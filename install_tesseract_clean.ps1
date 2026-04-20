# Installer Tesseract OCR
Write-Host "Telechargement Tesseract OCR..." -ForegroundColor Cyan

$url = "https://github.com/UB-Mannheim/tesseract/releases/download/v5.4.1/tesseract-ocr-w64-setup-v5.4.1.exe"
$installer = "$env:TEMP\tesseract-installer.exe"

try {
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    $ProgressPreference = 'SilentlyContinue'
    
    Write-Host "Telechargement..." -ForegroundColor Yellow
    Invoke-WebRequest -Uri $url -OutFile $installer -TimeoutSec 300
    Write-Host "Telechargement complet" -ForegroundColor Green
    
    Write-Host "Installation en cours..." -ForegroundColor Yellow
    Start-Process -FilePath $installer -ArgumentList '/S /D=C:\Program Files\Tesseract-OCR' -NoNewWindow -Wait
    
    Write-Host "Installation completee" -ForegroundColor Green
    
    # Ajouter au PATH
    $tesseractPath = "C:\Program Files\Tesseract-OCR"
    if ([Environment]::GetEnvironmentVariable("PATH", "Machine") -notlike "*Tesseract*") {
        Write-Host "Ajout au PATH..." -ForegroundColor Yellow
        [Environment]::SetEnvironmentVariable(
            "PATH",
            [Environment]::GetEnvironmentVariable("PATH", "Machine") + ";$tesseractPath",
            "Machine"
        )
        Write-Host "✓ PATH mis a jour" -ForegroundColor Green
    }
    
    Write-Host ""
    Write-Host "Verification..." -ForegroundColor Yellow
    & "$tesseractPath\tesseract.exe" --version
    Write-Host ""
    Write-Host "✓ Tesseract installe avec succes!" -ForegroundColor Green
    
} catch {
    Write-Host "Erreur: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Telechargement manuel:" -ForegroundColor Yellow
    Write-Host "1. Visitez: https://github.com/UB-Mannheim/tesseract/releases" -ForegroundColor Cyan
    Write-Host "2. Telecharger: tesseract-ocr-w64-setup-v5.4.1.exe" -ForegroundColor Cyan
    Write-Host "3. Installez (chemin par defaut: C:\Program Files\Tesseract-OCR)" -ForegroundColor Cyan
}
