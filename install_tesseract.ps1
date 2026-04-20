# Script PowerShell pour installer Tesseract OCR
Write-Host "================================" -ForegroundColor Cyan
Write-Host "Installation Tesseract OCR" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si Tesseract est déjà installé
Write-Host "[1/3] Vérification de Tesseract existant..." -ForegroundColor Yellow
try {
    $tesseract = tesseract --version 2>&1
    Write-Host "✓ Tesseract est déjà installé!" -ForegroundColor Green
    Write-Host $tesseract
    exit 0
} catch {
    Write-Host "⚠ Tesseract non trouvé, installation requise" -ForegroundColor Yellow
}

# Télécharger l'installeur Tesseract
Write-Host ""
Write-Host "[2/3] Téléchargement Tesseract OCR..." -ForegroundColor Yellow

$installerUrl = "https://github.com/UB-Mannheim/tesseract/releases/download/v5.4.1/tesseract-ocr-w64-setup-v5.4.1.exe"
$installerPath = "$env:TEMP\tesseract-installer.exe"

try {
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $installerUrl -OutFile $installerPath -TimeoutSec 300
    Write-Host "✓ Téléchargement complet" -ForegroundColor Green
} catch {
    Write-Host "✗ Erreur téléchargement: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Téléchargement manuel:" -ForegroundColor Yellow
    Write-Host "1. Visitez: https://github.com/UB-Mannheim/tesseract/releases" -ForegroundColor Cyan
    Write-Host "2. Téléchargez: tesseract-ocr-w64-setup-v5.4.1.exe" -ForegroundColor Cyan
    Write-Host "3. Exécutez l'installeur" -ForegroundColor Cyan
    Write-Host "4. Réexécutez ce script après installation" -ForegroundColor Cyan
    exit 1
}

# Installer Tesseract
Write-Host ""
Write-Host "[3/3] Installation Tesseract..." -ForegroundColor Yellow
Write-Host "Une fenêtre d'installation va s'ouvrir" -ForegroundColor Cyan
Write-Host "Cliquez 'Install' et attendez la fin" -ForegroundColor Cyan
Write-Host ""

try {
    Start-Process -FilePath $installerPath -Wait -NoNewWindow
    Write-Host "✓ Installation terminée!" -ForegroundColor Green
} catch {
    Write-Host "Erreur lors de l'installation: $_" -ForegroundColor Red
    exit 1
}

# Vérifier l'installation
Write-Host ""
Write-Host "Vérification..." -ForegroundColor Yellow
Start-Sleep -Seconds 2

try {
    $tesseract = tesseract --version 2>&1
    Write-Host "✓ Tesseract installé avec succès!" -ForegroundColor Green
    Write-Host $tesseract
    Write-Host ""
    Write-Host "Vous pouvez maintenant utiliser: python ocr_convert.py" -ForegroundColor Green
} catch {
    Write-Host "✗ Tesseract n'a pas pu être trouvé après installation" -ForegroundColor Red
    Write-Host "Ajoutez manuellement le chemin à votre PATH Windows" -ForegroundColor Yellow
    exit 1
}
