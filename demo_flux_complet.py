#!/usr/bin/env python3
"""Flux complet: upload PDF + questions"""

import requests
import json
import time
from pathlib import Path

api = 'http://localhost:8000'

print('\n' + '='*60)
print('DÉMONSTRATION COMPLÈTE - RAG ASSURANCE')
print('='*60 + '\n')

# Étape 1: Créer le PDF de démonstration
print('[ÉTAPE 1/4] Création du PDF de démonstration...')
if not Path('DEMO_ASSURANCE.pdf').exists():
    print('  Le PDF n\'existe pas, création...')
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    
    doc = SimpleDocTemplate("DEMO_ASSURANCE.pdf", pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    styles = getSampleStyleSheet()
    
    story = []
    story.append(Paragraph("POLICE D'ASSURANCE AUTOMOBILE", styles['Heading1']))
    story.append(Spacer(1, 0.2*inch))
    
    data = [
        ['Numéro de Police:', 'AUTO-CABLES-2024-001'],
        ['Assureur:', 'ASSURANCE TUNISIA SA'],
        ['Type de Couverture:', 'Responsabilité Civile'],
    ]
    table = Table(data, colWidths=[2.5*inch, 3.5*inch])
    table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 10),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.blue),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("COUVERTURES INCLUSES:", styles['Heading2']))
    story.append(Paragraph("• Responsabilité Civile: 1 000 000 EUR", styles['Normal']))
    story.append(Paragraph("• Dommages Matériels: Couverture complète", styles['Normal']))
    story.append(Paragraph("• Protection Juridique: 24/7", styles['Normal']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("FRANCHISES:", styles['Heading2']))
    story.append(Paragraph("• RC: 500 EUR", styles['Normal']))
    story.append(Paragraph("• Dommages: 300 EUR", styles['Normal']))
    story.append(Paragraph("• Vol: 0 EUR (Franchise zéro)", styles['Normal']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("DURÉE: 12 mois renouvelable automatiquement", styles['Heading2']))
    
    doc.build(story)
    print('  ✓ PDF créé')
else:
    print('  ✓ PDF existe déjà')

# Étape 2: Upload
print('\n[ÉTAPE 2/4] Upload du PDF...')
try:
    with open('DEMO_ASSURANCE.pdf', 'rb') as f:
        files = {'file': ('DEMO_ASSURANCE.pdf', f, 'application/pdf')}
        r = requests.post(f'{api}/upload', files=files, timeout=30)
    
    if r.ok:
        data = r.json()
        print(f'  ✓ Upload réussi!')
        print(f'    - Clauses: {data.get("chunks_count", 0)}')
        print(f'    - Texte: {data.get("text_length", 0)} caractères')
    else:
        print(f'  ✗ Erreur {r.status_code}: {r.text}')
        exit(1)
except Exception as e:
    print(f'  ✗ Erreur: {e}')
    exit(1)

time.sleep(1)

# Étape 3: Test des questions
print('\n[ÉTAPE 3/4] Test des questions...\n')

questions = [
    "Quelles sont les couvertures incluses?",
    "Quel est le montant de la franchise?",
    "Quelle est la durée du contrat?"
]

for i, question in enumerate(questions, 1):
    print(f'--- Question {i}/{len(questions)} ---')
    print(f'Q: {question}')
    
    try:
        r = requests.post(f'{api}/ask', json={'question': question}, timeout=30)
        if r.ok:
            data = r.json()
            answer = data.get('answer', '')
            # Limiter la longueur de la réponse affichée
            if len(answer) > 300:
                answer = answer[:300] + '...'
            print(f'A: {answer}')
        else:
            print(f'✗ Erreur: {r.text[:100]}')
    except Exception as e:
        print(f'✗ Erreur: {e}')
    
    print()
    time.sleep(1)

# Étape 4: Résumé
print('\n' + '='*60)
print('ÉTAPE 4/4 - RÉSUMÉ')
print('='*60 + '\n')

try:
    r = requests.get(f'{api}/status', timeout=5)
    if r.ok:
        data = r.json()
        print(f'État final:')
        print(f'  - Status: {data.get("status")}')
        print(f'  - PDF: {data.get("current_pdf")}')
        print(f'  - Clauses indexées: {data.get("documents_indexed")}')
        print(f'  - Index: {"Oui" if data.get("has_index") else "Non"}')
except:
    pass

print('\n✅ DÉMONSTRATION COMPLÈTE!\n')
print('Prochaines étapes:')
print('1. Allez à: http://localhost:8000')
print('2. Téléchargez votre propre PDF')
print('3. Posez des questions!')
print()
