# 🔴 Erreur: PDF sans texte extractible

## ❌ Problème
```
Erreur: ❌ PDF sans texte extractible (probablement un scan ou PDF protégé)
```

---

## 🔍 Causes possibles

### 1. **PDF Scanné (Image)**
- Le PDF est une photo/scan de document
- Pas de texte sélectionnable
- Nécessite OCR (reconnaissance optique)

**Comment vérifier:**
- Ouvrez le PDF dans Adobe Reader
- Essayez de sélectionner du texte avec la souris
- Si vous **ne pouvez pas** sélectionner → C'est un scan

### 2. **PDF Protégé/Chiffré**
- Le PDF a une protection contre la copie
- pdfplumber ne peut pas le lire

### 3. **PDF Vide ou Corrompu**
- Fichier vide ou endommag
- Téléchargement incomplet

---

## ✅ Solutions

### **Solution 1: Utiliser un PDF avec texte sélectionnable** (⭐ Recommandé)

Trouvez une version numérique du document (pas scannée) avec du texte vrai:
- Documents créés avec Word, Google Docs, etc.
- PDFs digitaux d'éditeurs
- **NON** des photos/scans

**Test rapide dans votre navigateur:**
```
1. Ouvrez le PDF
2. Essayez Ctrl+A (sélectionner tout)
3. Si le texte se sélectionne → Ça va fonctionner ✓
4. Si rien ne se passe → C'est un scan ✗
```

---

### **Solution 2: Convertir le PDF scanné en PDF textuel**

#### **Étape 1: Télécharger Tesseract OCR**
```bash
# Windows - Télécharger l'installeur:
https://github.com/UB-Mannheim/tesseract/wiki

# Ou via Chocolatey:
choco install tesseract
```

#### **Étape 2: Installer les dépendances Python**
```bash
pip install pytesseract pdf2image opencv-python pillow
```

#### **Étape 3: Créer un script de conversion**
Créez le fichier `convert_scanned_pdf.py`:

```python
#!/usr/bin/env python
"""Convertir un PDF scanné en PDF textuel avec OCR"""

import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

def ocr_pdf(input_path, output_path):
    """
    Convertir PDF scanné → PDF avec texte via OCR
    """
    print(f"📄 Traitement: {input_path}")
    
    # Convertir PDF en images
    images = convert_from_path(input_path)
    print(f"✓ {len(images)} pages converties en images")
    
    # OCR sur chaque page
    all_text = []
    for i, image in enumerate(images, 1):
        print(f"🔄 OCR page {i}/{len(images)}...", end=" ", flush=True)
        text = pytesseract.image_to_string(image, lang='ara+fra+eng')
        all_text.append(text)
        print("✓")
    
    # Sauvegarder le texte extracté
    txt_output = output_path.replace('.pdf', '_extracted.txt')
    with open(txt_output, 'w', encoding='utf-8') as f:
        f.write('\n\n--- PAGE SUIVANTE ---\n\n'.join(all_text))
    print(f"✓ Texte extrait: {txt_output}")
    
    return all_text

# Utilisation
if __name__ == "__main__":
    ocr_pdf("AUTO-CABLES_RC.pdf", "AUTO-CABLES_RC_OCR.pdf")
```

**Lancer la conversion:**
```bash
python convert_scanned_pdf.py
```

---

### **Solution 3: Utiliser un service OCR en ligne** (Rapide)

Gratuit:
- https://ocr.space/ (déposer PDF)
- https://smallpdf.com/ocr-pdf
- https://onlineocr.net/

Retélécharger le PDF converti

---

### **Solution 4: Implémenter l'OCR dans l'app** (Avancé)

Modifier `rag/parser.py` pour gérer les PDFs scannés:

```python
import pytesseract
from pdf2image import convert_from_path

@staticmethod
def extract_text_with_ocr(pdf_path: str) -> str:
    """Extraction avec OCR pour PDFs scannés"""
    text = ""
    images = convert_from_path(pdf_path)
    for image in images:
        text += pytesseract.image_to_string(image, lang='ara+fra+eng')
    return text
```

---

## 📋 Checklist

- [ ] Vérifier si le PDF a du texte sélectionnable
- [ ] Si oui → Télécharger directement
- [ ] Si non → Utiliser Solution 1 (trouver version numérique)
- [ ] Ou → Utiliser Solution 2 (OCR avec Tesseract)
- [ ] Ou → Utiliser Solution 3 (Service OCR en ligne)

---

## 🆘 Questions?

**Le fichier AUTO-CABLES_RC.pdf:**
- Type: `{FORMAT}` (à vérifier)
- Taille: `{SIZE}` (à vérifier)
- Pages: `{PAGES}` (vérifié dans logs)
- Texte extractible: **NON** ❌

➡️ C'est probablement un scan! 

**Prochaines étapes:**
1. Récupérer une version numérique du document
2. OU convertir le scan avec OCR
3. Retélécharger

