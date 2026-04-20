"""
Application FastAPI RAG pour l'analyse de contrats d'assurance
"""
import os
import shutil
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from anthropic import Anthropic

from rag.parser import PDFParser
from rag.chunker import JuridicalChunker
from rag.engine import RAGEngine


# Configuration
UPLOAD_DIR = "data/uploads"
INDEX_DIR = "data/index"
TEMPLATES_DIR = "templates"
PROMPTS_DIR = "prompts"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(INDEX_DIR, exist_ok=True)

# Initialiser l'app FastAPI
app = FastAPI(title="RAG Insurance Analyzer")

# Ajouter CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware personnalisé pour logger les erreurs
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Middleware pour logger les erreurs"""
    try:
        response = await call_next(request)
        if response.status_code == 400 and request.url.path == "/upload":
            print(f"[400 ERROR] /upload - Headers: {dict(request.headers)}")
        return response
    except Exception as e:
        print(f"[MIDDLEWARE ERROR] {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": f"Erreur serveur: {str(e)}"}
        )

# Variables globales
rag_engine = RAGEngine()

# Initialiser Anthropic avec gestion d'erreur
try:
    anthropic_client = Anthropic()
    print("[APP] ✓ Client Anthropic initialisé")
except Exception as e:
    print(f"[APP WARNING] Anthropic non configuré: {str(e)}")
    print("[APP] Configurez la clé API: export ANTHROPIC_API_KEY=votre_cle")
    anthropic_client = None

current_pdf_name = None


class QuestionRequest(BaseModel):
    """Modèle pour les requêtes de questions"""
    question: str


@app.get("/")
async def get_home():
    """Retourne la page HTML principale"""
    return FileResponse(os.path.join(TEMPLATES_DIR, "index.html"))


@app.get("/favicon.ico")
async def get_favicon():
    """Retourne le favicon de l'application"""
    favicon_path = os.path.join(TEMPLATES_DIR, "favicon.ico")
    if os.path.exists(favicon_path):
        return FileResponse(favicon_path, media_type="image/x-icon")
    else:
        # Retourner un 204 No Content si le favicon n'existe pas
        from fastapi.responses import Response
        return Response(status_code=204)


