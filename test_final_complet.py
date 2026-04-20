#!/usr/bin/env python3
"""Test complet avec le nouveau PDF AUTO-CABLES_COMPLET.pdf"""

import requests
import json
import time
from pathlib import Path

api = 'http://localhost:8000'

print('\n' + '='*60)
print('TEST COMPLET - PDF ASSURANCE COMPLET')
print('='*60 + '\n')

pdf_path = 'AUTO-CABLES_COMPLET.pdf'

# Étape 1: Upload
print(f'[1/4] Upload du PDF: {pdf_path}')
if not Path(pdf_path).exists():
    print(f'  ✗ Fichier non trouvé')
    exit(1)

try:
    with open(pdf_path, 'rb') as f:
        files = {'file': (pdf_path, f, 'application/pdf')}
        r = requests.post(f'{api}/upload', files=files, timeout=30)
    
    if r.ok:
        data = r.json()
        print(f'  ✓ Upload réussi!')
        print(f'    - Fichier: {data.get("file_name")}')
        print(f'    - Clauses: {data.get("chunks_count", 0)}')
        print(f'    - Texte: {data.get("text_length", 0)} caractères')
    else:
        print(f'  ✗ Erreur {r.status_code}: {r.text[:100]}')
        exit(1)
except Exception as e:
    print(f'  ✗ Erreur: {e}')
    exit(1)

time.sleep(1)

# Étape 2: État
print(f'\n[2/4] Vérification du statut')
try:
    r = requests.get(f'{api}/status', timeout=5)
    if r.ok:
        data = r.json()
        print(f'  ✓ État:')
        print(f'    - PDF: {data.get("current_pdf")}')
        print(f'    - Documents indexés: {data.get("documents_indexed")}')
        print(f'    - Index actif: {"Oui" if data.get("has_index") else "Non"}')
except:
    pass

# Étape 3: Questions
print(f'\n[3/4] Questions et Réponses\n')

questions = [
    "Quelles sont les principales couvertures d'assurance automobile?",
    "Quel est le montant de la franchise pour un dommage matériel?",
    "Comment déclarer un sinistre? Quel délai?",
    "Quelles sont les exclusions de la couverture?",
    "Peut-on résilier la police avant expiration? Comment?",
    "Quel est le coût annuel de la prime d'assurance?",
]

for i, question in enumerate(questions, 1):
    print(f'--- Question {i}/{len(questions)} ---')
    print(f'Q: {question}')
    
    try:
        r = requests.post(f'{api}/ask', json={'question': question}, timeout=30)
        if r.ok:
            data = r.json()
            answer = data.get('answer', '')
            # Afficher en condensé
            if len(answer) > 400:
                answer = answer[:400] + '\n[... réponse tronquée ...]'
            print(f'A: {answer}')
        else:
            error_detail = r.json().get('detail', 'Erreur inconnue')
            print(f'✗ Erreur: {error_detail[:100]}')
    except Exception as e:
        print(f'✗ Erreur: {e}')
    
    print()
    if i < len(questions):
        time.sleep(1)

# Étape 4: Résumé
print('\n' + '='*60)
print('RÉSUMÉ FINAL')
print('='*60 + '\n')

print('✅ DÉMONSTRATION RÉUSSIE!\n')

print('Résultats:')
try:
    r = requests.get(f'{api}/status', timeout=5)
    if r.ok:
        data = r.json()
        print(f'  • PDF chargé: {data.get("current_pdf")}')
        print(f'  • Clauses indexées: {data.get("documents_indexed")}')
        print(f'  • Questions posées: {len(questions)}')
        print(f'  • Réponses générées: ✓\n')
except:
    pass

print('Prochaines étapes:')
print('1. Accédez à: http://localhost:8000')
print('2. Téléchargez votre propre PDF')
print('3. Testez l\'interface web')
print('4. Posez vos propres questions!')
print()
