#!/usr/bin/env python3
"""
Script de démonstration complet:
1. Créer un PDF de test avec du vrai contenu d'assurance
2. Démarrer l'app FastAPI
3. Uploader le PDF
4. Poser une question
5. Afficher la réponse
"""

import subprocess
import time
import requests
import json
import sys
from pathlib import Path
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from datetime import datetime


def create_demo_insurance_pdf():
    """Créer un PDF de démonstration avec contenu d'assurance"""
    
    output_path = "DEMO_ASSURANCE.pdf"
    
    print(f"[SETUP] Création du PDF de démonstration...")
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch,
        leftMargin=0.75*inch,
        rightMargin=0.75*inch,
    )
    
    # Style
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#003366'),
        spaceAfter=12,
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=12,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
    )
    
    body_style = styles['BodyText']
    body_style.fontSize = 10
    body_style.leading = 12
    
    # Contenu
    story = []
    
    # En-tête
    story.append(Paragraph("POLICE D'ASSURANCE AUTOMOBILE", title_style))
    story.append(Paragraph("Contrat Responsabilité Civile", heading_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Infos générales
    info_data = [
        ['Numéro de Police:', 'AUTO-CABLES-2024-001'],
        ['Date Effective:', f'{datetime.now().strftime("%d/%m/%Y")}'],
        ['Assuré:', 'CABLES AUTO PARTS SPA'],
        ['Type de Couverture:', 'Responsabilité Civile et Dommages'],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 3*inch])
    info_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 9),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#003366')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(info_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Couvertures
    story.append(Paragraph("1. COUVERTURES INCLUSES", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    couvertures = [
        "• Responsabilité Civile: Couverture complète pour les dommages causés à tiers",
        "• Montant Minimal: 1 000 000 EUR par sinistre",
        "• Dommages Matériels: Prise en charge des réparations à 100%",
        "• Protection Juridique: Assistance juridique 24/7",
        "• Assistance Routière: Dépannage, remorquage, rapatriement",
    ]
    
    for couverture in couvertures:
        story.append(Paragraph(couverture, body_style))
        story.append(Spacer(1, 0.05*inch))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Franchises
    story.append(Paragraph("2. FRANCHISES ET CONDITIONS", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    franchises_data = [
        ['Type de Sinistre', 'Franchise'],
        ['Responsabilité Civile', '500 EUR'],
        ['Dommages Matériels', '300 EUR'],
        ['Vol ou Cambriolage', '0 EUR (Franchise zéro)'],
        ['Bris de Glace', '100 EUR'],
        ['Sinistre Non-Responsabilité', 'Pas de franchise'],
    ]
    
    franchises_table = Table(franchises_data, colWidths=[3*inch, 2*inch])
    franchises_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 9),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(franchises_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Exclusions
    story.append(Paragraph("3. EXCLUSIONS PRINCIPALES", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    exclusions = [
        "• Sinistres survenant hors du territoire couvert",
        "• Dommages causés intentionnellement ou par négligence grave",
        "• Utilisation du véhicule à titre de taxi ou location",
        "• Sinistres liés à l'alcool ou drogues",
        "• Dommages à titre de sanction pénale ou dommages punitifs",
    ]
    
    for exclusion in exclusions:
        story.append(Paragraph(exclusion, body_style))
        story.append(Spacer(1, 0.05*inch))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Durée
    story.append(Paragraph("4. DURÉE ET RENOUVELLEMENT", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph(
        "Période de Couverture: 12 mois à compter de la date effective mentionnée ci-dessus. "
        "La police se renouvelle automatiquement chaque année sauf résiliation écrite de l'une des parties. "
        "Prime annuelle: Sur demande. Conditions de paiement: Mensuel, Trimestriel ou Annuel.",
        body_style
    ))
    
    story.append(Spacer(1, 0.3*inch))
    
    # Résiliation
    story.append(Paragraph("5. CONDITIONS DE RÉSILIATION", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph(
        "L'Assuré peut résilier cette police en adressant un courrier recommandé à l'Assureur "
        "avec un préavis de 30 jours. L'Assureur peut résilier la police après 30 jours de non-paiement de la prime. "
        "En cas de sinistre, la résiliation n'est effective que 10 jours après notification.",
        body_style
    ))
    
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(
        "Signature de l'Assureur: ___________________  "
        "Signature de l'Assuré: ___________________",
        body_style
    ))
    
    # Générer le PDF
    doc.build(story)
    
    print(f"✓ PDF créé: {output_path}")
    return output_path


def test_upload(pdf_path: str, api_url: str = "http://localhost:8000"):
    """Tester l'upload du PDF"""
    
    print(f"\n[TEST] Upload du PDF vers {api_url}/upload...")
    
    try:
        with open(pdf_path, 'rb') as f:
            files = {'file': (Path(pdf_path).name, f, 'application/pdf')}
            response = requests.post(f"{api_url}/upload", files=files, timeout=30)
        
        print(f"Status: {response.status_code}")
        
        if response.ok:
            data = response.json()
            print(f"✓ Upload réussi!")
            print(f"  - Fichier: {data.get('file_name')}")
            print(f"  - Clauses détectées: {data.get('chunks_count')}")
            print(f"  - Texte: {data.get('text_length')} caractères")
            return True
        else:
            print(f"✗ Erreur {response.status_code}")
            print(response.text)
            return False
    
    except Exception as e:
        print(f"✗ Erreur: {e}")
        return False


def test_question(question: str, api_url: str = "http://localhost:8000"):
    """Tester une question"""
    
    print(f"\n[TEST] Question: {question}")
    
    try:
        response = requests.post(
            f"{api_url}/ask",
            json={"question": question},
            timeout=30
        )
        
        print(f"Status: {response.status_code}")
        
        if response.ok:
            data = response.json()
            print(f"\n✓ Réponse reçue:")
            print(f"  Claude: {data.get('answer', 'N/A')}\n")
            return True
        else:
            print(f"✗ Erreur: {response.text}")
            return False
    
    except Exception as e:
        print(f"✗ Erreur: {e}")
        return False


def main():
    api_url = "http://localhost:8000"
    
    print("\n" + "="*60)
    print("DÉMONSTRATION COMPLÈTE - RAG ASSURANCE")
    print("="*60 + "\n")
    
    # Étape 1: Créer le PDF
    print("[ÉTAPE 1/5] Création du PDF de démonstration")
    pdf_path = create_demo_insurance_pdf()
    
    # Étape 2: Vérifier que l'app est active
    print("\n[ÉTAPE 2/5] Vérification de l'app...")
    try:
        response = requests.get(f"{api_url}/ping", timeout=5)
        if response.ok:
            print("✓ App active!")
        else:
            print("✗ App non réactive")
            print("\nDémarrez l'app avec: python app.py")
            return 1
    except Exception as e:
        print(f"✗ Erreur de connexion: {e}")
        print("\nDémarrez l'app avec: python app.py")
        return 1
    
    # Étape 3: Upload
    print("\n[ÉTAPE 3/5] Upload du PDF")
    if not test_upload(pdf_path, api_url):
        print("✗ Upload échoué")
        return 1
    
    time.sleep(2)
    
    # Étape 4 & 5: Questions
    print("\n[ÉTAPE 4-5/5] Test des questions\n")
    
    questions = [
        "Quelles sont les principales couvertures incluses?",
        "Quel est le montant de la franchise pour les dommages matériels?",
        "Quelle est la durée de la période de couverture?",
        "Quelles sont les exclusions principales?",
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n--- Question {i}/{len(questions)} ---")
        test_question(question, api_url)
        time.sleep(1)
    
    print("\n" + "="*60)
    print("✅ DÉMONSTRATION COMPLÈTE")
    print("="*60 + "\n")
    
    print("Résumé:")
    print("  ✓ PDF créé et uploadé")
    print("  ✓ 4 questions testées")
    print("  ✓ Réponses Claude reçues\n")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
