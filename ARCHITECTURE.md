# Schémas Visuels - Architecture RAG Insurance

## 1. Pipeline Complet de Traitement

```
╔═══════════════════════════════════════════════════════════════════════════╗
║                     RAG INSURANCE ANALYZER PIPELINE                      ║
╚═══════════════════════════════════════════════════════════════════════════╝

PHASE 1: INGESTION (Upload)
═══════════════════════════════════════════════════════════════════════════

    User                Web UI              Backend             Storage
     │                   │                   │                    │
     │  Select PDF       │                   │                    │
     ├──────────────────>│                   │                    │
     │                   │  POST /upload      │                    │
     │                   ├──────────────────>│                    │
     │                   │                   │ Read File          │
     │                   │                   ├───────────────────>│
     │                   │                   │<───────────────────┤
     │                   │                   │ PDF Loaded         │
     │                   │                   │                    │
     │                   │                   │ ┌─────────────────┐
     │                   │                   │ │ 1. PDF Parsing  │
     │                   │                   │ │ pdfplumber      │
     │                   │                   │ └─────────────────┘
     │                   │                   │      ↓
     │                   │                   │ ┌─────────────────┐
     │                   │                   │ │ 2. Text Clean  │
     │                   │                   │ │ Regex Patterns │
     │                   │                   │ └─────────────────┘
     │                   │                   │      ↓
     │                   │                   │ ┌─────────────────┐
     │                   │                   │ │ 3. Chunking    │
     │                   │                   │ │ Section Detect │
     │                   │                   │ └─────────────────┘
     │                   │                   │      ↓
     │                   │                   │ ┌─────────────────┐
     │                   │                   │ │ 4. Embeddings  │
     │                   │                   │ │ S-Transformers │
     │                   │                   │ └─────────────────┘
     │                   │                   │      ↓
     │                   │                   │ ┌─────────────────┐
     │                   │                   │ │ 5. FAISS Index │
     │                   │                   │ │ 336D vectors   │
     │                   │                   │ └─────────────────┘
     │                   │                   │      ↓
     │                   │  Response (Success)
     │                   │<───────────────────┤
     │  ✓ Analyzed       │                    │
     │<──────────────────┤                    │
```

PHASE 2: RECHERCHE (Query)
═══════════════════════════════════════════════════════════════════════════

    User                Web UI              Backend            Storage
     │                   │                   │                   │
     │  Question?        │                   │                   │
     ├──────────────────>│                   │                   │
     │                   │  POST /ask         │                   │
     │                   ├──────────────────>│                   │
     │                   │                   │ ┌──────────────┐
     │                   │                   │ │ 1. Encode    │ Load Index
     │                   │                   │ │ Question     │<─────────┤
     │                   │                   │ │ 336D vector  │        │
     │                   │                   │ └──────────────┘
     │                   │                   │       ↓
     │                   │                   │ ┌──────────────┐
     │                   │                   │ │ 2. FAISS     │
     │                   │                   │ │ Search top-4 │
     │                   │                   │ └──────────────┘
     │                   │                   │       ↓
     │                   │                   │ ┌──────────────┐
     │                   │                   │ │ 3. Context   │
     │                   │                   │ │ Building     │
     │                   │                   │ └──────────────┘
     │                   │                   │       ↓
     │                   │                   │ ┌──────────────┐
     │                   │                   │ │ 4. Prompt    │
     │                   │                   │ │ Construction │
     │                   │                   │ └──────────────┘
     │                   │                   │       ↓
     │                   │                   │   ╔════════════════════╗
     │                   │                   │   ║ Claude Haiku API   ║
     │                   │                   │   ║ Text Generation    ║
     │                   │                   │   ╚════════════════════╝
     │                   │                   │       ↓
     │                   │  Structured Response
     │                   │<───────────────────┤
     │  Answer Formatted │                    │
     │<──────────────────┤                    │
