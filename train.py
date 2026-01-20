#!/usr/bin/env python
"""Script d'entraînement du modèle médical"""

from chatbot import MedicalChatBot

if __name__ == "__main__":
    print("=" * 70)
    print("🏥 ENTRAÎNEMENT DU MODÈLE DE CHATBOT MÉDICAL")
    print("=" * 70)
    
    # Créer une instance et entraîner
    chatbot = MedicalChatBot(data_dir="Data", artifacts_dir="artifacts")
    accuracy = chatbot.train_model()
    
    print("\n" + "=" * 70)
    print("✅ ENTRAÎNEMENT RÉUSSI !")
    print("=" * 70)
    print(f"\n📊 Précision du modèle: {accuracy:.2%}")
    print("\n🚀 Prochaines étapes:")
    print("   1. Vérifier les métriques ci-dessus")
    print("   2. Lancer Streamlit: streamlit run app.py")
    print("=" * 70)
