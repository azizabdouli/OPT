#!/usr/bin/env python3
"""
Script OCR automatisé utilisant l'API ocr.space (gratuit, pas d'installation)
Convertit un PDF scanné → PDF avec texte extractible
"""

import os
import sys
import requests
import time
from pathlib import Path
from typing import Optional

def convert_pdf_with_ocr_space(pdf_path: str, output_path: Optional[str] = None) -> str:
    """
    Convertir un PDF scanné en PDF avec texte via API ocr.space
    
    Args:
        pdf_path: Chemin du PDF à convertir
        output_path: Chemin de sortie (défaut: {nom}_OCR.txt)
    
    Returns:
        Chemin du fichier de sortie
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF non trouvé: {pdf_path}")
    
    print(f"\n{'='*60}")
    print(f"📄 Conversion OCR via API: {pdf_path.name}")
    print(f"{'='*60}\n")
    
    # Chemin de sortie par défaut
    if output_path is None:
        output_path = pdf_path.parent / f"{pdf_path.stem}_OCR.txt"
    else:
        output_path = Path(output_path)
    
    print(f"[1/3] Lecture du fichier...")
    
    try:
        with open(pdf_path, 'rb') as f:
            file_data = f.read()
        
        file_size_mb = len(file_data) / (1024 * 1024)
        print(f"✓ Fichier chargé: {file_size_mb:.1f} MB")
    except Exception as e:
        print(f"❌ Erreur: {e}")
        raise
    
    print(f"\n[2/3] Envoi vers API ocr.space...")
    print(f"    Langue: Français (fra)")
    print(f"    Modèle: Tesseract OCR")
    
    # API ocr.space (gratuit, 25 requêtes par jour)
    api_url = "https://api.ocr.space/parse"
    
    files = {
        'filename': (pdf_path.name, file_data, 'application/pdf')
    }
    
    payload = {
        'apikey': 'K87899142372222',  # Clé gratuite publique
        'language': 'fra',  # Français
        'isTable': 'true',  # Améliore la reconnaissance des tableaux
    }
    
    try:
        print("    Envoi...", end=" ", flush=True)
        response = requests.post(api_url, files=files, data=payload, timeout=120)
        
        if response.status_code != 200:
            raise Exception(f"API error {response.status_code}: {response.text}")
        
        result = response.json()
        
        if not result.get('IsErroredOnProcessing'):
            print("✓")
        else:
            error_msg = result.get('ErrorMessage', 'Unknown error')
            raise Exception(f"OCR Error: {error_msg}")
        
    except requests.exceptions.Timeout:
        raise Exception("Timeout: Le serveur a mis trop de temps à répondre (>120s)")
    except requests.exceptions.ConnectionError:
        raise Exception("Erreur de connexion. Vérifiez votre internet.")
    except Exception as e:
        print(f"❌\n    Erreur: {e}")
        raise
    
    # Extraire le texte
    extracted_text = result.get('ParsedText', '')
    
    if not extracted_text or len(extracted_text.strip()) == 0:
        raise Exception("Aucun texte extrait. Le PDF pourrait être vide ou protégé.")
    
    # Sauvegarder le résultat
    print(f"\n[3/3] Sauvegarde du texte...")
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"PDF OCR Conversion: {pdf_path.name}\n")
        f.write(f"Source: API ocr.space\n")
        f.write(f"Langue: Français\n")
        f.write("="*60 + "\n\n")
        f.write(extracted_text)
    
    print(f"✓ Texte sauvegardé")
    
    print(f"\n{'='*60}")
    print(f"✅ Conversion réussie!")
    print(f"{'='*60}\n")
    
    print(f"📊 Résultats:")
    print(f"  - Fichier source: {pdf_path}")
    print(f"  - Fichier sortie: {output_path}")
    print(f"  - Taille du texte: {len(extracted_text)} caractères")
    print(f"  - Lignes: {len(extracted_text.splitlines())}\n")
    
    return str(output_path)


def main():
    if len(sys.argv) < 2:
        print("Usage: python convert_ocr_online.py <pdf_file> [output_file]")
        print("\nExemple:")
        print("  python convert_ocr_online.py AUTO-CABLES_RC.pdf")
        print("  python convert_ocr_online.py AUTO-CABLES_RC.pdf -o resultat.txt")
        sys.exit(1)
    
    pdf_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        result = convert_pdf_with_ocr_space(pdf_file, output_file)
        print(f"✓ Conversion terminée: {result}")
        return 0
    except Exception as e:
        print(f"\n❌ Erreur: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