```

## 2. Structure de Fichiers

```
rag_insurance/
│
├── 📄 FICHIERS PRINCIPAUX
│   ├── app.py                    ← MAIN APPLICATION
│   ├── config.py                 ← Configuration
│   ├── requirements.txt          ← Dépendances
│   ├── run.bat / run.sh         ← Scripts lancement
│   └── test_api.py              ← Tests
│
├── 📁 RAG Module (rag/)
│   ├── __init__.py              ← Package init
│   ├── parser.py                ← PDF Parsing
│   │   ├── extract_text()       ✓ Extraction PDF
│   │   ├── _clean_text()        ✓ Nettoyage
│   │   └── extract_metadata()   ✓ Métadonnées
│   ├── chunker.py               ← Chunking intelligent
│   │   ├── chunk_text()         ✓ Découpage
│   │   ├── _identify_sections() ✓ Détection clauses
│   │   ├── _classify_section()  ✓ Classification
│   │   └── _chunk_section()     ✓ Split section
│   └── engine.py                ← Moteur RAG
│       ├── RAGEngine class      ✓ Classe principale
│       ├── add_documents()      ✓ Indexation
│       ├── search()             ✓ Recherche
│       └── save()/load()        ✓ Persistence
│
├── 🌐 Templates (templates/)
│   └── index.html              ← Interface Web
│       ├── Upload Zone         ✓ Drag-drop
│       ├── Question Form       ✓ Input/Button
│       ├── Response Display    ✓ Formatted output
│       └── Styling/JS          ✓ UX complète
│
├── 💬 Prompts (prompts/)
│   └── system_prompt.txt       ← Claude Instructions
│       ├── Rôle définition     ✓ Expert juridique
│       ├── Hard rules          ✓ Anti-hallucination
│       ├── Format obligatoire  ✓ Structure
│       ├── Language rules      ✓ Français
│       └── Context template    ✓ Injection variables
│
├── 💾 Data (data/)
│   ├── uploads/                ← PDFs téléchargés
│   ├── index/                  ← FAISS index
│   │   ├── faiss.index        ✓ Index sérialisé
│   │   └── data.json          ✓ Métadonnées
│   └── EXAMPLE_PDFS.md        ← Guide exemples
│
└── 📚 DOCUMENTATION
    ├── START_HERE.md           ← Point d'entrée
    ├── README.md               ← Documentation complète
    ├── QUICKSTART.md           ← 5 minutes
    ├── TECHNICAL_SPECS.md      ← Détails techniques
    ├── TEST_PLAN.md            ← Tests & QA
    ├── PROJECT_SUMMARY.md      ← Résumé projet
    ├── ARCHITECTURE.md         ← Ce fichier
    ├── .gitignore              ← Exclusions git
    ├── requirements-dev.txt    ← Dev dependencies
    └── config.py               ← Configuration
