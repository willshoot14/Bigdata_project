from reportlab.lib.pagesizes import letter, A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime
import io

def generate_pdf_report(result, symptoms_list, user_info=None):
    """
    Génère un rapport PDF médical professionnel
    
    Args:
        result: Dictionnaire contenant disease, confidence, specialist
        symptoms_list: Liste des symptômes
        user_info: Informations optionnelles de l'utilisateur
    
    Returns:
        BytesIO buffer contenant le PDF
    """
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    
    # Variables de position
    y_position = height - 50
    left_margin = 50
    right_margin = width - 50
    
    # ====== HEADER ======
    # Rectangle de header coloré
    c.setFillColor(colors.HexColor('#667eea'))
    c.rect(0, height - 100, width, 100, fill=True, stroke=False)
    
    # Titre en blanc
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width / 2, height - 50, "RAPPORT MÉDICAL")
    
    c.setFont("Helvetica", 12)
    c.drawCentredString(width / 2, height - 75, "Assistant Médical Intelligent")
    
    # Reset couleur
    c.setFillColor(colors.black)
    y_position = height - 130
    
    # ====== INFORMATIONS GÉNÉRALES ======
    c.setFont("Helvetica", 10)
    c.drawString(left_margin, y_position, f"Date du rapport : {datetime.now().strftime('%d/%m/%Y à %H:%M')}")
    y_position -= 20
    
    if user_info:
        c.drawString(left_margin, y_position, f"Patient : {user_info.get('name', 'Non renseigné')}")
        y_position -= 15
    
    # Ligne de séparation
    y_position -= 10
    c.setStrokeColor(colors.grey)
    c.line(left_margin, y_position, right_margin, y_position)
    y_position -= 30
    
    # ====== RÉSULTATS DE L'ANALYSE ======
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(colors.HexColor('#667eea'))
    c.drawString(left_margin, y_position, "RÉSULTATS DE L'ANALYSE")
    c.setFillColor(colors.black)
    y_position -= 25
    
    # Encadré pour le diagnostic
    c.setStrokeColor(colors.HexColor('#667eea'))
    c.setLineWidth(2)
    c.rect(left_margin - 5, y_position - 60, right_margin - left_margin + 10, 75, fill=False)
    
    c.setFont("Helvetica-Bold", 13)
    c.drawString(left_margin + 5, y_position - 5, "Diagnostic probable :")
    
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor('#764ba2'))
    c.drawString(left_margin + 5, y_position - 25, result['disease'])
    c.setFillColor(colors.black)
    
    c.setFont("Helvetica", 11)
    c.drawString(left_margin + 5, y_position - 45, f"Niveau de confiance : {result['confidence']:.1f}%")
    
    y_position -= 90
    
    # Spécialiste recommandé
    c.setFont("Helvetica-Bold", 12)
    c.drawString(left_margin, y_position, "Spécialiste recommandé :")
    c.setFont("Helvetica", 12)
    c.setFillColor(colors.HexColor('#667eea'))
    c.drawString(left_margin + 150, y_position, result['specialist'])
    c.setFillColor(colors.black)
    y_position -= 30
    
    # ====== SYMPTÔMES ANALYSÉS ======
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(colors.HexColor('#667eea'))
    c.drawString(left_margin, y_position, "SYMPTÔMES ANALYSÉS")
    c.setFillColor(colors.black)
    y_position -= 25
    
    c.setFont("Helvetica", 11)
    c.drawString(left_margin, y_position, f"Nombre total de symptômes détectés : {len(symptoms_list)}")
    y_position -= 20
    
    # Liste des symptômes
    c.setFont("Helvetica", 10)
    for i, symptom in enumerate(symptoms_list):
        if y_position < 100:  # Nouvelle page si nécessaire
            c.showPage()
            y_position = height - 50
            c.setFont("Helvetica", 10)
        
        # Formater le symptôme
        symptom_text = symptom.replace('_', ' ').title()
        c.drawString(left_margin + 20, y_position, f"• {symptom_text}")
        y_position -= 18
    
    y_position -= 20
    
    # ====== RECOMMANDATIONS ======
    if y_position < 200:
        c.showPage()
        y_position = height - 50
    
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(colors.HexColor('#667eea'))
    c.drawString(left_margin, y_position, "RECOMMANDATIONS")
    c.setFillColor(colors.black)
    y_position -= 25
    
    c.setFont("Helvetica", 11)
    recommendations = [
        f"1. Prenez rendez-vous avec un(e) {result['specialist']}",
        "2. Apportez ce rapport lors de votre consultation",
        "3. Notez l'évolution de vos symptômes",
        "4. Mentionnez vos antécédents médicaux",
        "5. Listez vos médicaments actuels si applicable"
    ]
    
    for rec in recommendations:
        c.drawString(left_margin + 10, y_position, rec)
        y_position -= 20
    
    y_position -= 20
    
    # ====== AVERTISSEMENT ======
    # Encadré rouge pour l'avertissement
    c.setStrokeColor(colors.red)
    c.setLineWidth(2)
    warning_height = 120
    c.rect(left_margin - 5, y_position - warning_height + 15, 
           right_margin - left_margin + 10, warning_height, fill=False)
    
    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(colors.red)
    c.drawString(left_margin + 5, y_position, "⚠ AVERTISSEMENT IMPORTANT")
    c.setFillColor(colors.black)
    y_position -= 25
    
    c.setFont("Helvetica", 10)
    warnings = [
        "• Ce rapport est généré par un système d'intelligence artificielle",
        "• Il est fourni à titre INFORMATIF UNIQUEMENT",
        "• Il ne remplace EN AUCUN CAS une consultation médicale",
        "• Seul un médecin peut établir un diagnostic définitif",
        "• En cas d'urgence vitale : appelez le 15 (SAMU) ou le 112"
    ]
    
    for warning in warnings:
        c.drawString(left_margin + 10, y_position, warning)
        y_position -= 18
    
    # ====== FOOTER ======
    c.setFont("Helvetica-Oblique", 8)
    c.setFillColor(colors.grey)
    c.drawCentredString(width / 2, 40, 
                       "Assistant Médical Intelligent - Projet Académique 2025")
    c.drawCentredString(width / 2, 25, 
                       "Développé par : Fatima, Marieme et [Votre Nom]")
    
    # Finaliser le PDF
    c.save()
    buffer.seek(0)
    return buffer