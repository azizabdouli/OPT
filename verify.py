#!/usr/bin/env python
"""
Script de test rapide avant lancement
Vérifie que tout est en place et fonctionnel
"""

import os
import sys
from pathlib import Path

def verify_project():
    """Vérifie l'état du projet"""
    
    root = Path(__file__).parent
    
    print("=" * 70)
    print("RAG INSURANCE ANALYZER - VÉRIFICATION FINALE")
    print("=" * 70)
    print()
    
    # 1. Vérifier fichiers core
    print("1️⃣  VÉRIFICATION - Fichiers Core")
    core_files = [
        "app.py",
        "rag/parser.py",
        "rag/chunker.py", 
        "rag/engine.py",
        "rag/__init__.py",
    ]
    
    core_ok = True
    for f in core_files:
        path = root / f
        if path.exists():
            print(f"   ✓ {f}")
        else:
            print(f"   ✗ {f} MANQUANT")
            core_ok = False
    
    print()
    
    # 2. Vérifier frontend
    print("2️⃣  VÉRIFICATION - Frontend")
    frontend_files = [
        "templates/index.html",
        "prompts/system_prompt.txt",
    ]
    
    frontend_ok = True
    for f in frontend_files:
        path = root / f
        if path.exists():
            print(f"   ✓ {f}")
        else:
            print(f"   ✗ {f} MANQUANT")
            frontend_ok = False
    
    print()
    
    # 3. Vérifier config
    print("3️⃣  VÉRIFICATION - Configuration")
    config_files = [
        "requirements.txt",
        "config.py",
    ]
    
    config_ok = True
    for f in config_files:
        path = root / f
        if path.exists():
            print(f"   ✓ {f}")
        else:
            print(f"   ✗ {f} MANQUANT")
            config_ok = False
    
    print()
    
    # 4. Vérifier scripts
    print("4️⃣  VÉRIFICATION - Scripts")
    scripts = [
        "run.bat",
        "run.sh",
        "test_api.py",
    ]
    
    scripts_ok = True
    for f in scripts:
        path = root / f
        if path.exists():
            print(f"   ✓ {f}")
        else:
            print(f"   ✗ {f} MANQUANT")
            scripts_ok = False
    
    print()
    
    # 5. Vérifier docs
    print("5️⃣  VÉRIFICATION - Documentation (8 fichiers)")
    docs = [
        "START_HERE.md",
        "README.md",
        "QUICKSTART.md",
        "TECHNICAL_SPECS.md",
        "TEST_PLAN.md",
        "ARCHITECTURE.md",
        "DEPLOYMENT.md",
        "PROJECT_SUMMARY.md",
    ]
    
    docs_ok = True
    for f in docs:
        path = root / f
        if path.exists():
            print(f"   ✓ {f}")
        else:
            print(f"   ✗ {f} MANQUANT")
            docs_ok = False
    
    print()
    
    # 6. Vérifier Python
    print("6️⃣  VÉRIFICATION - Environnement Python")
    py_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    if sys.version_info >= (3, 8):
        print(f"   ✓ Python {py_version}")
    else:
        print(f"   ✗ Python {py_version} (3.8+ required)")
    
    print()
    
    # 7. Vérifier API key
    print("7️⃣  VÉRIFICATION - Clé API Anthropic")
    if os.getenv("ANTHROPIC_API_KEY"):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        masked = api_key[:10] + "***" + api_key[-5:]
        print(f"   ✓ API Key configurée: {masked}")
    else:
        print(f"   ⚠ API Key NOT configurée")
        print(f"     Set: export ANTHROPIC_API_KEY=sk-ant-...")
    
    print()
    
    # Résumé
    print("=" * 70)
    
    if core_ok and frontend_ok and config_ok and scripts_ok and docs_ok:
        print("✅ VÉRIFICATION COMPLÈTE - TOUT EST EN PLACE!")
        print()
        print("Prochaines étapes:")
        print("1. pip install -r requirements.txt")
        print("2. export ANTHROPIC_API_KEY=sk-ant-xxxxx")
        print("3. python app.py")
        print("4. Ouvrir: http://localhost:8000")
        return 0
    else:
        print("⚠ PROBLÈMES DÉTECTÉS")
        print()
        print("Fichiers manquants détectés.")
        print("Vérifiez que vous êtes dans le bon répertoire.")
        return 1


if __name__ == "__main__":
    sys.exit(verify_project())
