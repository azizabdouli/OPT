@echo off
REM Script batch pour faciliter la conversion OCR

setlocal enabledelayedexpansion

echo.
echo ================================================================================
echo                       CONVERTISSEUR OCR - Tesseract
echo ================================================================================
echo.
echo Ce script convertit un PDF scanne (image) en PDF avec texte extractible
echo.
echo PREREQUIS: Tesseract OCR doit etre installe
echo.

REM Verifier Tesseract
echo [1/4] Verification de Tesseract OCR...
tesseract --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo [!] Tesseract OCR non trouve!
    echo.
    echo Solutions:
    echo.
    echo Option A: Installer via PowerShell (RECOMMANDE)
    echo   powershell -ExecutionPolicy Bypass -File install_tesseract.ps1
    echo.
    echo Option B: Telecharger manuellement
    echo   https://github.com/UB-Mannheim/tesseract/releases
    echo.
    pause
    exit /b 1
)
echo OK - Tesseract trouve

REM Demander le fichier a traiter
echo.
echo [2/4] Selection du fichier PDF...
if "%1"=="" (
    echo.
    echo Usage: ocr_convert.bat ^<fichier.pdf^>
    echo.
    echo Exemples:
    echo   ocr_convert.bat AUTO-CABLES_RC.pdf
    echo   ocr_convert.bat mon_contrat.pdf
    echo.
    set /p pdf_file="Entrez le chemin du PDF: "
) else (
    set "pdf_file=%1"
)

if not exist "!pdf_file!" (
    echo.
    echo [ERROR] Fichier non trouve: !pdf_file!
    pause
    exit /b 1
)

echo OK - Fichier trouve: !pdf_file!

REM Extraire le nom sans extension
for %%F in ("!pdf_file!") do (
    set "name=%%~nF"
    set "name_no_ext=%%~nF"
)

REM Enlever l'extension
set "name_no_ext=!name_no_ext:.pdf=!"

echo.
echo [3/4] Configuration...
echo   Fichier entree: !pdf_file!
echo   Fichier sortie: !name_no_ext!_OCR.txt
echo   DPI: 300
echo   Langues: Francais + Anglais + Arabe
echo.

REM Lancer la conversion
echo [4/4] Conversion en cours (cela peut prendre quelques minutes)...
echo.

python ocr_convert.py "!pdf_file!" -o "!name_no_ext!_OCR.txt" --dpi 300 --lang fra+eng+ara

if errorlevel 1 (
    echo.
    echo [ERROR] Conversion echouee
    pause
    exit /b 1
)

echo.
echo ================================================================================
echo                           CONVERSION TERMINEE!
echo ================================================================================
echo.
echo Fichier cree: !name_no_ext!_OCR.txt
echo.
echo Prochaines etapes:
echo.
echo 1. Ouvrez le fichier TXT pour voir le texte extrait
echo 2. Nettoyez le texte si necessaire
echo 3. Reconvertissez en PDF avec:
echo.
echo    python -c "from reportlab.lib.pagesizes import letter; from reportlab.pdfgen import canvas; c=canvas.Canvas('!name_no_ext!_OCR.pdf', pagesize=letter); txt=open('!name_no_ext!_OCR.txt').read(); from textwrap import wrap; c.drawString(50, 750, 'Texte extrait'); pause"
echo.
echo    OU utilisez un service en ligne: https://ocr.space/
echo.
pause
