"""
Configuration de l'application RAG
"""

# Configuration FastAPI
FASTAPI_HOST = "0.0.0.0"
FASTAPI_PORT = 8000
FASTAPI_RELOAD = True

# Configuration RAG
RAG_CHUNK_SIZE = 500           # Taille des chunks en caractères
RAG_CHUNK_OVERLAP = 100        # Chevauchement entre chunks
RAG_TOP_K_RETRIEVAL = 4        # Nombre de documents à récupérer
RAG_EMBEDDING_MODEL = "distiluse-base-multilingual-cased-v2"

# Configuration LLM
LLM_MODEL = "claude-3-5-haiku-20241022"
LLM_MAX_TOKENS = 1024
LLM_TEMPERATURE = 0.3  # Plus bas = plus déterministe

# Chemins
UPLOAD_DIR = "data/uploads"
INDEX_DIR = "data/index"
TEMPLATES_DIR = "templates"
PROMPTS_DIR = "prompts"

# Limites
MAX_FILE_SIZE_MB = 50
MAX_TEXT_LENGTH = 1_000_000  # 1M caractères
MAX_QUESTION_LENGTH = 500

# Debug
DEBUG = False
VERBOSE = True
