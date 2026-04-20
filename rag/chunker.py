"""
Module pour le découpage intelligent du texte en clauses juridiques
"""
import re
from typing import List, Dict


class JuridicalChunker:
    """Découpage du texte en clauses juridiques intelligentes"""
    
    # Mots-clés pour détecter les sections principales
    SECTION_KEYWORDS = [
        r'article\s+\d+',
        r'garantie',
        r'exclusion',
        r'franchise',
        r'conditions',
        r'clauses',
        r'responsabilité',
        r'assurance',
        r'couverture',
        r'prestations',
        r'obligations',
        r'résiliation'
    ]
    
    def __init__(self, chunk_size: int = 500, overlap: int = 100):
        """
        Initialise le chunker
        
        Args:
            chunk_size: Taille cible d'un chunk (caractères)
            overlap: Chevauchement entre chunks (caractères)
        """
        self.chunk_size = chunk_size
        self.overlap = overlap
    
    def chunk_text(self, text: str) -> List[Dict]:
        """
        Découpe le texte en chunks intelligents avec contexte juridique
        
        Args:
            text: Texte à découper
            
        Returns:
            Liste de dictionnaires avec chunk et métadonnées
        """
        # D'abord, identifier les sections
        sections = self._identify_sections(text)
        
        chunks = []
        
        if sections:
            # Chunking basé sur les sections détectées
            for section_type, section_text in sections:
                section_chunks = self._chunk_section(section_text, section_type)
                chunks.extend(section_chunks)
        else:
            # Fallback: chunking simple par taille
            chunks = self._chunk_by_size(text)
        
        return chunks
    
    def _identify_sections(self, text: str) -> List[tuple]:
        """
        Identifie les sections principales du contrat
        
        Args:
            text: Texte complet
            
        Returns:
            Liste de tuples (type_section, texte_section)
        """
        sections = []
        
        # Convertir en minuscules pour la détection
        text_lower = text.lower()
        
        # Pattern pour détecter les articles
        article_pattern = r'(article\s+\d+[^A-Z]*?)(?=article\s+\d+|garantie|exclusion|$)'
        
        articles = re.finditer(article_pattern, text_lower, re.IGNORECASE | re.DOTALL)
        
        for match in articles:
            section_text = text[match.start():match.end()]
            section_type = self._classify_section(section_text)
            sections.append((section_type, section_text))
        
        return sections
    
    def _classify_section(self, text: str) -> str:
        """
        Classifie le type de section
        
        Args:
            text: Texte de la section
            
        Returns:
            Type de section (GARANTIE, EXCLUSION, FRANCHISE, ARTICLE, AUTRE)
        """
        text_lower = text.lower()
        
        if 'garantie' in text_lower:
            return 'GARANTIE'
        elif 'exclusion' in text_lower:
            return 'EXCLUSION'
        elif 'franchise' in text_lower:
            return 'FRANCHISE'
        elif re.search(r'article\s+\d+', text_lower):
            return 'ARTICLE'
        else:
            return 'AUTRE'
    
    def _chunk_section(self, section_text: str, section_type: str) -> List[Dict]:
        """
        Découpe une section en chunks
        
        Args:
            section_text: Texte de la section
            section_type: Type de section
            
        Returns:
            Liste de chunks
        """
        chunks = []
        
        # Si section petite, retourner en un chunk
        if len(section_text) <= self.chunk_size:
            chunks.append({
                'text': section_text.strip(),
                'section_type': section_type,
                'position': 0
            })
            return chunks
        
        # Sinon, découper par phrases
        sentences = re.split(r'(?<=[.!?])\s+', section_text)
        
        current_chunk = ""
        position = 0
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) < self.chunk_size:
                current_chunk += " " + sentence
            else:
                if current_chunk:
                    chunks.append({
                        'text': current_chunk.strip(),
                        'section_type': section_type,
                        'position': position
                    })
                    position += 1
                current_chunk = sentence
        
        # Ajouter le dernier chunk
        if current_chunk:
            chunks.append({
                'text': current_chunk.strip(),
                'section_type': section_type,
                'position': position
            })
        
        return chunks
    
    def _chunk_by_size(self, text: str) -> List[Dict]:
        """
        Découpe le texte par taille fixe (fallback)
        
        Args:
            text: Texte à découper
            
        Returns:
            Liste de chunks
        """
        chunks = []
        position = 0
        
        for i in range(0, len(text), self.chunk_size - self.overlap):
            chunk_text = text[i:i + self.chunk_size]
            
            if chunk_text.strip():
                section_type = self._classify_section(chunk_text)
                chunks.append({
                    'text': chunk_text.strip(),
                    'section_type': section_type,
                    'position': position
                })
                position += 1
        
        return chunks
