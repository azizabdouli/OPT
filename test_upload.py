#!/usr/bin/env python
"""Script de test pour l'endpoint /upload"""

import requests
import json

BASE_URL = "http://localhost:8000"

print("\n" + "="*60)
print("TEST 1: Vérifier que le serveur est actif")
print("="*60)
try:
    resp = requests.get(f"{BASE_URL}/ping", timeout=5)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
except Exception as e:
    print(f"Erreur: {e}")

print("\n" + "="*60)
print("TEST 2: Vérifier le statut initial")
print("="*60)
try:
    resp = requests.get(f"{BASE_URL}/status", timeout=5)
    print(f"Status: {resp.status_code}")
    print(f"Response: {json.dumps(resp.json(), indent=2)}")
except Exception as e:
    print(f"Erreur: {e}")

print("\n" + "="*60)
print("TEST 3: Créer un PDF de test valide")
print("="*60)

# Créer un PDF minimal mais valide
pdf_content = b"""%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>
endobj
4 0 obj
<< /Length 44 >>
stream
BT
/F1 12 Tf
100 700 Td
(Test PDF) Tj
ET
endstream
endobj
5 0 obj
<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>
endobj
xref
0 6
0000000000 65535 f
0000000009 00000 n
0000000074 00000 n
0000000131 00000 n
0000000236 00000 n
0000000332 00000 n
trailer
<< /Size 6 /Root 1 0 R >>
startxref
410
%%EOF
"""

with open("test_pdf.pdf", "wb") as f:
    f.write(pdf_content)
print(f"✓ Fichier test_pdf.pdf créé ({len(pdf_content)} bytes)")

print("\n" + "="*60)
print("TEST 4: Télécharger le PDF")
print("="*60)

try:
    with open("test_pdf.pdf", "rb") as f:
        files = {"file": ("test_pdf.pdf", f, "application/pdf")}
        print(f"Envoi du fichier...")
        resp = requests.post(f"{BASE_URL}/upload", files=files, timeout=30)
        
    print(f"Status: {resp.status_code}")
    print(f"Headers: {dict(resp.headers)}")
    
    try:
        data = resp.json()
        print(f"Response: {json.dumps(data, indent=2, ensure_ascii=False)}")
    except:
        print(f"Response (raw): {resp.text[:500]}")
        
except Exception as e:
    print(f"Erreur: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("TEST 5: Vérifier le statut après upload")
print("="*60)
try:
    resp = requests.get(f"{BASE_URL}/status", timeout=5)
    print(f"Status: {resp.status_code}")
    print(f"Response: {json.dumps(resp.json(), indent=2)}")
except Exception as e:
    print(f"Erreur: {e}")

print("\n" + "="*60)
print("FIN DES TESTS")
print("="*60 + "\n")
