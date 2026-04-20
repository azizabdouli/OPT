#!/usr/bin/env python3
"""
Extraction de texte robuste avec fallback:
1. pdfplumber (première tentative)
2. pymupdf/fitz (alternative)
3. EasyOCR (si c'est un scan/image)
"""

import sys
import os
from pathlib import Path

def extract_with_pdfplumber(pdf_path):
    """Essayer avec pdfplumber"""
    try:
        import pdfplumber
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text if len(text.strip()) > 0 else None
    except Exception as e:
        print(f"  pdfplumber: {str(e)[:50]}...")
        return None

def extract_with_fitz(pdf_path):
    """Essayer avec PyMuPDF (fitz)"""
    try:
        import fitz  # pymupdf
        text = ""
        doc = fitz.open(pdf_path)
        for page in doc:
            text += page.get_text()
        doc.close()
        return text if len(text.strip()) > 0 else None
    except Exception as e:
        print(f"  fitz: {str(e)[:50]}...")
        return None

def extract_with_ocr(pdf_path):
    """Essayer avec EasyOCR"""
    try:
        print("  OCR: Chargement du modèle...", end=" ", flush=True)
        import easyocr
        from pdf2image import convert_from_path
        import numpy as np
        
        # Convertir PDF en images
        print("conversion...", end=" ", flush=True)
        pages = convert_from_path(pdf_path, dpi=150)
        
        # OCR
        print("extraction...", end=" ", flush=True)
        reader = easyocr.Reader(['fr', 'en', 'ar'], gpu=False)
        text = ""
        
        for page_num, page_image in enumerate(pages, 1):
            results = reader.readtext(np.array(page_image))
            for detection in results:
                text += detection[1] + " "
            if page_num % 5 == 0:
                print(f"\n         Page {page_num}/{len(pages)}", end=" ", flush=True)
        
        print(f"\n  OCR: ✓")
        return text if len(text.strip()) > 0 else None
    except Exception as e:
        print(f"\n  OCR: {str(e)[:50]}...")
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_robust.py <pdf_path> [output_file]")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not Path(pdf_path).exists():
        print(f"❌ Fichier non trouvé: {pdf_path}")
        sys.exit(1)
    
    file_size = Path(pdf_path).stat().st_size / (1024 * 1024)
    
    print(f"\n{'='*60}")
    print(f"📄 Extraction robuste: {Path(pdf_path).name} ({file_size:.1f} MB)")
    print(f"{'='*60}\n")
    
    text = None
    
    # Essai 1: pdfplumber
    print("Tentative 1/3: pdfplumber")
    text = extract_with_pdfplumber(pdf_path)
    if text:
        print(f"  ✓ Succès ({len(text)} caractères)\n")
    else:
        print("  ✗ Pas de texte\n")
    
    # Essai 2: PyMuPDF
    if text is None:
        print("Tentative 2/3: PyMuPDF (fitz)")
        text = extract_with_fitz(pdf_path)
        if text:
            print(f"  ✓ Succès ({len(text)} caractères)\n")
        else:
            print("  ✗ Pas de texte\n")
    
    # Essai 3: EasyOCR
    if text is None:
        print("Tentative 3/3: EasyOCR (reconnaissance d'images)")
        text = extract_with_ocr(pdf_path)
        if text:
            print(f"  ✓ Succès ({len(text)} caractères)\n")
        else:
            print("  ✗ Pas de texte\n")
    
    if text is None:
        print("❌ ERREUR: Impossible d'extraire le texte")
        print("Le PDF pourrait être:")
        print("  - Vide")
        print("  - Protégé/Chiffré")
        print("  - Corrompu")
        sys.exit(1)
    
    # Sauvegarder
    if output_path is None:
        output_path = Path(pdf_path).stem + "_extracted.txt"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)
    
    print(f"{'='*60}")
    print(f"✅ Extraction réussie!")
    print(f"{'='*60}\n")
    print(f"Fichier: {output_path}")
    print(f"Taille: {len(text)} caractères")
    print(f"Lignes: {len(text.splitlines())}\n")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
