#!/usr/bin/env python3
"""
Script de conversion OCR - Transformer un PDF scanné en PDF avec texte
Utilise Tesseract OCR pour extraire le texte des images
"""

import os
import sys
import argparse
from pathlib import Path
from typing import List, Tuple

# Vérifications des dépendances
try:
    import pytesseract
    from pdf2image import convert_from_path
    from PIL import Image
    import cv2
    import numpy as np
except ImportError as e:
    print(f"❌ Dépendance manquante: {e}")
    print("\nVeuillez installer: python -m pip install pytesseract pdf2image pillow opencv-python")
    sys.exit(1)


class OCRConverter:
    """Convertir des PDFs scannés en PDFs avec texte"""
    
    def __init__(self, tesseract_path: str = None, languages: str = "fra+eng+ara"):
        """
        Initialiser le convertisseur OCR
        
        Args:
            tesseract_path: Chemin vers l'exécutable tesseract
            languages: Langues pour l'OCR (fra=français, eng=anglais, ara=arabe)
        """
        self.languages = languages
        
        if tesseract_path:
            pytesseract.pytesseract.pytesseract_cmd = tesseract_path
            print(f"[OCR] Tesseract path: {tesseract_path}")
        
        # Vérifier Tesseract
        try:
            pytesseract.get_tesseract_version()
            print("✓ Tesseract OCR trouvé")
        except Exception as e:
            print(f"❌ Erreur Tesseract: {e}")
            print("\nPossibles solutions:")
            print("1. Installer Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
            print("2. Ou utiliser le script: powershell -ExecutionPolicy Bypass -File install_tesseract.ps1")
            sys.exit(1)
    
    def preprocess_image(self, image: Image.Image) -> Image.Image:
        """
        Prétraitement de l'image pour améliorer l'OCR
        - Conversion en niveaux de gris
        - Binarisation
        - Dénoise
        - Augmentation du contraste
        """
        # Convertir PIL Image en numpy array
        img = np.array(image)
        
        # Conversion en niveaux de gris
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        else:
            gray = img
        
        # Binarisation adaptative (meilleur que seuil simple)
        binary = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11,
            2
        )
        
        # Dénoise
        denoised = cv2.fastNlMeansDenoising(binary, h=10)
        
        # Dilatation/Érosion pour nettoyer le texte
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
        cleaned = cv2.morphologyEx(denoised, cv2.MORPH_CLOSE, kernel, iterations=1)
        
        # Convertir back en PIL Image
        return Image.fromarray(cleaned)
    
    def extract_text_from_page(self, page_image: Image.Image, page_num: int) -> Tuple[str, float]:
        """
        Extraire le texte d'une page avec OCR
        
        Returns:
            (texte, confiance)
        """
        print(f"  📄 Page {page_num}: Prétraitement...", end=" ", flush=True)
        preprocessed = self.preprocess_image(page_image)
        
        print("OCR...", end=" ", flush=True)
        data = pytesseract.image_to_data(
            preprocessed,
            lang=self.languages,
            output_type=pytesseract.Output.DICT
        )
        
        # Extraire le texte et calculer la confiance moyenne
        text = pytesseract.image_to_string(preprocessed, lang=self.languages)
        
        # Confiance moyenne (scores > 0)
        confidences = [int(c) for c in data['confidence'] if int(c) > 0]
        confidence = sum(confidences) / len(confidences) if confidences else 0
        
        print(f"✓ ({confidence:.0f}% confiance, {len(text)} chars)")
        
        return text, confidence
    
    def convert_pdf(self, pdf_path: str, output_path: str = None, dpi: int = 300) -> str:
        """
        Convertir un PDF scanné en PDF avec texte
        
        Args:
            pdf_path: Chemin du PDF scanné
            output_path: Chemin de sortie (défaut: {nom}_OCR.txt)
            dpi: Résolution pour la conversion (plus haut = plus lent)
        
        Returns:
            Chemin du fichier de sortie
        """
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF non trouvé: {pdf_path}")
        
        print(f"\n{'='*60}")
        print(f"📄 Conversion OCR: {pdf_path.name}")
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
            print(f"❌ Erreur lors de la conversion: {e}")
            raise
        
        # OCR sur chaque page
        print(f"[2/3] Extraction du texte avec OCR...")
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
            # En-tête
            f.write(f"PDF OCR Conversion: {pdf_path.name}\n")
            f.write(f"Pages: {len(pages)}\n")
            f.write(f"Confiance moyenne: {sum(confidences)/len(confidences):.1f}%\n")
            f.write("="*60 + "\n\n")
            f.write(combined_text)
        
        print(f"✓ Texte sauvegardé: {output_path}")
        print(f"\n{'='*60}")
        print(f"✅ Conversion réussie!")
        print(f"{'='*60}\n")
        print(f"📊 Statistiques:")
        print(f"  - Pages: {len(pages)}")
        print(f"  - Confiance moyenne: {sum(confidences)/len(confidences):.1f}%")
        print(f"  - Caractères extraits: {len(combined_text)}")
        print(f"  - Fichier: {output_path}\n")
        
        return str(output_path)


def main():
    parser = argparse.ArgumentParser(
        description="Convertir un PDF scanné en PDF avec texte extractible via OCR",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  python ocr_convert.py mon_document.pdf
  python ocr_convert.py mon_document.pdf -o resultat.txt
  python ocr_convert.py mon_document.pdf --dpi 400 --lang fra+eng
        """
    )
    
    parser.add_argument("pdf_file", help="Chemin du PDF à convertir")
    parser.add_argument("-o", "--output", help="Fichier de sortie (défaut: {nom}_OCR.txt)")
    parser.add_argument("--dpi", type=int, default=300, help="Résolution OCR (défaut: 300)")
    parser.add_argument("--lang", default="fra+eng+ara", help="Langues OCR (défaut: fra+eng+ara)")
    parser.add_argument("--tesseract-path", help="Chemin vers tesseract.exe (si non détecté)")
    
    args = parser.parse_args()
    
    try:
        converter = OCRConverter(
            tesseract_path=args.tesseract_path,
            languages=args.lang
        )
        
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
