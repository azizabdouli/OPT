#!/usr/bin/env python
"""
Vérificateur d'installation du projet RAG Insurance Analyzer
Lance ce script pour vérifier que tous les fichiers sont présents
"""

import os
import sys
from pathlib import Path

def check_installation():
    """Vérifie que tous les fichiers requis sont présents"""
    
    project_root = Path(__file__).parent
    
    # Fichiers/dossiers requis
    required_files = [
        # Core
        "app.py",
        "config.py",
        "requirements.txt",
        "requirements-dev.txt",
        
        # RAG Module
        "rag/__init__.py",
        "rag/parser.py",
        "rag/chunker.py",
        "rag/engine.py",
        
        # Frontend
        "templates/index.html",
        
        # Prompts
        "prompts/system_prompt.txt",
        
        # Tests
        "test_api.py",
        
        # Scripts
        "run.bat",
        "run.sh",
        
        # Documentation
        "START_HERE.md",
        "README.md",
        "QUICKSTART.md",
        "TECHNICAL_SPECS.md",
        "TEST_PLAN.md",
        "ARCHITECTURE.md",
        "DEPLOYMENT.md",
        "PROJECT_SUMMARY.md",
        "FINAL_SUMMARY.txt",
        
        # Config
        ".gitignore",
    ]
    
    # Dossiers requis
    required_dirs = [
        "rag",
        "templates",
        "prompts",
        "data",
    ]
    
    print("=" * 70)
    print("RAG INSURANCE ANALYZER - Vérification d'Installation")
    print("=" * 70)
    print()
    
    # Vérifier dossiers
    print("📁 Vérification des dossiers...")
    dirs_ok = True
    for dir_name in required_dirs:
        dir_path = project_root / dir_name
        if dir_path.exists() and dir_path.is_dir():
            print(f"   ✓ {dir_name}/")
        else:
            print(f"   ✗ {dir_name}/ (MANQUANT)")
            dirs_ok = False
    
    print()
    
    # Vérifier fichiers
    print("📄 Vérification des fichiers...")
    files_ok = True
    for file_name in required_files:
        file_path = project_root / file_name
        if file_path.exists() and file_path.is_file():
            size = file_path.stat().st_size
            print(f"   ✓ {file_name} ({size:,} bytes)")
        else:
            print(f"   ✗ {file_name} (MANQUANT)")
            files_ok = False
    
    print()
    
    # Vérifier Python
    print("🐍 Vérification de Python...")
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 8):
        print(f"   ✓ Python {python_version}")
    else:
        print(f"   ✗ Python {python_version} (Python 3.8+ requis)")
    
    print()
    
    # Vérifier pip
    print("📦 Vérification de pip...")
    try:
        import pip
        print(f"   ✓ pip est installé")
    except ImportError:
        print(f"   ✗ pip n'est pas installé")
    
    print()
    
    # Résumé
    print("=" * 70)
    if dirs_ok and files_ok:
        print("✅ INSTALLATION COMPLÈTE!")
        print()
        print("Prochaines étapes:")
        print("1. Installer les dépendances:")
        print("   pip install -r requirements.txt")
        print()
        print("2. Configurer la clé API:")
        print("   export ANTHROPIC_API_KEY=sk-ant-xxxxx")
        print()
        print("3. Lancer l'application:")
        print("   python app.py")
        print()
        print("4. Ouvrir le navigateur:")
        print("   http://localhost:8000")
        print()
        return 0
    else:
        print("❌ FICHIERS OU DOSSIERS MANQUANTS")
        print()
        print("Certains fichiers ou dossiers requis sont manquants.")
        print("Vérifiez que vous êtes dans le bon répertoire.")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(check_installation())
