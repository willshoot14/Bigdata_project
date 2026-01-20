import streamlit as st
from chatbot import MedicalChatBot

def show_conversation_mode():
    """
    Mode conversation interactive avec l'assistant médical
    """
    st.markdown("### 💬 Conversation Interactive avec l'Assistant Médical")
    st.info("""
    🤖 **Mode conversation activé !** 
    
    Je vais vous poser des questions pour mieux comprendre vos symptômes et affiner le diagnostic.
    Répondez naturellement, comme si vous parliez à un médecin.
    """)
    
    # Initialiser l'historique de conversation
    if 'chat_messages' not in st.session_state:
        st.session_state.chat_messages = [
            {
                "role": "assistant", 
                "content": """👋 Bonjour ! Je suis votre assistant médical virtuel.

Pour vous aider au mieux, pouvez-vous me décrire vos symptômes ? 

Par exemple :
- "J'ai de la fièvre depuis 2 jours"
- "J'ai mal à la tête et des nausées"
- "Je tousse et j'ai du mal à respirer"

N'hésitez pas à être précis sur :
- Quand les symptômes ont commencé
- Leur intensité
- S'ils s'aggravent ou s'améliorent"""
            }
        ]
    
    if 'detected_symptoms' not in st.session_state:
        st.session_state.detected_symptoms = []
    
    if 'diagnostic_done' not in st.session_state:
        st.session_state.diagnostic_done = False
    
    # Charger le chatbot
    chatbot = MedicalChatBot(data_dir="Data")
    chatbot.load_model()
    
    # Conteneur pour les messages
    chat_container = st.container()
    
    with chat_container:
        # Afficher l'historique des messages
        for message in st.session_state.chat_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # Zone d'input en bas
    if prompt := st.chat_input("Décrivez vos symptômes ou répondez aux questions..."):
        # Ajouter le message utilisateur
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)
        
        # Extraire les symptômes du texte
        new_symptoms = chatbot.extract_symptoms_from_text(prompt)
        
        # Ajouter aux symptômes détectés
        if new_symptoms:
            for symptom in new_symptoms:
                if symptom not in st.session_state.detected_symptoms:
                    st.session_state.detected_symptoms.append(symptom)
        
        # Générer la réponse de l'assistant
        response = generate_assistant_response(
            chatbot, 
            prompt, 
            new_symptoms, 
            st.session_state.detected_symptoms
        )
        
        # Ajouter la réponse de l'assistant
        st.session_state.chat_messages.append({"role": "assistant", "content": response})
        
        with chat_container:
            with st.chat_message("assistant"):
                st.markdown(response)
    
    # Barre latérale avec résumé
    with st.sidebar:
        st.markdown("### 📋 Résumé de la consultation")
        
        if st.session_state.detected_symptoms:
            st.markdown(f"**Symptômes détectés ({len(st.session_state.detected_symptoms)}) :**")
            for symptom in st.session_state.detected_symptoms:
                st.markdown(f"- {symptom.replace('_', ' ')}")
        else:
            st.info("Aucun symptôme détecté pour le moment")
        
        st.divider()
        
        if st.button("🔄 Nouvelle consultation", use_container_width=True):
            st.session_state.chat_messages = [
                {
                    "role": "assistant", 
                    "content": "👋 Bonjour ! Je suis prêt pour une nouvelle consultation. Comment puis-je vous aider ?"
                }
            ]
            st.session_state.detected_symptoms = []
            st.session_state.diagnostic_done = False
            st.rerun()


def generate_assistant_response(chatbot, user_input, new_symptoms, all_symptoms):
    """
    Génère une réponse intelligente de l'assistant
    """
    # Si aucun symptôme détecté dans ce message
    if not new_symptoms and not all_symptoms:
        return """
Je n'ai pas réussi à identifier de symptômes spécifiques dans votre message. 

Pouvez-vous décrire vos symptômes de manière plus précise ? Par exemple :

- "J'ai de la fièvre et des frissons"
- "Je ressens des douleurs au ventre"
- "J'ai la tête qui tourne et des nausées"

Plus vous serez précis, mieux je pourrai vous aider !
        """
    
    # Si nouveaux symptômes détectés
    if new_symptoms:
        response = f"✅ J'ai bien noté : **{', '.join([s.replace('_', ' ') for s in new_symptoms])}**\n\n"
    else:
        response = "D'accord, je comprends.\n\n"
    
    # Si on a assez de symptômes pour un diagnostic (au moins 2)
    if len(all_symptoms) >= 2:
        result = chatbot.predict_disease(all_symptoms)
        
        response += f"""
📊 **Analyse diagnostique**

Basé sur vos symptômes ({len(all_symptoms)} détectés), voici mon analyse :

🔍 **Diagnostic probable :** {result['disease']}
📈 **Niveau de confiance :** {result['confidence']:.1f}%
👨‍⚕️ **Spécialiste recommandé :** {result['specialist']}

---

**Questions complémentaires pour affiner :**

1. Depuis combien de temps avez-vous ces symptômes ?
2. L'intensité est-elle constante ou variable ?
3. Avez-vous d'autres symptômes que vous n'avez pas encore mentionnés ?

⚠️ **Important :** Ce diagnostic est indicatif. Consultez un médecin pour un avis professionnel.
        """
        
        st.session_state.diagnostic_done = True
        
    else:
        # Poser des questions pour avoir plus d'informations
        response += f"""
Pour affiner mon analyse, j'ai besoin d'un peu plus d'informations.

**Avez-vous également :**

- De la fièvre ou des frissons ?
- Des douleurs (tête, ventre, muscles) ?
- Des troubles digestifs (nausées, vomissements, diarrhée) ?
- Des problèmes respiratoires (toux, essoufflement) ?
- De la fatigue inhabituelle ?

N'hésitez pas à décrire tout ce que vous ressentez !
        """
    
    return response