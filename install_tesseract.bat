@echo off
REM Installer Tesseract OCR automatiquement

echo Telechargement Tesseract OCR v5.4.1...

cd /d %TEMP%

if exist tesseract-installer.exe (
    echo Suppression ancien installeur...
    del tesseract-installer.exe
)

REM Utiliser bitsadmin pour telecharger (plus fiable que PowerShell)
bitsadmin /transfer tesseract_download /download /resume ^
    https://github.com/UB-Mannheim/tesseract/releases/download/v5.4.1/tesseract-ocr-w64-setup-v5.4.1.exe ^
    "%TEMP%\tesseract-installer.exe"

if errorlevel 1 (
    echo Telechargement echoue. Essai avec curl...
    curl -L -o tesseract-installer.exe ^
        https://github.com/UB-Mannheim/tesseract/releases/download/v5.4.1/tesseract-ocr-w64-setup-v5.4.1.exe
)

if not exist tesseract-installer.exe (
    echo Erreur: Impossible de telecharger l'installeur
    echo.
    echo Telechargement manuel:
    echo https://github.com/UB-Mannheim/tesseract/releases/download/v5.4.1/tesseract-ocr-w64-setup-v5.4.1.exe
    echo.
    pause
    exit /b 1
)

echo Telechargement complet. Installation en cours...
echo.

REM Installer silencieusement
tesseract-installer.exe /S /D=C:\Program Files\Tesseract-OCR

if errorlevel 1 (
    echo Erreur lors de l'installation
    pause
    exit /b 1
)

echo.
echo Installation completee!
echo.
echo Verification...

"C:\Program Files\Tesseract-OCR\tesseract.exe" --version

if errorlevel 1 (
    echo Erreur: Tesseract non installe correctement
    pause
    exit /b 1
)

echo.
echo OK - Tesseract est pret!
echo Vous pouvez maintenant lancer: ocr_convert.bat

pause
