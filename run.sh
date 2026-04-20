#!/bin/bash
# Script de démarrage RAG Insurance Analyzer pour Linux/Mac

echo ""
echo "================================================"
echo "RAG Insurance Analyzer - Démarrage"
echo "================================================"
echo ""

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python n'est pas installé"
    exit 1
fi

# Créer l'environnement virtuel s'il n'existe pas
if [ ! -d venv ]; then
    echo "[1/3] Création de l'environnement virtuel..."
    python3 -m venv venv
fi

# Activer l'environnement virtuel
echo "[2/3] Activation de l'environnement virtuel..."
source venv/bin/activate

# Installer les dépendances
echo "[3/3] Installation des dépendances..."
pip install -q -r requirements.txt

# Vérifier la clé API
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo ""
    echo "WARNING: ANTHROPIC_API_KEY n'est pas configurée!"
    echo "Veuillez définir votre clé API:"
    echo "  export ANTHROPIC_API_KEY=sk-ant-..."
    echo ""
fi

# Lancer l'application
echo ""
echo "================================================"
echo "Démarrage de l'application..."
echo "Accédez à: http://localhost:8000"
echo "================================================"
echo ""

python app.py
