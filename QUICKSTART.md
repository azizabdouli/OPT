# Guide Rapide de Lancement

## ⚡ Démarrage Rapide (5 minutes)

### 1️⃣ Installer l'environnement
```bash
cd rag_insurance
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2️⃣ Configurer la clé API
```bash
# Windows PowerShell
$env:ANTHROPIC_API_KEY="sk-ant-..."

# Windows CMD
set ANTHROPIC_API_KEY=sk-ant-...

# Linux/Mac
export ANTHROPIC_API_KEY=sk-ant-...
```

### 3️⃣ Lancer l'application
```bash
python app.py
```

### 4️⃣ Accéder au navigateur
```
http://localhost:8000
```

---

## 📝 Exemple d'Utilisation

### Scénario: Analyser un contrat d'assurance

1. **Télécharger le contrat**
   - Cliquez sur la zone de dépôt
   - Sélectionnez votre PDF
   - Cliquez "Télécharger et Analyser"
   - Attendez: ⏳ 5-10 secondes

2. **Poser des questions**
   - "Qu'est-ce qui est couvert par les garanties principales?"
   - "Quelles sont les exclusions importantes?"
   - "Quelle est la franchise à appliquer?"

3. **Lire la réponse**
   - Réponse structurée
   - Conditions applicables
   - Exclusions pertinentes
   - Citations exactes du contrat

---

## 🔗 API REST - Exemples cURL

### 1. Vérifier le statut
```bash
curl http://localhost:8000/status
```

**Réponse:**
```json
{
  "status": "running",
  "current_pdf": "contrat.pdf",
  "documents_indexed": 42,
  "has_index": true
}
```

### 2. Télécharger un PDF
```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@contrat_assurance.pdf"
```

**Réponse:**
```json
{
  "status": "success",
  "message": "Contrat analysé avec succès",
  "file_name": "contrat_assurance.pdf",
  "chunks_count": 42,
  "text_length": 23456
}
```

### 3. Poser une question
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Quelles sont les garanties de base?"
  }'
```

**Réponse:**
```json
{
  "status": "success",
  "question": "Quelles sont les garanties de base?",
  "answer": "**RÉPONSE:**\nLes garanties de base incluent...",
  "context": "[GARANTIE] Le contrat couvre...",
  "sources_count": 4
}
```

### 4. Réinitialiser
```bash
curl -X POST http://localhost:8000/clear
```

---

## 🧪 Test Automatisé

```bash
python test_api.py
```

Remplacez le chemin `pdf_path` dans le script avec votre PDF.

---

## 📊 Architecture du Projet

```
rag_insurance/
├── app.py                 ← Application principale
├── config.py              ← Configuration
├── requirements.txt       ← Dépendances
├── test_api.py           ← Tests
├── rag/
│   ├── parser.py         ← Parsing PDF
│   ├── chunker.py        ← Découpage clauses
│   └── engine.py         ← Moteur RAG + FAISS
├── templates/
│   └── index.html        ← Interface web
├── prompts/
│   └── system_prompt.txt ← Prompt système
└── data/
    ├── uploads/          ← PDFs téléchargés
    └── index/            ← Index FAISS
```

---

## 🚨 Problèmes Courants

### ❌ "ANTHROPIC_API_KEY not found"
**Solution:** Vérifiez que la clé API est configurée dans l'environnement
```bash
echo %ANTHROPIC_API_KEY%  # Windows
echo $ANTHROPIC_API_KEY    # Linux
```

### ❌ "Connection refused"
**Solution:** Vérifiez que l'application est lancée
```bash
python app.py
```

### ❌ "Module not found: pdfplumber"
**Solution:** Installez les dépendances
```bash
pip install -r requirements.txt
```

### ❌ "Impossible d'extraire le texte"
**Solution:** Le PDF peut être scannérisé (image). Utilisez un PDF textuel.

### ❌ "Erreur FAISS"
**Solution:** Réinstallez FAISS
```bash
pip install --upgrade --force-reinstall faiss-cpu
```

---

## ⚙️ Configuration Avancée

### Modifier la taille des chunks
**Fichier:** `rag/chunker.py`
```python
chunker = JuridicalChunker(chunk_size=600, overlap=150)
```

### Augmenter le nombre de résultats
**Fichier:** `app.py`
```python
search_results = rag_engine.search(request.question, k=5)  # au lieu de 4
```

### Changer le modèle d'embeddings
**Fichier:** `rag/engine.py`
```python
self.model = SentenceTransformer("sentence-transformers/multilingual-MiniLM-L12-v2")
```

---

## 📈 Performance

| Opération | Temps |
|-----------|-------|
| Upload + traitement | 5-10s |
| Recherche sémantique | 0.1-0.3s |
| Appel Claude Haiku | 1-2s |
| **Total par question** | **1-3s** |

*Pour PDF de 20 pages environ*

---

## 🔐 Sécurité

✅ Clé API jamais exposée
✅ Requêtes HTTPS recommandées en production
✅ Pas de stockage permanent des réponses
✅ Conformité RGPD

---

## 📞 Débugage

Activer le mode verbose dans `config.py`:
```python
VERBOSE = True
DEBUG = True
```

Voir les logs:
```bash
python app.py  # Logs affichés dans le terminal
```

---

## 🎯 Cas d'Usage

1. **Analyse de contrats**: Vérifier les clauses facilement
2. **Questions/Réponses**: Obtenir des réponses structurées
3. **Conformité**: Vérifier les exclusions et franchises
4. **Comparaison**: Analyser plusieurs contrats

---

**Version**: 1.0.0
**Dernière mise à jour**: Avril 2024
**Support**: Consultez README.md pour plus d'infos
