@echo off
REM Script de démarrage RAG Insurance Analyzer pour Windows

echo.
echo ================================================
echo RAG Insurance Analyzer - Démarrage
echo ================================================
echo.

REM Vérifier Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python n'est pas installé ou pas dans PATH
    pause
    exit /b 1
)

REM Créer l'environnement virtuel s'il n'existe pas
if not exist venv (
    echo [1/3] Création de l'environnement virtuel...
    python -m venv venv
)

REM Activer l'environnement virtuel
echo [2/3] Activation de l'environnement virtuel...
call venv\Scripts\activate.bat

REM Installer les dépendances
echo [3/3] Installation des dépendances...
pip install -q -r requirements.txt

REM Vérifier la clé API
if not defined ANTHROPIC_API_KEY (
    echo.
    echo WARNING: ANTHROPIC_API_KEY n'est pas configurée!
    echo Veuillez définir votre clé API:
    echo   set ANTHROPIC_API_KEY=sk-ant-...
    echo.
)

REM Lancer l'application
echo.
echo ================================================
echo Démarrage de l'application...
echo Accédez à: http://localhost:8000
echo ================================================
echo.

python app.py

pause
