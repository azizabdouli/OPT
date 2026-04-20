#!/usr/bin/env python3
"""Test rapide des questions"""

import requests
import json

print('\n' + '='*60)
print('TEST RAPIDE - Questions')
print('='*60 + '\n')

api = 'http://localhost:8000'

# Test 1: Ping
print('[1] Vérification du serveur...')
try:
    r = requests.get(f'{api}/ping', timeout=5)
    print(f'✓ Serveur actif (status {r.status_code})\n')
except Exception as e:
    print(f'✗ Erreur: {e}\n')
    exit(1)

# Test 2: Status
print('[2] État du RAG...')
try:
    r = requests.get(f'{api}/status', timeout=5)
    data = r.json()
    print(f'✓ État: {json.dumps(data, indent=2)}\n')
except Exception as e:
    print(f'✗ Erreur: {e}\n')

# Test 3: Question
print('[3] Question de test...')
question = 'Quelles couvertures sont incluses?'
print(f'Q: {question}')

try:
    r = requests.post(f'{api}/ask', json={'question': question}, timeout=30)
    if r.ok:
        data = r.json()
        answer = data.get('answer', 'N/A')
        print(f'A: {answer}\n')
    else:
        print(f'✗ Erreur {r.status_code}: {r.text}\n')
except Exception as e:
    print(f'✗ Timeout/Erreur: {e}\n')

print('='*60)
