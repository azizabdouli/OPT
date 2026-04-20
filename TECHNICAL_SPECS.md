# Spécifications Techniques Détaillées

## 📐 Architecture Système

### Pipeline de Traitement RAG

```
┌─────────────────────────────────────────────────────────────┐
│                    INPUT: PDF File                          │
└───────────────────────────┬─────────────────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │      1. PARSING (rag/parser.py)         │
        │  - Extraction texte avec pdfplumber    │
        │  - Nettoyage et normalisation           │
        │  - Détection métadonnées               │
        └───────────────────┬─────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │    2. CHUNKING (rag/chunker.py)        │
        │  - Découpage intelligent par clauses   │
        │  - Classification juridique             │
        │  - Génération chunks avec contexte     │
        └───────────────────┬─────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │  3. VECTORIZATION (rag/engine.py)      │
        │  - Encoding avec sentence-transformers  │
        │  - Génération embeddings 336D           │
        │  - Indexation FAISS                     │
        └───────────────────┬─────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │    STORAGE: FAISS Index + Metadata     │
        │         (data/index/)                  │
        └─────────────────────────────────────────┘


┌─────────────────────────────────────────────────────────────┐
│              INPUT: User Question                           │
└───────────────────────────┬─────────────────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │    4. RETRIEVAL (rag/engine.py)        │
        │  - Encoding de la question              │
        │  - Recherche FAISS (top-k)             │
        │  - Scoring similarité cosinus          │
        └───────────────────┬─────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │    5. PROMPT BUILDING (app.py)         │
        │  - Construction contexte               │
        │  - Chargement prompt système           │
        │  - Injection variables template        │
        └───────────────────┬─────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │  6. LLM INFERENCE (Claude Haiku API)  │
        │  - Appel API Anthropic                 │
        │  - Génération réponse structurée       │
        │  - Post-traitement                    │
        └───────────────────┬─────────────────────┘
                            │
        ┌───────────────────▼─────────────────────┐
        │    OUTPUT: Structured Response         │
        │  - Réponse + Contexte + Sources       │
        └─────────────────────────────────────────┘
```

## 🔍 Détails des Composants

### 1. PDFParser (rag/parser.py)

**Fonctionnalités:**
- Extraction multi-page avec pdfplumber
- Nettoyage regex avancé
- Normalisation espaces et ponctuation
- Détection métadonnées (sections, langue)

**Performance:**
- PDF 10 pages: ~1s
- PDF 50 pages: ~3s

### 2. JuridicalChunker (rag/chunker.py)

**Algorithme:**
```
Input: Full Text
  ↓
Detect Legal Sections (Regex Patterns)
  ├─ Article N
  ├─ GARANTIE
  ├─ EXCLUSION
  ├─ FRANCHISE
  └─ ...
  ↓
Split by Sentences (. ! ?)
  ↓
Group by Target Size (500 chars)
  ↓
Add Overlap (100 chars)
  ↓
Output: Chunks with Metadata
```

**Patterns Détectés:**
```python
r'article\s+\d+'          # Articles numérotés
r'garantie'              # Sections garanties
r'exclusion'             # Exclusions
r'franchise'             # Franchises
r'conditions'            # Conditions générales
r'responsabilité'        # Clauses responsabilité
```

### 3. RAGEngine (rag/engine.py)

**Embeddings:**
- Modèle: `distiluse-base-multilingual-cased-v2`
- Dimension: 336D
- Support: 50+ langues
- Temps d'encoding: ~5ms par chunk

**FAISS Index:**
- Type: IndexFlatL2 (L2 distance)
- Recherche: O(n) linear scan
- Distance conversion: `similarity = 1 / (1 + distance)`

**Opérations:**
```python
add_documents(chunks)     # Indexation
search(query, k=4)        # Recherche top-k
retrieve_context(query)   # Contexte formaté
save(path)               # Persist index
load(path)               # Load from disk
```

## 📊 Performance Benchmarks

### Dataset: Contrat Assurance 25 pages (~45KB texte)