@app.get("/ping")
async def ping():
    """Endpoint pour vérifier que le serveur est actif"""
    return {"status": "OK", "message": "Serveur en ligne"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Endpoint pour télécharger et traiter un PDF
    
    1. Sauvegarde le fichier
    2. Extrait le texte
    3. Découpe en clauses
    4. Crée les embeddings
    5. Indexe dans FAISS
    """
    global current_pdf_name
    
    print(f"\n[UPLOAD] =================================")
    print(f"[UPLOAD] Fichier reçu: {file.filename}")
    print(f"[UPLOAD] Content-Type: {file.content_type}")
    print(f"[UPLOAD] Size: {file.size if hasattr(file, 'size') else 'unknown'}")
    print(f"[UPLOAD] =================================\n")
    
    try:
        # Validation 1: Vérifier le nom du fichier
        if not file.filename:
            print("[UPLOAD ERROR] file.filename est None/vide")
            raise HTTPException(status_code=400, detail="Fichier non reçu")
        
        if not file.filename.lower().endswith('.pdf'):
            print(f"[UPLOAD ERROR] Extension non-PDF: {file.filename}")
            raise HTTPException(status_code=400, detail="Seuls les fichiers PDF sont acceptés")
        
        # Validation 2: Lire et vérifier le contenu
        print("[UPLOAD] Lecture du fichier...")
        content = await file.read()
        
        if not content:
            print("[UPLOAD ERROR] Contenu vide")
            raise HTTPException(status_code=400, detail="Le fichier reçu est vide")
        
        print(f"[UPLOAD] Fichier lu: {len(content)} bytes")
        
        # Validation 3: Vérifier que c'est un PDF valide
        if not content.startswith(b'%PDF'):
            print("[UPLOAD ERROR] Pas une signature PDF valide")
            raise HTTPException(status_code=400, detail="Le fichier n'est pas un PDF valide")
        
        # Sauvegarder le fichier
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as f:
            f.write(content)
        
        print(f"[UPLOAD] Fichier sauvegardé: {file_path}")
        current_pdf_name = file.filename
        
        # Étape 1: Extraction du texte
        print("[UPLOAD] Extraction du texte PDF...")
        pdf_parser = PDFParser()
        try:
            text = pdf_parser.extract_text(file_path)
        except Exception as extract_error:
            error_msg = str(extract_error)
            print(f"[UPLOAD ERROR] {error_msg}")
            raise HTTPException(status_code=400, detail=error_msg)
        
        print(f"[UPLOAD] ✓ Texte extrait: {len(text)} caractères")
        
        # Étape 2: Découpage intelligent
        print("[UPLOAD] Découpage en clauses...")
        chunker = JuridicalChunker(chunk_size=500, overlap=100)
        chunks = chunker.chunk_text(text)
        
        if not chunks:
            print("[UPLOAD ERROR] Aucune clause détectée")
            raise HTTPException(status_code=400, detail="Aucune clause détectée")
        
        print(f"[UPLOAD] {len(chunks)} clauses créées")
        
        # Étape 3: Création des embeddings et indexation
        print("[UPLOAD] Création des embeddings et indexation FAISS...")
        global rag_engine
        rag_engine = RAGEngine()  # Réinitialiser le moteur
        rag_engine.add_documents(chunks)
        rag_engine.save(INDEX_DIR)
        
        print("[UPLOAD] ✓ Indexation complète\n")
        
        return {
            "status": "success",
            "message": f"Contrat analysé avec succès",
            "file_name": file.filename,
            "chunks_count": len(chunks),
            "text_length": len(text)
        }
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"[UPLOAD ERROR] Exception: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Erreur: {str(e)}")


@app.post("/ask")
async def ask_question(request: QuestionRequest):
    """
    Endpoint pour poser une question sur le contrat
    
    1. Recherche les clauses pertinentes (retrieval)
    2. Construit le prompt
    3. Appelle Claude Haiku
    4. Retourne la réponse structurée
    """
    print(f"[ASK] Question reçue: {request.question}")
    
    try:
        if not request.question or len(request.question.strip()) == 0:
            print("[ASK ERROR] Question vide")
            raise HTTPException(status_code=400, detail="Veuillez poser une question")
        
        # Vérifier que le moteur a des documents
        if rag_engine.index is None or len(rag_engine.documents) == 0:
            print("[ASK ERROR] Aucun contrat chargé")
            raise HTTPException(
                status_code=400,
                detail="Veuillez d'abord télécharger et analyser un contrat"
            )
        
        # Étape 1: Recherche des clauses pertinentes
        print(f"[ASK] Recherche de clauses pertinentes...")
        search_results = rag_engine.search(request.question, k=4)
        print(f"[ASK] {len(search_results)} résultats trouvés")
        
        if not search_results:
            context = "Aucun document pertinent trouvé"
        else:
            # Formatter le contexte
            context_parts = []
            for i, result in enumerate(search_results, 1):
                section = result['section_type']
                text = result['text']
                similarity = f"{result['similarity']*100:.1f}%"
                context_parts.append(f"[{section}] (pertinence: {similarity})\n{text}")
            context = "\n\n".join(context_parts)
        
        # Étape 2: Charger le prompt système
        prompt_path = os.path.join(PROMPTS_DIR, "system_prompt.txt")
        if not os.path.exists(prompt_path):
            print(f"[ASK ERROR] Fichier prompt introuvable: {prompt_path}")
            raise HTTPException(status_code=500, detail=f"Fichier de configuration manquant")
        
        with open(prompt_path, 'r', encoding='utf-8') as f:
            system_prompt_template = f.read()
        
        # Étape 3: Construire le prompt final
        system_prompt = system_prompt_template.format(
            context=context,
            question=request.question
        )
        
        # Étape 4: Appeler Claude Haiku
        print("[ASK] Appel à Claude Haiku...")
        answer_text = None
        
        if anthropic_client is not None:
            try:
                message = anthropic_client.messages.create(
                    model="claude-3-5-haiku-20241022",
                    max_tokens=1024,
                    messages=[
                        {
                            "role": "user",
                            "content": system_prompt
                        }
                    ]
                )
                answer_text = message.content[0].text
                print("[ASK] ✓ Réponse générée par Claude")
            except Exception as api_error:
                print(f"[ASK WARNING] Erreur API: {str(api_error)}")
                answer_text = None  # Fallback
        
        # Si Anthropic n'est pas disponible, utiliser le contexte seul
        if answer_text is None:
            print("[ASK] Mode démo - Réponse basée sur le contexte RAG seul")
            answer_text = f"""📚 RÉPONSE BASÉE SUR LE CONTEXTE RAG
(Sans Claude API - Mode Démonstration)

Voici la réponse construite à partir du contexte pertinent trouvé:

{context}

---
Note: Pour obtenir une réponse complète avec Claude 3.5 Haiku, configurez votre clé API:
export ANTHROPIC_API_KEY=sk-ant-votre-cle
"""
        
        return {
            "status": "success",
            "question": request.question,
            "answer": answer_text,
            "context": context,
            "sources_count": len(search_results)
        }
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"[ASK ERROR] Exception: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Erreur lors du traitement: {str(e)}")


@app.get("/status")
async def get_status():
    """Retourne le statut actuel de l'application"""
    return {
        "status": "running",
        "current_pdf": current_pdf_name,
        "documents_indexed": len(rag_engine.documents),
        "has_index": rag_engine.index is not None
    }


@app.post("/clear")
async def clear_data():
    """Nettoie les données et réinitialise l'application"""
    try:
        global rag_engine, current_pdf_name
        
        # Nettoyer les répertoires
        for directory in [UPLOAD_DIR, INDEX_DIR]:
            if os.path.exists(directory):
                shutil.rmtree(directory)
            os.makedirs(directory, exist_ok=True)
        
        # Réinitialiser les variables
        rag_engine = RAGEngine()
        current_pdf_name = None
        
        return {
            "status": "success",
            "message": "Données supprimées et application réinitialisée"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
