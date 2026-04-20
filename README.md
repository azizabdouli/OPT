# RAG Insurance Analyzer

Analyseur de contrats d'assurance tunisiens utilisant la Génération Augmentée par Récupération (RAG) avec Claude Haiku.

## 🎯 Fonctionnalités

- ✅ Upload de contrats PDF
- ✅ Extraction intelligente de clauses (Garanties, Exclusions, Franchises)
- ✅ Recherche sémantique avec embeddings multilinguales
- ✅ Réponses structurées basées sur Claude Haiku API
- ✅ Interface web simple et intuitive
- ✅ Stricte conformité anti-hallucination

## 🛠️ Installation

### Prérequis
- Python 3.8+
- Clé API Anthropic (Claude Haiku)

### Étapes

1. **Cloner/Créer le projet**
```bash
cd rag_insurance
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# ou
source venv/bin/activate  # Linux/Mac
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer la clé API**
```bash
# Windows
set ANTHROPIC_API_KEY=votre_clé_api

# Linux/Mac
export ANTHROPIC_API_KEY=votre_clé_api
```

5. **Lancer l'application**
```bash
python app.py
```

L'application sera disponible à `http://localhost:8000`

## 📁 Structure du Projet

```
rag_insurance/
├── app.py                      # Application FastAPI principale
├── requirements.txt            # Dépendances
├── README.md                   # Documentation
├── rag/
│   ├── __init__.py
│   ├── parser.py              # Extraction PDF
│   ├── chunker.py             # Découpage intelligente
│   └── engine.py              # Moteur RAG + FAISS
├── templates/
│   └── index.html             # Interface utilisateur
├── prompts/
│   └── system_prompt.txt      # Prompt système Claude
└── data/
    ├── uploads/               # PDFs téléchargés
    └── index/                 # Index FAISS
```

## 🚀 Utilisation

### Via Interface Web

1. Accédez à `http://localhost:8000`
2. Téléchargez un contrat PDF
3. Posez votre question
4. Obtenez une réponse structurée avec citations

### Via API REST

**Upload PDF:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@contrat.pdf"
```

**Poser une Question:**
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question":"Quelles sont les garanties principales?"}'
```

**Vérifier le Statut:**
```bash
curl "http://localhost:8000/status"
```

**Réinitialiser:**
```bash
curl -X POST "http://localhost:8000/clear"
```

## 📋 Exemples de Questions

- "Quelles sont les garanties couvrant les dégâts d'eau?"
- "Quelles sont les exclusions de couverture?"
- "Quel est le montant de la franchise?"
- "Quelles conditions doivent être remplies pour le remboursement?"
- "Quelle est la durée de couverture?"

## 🔒 Sécurité et Conformité

- **Anti-Hallucination**: Réponses basées UNIQUEMENT sur le contrat
- **Citations Obligatoires**: Chaque réponse cite ses sources
- **Langue Française**: Réponses toujours en français
- **Format Structuré**: Réponse / Conditions / Exclusions / Justification

## 📊 Architecture Technique

### Pipeline RAG

```
PDF → Extraction → Chunking → Embeddings → FAISS Index
                                            ↓
                              Query (Question utilisateur)
                                            ↓
                              Retrieval (Top-4 clauses)
                                            ↓
                              Prompt Construction
                                            ↓
                              Claude Haiku API
                                            ↓
                              Response (Structurée)
```

### Modèles Utilisés

- **Embeddings**: `distiluse-base-multilingual-cased-v2` (336 dimensions)
- **LLM**: Claude 3.5 Haiku (Anthropic)
- **Vector DB**: FAISS (IndexFlatL2)

## ⚙️ Configuration Avancée

### Modifier la taille des chunks
Éditer `rag/chunker.py`:
```python
chunker = JuridicalChunker(chunk_size=600, overlap=150)
```

### Modifier le nombre de résultats
Éditer `app.py` dans la fonction `ask_question`:
```python
search_results = rag_engine.search(request.question, k=5)  # Au lieu de 4
```

### Utiliser un autre modèle d'embeddings
Éditer `rag/engine.py`:
```python
self.model = SentenceTransformer("autre-modèle-multilingual")
```

## 🐛 Troubleshooting

**"ANTHROPIC_API_KEY not found"**
- Vérifiez que votre clé API est correctement configurée

**"Aucun document indexé"**
- Assurez-vous d'avoir téléchargé et traité un PDF

**"Impossible d'extraire le texte du PDF"**
- Le PDF peut être image/scannérisé
- Utilisez un PDF textuel

**"Erreur FAISS"**
- Réinstallez faiss-cpu: `pip install --upgrade --force-reinstall faiss-cpu`

## 📝 Limitations Connues

- PDFs scannérisés non supportés (utilisez OCR d'abord)
- Taille max recommandée: 50 pages
- Temps de traitement: 5-10 secondes pour 20 pages

## 🔄 Mises à jour Futures

- Support de l'OCR pour PDFs scannérisés
- Export des réponses en PDF
- Historique des questions/réponses
- Support multilingue avancé
- Dashboard d'analyse

## 📄 Licence

MIT License - Libre d'utilisation

## 📞 Support

Pour les problèmes ou suggestions:
- Consultez le fichier de log
- Vérifiez les statuts des services externes
- Testez avec un PDF d'exemple simple

---

**Version**: 1.0.0
**Dernière mise à jour**: Avril 2024
