#!/usr/bin/env python3
"""
Alternative OCR: Utiliser Google Tesseract en ligne ou Tesseract Portable
Convertir un PDF scannéen texte avec OCR via EasyOCR (plus simple à installer)
"""

import os
import sys
import argparse
from pathlib import Path
from typing import List, Tuple

print("Vérification des dépendances...")
print("================================\n")

# Dépendances requises
deps_needed = []

try:
    import easyocr
    print("✓ easyocr trouvé")
except ImportError:
    deps_needed.append("easyocr")
    print("✗ easyocr manquant")

try:
    from pdf2image import convert_from_path
    print("✓ pdf2image trouvé")
except ImportError:
    deps_needed.append("pdf2image")
    print("✗ pdf2image manquant")

try:
    from PIL import Image
    print("✓ Pillow trouvé")
except ImportError:
    deps_needed.append("pillow")
    print("✗ Pillow manquant")

try:
    import cv2
    print("✓ opencv-python trouvé")
except ImportError:
    deps_needed.append("opencv-python")
    print("✗ opencv-python manquant")

print("\n================================")

if deps_needed:
    print(f"\n⚠ Installation requise: {', '.join(deps_needed)}\n")
    print("Installation en cours...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install"] + deps_needed)
    print("\n✓ Installation complétée\n")

# Import après installation
import easyocr
from pdf2image import convert_from_path
from PIL import Image
import numpy as np
import cv2


class EasyOCRConverter:
    """Convertir des PDFs scannés en PDFs avec texte via EasyOCR"""
    
    def __init__(self, languages: List[str] = None):
        """
        Initialiser le convertisseur EasyOCR
        
        Args:
            languages: Langues pour l'OCR (défaut: ['fr', 'en', 'ar'])
        """
        if languages is None:
            languages = ['fr', 'en', 'ar']
        
        self.languages = languages
        
        print(f"\n[OCR] Chargement du modèle EasyOCR...")
        print(f"[OCR] Langues: {', '.join(languages)}")
        print("[OCR] Cela peut prendre 1-2 minutes la première fois...\n")
        
        self.reader = easyocr.Reader(languages, gpu=False)
        print("✓ Modèle chargé\n")
    
    def preprocess_image(self, image: Image.Image) -> Image.Image:
        """Prétraitement de l'image pour améliorer l'OCR"""
        img = np.array(image)
        
        # Conversion en niveaux de gris
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        else:
            gray = img
        
        # Augmentation du contraste
        lab = cv2.cvtColor(cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR), cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l = clahe.apply(l)
        enhanced = cv2.merge([l, a, b])
        enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
        enhanced = cv2.cvtColor(enhanced, cv2.COLOR_BGR2GRAY)
        
        return Image.fromarray(enhanced)
    
    def extract_text_from_page(self, page_image: Image.Image, page_num: int) -> Tuple[str, float]:
        """Extraire le texte d'une page avec OCR"""
        print(f"  📄 Page {page_num}: Traitement...", end=" ", flush=True)
        
        # Prétraitement
        preprocessed = self.preprocess_image(page_image)
        
        # OCR
        results = self.reader.readtext(np.array(preprocessed), detail=1)
        
        # Extraire le texte et la confiance
        text = ""
        confidences = []
        
        for detection in results:
            text_part = detection[1]
            confidence = detection[2]
            text += text_part + " "
            confidences.append(confidence)
        
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0
        
        print(f"✓ ({avg_confidence*100:.0f}% confiance, {len(text)} chars)")
        
        return text, avg_confidence
    
    def convert_pdf(self, pdf_path: str, output_path: str = None, dpi: int = 200) -> str:
        """Convertir un PDF scanné en PDF avec texte"""
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF non trouvé: {pdf_path}")
        
        print(f"\n{'='*60}")
        print(f"📄 Conversion OCR (EasyOCR): {pdf_path.name}")
        print(f"{'='*60}\n")
        
        # Chemin de sortie par défaut
        if output_path is None:
            output_path = pdf_path.parent / f"{pdf_path.stem}_OCR.txt"
        else:
            output_path = Path(output_path)
        
        # Convertir PDF en images
        print(f"[1/3] Conversion PDF → Images (DPI={dpi})...")
        try:
            pages = convert_from_path(str(pdf_path), dpi=dpi)
            print(f"✓ {len(pages)} pages converties\n")
        except Exception as e:
            print(f"❌ Erreur: {e}")
            raise
        
        # OCR sur chaque page
        print(f"[2/3] Extraction du texte avec EasyOCR...")
        all_text = []
        confidences = []
        
        for page_num, page_image in enumerate(pages, 1):
            text, confidence = self.extract_text_from_page(page_image, page_num)
            all_text.append(text)
            confidences.append(confidence)
        
        # Sauvegarder le texte
        print(f"\n[3/3] Sauvegarde du texte extrait...")
        
        combined_text = "\n\n" + "─" * 60 + "\nPAGE SUIVANTE\n" + "─" * 60 + "\n\n".join(all_text)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"PDF OCR Conversion: {pdf_path.name}\n")
            f.write(f"Pages: {len(pages)}\n")
            f.write(f"Confiance moyenne: {sum(confidences)/len(confidences)*100:.1f}%\n")
            f.write("="*60 + "\n\n")
            f.write(combined_text)
        
        print(f"✓ Texte sauvegardé: {output_path}")
        print(f"\n{'='*60}")
        print(f"✅ Conversion réussie!")
        print(f"{'='*60}\n")
        print(f"📊 Statistiques:")
        print(f"  - Pages: {len(pages)}")
        print(f"  - Confiance moyenne: {sum(confidences)/len(confidences)*100:.1f}%")
        print(f"  - Caractères extraits: {len(combined_text)}")
        print(f"  - Fichier: {output_path}\n")
        
        return str(output_path)


def main():
    parser = argparse.ArgumentParser(
        description="Convertir PDF scanné en PDF avec texte extractible (EasyOCR)",
    )
    
    parser.add_argument("pdf_file", help="Chemin du PDF à convertir")
    parser.add_argument("-o", "--output", help="Fichier de sortie")
    parser.add_argument("--dpi", type=int, default=200, help="Résolution OCR (défaut: 200)")
    parser.add_argument("--lang", help="Langues séparées par virgule (défaut: fr,en,ar)")
    
    args = parser.parse_args()
    
    try:
        languages = args.lang.split(',') if args.lang else ['fr', 'en', 'ar']
        
        converter = EasyOCRConverter(languages=languages)
        output = converter.convert_pdf(
            args.pdf_file,
            output_path=args.output,
            dpi=args.dpi
        )
        
        return 0
    
    except Exception as e:
        print(f"\n❌ Erreur: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
