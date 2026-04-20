# Exemples de Fichiers pour Tests

## Comment générer un PDF d'exemple?

### Option 1: Utiliser un contrat existant
Utilisez votre propre contrat d'assurance en PDF.

### Option 2: Créer un PDF d'exemple minimal
```python
# Créer sample_contract.py
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from datetime import datetime

# Créer le PDF
doc = SimpleDocTemplate("example_contract.pdf", pagesize=letter)
styles = getSampleStyleSheet()
story = []

# Titre
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=18,
    textColor='#333333',
    alignment=1
)
story.append(Paragraph("CONTRAT D'ASSURANCE MULTIRISQUE HABITATION", title_style))
story.append(Spacer(1, 0.3))

# Contenu
content = """
<b>Article 1 - Garanties Principales</b><br/>
Le présent contrat couvre les garanties suivantes:<br/>
- Incendie et explosion<br/>
- Dégâts d'eau et canalisations<br/>
- Bris de glace<br/>
- Responsabilité civile<br/>
- Assurance des biens à l'intérieur du logement<br/>
<br/>

<b>Article 2 - Exclusions</b><br/>
Ne sont pas couverts:<br/>
- Les dommages dus à la vétusté<br/>
- Les dommages dus à l'usure normale<br/>
- Les dommages volontaires de l'assuré<br/>
- Les dommages liés à une maintenance insuffisante<br/>
<br/>

<b>Article 3 - Franchises</b><br/>
Les franchises applicables sont:<br/>
- Franchise incendie: 100 DT<br/>
- Franchise dégâts d'eau: 150 DT<br/>
- Franchise bris de glace: 50 DT<br/>
<br/>

<b>Article 4 - Conditions d'Application</b><br/>
Pour bénéficier de la couverture, l'assuré s'engage à:<br/>
- Maintenir le logement en bon état<br/>
- Signaler les sinistres dans les 48 heures<br/>
- Fournir tous les documents justificatifs<br/>
- Payer la prime à l'échéance convenue<br/>
<br/>

<b>Article 5 - Durée du Contrat</b><br/>
Le contrat prend effet à partir de la date d'effet et s'étend 
pour une période d'un an renouvelable.
"""

story.append(Paragraph(content, styles['BodyText']))

# Générer le PDF
doc.build(story)
print("✓ Fichier example_contract.pdf créé")
```

### Option 3: Utiliser pdfplumber pour générer
```bash
pip install reportlab
python create_pdf.py
```

## Fichiers de Test Disponibles

Placez vos fichiers PDF ici:
```
data/uploads/
├── contrat_assurance.pdf
├── contract_multirisque.pdf
└── insurance_terms.pdf
```

## Utiliser les Fichiers pour les Tests

### Via Interface Web:
1. Accédez à http://localhost:8000
2. Téléchargez le PDF
3. Posez vos questions

### Via API REST:
```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@data/uploads/example_contract.pdf"
```

### Via Script de Test:
```bash
python test_api.py
```

## Modifications pour vos PDFs

Dans `test_api.py`, changez:
```python
pdf_path = "data/uploads/votre_fichier.pdf"
```

---

**Note**: Les PDFs scannérisés (images) ne sont pas supportés.
Utilisez des PDFs textuels.
