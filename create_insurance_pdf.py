#!/usr/bin/env python3
"""
Créer un PDF d'assurance automobile réaliste et complet
Basé sur les standards d'assurance IARD en Tunisie
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime, timedelta

def create_comprehensive_insurance_pdf():
    """Créer un PDF d'assurance automobile complet"""
    
    output_path = "AUTO-CABLES_COMPLET.pdf"
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        topMargin=0.4*inch,
        bottomMargin=0.4*inch,
        leftMargin=0.6*inch,
        rightMargin=0.6*inch,
    )
    
    styles = getSampleStyleSheet()
    
    # Styles personnalisés
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=14,
        textColor=colors.HexColor('#003366'),
        spaceAfter=8,
        alignment=1,  # Center
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        spaceBefore=6,
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['BodyText'],
        fontSize=9,
        leading=11,
    )
    
    story = []
    
    # ===== PAGE 1: En-tête et infos générales =====
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("SOCIÉTÉ TUNISIENNE D'ASSURANCE", title_style))
    story.append(Paragraph("POLICE D'ASSURANCE AUTOMOBILE - RESPONSABILITÉ CIVILE", heading_style))
    story.append(Spacer(1, 0.15*inch))
    
    # Bloc d'information
    info_data = [
        ['NUMÉRO DE POLICE', 'AUTO-CABLES-RC-2024-001325'],
        ['ASSURÉ', 'CABLES AUTO PARTS TUNISIA SARL'],
        ['ADRESSE', 'Route de Sfax, Zone Industrielle, Tunis 2084'],
        ['SITUATION CIVILE', 'Personne Morale - Entreprise Automobile'],
        ['CIN/NUMÉRO REGISTRE', 'RC-1234567-890'],
        ['TÉLÉPHONE', '+216 71 234 567 - +216 24 567 890'],
        ['EMAIL', 'contact@cables-auto.com.tn'],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 8),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#003366')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f9f9f9')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    
    story.append(info_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Dates d'effet
    dates_data = [
        ['Date d\'effet', datetime.now().strftime("%d/%m/%Y")],
        ['Date d\'expiration', (datetime.now() + timedelta(days=365)).strftime("%d/%m/%Y")],
        ['Durée', '12 mois'],
        ['Période de grâce', '10 jours'],
        ['Statut', 'En vigueur'],
    ]
    
    dates_table = Table(dates_data, colWidths=[2.5*inch, 3.5*inch])
    dates_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 9),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.white),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#003366')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(dates_table)
    story.append(Spacer(1, 0.2*inch))
    
    # ===== SECTION 1: Véhicules assurés =====
    story.append(Paragraph("1. VÉHICULES ASSURÉS", heading_style))
    
    vehicles_data = [
        ['Marque', 'Modèle', 'Année', 'Immatriculation', 'Puissance', 'Type'],
        ['Peugeot', 'Partner Tepee', '2018', 'TN-123-ABC', '75 CV', 'Utilitaire'],
        ['Renault', 'Master', '2019', 'TN-456-DEF', '110 CV', 'Camionnette'],
        ['Fiat', 'Ducato', '2017', 'TN-789-GHI', '120 CV', 'Fourgon'],
    ]
    
    vehicles_table = Table(vehicles_data, colWidths=[1.2*inch, 1.2*inch, 0.8*inch, 1.3*inch, 1*inch, 1*inch])
    vehicles_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 8),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    
    story.append(vehicles_table)
    story.append(Spacer(1, 0.2*inch))
    
    # ===== SECTION 2: Couvertures =====
    story.append(Paragraph("2. COUVERTURES INCLUSES", heading_style))
    
    story.append(Paragraph("A. Responsabilité Civile Automobile (RCA)", styles['Heading3']))
    story.append(Paragraph(
        "• Montant minimal obligatoire: 1 000 000 EUR par sinistre (RC)",
        body_style
    ))
    story.append(Paragraph(
        "• Dommages corporels: Couverture complète des tiers lésés",
        body_style
    ))
    story.append(Paragraph(
        "• Dommages matériels: Couverture complète des biens tiers",
        body_style
    ))
    story.append(Paragraph(
        "• Frais de secours: Pris en charge à 100%",
        body_style
    ))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("B. Dommages Tous Accidents (TGA)", styles['Heading3']))
    story.append(Paragraph(
        "• Vol/Cambriolage: Couverture intégrale (valeur à neuf moins dépréciation)",
        body_style
    ))
    story.append(Paragraph(
        "• Collision/Renversement: Réparation à neuf ou remboursement valeur",
        body_style
    ))
    story.append(Paragraph(
        "• Bris de glace: Couverture avec franchise réduite",
        body_style
    ))
    story.append(Paragraph(
        "• Actes de vandalisme: Protection contre les dégâts intentionnels",
        body_style
    ))
    story.append(Paragraph(
        "• Catastrophes naturelles: Tempêtes, tremblements de terre, inondations",
        body_style
    ))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("C. Services d'Assistance", styles['Heading3']))
    story.append(Paragraph(
        "• Dépannage/Remorquage: 24/7 dans le périmètre couvert",
        body_style
    ))
    story.append(Paragraph(
        "• Rapatriement: Transport du véhicule hors de portée",
        body_style
    ))
    story.append(Paragraph(
        "• Hébergement d'urgence: Prise en charge de 3 nuits en hôtel",
        body_style
    ))
    story.append(Paragraph(
        "• Garde du véhicule: Parking sécurisé en cas de sinistre",
        body_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    # ===== SECTION 3: Franchises =====
    story.append(Paragraph("3. FRANCHISES", heading_style))
    
    franchises_data = [
        ['Type de Sinistre', 'Franchise en TND', 'Observations'],
        ['Responsabilité Civile', 'Sans franchise', 'Obligation légale'],
        ['Dommages Matériels', '300 TND', 'Par sinistre'],
        ['Collision (RC de tiers identifié)', '200 TND', 'Franchise réduite'],
        ['Collision (Tiers non identifié)', '400 TND', 'Augmentée'],
        ['Vol/Cambriolage', '0 TND', 'Franchise zéro'],
        ['Bris de Glace', '50 TND', 'Très réduite'],
        ['Tempête/Inondation', '500 TND', 'Événement climatique'],
        ['Vandalisme', '250 TND', 'Actes intentionnels'],
        ['Assistance', '0 TND', 'Aucune franchise'],
    ]
    
    franchises_table = Table(franchises_data, colWidths=[2.5*inch, 1.5*inch, 2.5*inch])
    franchises_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 8),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    
    story.append(franchises_table)
    story.append(PageBreak())
    
    # ===== PAGE 2: Conditions =====
    story.append(Paragraph("4. EXCLUSIONS PRINCIPALES", heading_style))
    
    exclusions = [
        "Sinistres survenant hors du territoire couvert par la police",
        "Utilisation du véhicule à titre de taxi, location ou livraison sans couverture spéciale",
        "Conduite sous influence d'alcool ou de drogues",
        "Sinistres causés par conduite délibérée ou témerité grave",
        "Dommages résultant de guerres, terrorisme ou violences civiles",
        "Sinistres dus à l'usure normale ou manque d'entretien",
        "Participation à compétitions, courses ou rallyes officiels",
        "Dommages causés par conducteur sans permis valide",
        "Sinistres antérieurs à la date d'effet (retroactivity exclusion)",
        "Dommages indirects, pertes commerciales ou interruption d'activité",
    ]
    
    for exclusion in exclusions:
        story.append(Paragraph(f"• {exclusion}", body_style))
    
    story.append(Spacer(1, 0.15*inch))
    
    # ===== SECTION 5: Conditions générales =====
    story.append(Paragraph("5. CONDITIONS GÉNÉRALES", heading_style))
    
    story.append(Paragraph("A. Obligations de l'Assuré", styles['Heading3']))
    story.append(Paragraph(
        "• Paiement de la prime aux échéances convenues",
        body_style
    ))
    story.append(Paragraph(
        "• Entretien régulier et légal du véhicule",
        body_style
    ))
    story.append(Paragraph(
        "• Déclaration immédiate de tout sinistre (dans 24-48 heures)",
        body_style
    ))
    story.append(Paragraph(
        "• Communication de modifications importantes (changement d'usage, d'adresse)",
        body_style
    ))
    story.append(Paragraph(
        "• Respect des conditions de conduite et d'usage autorisé",
        body_style
    ))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("B. Obligations de l'Assureur", styles['Heading3']))
    story.append(Paragraph(
        "• Prise en charge des sinistres couverts dans un délai de 15 jours",
        body_style
    ))
    story.append(Paragraph(
        "• Remboursement des franchises après liquidation",
        body_style
    ))
    story.append(Paragraph(
        "• Assistance permanente 24/7 sans frais supplémentaires",
        body_style
    ))
    story.append(Paragraph(
        "• Respect de la confidentialité des données de l'assuré",
        body_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    # ===== SECTION 6: Tarification et Paiement =====
    story.append(Paragraph("6. PRIME ET CONDITIONS DE PAIEMENT", heading_style))
    
    premium_data = [
        ['Couverture', 'Prime Annuelle (TND)', 'Tarif Mensuel (TND)'],
        ['RC Obligatoire', '420', '42'],
        ['Dommages Tous Accidents', '1200', '120'],
        ['Assistance Complète', '150', '15'],
        ['Protection Juridique', '80', '8'],
        ['TOTAL', '1850', '185'],
    ]
    
    premium_table = Table(premium_data, colWidths=[2.5*inch, 2*inch, 1.5*inch])
    premium_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 9),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#e6e6e6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (1, 0), (-1, -1), 'RIGHT'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(premium_table)
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph(
        "Modalités de paiement: Mensuel par prélèvement bancaire, Trimestriel, ou Annuel par chèque/virement",
        body_style
    ))
    story.append(Paragraph(
        "Retard de paiement: Suspension automatique après 30 jours, résiliation après 60 jours",
        body_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    # ===== SECTION 7: Durée et Résiliation =====
    story.append(Paragraph("7. DURÉE ET RÉSILIATION", heading_style))
    
    story.append(Paragraph(
        "Période de couverture: La police est conclue pour une période de 12 mois à compter de la date d'effet indiquée ci-dessus.",
        body_style
    ))
    story.append(Spacer(1, 0.05*inch))
    
    story.append(Paragraph(
        "Renouvellement automatique: La police se renouvelle automatiquement pour des périodes successives de 12 mois, sauf résiliation écrite de l'une des parties adressée 30 jours avant l'expiration.",
        body_style
    ))
    story.append(Spacer(1, 0.05*inch))
    
    story.append(Paragraph(
        "Résiliation par l'Assuré: Possible à tout moment avec 30 jours de préavis par courrier recommandé.",
        body_style
    ))
    story.append(Spacer(1, 0.05*inch))
    
    story.append(Paragraph(
        "Résiliation par l'Assureur: Possible en cas de non-paiement persistant (après mise en demeure), aggravation importante du risque, ou inexécution des conditions.",
        body_style
    ))
    story.append(Spacer(1, 0.1*inch))
    
    # ===== SECTION 8: Sinistres =====
    story.append(Paragraph("8. DÉCLARATION DE SINISTRE", heading_style))
    
    story.append(Paragraph(
        "Tout sinistre doit être déclaré dans un délai maximum de 48 heures (ou 24 heures pour les sinistres graves). La déclaration doit inclure: date, heure, lieu du sinistre, circonstances détaillées, identification des tiers impliqués, rapport de police si disponible.",
        body_style
    ))
    story.append(Spacer(1, 0.1*inch))
    
    # ===== SECTION 9: Frais généraux =====
    story.append(Paragraph("9. TAXES ET FRAIS", heading_style))
    
    taxes_data = [
        ['Description', 'Montant TND', 'Base'],
        ['Taxe gouvernementale', '92.50', '5% de prime'],
        ['Timbre fiscal', '2.50', 'Par certificat'],
        ['Frais de gestion', '45.00', 'Forfaitaire annuel'],
        ['Commission agence', '55.50', '3% de prime'],
        ['TOTAL TAXES', '195.50', ''],
    ]
    
    taxes_table = Table(taxes_data, colWidths=[3*inch, 1.5*inch, 1.5*inch])
    taxes_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 8),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#e6e6e6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ALIGN', (1, 0), (-1, -1), 'RIGHT'),
    ]))
    
    story.append(taxes_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Signatures
    story.append(Paragraph(
        f"Fait à Tunis, le {datetime.now().strftime('%d/%m/%Y')}",
        body_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    sig_data = [
        ['Signature de l\'Assuré', 'Cachet Assureur', 'Signature Agent'],
        ['_____________________', '_____________________', '_____________________'],
    ]
    
    sig_table = Table(sig_data, colWidths=[2*inch, 2*inch, 2*inch])
    sig_table.setStyle(TableStyle([
        ('FONT', (0, 0), (-1, -1), 'Helvetica', 9),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0, colors.white),
        ('TOPPADDING', (0, 0), (-1, -1), 20),
    ]))
    
    story.append(sig_table)
    
    # Générer le PDF
    doc.build(story)
    
    print(f"\n✅ PDF créé: {output_path}")
    return output_path

if __name__ == "__main__":
    create_comprehensive_insurance_pdf()