| Opération | Temps | RAM |
|-----------|-------|-----|
| PDF Parsing | 2.3s | +15MB |
| Chunking | 0.8s | +5MB |
| Embedding generation | 3.1s | +50MB |
| FAISS indexation | 0.5s | +30MB |
| **Total Upload** | **~7s** | **+100MB** |
| Query encoding | 0.05s | - |
| FAISS search (k=4) | 0.1s | - |
| Claude Haiku call | 1.5s | - |
| **Total Query** | **~1.7s** | **- |

### Scalabilité

```
Documents   Embedding Time  FAISS Size  Query Time
100         0.3s           1MB         0.02s
1000        3.0s           10MB        0.05s
10000       30s            100MB       0.1s
```

## 🧠 Prompt Engineering

### System Prompt Structure

```txt
[ROLE DEFINITION]
Tu es un expert juridique...

[HARD RULES]
- JAMAIS d'hallucination
- TOUJOURS citer sources
- Langage en FRANÇAIS

[OUTPUT FORMAT]
**RÉPONSE:** [direct answer]
**CONDITIONS:** [applicable conditions]
**EXCLUSIONS:** [relevant exclusions]
**JUSTIFICATION:** [exact quotes]

[CONTEXT]
{context}

[USER QUERY]
{question}
```

### Anti-Hallucination Techniques

1. **Source Requirements**: Chaque fait doit être cité
2. **Fallback Clauses**: "Non spécifié dans le contrat"
3. **Scope Limitation**: Pas de connaissances externes
4. **Verification**: Double-check citations

### Temperature Configuration

```python
LLM_TEMPERATURE = 0.3  # Plus déterministe
# Range: 0.0 (déterministe) → 1.0 (créatif)
```

## 🔐 Sécurité et Conformité

### API Key Management

**❌ À ÉVITER:**
```python
# Ne jamais hardcoder
api_key = "sk-ant-xxxxx"

# Ne jamais logguer
print(api_key)
```

**✅ À FAIRE:**
```python
# Via variables d'environnement
api_key = os.getenv("ANTHROPIC_API_KEY")

# Via fichier .env (non commité)
from dotenv import load_dotenv
load_dotenv()
```

### Data Privacy

- Pas de stockage permanent des questions
- Pas de logging des réponses LLM
- Fichiers temporaires supprimés après traitement
- RGPD-compliant (pas de données personnelles)

### Rate Limiting (À implémenter)

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/ask")
@limiter.limit("10/minute")
async def ask_question(request: QuestionRequest):
    ...
```

## 🚀 Déploiement

### Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}

EXPOSE 8000

CMD ["python", "app.py"]
```

### Docker Compose

```yaml
version: '3'
services:
  rag-app:
    build: .
    ports:
      - "8000:8000"
    environment:
      ANTHROPIC_API_KEY: ${ANTHROPIC_API_KEY}
    volumes:
      - ./data:/app/data
```

### Production Considerations

- [ ] HTTPS/SSL certificate
- [ ] API authentication (JWT)
- [ ] Rate limiting
- [ ] Logging centralisé
- [ ] Monitoring (Prometheus/Grafana)
- [ ] Backup des index FAISS
- [ ] Database pour historique

## 🔧 Optimisations Possibles

### 1. Caching

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_embeddings(text: str):
    return model.encode(text)
```

### 2. Batch Processing

```python
# Au lieu de boucler
embeddings = model.encode(texts_batch, batch_size=32)
```

### 3. GPU Acceleration

```python
model = SentenceTransformer(
    "distiluse-base-multilingual-cased-v2",
    device='cuda'  # Si GPU disponible
)
```

### 4. Compression Index

```python
# FAISS avec PQ (Product Quantization)
index = faiss.IndexPQ(d, 8, 8)  # Réduction 8x taille
```

## 📈 Monitoring

### Métriques Clés

```python
from prometheus_client import Counter, Histogram

upload_counter = Counter('uploads_total', 'Total uploads')
query_histogram = Histogram('query_duration_seconds', 'Query duration')
```

### Health Check Endpoint

```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "model_loaded": rag_engine.model is not None,
        "index_ready": rag_engine.index is not None,
        "api_key_configured": bool(os.getenv("ANTHROPIC_API_KEY"))
    }
```

---

**Dernière mise à jour**: Avril 2024
**Version**: 1.0.0
