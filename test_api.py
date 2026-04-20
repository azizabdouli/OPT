#!/usr/bin/env python
"""
Script de test pour l'API RAG
Démontre le fonctionnement de l'application
"""

import requests
import json
import time
from pathlib import Path


BASE_URL = "http://localhost:8000"


def test_status():
    """Vérifier le statut de l'application"""
    print("\n=== TEST 1: Vérifier le statut ===")
    try:
        response = requests.get(f"{BASE_URL}/status")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_clear():
    """Réinitialiser l'application"""
    print("\n=== TEST 2: Réinitialiser l'application ===")
    try:
        response = requests.post(f"{BASE_URL}/clear")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_upload(pdf_path: str):
    """Télécharger un PDF"""
    print(f"\n=== TEST 3: Télécharger un PDF ===")
    
    if not Path(pdf_path).exists():
        print(f"❌ Fichier non trouvé: {pdf_path}")
        print(f"   Veuillez fournir un fichier PDF valide")
        return False
    
    try:
        with open(pdf_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{BASE_URL}/upload", files=files)
        
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"Response: {json.dumps(result, indent=2, ensure_ascii=False)}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_ask(question: str):
    """Poser une question"""
    print(f"\n=== TEST 4: Poser une question ===")
    print(f"Question: {question}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/ask",
            json={"question": question},
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status: {response.status_code}")
        result = response.json()
        
        if response.status_code == 200:
            print(f"\n✅ Réponse reçue:")
            print(f"\nRéponse:\n{result['answer']}")
            print(f"\n---\nContexte pertinent (sources):\n{result['context']}")
            print(f"\nNombre de sources: {result['sources_count']}")
        else:
            print(f"❌ Erreur: {result.get('detail', 'Erreur inconnue')}")
        
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def main():
    """Script principal de test"""
    print("=" * 60)
    print("RAG INSURANCE ANALYZER - SCRIPT DE TEST")
    print("=" * 60)
    
    # Test 1: Status
    if not test_status():
        print("\n❌ L'application n'est pas accessible!")
        print("   Assurez-vous que l'application est lancée: python app.py")
        return
    
    # Test 2: Clear
    test_clear()
    time.sleep(1)
    
    # Test 3: Upload
    # IMPORTANT: Remplacer par un chemin vers un vrai PDF
    pdf_path = "data/uploads/example.pdf"  # À adapter!
    
    print("\n" + "=" * 60)
    print("⚠️  IMPORTANT: Fournir un fichier PDF")
    print("=" * 60)
    print(f"""
Pour tester l'application, vous devez:

1. Placer un fichier PDF dans: {pdf_path}
   OU modifier pdf_path dans ce script

2. Exemples de questions à poser:
   - "Quelles sont les garanties couvrant les dégâts d'eau?"
   - "Quelles sont les exclusions?"
   - "Quel est le montant de la franchise?"

3. Puis relancer ce script
    """)
    
    if Path(pdf_path).exists():
        print(f"✓ PDF trouvé: {pdf_path}")
        
        if test_upload(pdf_path):
            time.sleep(2)
            
            # Test 4: Exemples de questions
            questions = [
                "Quelles sont les garanties principales?",
                "Quelles sont les exclusions?",
                "Quel est le montant de la franchise?",
            ]
            
            for question in questions:
                test_ask(question)
                time.sleep(1)
    else:
        print(f"\n❌ PDF d'exemple non trouvé à: {pdf_path}")
        print("\n   Créez un fichier PDF de test ou modifiez pdf_path")


if __name__ == "__main__":
    main()
