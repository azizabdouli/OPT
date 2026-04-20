# Plan de Test

## Tests Unitaires (À implémenter avec pytest)

### Test Parser

```python
# tests/test_parser.py
import pytest
from rag.parser import PDFParser

def test_extract_text():
    parser = PDFParser()
    text = parser.extract_text("sample.pdf")
    assert len(text) > 0
    assert isinstance(text, str)

def test_clean_text():
    text = "Hello   world    test"
    cleaned = PDFParser._clean_text(text)
    assert "   " not in cleaned
```

### Test Chunker

```python
# tests/test_chunker.py
from rag.chunker import JuridicalChunker

def test_chunk_text():
    chunker = JuridicalChunker()
    text = "Article 1: Garanties..." # Long text
    chunks = chunker.chunk_text(text)
    assert len(chunks) > 0
    assert all('text' in chunk for chunk in chunks)
```

### Test Engine

```python
# tests/test_engine.py
from rag.engine import RAGEngine

def test_add_documents():
    engine = RAGEngine()
    docs = [{"text": "Test document", "section_type": "ARTICLE"}]
    engine.add_documents(docs)
    assert len(engine.documents) == 1

def test_search():
    engine = RAGEngine()
    docs = [{"text": "Garantie dégâts d'eau", "section_type": "GARANTIE"}]
    engine.add_documents(docs)
    results = engine.search("eau", k=1)
    assert len(results) > 0
```

## Tests d'Intégration

### Upload → Search → Query

```bash
# 1. Démarrer l'app
python app.py

# 2. Lancer les tests
python test_api.py

# 3. Vérifier les résultats
- Status: 200 OK
- Chunks indexed: > 0
- Query response: Structurée
```

## Tests Manuels

### Scénario 1: Upload Simple

1. [ ] Ouvrir http://localhost:8000
2. [ ] Sélectionner PDF
3. [ ] Vérifier: "✓ Contrat analysé avec succès"
4. [ ] Vérifier: Section question déverrouillée

### Scénario 2: Question Simple

1. [ ] Taper: "Quelles sont les garanties?"
2. [ ] Cliquer "Analyser"
3. [ ] Vérifier: Réponse reçue en <3s
4. [ ] Vérifier: Format structuré

### Scénario 3: Cas Extrêmes

- [ ] PDF vide
- [ ] PDF très grand (>100MB)
- [ ] Question trop longue (>1000 chars)
- [ ] Pas de contexte pertinent
- [ ] API key invalide

## Performance Tests

### Load Testing

```bash
# Installer locust
pip install locust

# Créer locustfile.py
# Tester 10 utilisateurs simultanés
locust -f locustfile.py --host=http://localhost:8000
```

### Memory Profiling

```python
from memory_profiler import profile

@profile
def upload_pdf():
    parser = PDFParser()
    text = parser.extract_text("large.pdf")
    ...
```

Lancer:
```bash
python -m memory_profiler script.py
```

## Tests de Réponse LLM

### Vérifier Anti-Hallucination

Test Query: "Quel est le prix de la pizza?"
Expected: "Non spécifié dans le contrat"
Actual: ✓ Correct

### Vérifier Citations

Test Query: "Quelles exclusions?"
Expected: Chaque réponse cite une clause
Actual: ✓ [Article 2: ...], [Clause: ...]

### Vérifier Langue Française

Test Query: "What are the guarantees?"
Expected: Réponse en français
Actual: ✓ Réponse en français

## Résultats Attendus

### Cas Normal

Input: "Dégâts d'eau couverts?"
Output:
```
**RÉPONSE:**
Oui, les dégâts d'eau sont couverts par le contrat.

**CONDITIONS APPLICABLES:**
- Franchise de 150 DT applicable
- Signaler le sinistre dans 48h

**EXCLUSIONS:**
- Dégâts dus à l'usure
- Absence maintenance

**JUSTIFICATION:**
[GARANTIE] Article 1: "Dégâts d'eau et canalisations"
[FRANCHISE] Article 3: "Franchise dégâts d'eau: 150 DT"
```

### Cas "Non Trouvé"

Input: "Quel est le directeur?"
Output:
```
**RÉPONSE:**
Non spécifié dans le contrat.

**JUSTIFICATION:**
L'information sur le directeur de la compagnie n'est pas 
présente dans les documents analysés.
```

## Checklist Avant Production

- [ ] Tous les tests unitaires passent
- [ ] Tous les tests d'intégration passent
- [ ] Performance < 3s par query
- [ ] Memory usage < 200MB
- [ ] API key sécurisée
- [ ] Logs configurés
- [ ] Documentation à jour
- [ ] .gitignore contient secrets
- [ ] Dockerfile testé
- [ ] Monitoring en place

---

**Template de Rapport de Test:**

```
Date: 2024-04-20
Tester: [Nom]
Version: 1.0.0

RÉSULTATS:
- Upload: ✓ PASS
- Parsing: ✓ PASS
- Chunking: ✓ PASS
- Embeddings: ✓ PASS
- Search: ✓ PASS
- LLM Integration: ✓ PASS
- UI: ✓ PASS

ISSUES: Aucun

STATUS: ✓ READY FOR PRODUCTION
```
