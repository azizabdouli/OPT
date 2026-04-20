@echo off
REM Script de test pour l'endpoint /upload

echo Test 1: Vérifier que le serveur est actif
curl -X GET http://localhost:8000/ping
echo.
echo.

echo Test 2: Tester l'upload avec un fichier test
REM Créer un fichier PDF de test
echo %% PDF
echo 1 0 obj
echo ^<^</Type /Catalog /Pages 2 0 R^>^>
echo endobj
echo 2 0 obj
echo ^<^</Type /Pages /Kids [3 0 R] /Count 1^>^>
echo endobj
echo 3 0 obj
echo ^<^</Type /Page /Parent 2 0 R /Resources ^<^</Font ^<^</F1 4 0 R^>^>^>^> /MediaBox [0 0 612 792] /Contents 5 0 R^>^>
echo endobj
echo 4 0 obj
echo ^<^</Type /Font /Subtype /Type1 /BaseFont /Helvetica^>^>
echo endobj
echo 5 0 obj
echo ^<^</Length 44^>^>
echo stream
echo BT
echo /F1 12 Tf
echo 100 700 Td
echo (Test PDF) Tj
echo ET
echo endstream
echo endobj
echo xref
echo 0 6
echo 0000000000 65535 f 
echo 0000000009 00000 n 
echo 0000000058 00000 n 
echo 0000000115 00000 n 
echo 0000000214 00000 n 
echo 0000000301 00000 n 
echo trailer
echo ^<^</Size 6 /Root 1 0 R^>^>
echo %%%%EOF
) > test.pdf

echo Fichier test.pdf créé
echo.

echo Envoi du fichier...
curl -X POST http://localhost:8000/upload -F "file=@test.pdf" -v

echo.
echo.
echo Test 3: Vérifier le statut de l'app
curl -X GET http://localhost:8000/status
echo.

pause