```

## 3. Flow Diagramme Complet

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           USER INTERACTION                              │
└─────────────────────────────────────────────────────────────────────────┘
         │
         ├──> 1. UPLOAD PDF
         │         │
         │         └──> validators.py
         │              ├─ Filetype check
         │              └─ Size check
         │
         ├──> 2. PROCESS PDF
         │         │
         │         └──> parser.py (PDFParser)
         │              ├─ pdfplumber.open()
         │              ├─ page.extract_text()
         │              └─ _clean_text()
         │                  ├─ Remove extra spaces
         │                  └─ Normalize punctuation
         │
         ├──> 3. CHUNK TEXT
         │         │
         │         └──> chunker.py (JuridicalChunker)
         │              ├─ _identify_sections()
         │              │   ├─ Regex patterns
         │              │   ├─ "Article N"
         │              │   ├─ "GARANTIE"
         │              │   ├─ "EXCLUSION"
         │              │   └─ "FRANCHISE"
         │              ├─ _classify_section()
         │              │   └─ Section type
         │              └─ _chunk_section()
         │                  ├─ Split by sentences
         │                  ├─ Group by size
         │                  └─ Add overlap
         │
         ├──> 4. VECTORIZE
         │         │
         │         └──> engine.py (RAGEngine)
         │              ├─ SentenceTransformer
         │              │   └─ multilingual model
         │              ├─ model.encode()
         │              │   └─ 336D vectors
         │              └─ numpy arrays
         │
         ├──> 5. INDEX
         │         │
         │         └──> FAISS (IndexFlatL2)
         │              ├─ faiss.IndexFlatL2()
         │              ├─ index.add()
         │              └─ faiss.write_index()
         │
         ├──> [STORED STATE]
         │         │
         │         ├─ faiss.index (Serialized)
         │         ├─ documents (List)
         │         └─ metadata (JSON)
         │
         └──> 6. USER QUESTION
                   │
                   ├──> Query Encoding
                   │    └─ model.encode(question)
                   │
                   ├──> FAISS Search
                   │    ├─ index.search(query_vector, k=4)
                   │    └─ Get top-4 similar docs
                   │
                   ├──> Context Building
                   │    ├─ Format chunks
                   │    ├─ Add section types
                   │    └─ Add similarity scores
                   │
                   ├──> Prompt Construction
                   │    ├─ Load system_prompt.txt
                   │    ├─ Inject {context}
                   │    ├─ Inject {question}
                   │    └─ Add instructions
                   │
                   ├──> Claude Haiku API
                   │    ├─ POST /messages
                   │    ├─ model: claude-3-5-haiku-20241022
                   │    ├─ max_tokens: 1024
                   │    └─ temperature: 0.3
                   │
                   └──> Response Generation
                        ├─ **RÉPONSE:**
                        ├─ **CONDITIONS:**
                        ├─ **EXCLUSIONS:**
                        ├─ **JUSTIFICATION:**
                        └─ [Citations]

```

## 4. Data Flow Détaillé

```
UPLOAD PHASE
════════════════════════════════════════════════════════════════

PDF File (Binary)
    ↓
Save to Disk
    ↓ data/uploads/contract.pdf
Read as Binary
    ↓
PDFPlumber Parse
    ├─ Page 1 → "Article 1: Garanties..."
    ├─ Page 2 → "EXCLUSION: Les dommages..."
    ├─ Page 3 → "FRANCHISE: 150 DT"
    └─ ...
    ↓ Concatenated
Full Text (Str)
    ├─ Clean regex
    ├─ Remove dups
    └─ Normalize
    ↓ "Article 1: Garanties..."
Chunker Process
    ├─ Detect: Article, Garantie, Exclusion, Franchise
    ├─ Split by sentences
    ├─ Group by size (500 chars)
    └─ Add metadata {section_type, position}
    ↓
Chunks List
    ├─ Chunk 1: {text: "Garantie...", type: "GARANTIE"}
    ├─ Chunk 2: {text: "Exclusion...", type: "EXCLUSION"}
    └─ ...
    ↓
SentenceTransformer Encode
    ├─ For each chunk
    └─ Generate 336D vector
    ↓
Numpy Array (n_chunks × 336)
    ↓
FAISS Indexing
    ├─ Create IndexFlatL2
    ├─ Add vectors
    └─ Save to disk
    ↓
Persistent Storage
    ├─ data/index/faiss.index (Binary)
    └─ data/index/data.json (Metadata)


QUERY PHASE
════════════════════════════════════════════════════════════════

User Question (String)
    ├─ "Dégâts d'eau couverts?"
    ↓
SentenceTransformer Encode
    ├─ Same model as chunks
    └─ Generate 336D vector
    ↓
Query Vector (336D)
    ↓
FAISS Search
    ├─ L2 distance calculation
    ├─ Find top-4 closest vectors
    └─ Return indices + distances
    ↓
Retrieved Chunks (Top-4)
    ├─ Chunk 47: "Dégâts d'eau couverts..." (similarity: 0.95)
    ├─ Chunk 51: "Franchise 150 DT..." (similarity: 0.82)
    ├─ Chunk 12: "Conditions sinistre..." (similarity: 0.71)
    └─ Chunk 8: "Exclusions vétusté..." (similarity: 0.68)
    ↓
Format Context
    ├─ "[GARANTIE] Dégâts d'eau..."
    ├─ "[FRANCHISE] Franchise..."
    ├─ "[ARTICLE] Conditions..."
    └─ "[EXCLUSION] Exclusions..."
    ↓
Load system_prompt.txt
    ├─ Role: Expert juridique
    ├─ Rules: Anti-hallucination
    ├─ Format: Required structure
    └─ Template: {context}, {question}
    ↓
Build Full Prompt
    ├─ Role Definition
    ├─ Rules
    ├─ Format Instructions
    ├─ [CONTEXT]
    ├─ [QUESTION]
    ↓
Call Claude Haiku API
    ├─ Model: claude-3-5-haiku-20241022
    ├─ max_tokens: 1024
    ├─ temperature: 0.3 (deterministic)
    ├─ system prompt + user prompt
    ↓
Claude Response (Streaming)
    ├─ **RÉPONSE:**
    ├─ Oui, dégâts d'eau couverts
    ├─ **CONDITIONS:**
    ├─ Franchise 150 DT
    ├─ **EXCLUSIONS:**
    ├─ Vétusté, usure
    ├─ **JUSTIFICATION:**
    ├─ [Article 1]: "Dégâts d'eau..."
    ↓
Format & Return
    ├─ JSON Response
    ├─ Status: 200
    └─ Body: {answer, context, sources_count}
    ↓
Send to Frontend
    ├─ Parse JSON
    ├─ Format Display
    ├─ Show Response
    └─ Highlight Sources
    ↓
Display to User ✓

```

