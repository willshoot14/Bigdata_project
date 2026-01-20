import streamlit as st
from chatbot import MedicalChatBot, check_urgency_level
from datetime import datetime

# Configuration de la page
st.set_page_config(
    page_title="🏥 Medical ChatBot",
    page_icon="🏥",
    layout="wide"
)

# CSS personnalisé pour améliorer l'interface
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .mode-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #667eea;
        margin: 1rem 0;
        transition: transform 0.2s;
    }
    
    .mode-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    
    .result-box {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-top: 2rem;
    }
    
    .urgence-critique {
        background-color: #ff4444;
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        font-weight: bold;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.8; }
        100% { opacity: 1; }
    }
</style>
""", unsafe_allow_html=True)

# Header stylisé
st.markdown("""
<div class="main-header">
    <h1>🏥 Assistant Médical Intelligent</h1>
    <p>Analyse de symptômes avec IA • Recommandation de spécialistes • Diagnostic rapide</p>
</div>
""", unsafe_allow_html=True)

# Initialiser le chatbot
@st.cache_resource
def get_chatbot():
    chatbot = MedicalChatBot(data_dir="Data")
    chatbot.load_model()
    return chatbot

chatbot = get_chatbot()

# Initialiser l'historique dans session_state
if 'consultation_history' not in st.session_state:
    st.session_state.consultation_history = []

# Sidebar - Info et Statistiques
with st.sidebar:
    st.header("ℹ️ Informations")
    
    st.markdown("""
    ### 📖 Guide d'utilisation
    
    **Mode 1 : 🩺 Sélection**
    - Liste complète de symptômes
    - Recherche intelligente
    - Suggestions automatiques
    
    **Mode 2 : 💬 Description**
    - Texte libre en français
    - Détection automatique
    - Tolérant aux fautes
    
    **Mode 3 : 🤖 Conversation**
    - Chat interactif
    - Questions ciblées
    - Diagnostic progressif
    """)
    
    st.divider()
    
    # Historique des consultations
    if st.session_state.consultation_history:
        st.markdown("### 📜 Historique")
        
        with st.expander(f"📊 {len(st.session_state.consultation_history)} consultation(s)"):
            for i, consult in enumerate(reversed(st.session_state.consultation_history[-5:])):
                st.markdown(f"""
                **#{len(st.session_state.consultation_history) - i}** - {consult.get('timestamp', 'N/A')}
                - 🦠 **{consult['disease']}**
                - 👨‍⚕️ {consult['specialist']}
                - 📊 {consult['confidence']:.1f}%
                ---
                """)
        
        if st.button("🗑️ Effacer l'historique", use_container_width=True):
            st.session_state.consultation_history = []
            st.rerun()
        
        st.divider()
        
        # Statistiques
        st.markdown("### 📊 Statistiques")
        
        total_consultations = len(st.session_state.consultation_history)
        diseases = [c['disease'] for c in st.session_state.consultation_history]
        most_common = max(set(diseases), key=diseases.count) if diseases else "N/A"
        avg_confidence = sum(c['confidence'] for c in st.session_state.consultation_history) / total_consultations
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total", total_consultations)
        with col2:
            st.metric("Confiance", f"{avg_confidence:.0f}%")
        
        st.info(f"🔝 Plus fréquent : **{most_common}**")
        
        st.divider()
    
    st.warning("""
    ⚠️ **DISCLAIMER**
    
    Ce chatbot est à titre **informatif uniquement**.
    
    Il **ne remplace PAS** une consultation médicale professionnelle.
    
    🚨 **Urgence : 15 (SAMU) ou 112**
    """)
    
    st.divider()
    
    st.info("""
    🎓 **Projet BigData 2026**
    
    Développé par :
    - **Fatima** (Interface)
    - **Marieme** (IA/Backend)
    - **Mouhamadou** (Optimisation)
    
    📚 Data Science & ML
    """)

# Interface principale
st.markdown("## 🔍 Choisissez votre mode d'analyse")

# Afficher les trois modes de manière attractive
col_mode1, col_mode2, col_mode3 = st.columns(3)

with col_mode1:
    st.markdown("""
    <div class="mode-card">
        <h3 style='text-align: center;'>🩺</h3>
        <h4 style='text-align: center;'>Sélection</h4>
        <p style='text-align: center; font-size: 0.9em;'>Liste prédéfinie avec recherche</p>
    </div>
    """, unsafe_allow_html=True)

with col_mode2:
    st.markdown("""
    <div class="mode-card">
        <h3 style='text-align: center;'>💬</h3>
        <h4 style='text-align: center;'>Description</h4>
        <p style='text-align: center; font-size: 0.9em;'>Texte libre intelligent</p>
    </div>
    """, unsafe_allow_html=True)

with col_mode3:
    st.markdown("""
    <div class="mode-card">
        <h3 style='text-align: center;'>🤖</h3>
        <h4 style='text-align: center;'>Conversation</h4>
        <p style='text-align: center; font-size: 0.9em;'>Chat interactif guidé</p>
    </div>
    """, unsafe_allow_html=True)

# Radio buttons pour choisir le mode
mode = st.radio(
    "**Sélectionnez votre méthode préférée :**",
    ["🩺 Sélection de symptômes", "💬 Décrire mes symptômes", "🤖 Conversation interactive"],
    horizontal=True,
    label_visibility="visible"
)

# Si mode conversation, afficher l'interface spéciale
if mode == "🤖 Conversation interactive":
    from conversation_mode import show_conversation_mode
    show_conversation_mode()
    st.stop()  # Arrêter le reste du code

st.divider()

# Récupérer tous les symptômes
all_symptoms = chatbot.get_all_symptoms()

# ========================================
# MODE 1 : SÉLECTION DE SYMPTÔMES
# ========================================
if mode == "🩺 Sélection de symptômes":
    st.markdown("### 📋 Sélectionnez vos symptômes")
    
    # Recherche intelligente de symptômes
    search_term = st.text_input(
        "🔍 Rechercher un symptôme", 
        placeholder="Ex: fever, headache, pain...",
        help="Tapez pour filtrer la liste des symptômes"
    )
    
    if search_term:
        filtered_symptoms = [s for s in all_symptoms if search_term.lower() in s.lower()]
        st.info(f"🎯 {len(filtered_symptoms)} symptôme(s) trouvé(s)")
    else:
        filtered_symptoms = all_symptoms
    
    selected_symptoms = st.multiselect(
        "Symptômes disponibles",
        options=filtered_symptoms,
        help="Sélectionnez tous les symptômes que vous ressentez",
        placeholder="Cliquez pour voir la liste complète..."
    )
    
    if selected_symptoms:
        st.success(f"✅ {len(selected_symptoms)} symptôme(s) sélectionné(s)")
        
        # AMÉLIORATION #2 : Suggestions intelligentes
        st.markdown("### 💡 Symptômes souvent associés")
        suggestions = chatbot.suggest_related_symptoms(selected_symptoms)
        
        if suggestions:
            st.info("💭 D'après notre analyse, ces symptômes sont souvent associés. En avez-vous ?")
            
            # Afficher les suggestions en colonnes
            num_cols = min(len(suggestions), 3)
            cols = st.columns(num_cols)
            
            for i, symptom in enumerate(suggestions[:num_cols]):
                with cols[i]:
                    st.markdown(f"""
                    <div style='background: #e8f4f8; padding: 0.8rem; border-radius: 8px; text-align: center;'>
                        <strong>{symptom.replace('_', ' ').title()}</strong>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Autres suggestions
            if len(suggestions) > num_cols:
                with st.expander(f"➕ Voir {len(suggestions) - num_cols} autres suggestions"):
                    for symptom in suggestions[num_cols:]:
                        st.write(f"• {symptom.replace('_', ' ').title()}")
    
    st.divider()
    
    # Boutons d'action
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        predict_button = st.button("🔍 Analyser mes symptômes", type="primary", use_container_width=True)
    
    with col2:
        clear_button = st.button("🔄 Réinitialiser", use_container_width=True)
    
    with col3:
        help_button = st.button("❓ Aide", use_container_width=True)
    
    if help_button:
        st.info("💡 **Astuce** : Le mode 'Conversation interactive' peut vous aider à identifier vos symptômes plus facilement !")
    
    if clear_button:
        st.rerun()
    
    # LOGIQUE DE PRÉDICTION
    if predict_button:
        if not selected_symptoms:
            st.error("❌ Veuillez sélectionner au moins un symptôme")
        else:
            with st.spinner("🔍 Analyse en cours..."):
                result = chatbot.predict_disease(selected_symptoms)
            
            # AMÉLIORATION #3 : Vérifier le niveau d'urgence
            urgency = check_urgency_level(selected_symptoms)
            
            # Afficher l'alerte d'urgence si nécessaire
            if urgency == "critique":
                st.markdown("""
                <div class="urgence-critique">
                    🚨 URGENCE VITALE DÉTECTÉE 🚨
                </div>
                """, unsafe_allow_html=True)
                
                st.error("""
                ### ⚠️ ALERTE CRITIQUE - ACTION IMMÉDIATE REQUISE
                
                Vos symptômes peuvent indiquer une urgence médicale grave nécessitant une intervention immédiate.
                
                **APPELEZ IMMÉDIATEMENT :**
                - 🚑 **15** (SAMU - Urgences médicales)
                - 🚑 **112** (Numéro d'urgence européen)
                
                **NE PERDEZ PAS DE TEMPS** - Chaque minute compte !
                
                N'attendez PAS de rendez-vous, rendez-vous directement aux urgences ou appelez les secours.
                """)
                st.divider()
            
            elif urgency == "urgent":
                st.warning("""
                ### ⚠️ SITUATION URGENTE
                
                Vos symptômes suggèrent une situation qui nécessite une attention médicale rapide.
                
                **Recommandations :**
                - 📞 Contactez votre médecin **aujourd'hui** si possible
                - 🏥 Rendez-vous aux urgences si aggravation
                - ⏰ Ne pas attendre plusieurs jours
                - 📋 Notez l'évolution de vos symptômes
                """)
                st.divider()
            
            # Sauvegarder dans l'historique
            st.session_state.consultation_history.append({
                'disease': result['disease'],
                'specialist': result['specialist'],
                'confidence': result['confidence'],
                'symptoms_count': result['symptoms_count'],
                'timestamp': datetime.now().strftime('%d/%m/%Y %H:%M'),
                'urgency': urgency
            })
            
            # AFFICHAGE DES RÉSULTATS
            st.markdown("---")
            st.markdown("## 📊 Résultats de l'analyse médicale")
            
            # Métriques principales
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "🦠 Maladie détectée",
                    result["disease"],
                    help="Diagnostic le plus probable selon l'IA"
                )
            
            with col2:
                confidence_color = "🟢" if result['confidence'] >= 80 else "🟡" if result['confidence'] >= 60 else "🔴"
                st.metric(
                    "📈 Confiance",
                    f"{result['confidence']:.1f}%",
                    help="Niveau de certitude du diagnostic"
                )
                st.caption(f"{confidence_color} {'Très fiable' if result['confidence'] >= 80 else 'Fiable' if result['confidence'] >= 60 else 'Peu fiable'}")
            
            with col3:
                st.metric(
                    "📋 Symptômes",
                    result["symptoms_count"],
                    help="Nombre de symptômes analysés"
                )
            
            st.divider()
            
            # Spécialiste recommandé
            st.markdown("### 👨‍⚕️ Spécialiste recommandé")
            st.info(f"""
            **{result['specialist']}**
            
            💡 **Recommandation :** Prenez rendez-vous avec un(e) {result['specialist']} 
            pour obtenir un diagnostic médical précis et un traitement adapté à votre situation.
            """)
            
            # AMÉLIORATION #4 : Informations détaillées sur la maladie
            from disease_info import get_disease_info
            
            disease_info = get_disease_info(result['disease'])
            
            if disease_info:
                with st.expander("📚 En savoir plus sur cette maladie", expanded=False):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"**📌 Nom français :** {disease_info['nom_fr']}")
                        st.markdown(f"**⚠️ Gravité :** {disease_info['gravite']}")
                        st.markdown(f"**🦠 Contagiosité :** {disease_info['contagiosite']}")
                    
                    with col2:
                        st.markdown(f"**⏱️ Durée typique :** {disease_info['duree']}")
                    
                    st.divider()
                    
                    st.markdown(f"**📖 Description :**")
                    st.write(disease_info['description'])
                    
                    st.markdown("**💊 Conseils pratiques :**")
                    for conseil in disease_info['conseils']:
                        st.markdown(f"- {conseil}")
                    
                    st.divider()
                    
                    st.markdown("**🏥 Quand consulter en urgence :**")
                    for critere in disease_info['quand_consulter']:
                        st.markdown(f"- ⚠️ {critere}")
            
            st.divider()
            
            # AMÉLIORATION #1 : Export PDF
            from pdf_generator import generate_pdf_report
            
            col_pdf1, col_pdf2 = st.columns([1, 2])
            
            with col_pdf1:
                if st.button("📄 Générer rapport PDF", use_container_width=True, type="secondary"):
                    with st.spinner("📝 Génération du rapport PDF..."):
                        pdf_buffer = generate_pdf_report(
                            result=result,
                            symptoms_list=selected_symptoms
                        )
                    
                    st.download_button(
                        label="⬇️ Télécharger le PDF",
                        data=pdf_buffer,
                        file_name=f"rapport_medical_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                    st.success("✅ Rapport PDF généré ! Cliquez pour télécharger.")
            
            with col_pdf2:
                st.caption("💡 Le rapport PDF contient tous les détails de votre consultation et peut être partagé avec votre médecin.")
            
            # Avertissement final
            st.markdown("### ⚠️ Avertissement important")
            st.warning("""
            **Limitations de cette analyse :**
            
            - ✋ Cette analyse est **purement informative** et basée sur l'intelligence artificielle
            - 🚫 Elle **ne remplace en AUCUN CAS** une consultation médicale professionnelle
            - 👨‍⚕️ Seul un médecin qualifié peut établir un diagnostic définitif
            - 📞 Consultez rapidement un professionnel de santé si vos symptômes persistent ou s'aggravent
            - 🚨 **En cas d'urgence vitale : appelez le 15 (SAMU) ou le 112**
            
            **Ce rapport peut servir de support lors de votre consultation médicale.**
            """)

# ========================================
# MODE 2 : DESCRIPTION LIBRE
# ========================================
else:
    st.markdown("### ✍️ Décrivez vos symptômes librement")
    
    # Exemples pour aider l'utilisateur
    with st.expander("💡 Voir des exemples de descriptions"):
        st.markdown("""
        **Exemples de descriptions efficaces :**
        
        - "J'ai de la fièvre depuis 2 jours, mal à la tête et je tousse beaucoup"
        - "Mal au ventre avec nausées et diarrhée depuis hier soir"
        - "Je me sens très fatigué, j'ai des frissons et des douleurs musculaires"
        - "Difficultés à respirer, oppression dans la poitrine et toux sèche"
        
        **N'hésitez pas à :**
        - Mentionner la durée des symptômes
        - Décrire l'intensité (léger, modéré, intense)
        - Préciser si ça s'aggrave ou s'améliore
        """)
    
    user_text = st.text_area(
        "Votre description",
        placeholder="Exemple: Depuis hier, j'ai de la fièvre, des maux de tête intenses et une grande fatigue. Je tousse aussi un peu...",
        height=150,
        help="Écrivez naturellement en français. Les fautes d'orthographe sont tolérées !"
    )
    
    if user_text and len(user_text.strip()) > 10:
        st.success(f"✅ Texte saisi ({len(user_text)} caractères) - Prêt à analyser !")
    
    st.divider()
    
    # Boutons d'action
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        predict_button = st.button("🔍 Analyser mes symptômes", type="primary", use_container_width=True)
    
    with col2:
        clear_button = st.button("🔄 Réinitialiser", use_container_width=True)
    
    with col3:
        if st.button("💡 Astuce", use_container_width=True):
            st.info("Plus vous donnez de détails, plus l'analyse sera précise !")
    
    if clear_button:
        st.rerun()
    
    # LOGIQUE DE PRÉDICTION
    if predict_button:
        if not user_text or user_text.strip() == "":
            st.error("❌ Veuillez décrire vos symptômes dans la zone de texte")
        else:
            with st.spinner("🔍 Analyse de vos symptômes en cours..."):
                # Extraire les symptômes
                detected_symptoms = chatbot.extract_symptoms_from_text(user_text)
                
                if not detected_symptoms:
                    st.error("❌ Aucun symptôme médical reconnu dans votre texte")
                    st.info("""
                    **💡 Essayez de mentionner des symptômes comme :**
                    
                    - Fièvre, température, chaud
                    - Toux, mal de gorge
                    - Mal de tête, migraine
                    - Mal de ventre, nausées, vomissements
                    - Douleurs, fatigue, faiblesse
                    - Essoufflement, difficulté à respirer
                    
                    **Exemple :** "J'ai de la fièvre et mal à la tête depuis 2 jours"
                    """)
                else:
                    # Faire la prédiction
                    result = chatbot.predict_disease(detected_symptoms)
                    
                    # AMÉLIORATION #3 : Vérifier urgence
                    urgency = check_urgency_level(detected_symptoms)
                    
                    # Afficher alerte urgence
                    if urgency == "critique":
                        st.markdown("""
                        <div class="urgence-critique">
                            🚨 URGENCE VITALE DÉTECTÉE 🚨
                        </div>
                        """, unsafe_allow_html=True)
                        
                        st.error("""
                        ### ⚠️ ALERTE CRITIQUE - ACTION IMMÉDIATE REQUISE
                        
                        **APPELEZ IMMÉDIATEMENT :**
                        - 🚑 **15** (SAMU)
                        - 🚑 **112** (Urgence européenne)
                        
                        Ne perdez pas de temps avec cette analyse !
                        """)
                        st.divider()
                    
                    elif urgency == "urgent":
                        st.warning("""
                        ### ⚠️ SITUATION URGENTE
                        
                        Consultez un médecin **rapidement** (aujourd'hui si possible).
                        """)
                        st.divider()
                    
                    # Sauvegarder historique
                    st.session_state.consultation_history.append({
                        'disease': result['disease'],
                        'specialist': result['specialist'],
                        'confidence': result['confidence'],
                        'symptoms_count': result['symptoms_count'],
                        'timestamp': datetime.now().strftime('%d/%m/%Y %H:%M'),
                        'urgency': urgency
                    })
                    
                    # AFFICHAGE RÉSULTATS
                    st.markdown("---")
                    st.markdown("## 📊 Résultats de l'analyse médicale")
                    
                    # Afficher symptômes détectés
                    st.markdown("### 🔍 Symptômes détectés dans votre description")
                    
                    cols = st.columns(min(len(detected_symptoms), 4))
                    for i, symptom in enumerate(detected_symptoms):
                        with cols[i % 4]:
                            st.markdown(f"""
                            <div style='background: #e8f4f8; padding: 1rem; border-radius: 8px; text-align: center; margin: 0.3rem;'>
                                <strong>✓ {symptom.replace('_', ' ').title()}</strong>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    st.divider()
                    
                    # Métriques
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric(
                            "🦠 Maladie détectée",
                            result["disease"],
                            help="Diagnostic le plus probable"
                        )
                    
                    with col2:
                        confidence_color = "🟢" if result['confidence'] >= 80 else "🟡" if result['confidence'] >= 60 else "🔴"
                        st.metric(
                            "📈 Confiance",
                            f"{result['confidence']:.1f}%",
                            help="Fiabilité de la prédiction"
                        )
                        st.caption(f"{confidence_color} {'Très fiable' if result['confidence'] >= 80 else 'Fiable' if result['confidence'] >= 60 else 'Peu fiable'}")
                    
                    with col3:
                        st.metric(
                            "📋 Symptômes",
                            result["symptoms_count"],
                            help="Nombre de symptômes détectés"
                        )
                    
                    st.divider()
                    
                    # Spécialiste
                    st.markdown("### 👨‍⚕️ Spécialiste recommandé")
                    st.info(f"""
                    **{result['specialist']}**
                    
                    💡 Prenez rendez-vous avec un(e) {result['specialist']} pour un diagnostic précis.
                    """)
                    
                    # AMÉLIORATION #4 : Infos maladie
                    from disease_info import get_disease_info
                    
                    disease_info = get_disease_info(result['disease'])
                    
                    if disease_info:
                        with st.expander("📚 En savoir plus sur cette maladie"):
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                st.markdown(f"**📌 Nom français :** {disease_info['nom_fr']}")
                                st.markdown(f"**⚠️ Gravité :** {disease_info['gravite']}")
                                st.markdown(f"**🦠 Contagiosité :** {disease_info['contagiosite']}")
                            
                            with col2:
                                st.markdown(f"**⏱️ Durée :** {disease_info['duree']}")
                            
                            st.divider()
                            st.markdown(f"**Description :** {disease_info['description']}")
                            
                            st.markdown("**💊 Conseils :**")
                            for conseil in disease_info['conseils']:
                                st.markdown(f"- {conseil}")
                            
                            st.markdown("**🏥 Quand consulter :**")
                            for critere in disease_info['quand_consulter']:
                                st.markdown(f"- ⚠️ {critere}")
                    
                    st.divider()
                    
                    # AMÉLIORATION #1 : PDF
                    from pdf_generator import generate_pdf_report
                    
                    col1, col2 = st.columns([1, 2])
                    
                    with col1:
                        if st.button("📄 Générer PDF", use_container_width=True):
                            pdf_buffer = generate_pdf_report(result, detected_symptoms)
                            st.download_button(
                                "⬇️ Télécharger",
                                pdf_buffer,
                                f"rapport_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                                "application/pdf",
                                use_container_width=True
                            )
                            st.success("✅ PDF généré !")
                    
                    # Avertissement
                    st.markdown("### ⚠️ Avertissement")
                    st.warning("""
                    - Analyse **informative** uniquement
                    - **Ne remplace pas** une consultation médicale
                    - Consultez un médecin pour diagnostic définitif
                    - 🚨 **Urgence : 15 ou 112**
                    """)

# Footer
st.divider()
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 2rem;'>
        <p style='font-size: 1.1em;'>
            💡 <i>Assistant médical intelligent propulsé par l'IA</i>
        </p>
        <p style='font-size: 0.9em;'>
            🎓 Projet académique - Data Science 2025<br>
            Développé avec ❤️ par Fatima, Marieme et Mouhamadou
        </p>
    </div>
    """, 
    unsafe_allow_html=True
)