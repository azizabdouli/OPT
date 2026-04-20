"""
Moteur RAG principal pour la recherche et génération de réponses
"""
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Tuple
import json
import os


class RAGEngine:
    """Moteur de recherche et génération augmentée par récupération"""
    
    def __init__(self, model_name: str = "distiluse-base-multilingual-cased-v2"):
        """
        Initialise le moteur RAG
        
        Args:
            model_name: Nom du modèle sentence-transformers
        """
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.documents = []
        self.metadata = []
    
    def add_documents(self, chunks: List[Dict]) -> None:
        """
        Ajoute des documents à l'index
        
        Args:
            chunks: Liste de dictionnaires avec 'text' et 'section_type'
        """
        # Extraire les textes
        texts = [chunk['text'] for chunk in chunks]
        
        # Générer les embeddings
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        embeddings = np.array(embeddings, dtype=np.float32)
        
        # Créer l'index FAISS
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)
        
        # Stocker les documents et métadonnées
        self.documents = texts
        self.metadata = chunks
    
    def search(self, query: str, k: int = 4) -> List[Dict]:
        """
        Recherche les k documents les plus pertinents
        
        Args:
            query: Question/requête
            k: Nombre de résultats à retourner
            
        Returns:
            Liste de dictionnaires avec document et score de similarité
        """
        if self.index is None or len(self.documents) == 0:
            return []
        
        # Encoder la requête
        query_embedding = self.model.encode([query], convert_to_numpy=True)
        query_embedding = np.array(query_embedding, dtype=np.float32)
        
        # Rechercher dans l'index
        distances, indices = self.index.search(query_embedding, min(k, len(self.documents)))
        
        # Formatter les résultats
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.documents):
                results.append({
                    'text': self.documents[idx],
                    'section_type': self.metadata[idx].get('section_type', 'AUTRE'),
                    'distance': float(distance),
                    'similarity': float(1 / (1 + distance))  # Convertir distance en similarité
                })
        
        return results
    
    def retrieve_context(self, query: str, k: int = 4) -> str:
        """
        Récupère le contexte pour une requête (texte formaté)
        
        Args:
            query: Question
            k: Nombre de documents
            
        Returns:
            Contexte formaté en texte
        """
        results = self.search(query, k)
        
        if not results:
            return "Aucun document pertinent trouvé."
        
        context_parts = []
        for i, result in enumerate(results, 1):
            section = result['section_type']
            text = result['text'][:200]  # Limiter à 200 caractères
            context_parts.append(f"[{section}] {text}...")
        
        return "\n".join(context_parts)
    
    def save(self, path: str) -> None:
        """
        Sauvegarde l'index et les métadonnées
        
        Args:
            path: Chemin du répertoire de sauvegarde
        """
        os.makedirs(path, exist_ok=True)
        
        # Sauvegarder l'index FAISS
        if self.index is not None:
            faiss.write_index(self.index, os.path.join(path, "faiss.index"))
        
        # Sauvegarder métadonnées et documents
        data = {
            'documents': self.documents,
            'metadata': self.metadata
        }
        with open(os.path.join(path, "data.json"), 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def load(self, path: str) -> None:
        """
        Charge l'index et les métadonnées
        
        Args:
            path: Chemin du répertoire de sauvegarde
        """
        # Charger l'index FAISS
        index_path = os.path.join(path, "faiss.index")
        if os.path.exists(index_path):
            self.index = faiss.read_index(index_path)
        
        # Charger métadonnées et documents
        data_path = os.path.join(path, "data.json")
        if os.path.exists(data_path):
            with open(data_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.documents = data['documents']
                self.metadata = data['metadata']