## 5. État du Système

```
┌─────────────────────────────────────┐
│      APPLICATION STATE MACHINE      │
└─────────────────────────────────────┘

STATE 1: IDLE
├─ No PDF loaded
├─ FAISS index: NULL
├─ Ask disabled
└─ Ready for upload

    ↓ (Upload PDF)

STATE 2: PROCESSING
├─ PDF parsing...
├─ Chunking...
├─ Embedding...
├─ Indexing...
└─ Loading indicator

    ↓ (Complete)

STATE 3: READY
├─ PDF loaded: "contract.pdf"
├─ FAISS index: 42 chunks
├─ Ask enabled
├─ Can process queries
└─ Show query form

    ↓ (Ask Question)

STATE 4: QUERYING
├─ Encoding question...
├─ Searching index...
├─ Calling Claude...
├─ Loading indicator
└─ Disable input

    ↓ (Response received)

STATE 5: RESPONSE_SHOWN
├─ Question: "..."
├─ Answer: "..."
├─ Context: "..."
├─ Can ask new question
└─ Back to STATE 4

    ↓ (Clear / New PDF)

STATE 1: IDLE (cycle)

```

## 6. Décision Tree - Routing

```
                        Request Received
                            │
                    ┌───────┴───────┐
                    │               │
                  GET /           POST /upload
                    │               │
            Return index.html    Validate PDF
                    │               │
                    │        ┌──────┴──────┐
                    │        │             │
                    │      Valid        Invalid
                    │        │             │
                    │      Process      Error 400
                    │        │             │
                    │        └──> Check: API Key
                    │               │
                    │         ┌─────┴─────┐
                    │         │           │
                    │        Set       Not Set
                    │         │           │
                    │      Continue    Warn (Continue anyway)
                    │         │           │
                    │         └─────┬─────┘
                    │               │
                    │            Parse PDF
                    │               │
                    │            Chunk Text
                    │               │
                    │            Vectorize
                    │               │
                    │            Index FAISS
                    │               │
                    │            Save Index
                    │               │
                    │            Return 200 OK


                        POST /ask
                            │
                    Validate Question
                            │
                    ┌──────┴──────┐
                    │             │
                  Valid       Invalid
                    │             │
                    │         Error 400
                    │             │
                  Check: Index
                    │
            ┌───────┴────────┐
            │                │
         Loaded          Not Loaded
            │                │
         Search          Error 400
            │
        Encode Query
            │
        FAISS Search
            │
        Retrieve Context
            │
        Build Prompt
            │
        Call Claude API
            │
        Format Response
            │
        Return 200 OK + Answer

```

---

**Diagrammes créés**: 6
**Dernière mise à jour**: Avril 2024
