import pandas as pd
import joblib
from pathlib import Path
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
from deep_translator import GoogleTranslator


# Dictionnaire de détection d'urgence
URGENCY_KEYWORDS = {
    "critique": [
        "chest_pain", "difficulty_breathing", "severe_bleeding", "unconsciousness",
        "continuous_pain", "loss_of_consciousness", "severe_vomiting"
    ],
    "urgent": [
        "high_fever", "severe_headache", "confusion", "weakness_of_one_body_side",
        "acute_liver_failure", "fluid_overload"
    ]
}

def check_urgency_level(symptoms):
    """
    Vérifie le niveau d'urgence des symptômes
    Returns: "critique", "urgent", ou "normal"
    """
    for symptom in symptoms:
        # Vérifier les urgences critiques
        if any(critical in symptom.lower() for critical in URGENCY_KEYWORDS["critique"]):
            return "critique"
        
        # Vérifier les urgences
        if any(urgent in symptom.lower() for urgent in URGENCY_KEYWORDS["urgent"]):
            return "urgent"
    
    return "normal"

# Dictionnaire de normalisation des symptômes (FR → clé médicale)
# Inclut les fautes d'orthographe courantes
SYMPTOM_NORMALIZATION = {
    # Fièvre
    "fièvre": "high_fever",
    "fievre": "high_fever",
    "fiévre": "high_fever",
    "grosse fièvre": "high_fever",
    "température": "high_fever",
    "temperature": "high_fever",
    "chaud": "high_fever",
    "chaleur": "high_fever",
    
    # Maux de tête
    "mal de tête": "headache",
    "mal de tete": "headache",
    "maux de tête": "headache",
    "maux de tete": "headache",
    "migraine": "headache",
    "mal au crane": "headache",
    "mal crane": "headache",
    "tête qui fait mal": "headache",
    "douleur tête": "headache",
    "douleur tete": "headache",
    
    # Fatigue
    "fatigue": "fatigue",
    "fatigué": "fatigue",
    "fatigue": "fatigue",
    "épuisement": "fatigue",
    "epuisement": "fatigue",
    "faiblesse": "fatigue",
    "faible": "fatigue",
    "sans force": "fatigue",
    "pas d'énergie": "fatigue",
    "pas d'energie": "fatigue",
    "crevé": "fatigue",
    "crevee": "fatigue",
    
    # Toux
    "toux": "cough",
    "tousse": "cough",
    "toux sèche": "cough",
    "toux seche": "cough",
    "toux grasse": "cough",
    "je tousse": "cough",
    
    # Nausée / Vomissement
    "nausée": "nausea",
    "nausee": "nausea",
    "nauséé": "nausea",
    "envie de vomir": "nausea",
    "mal au coeur": "nausea",
    "mal au cœur": "nausea",
    "vomissement": "vomiting",
    "vomissement": "vomiting",
    "vomir": "vomiting",
    "vomi": "vomiting",
    "j'ai vomi": "vomiting",
    
    # Douleurs abdominales
    "mal au ventre": "abdominal_pain",
    "mal de ventre": "abdominal_pain",
    "douleur au ventre": "abdominal_pain",
    "douleur abdominale": "abdominal_pain",
    "douleur estomac": "abdominal_pain",
    "mal à l'estomac": "abdominal_pain",
    "ventre qui fait mal": "abdominal_pain",
    
    # Diarrhée
    "diarrhée": "diarrhea",
    "diarrhee": "diarrhea",
    "diarrée": "diarrhea",
    "selles liquides": "diarrhea",
    "courante": "diarrhea",
    
    # Essoufflement
    "essoufflement": "breathlessness",
    "essouflment": "breathlessness",
    "difficulté à respirer": "breathlessness",
    "difficulte a respirer": "breathlessness",
    "difficile de respirer": "breathlessness",
    "manque d'air": "breathlessness",
    "pas d'air": "breathlessness",
    "souffle court": "breathlessness",
    
    # Douleurs musculaires
    "douleur musculaire": "muscle_pain",
    "douleurs musculaires": "muscle_pain",
    "courbatures": "muscle_pain",
    "courbature": "muscle_pain",
    "muscles qui font mal": "muscle_pain",
    "mal aux muscles": "muscle_pain",
    
    # Frissons
    "frissons": "chills",
    "frisson": "chills",
    "je frissonne": "chills",
    "tremblement": "chills",
    
    # Mal de gorge
    "mal de gorge": "throat_pain",
    "mal à la gorge": "throat_pain",
    "gorge qui fait mal": "throat_pain",
    "douleur gorge": "throat_pain",
    
    # Congestion
    "nez bouché": "nasal_congestion",
    "nez bouche": "nasal_congestion",
    "congestion": "nasal_congestion",
    "nez qui coule": "runny_nose",
    
    # Vertiges
    "vertige": "dizziness",
    "vertiges": "dizziness",
    "tête qui tourne": "dizziness",
    "tete qui tourne": "dizziness",
    "étourdissement": "dizziness",
    
    # Perte d'appétit
    "pas faim": "loss_of_appetite",
    "perte d'appétit": "loss_of_appetite",
    "perte d'appetit": "loss_of_appetite",
    "plus faim": "loss_of_appetite",
}



class MedicalChatBot:
    def __init__(self, data_dir="Data", artifacts_dir="artifacts"):
        self.data_dir = Path(data_dir)
        self.artifacts_dir = Path(artifacts_dir)
        self.model = None
        self.symptom_columns = None
        self.translator_fr_en = GoogleTranslator(source='fr', target='en')
        self.translator_en_fr = GoogleTranslator(source='en', target='fr')
       
        
    def train_model(self):
        """Entraîne le modèle sur les données"""
        print("🏥 Entraînement du modèle...")
        
        # Charger les données d'entraînement et de test
        train = pd.read_csv(self.data_dir / "Training.csv")
        test = pd.read_csv(self.data_dir / "Testing.csv")
        
        # Préparer les données
        X_train = train.drop(columns=["prognosis"])
        y_train = train["prognosis"]
        
        X_test = test.drop(columns=["prognosis"])
        y_test = test["prognosis"]
        
        # Entraîner le modèle
        self.model = DecisionTreeClassifier(random_state=42)
        self.model.fit(X_train, y_train)
        
        # Évaluation
        pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, pred)
        
        print(f"✓ Modèle entraîné avec une précision de {accuracy:.2%}")
        print("\nRapport de classification:")
        print(classification_report(y_test, pred))
        
        # Sauvegarder le modèle et les colonnes
        self.symptom_columns = list(X_train.columns)
        self.artifacts_dir.mkdir(exist_ok=True)
        joblib.dump(self.model, self.artifacts_dir / "disease_model.pkl")
        joblib.dump(self.symptom_columns, self.artifacts_dir / "symptom_columns.pkl")
        
        print(f"\n✓ Modèle sauvegardé: {self.artifacts_dir / 'disease_model.pkl'}")
        print(f"✓ Symptômes sauvegardés: {self.artifacts_dir / 'symptom_columns.pkl'}")
        
        return accuracy
    
    def load_model(self):
        """Charge le modèle sauvegardé"""
        try:
            self.model = joblib.load(self.artifacts_dir / "disease_model.pkl")
            self.symptom_columns = joblib.load(self.artifacts_dir / "symptom_columns.pkl")
            print("✓ Modèle chargé avec succès")
            return True
        except FileNotFoundError:
            print("⚠️ Modèle non trouvé. Veuillez d'abord entraîner le modèle.")
            return False
    
    def get_all_symptoms(self):
        """Retourne la liste de tous les symptômes"""
        if self.symptom_columns is None:
            self.load_model()
        return sorted(self.symptom_columns)
    
    def predict_disease(self, selected_symptoms):
        
        specialist_map = {
    # Maladies respiratoires
    "Flu": "Médecin généraliste",
    "Common Cold": "Médecin généraliste",
    "Pneumonia": "Pneumologue",
    "Bronchial Asthma": "Pneumologue",
    "GERD": "Gastro-entérologue",
    
    # Maladies infectieuses
    "Malaria": "Infectiologue",
    "Dengue": "Infectiologue",
    "Typhoid": "Infectiologue",
    "Tuberculosis": "Pneumologue / Infectiologue",
    "Hepatitis A": "Hépatologue",
    "Hepatitis B": "Hépatologue",
    "Hepatitis C": "Hépatologue",
    "Hepatitis D": "Hépatologue",
    "Hepatitis E": "Hépatologue",
    "AIDS": "Infectiologue",
    "Chickenpox": "Médecin généraliste / Dermatologue",
    
    # Maladies neurologiques
    "Migraine": "Neurologue",
    "Paralysis (brain hemorrhage)": "Neurologue (urgence)",
    "Cervical spondylosis": "Neurologue / Rhumatologue",
    
    # Maladies cardiovasculaires
    "Heart attack": "Cardiologue (urgence)",
    "Hypertension": "Cardiologue",
    
    # Maladies gastro-intestinales
    "Gastroenteritis": "Gastro-entérologue",
    "Peptic ulcer diseae": "Gastro-entérologue",
    "Chronic cholestasis": "Hépatologue",
    
    # Maladies dermatologiques
    "Fungal infection": "Dermatologue",
    "Acne": "Dermatologue",
    "Psoriasis": "Dermatologue",
    "Impetigo": "Dermatologue",
    
    # Maladies rhumatologiques
    "Arthritis": "Rhumatologue",
    "Osteoarthristis": "Rhumatologue",
    
    # Maladies endocriniennes
    "Diabetes": "Endocrinologue",
    "Hyperthyroidism": "Endocrinologue",
    "Hypothyroidism": "Endocrinologue",
    "Hypoglycemia": "Endocrinologue",
    
    # Maladies urologiques
    "Urinary tract infection": "Urologue",
    "Drug Reaction": "Médecin généraliste / Allergologue",
    
    # Autres
    "Jaundice": "Hépatologue",
    "Allergy": "Allergologue",
    "Varicose veins": "Chirurgien vasculaire",
    "(vertigo) Paroymsal  Positional Vertigo": "ORL / Neurologue",
}

        """
        Prédit la maladie à partir des symptômes sélectionnés
        
        Args:
            selected_symptoms (list): Liste des symptômes sélectionnés
        
        Returns:
            dict: {'disease': nom_maladie, 'confidence': confiance_en_%}
        """
        if self.model is None:
            self.load_model()
        
        # Créer le vecteur de symptômes
        symptom_vector = [1 if symptom in selected_symptoms else 0 
                         for symptom in self.symptom_columns]
        
        # Prédire
        prediction = self.model.predict([symptom_vector])[0]
        
        # Confiance
        probabilities = self.model.predict_proba([symptom_vector])[0]
        confidence = max(probabilities) * 100
        
        return {
            "disease": prediction,
            "confidence": confidence,
            "symptoms_count": len(selected_symptoms),
            "specialist": specialist_map.get(prediction, "Médecin généraliste")
        }
        
    
    def validate_symptom(self, symptom_input):
        """Valide et suggère les symptômes proches"""
        all_symptoms = self.get_all_symptoms()
        symptom_input = symptom_input.lower().replace(" ", "_")
        
        # Recherche exacte
        if symptom_input in all_symptoms:
            return True, [symptom_input]
        
        # Recherche partielle
        matches = [s for s in all_symptoms if symptom_input in s]
        
        if matches:
            return True, matches
        return False, []
    
    
    def suggest_related_symptoms(self, selected_symptoms):
       """
       Suggère des symptômes liés basés sur les symptômes déjà sélectionnés
       Utilise les données d'entraînement pour trouver les symptômes fréquemment associés
       """
       if not selected_symptoms or len(selected_symptoms) == 0:
           return []
    
       try:
           # Charger les données d'entraînement
           import pandas as pd
           train = pd.read_csv(self.data_dir / "Training.csv")
        
           # Filtrer les lignes qui ont au moins un symptôme sélectionné
           mask = train[selected_symptoms].sum(axis=1) > 0
           related_rows = train[mask]
        
           # Trouver les symptômes fréquemment associés
           suggestions = {}
           for symptom in self.symptom_columns:
               if symptom not in selected_symptoms:
                   # Compter combien de fois ce symptôme apparaît avec les symptômes sélectionnés
                   count = related_rows[symptom].sum()
                   if count > 0:
                       suggestions[symptom] = count
        
           # Retourner les 5 symptômes les plus fréquents
           sorted_suggestions = sorted(suggestions.items(), key=lambda x: x[1], reverse=True)[:5]
           return [s[0] for s in sorted_suggestions]
    
       except Exception as e:
           print(f"Erreur suggestions: {e}")
           return []


    def extract_symptoms_from_text(self, text):
        """
        Extrait les symptômes à partir d'un texte utilisateur (FR → EN)
        Tolère les fautes d'orthographe et les variations
        """
        text_lower = text.lower()
        all_symptoms = self.get_all_symptoms()
        found_symptoms = []
    
        # Méthode 1 : Recherche directe dans le dictionnaire
        for fr_symptom, normalized in SYMPTOM_NORMALIZATION.items():
           if fr_symptom in text_lower and normalized in all_symptoms:
               found_symptoms.append(normalized)
    
        # Méthode 2 : Recherche de mots-clés dans les symptômes anglais
        # Cela aide quand l'utilisateur écrit en anglais ou mélange les langues
        words = text_lower.split()
        for symptom in all_symptoms:
            symptom_words = symptom.lower().replace("_", " ").split()
            # Si au moins un mot du symptôme est dans le texte
            if any(word in words for word in symptom_words if len(word) > 3):
               found_symptoms.append(symptom)
    
        # Enlever les doublons
        return list(set(found_symptoms))





    def generate_response(self, user_input):
        """
        Génère une réponse basée sur le texte utilisateur
        """
        # Extraire les symptômes du texte
        symptoms = self.extract_symptoms_from_text(user_input)
    
        if not symptoms:
            return """

     ❌ **Aucun symptôme reconnu**
     je n'ai pas pu identifier vos symptômes dans votre message. 

     **Essayez de mentionner des symptômes comme:**
     - Fièvre, toux, mal de tête
     - Mal de ventre, nausées, vomissements
     - Douleur à la poitrine, essoufflement
     - Fatigue, frissons, courbatures

     **Exemples de phrases:**
     - "J'ai de la fièvre et mal à la tête"
     - "Je tousse et j'ai des frissons"
     - "Mal au ventre avec de la diarrhée"
            """
        # Faire la prédiction
        result = self.predict_disease(symptoms)
        disease = result["disease"]
        confidence = result['confidence']
        specialist = result['specialist']
    
        # Traduire les symptômes en français pour l'affichage
        symptoms_fr = []
        for symptom in symptoms:
            # Chercher la traduction française
            fr_name = None
            for fr, en in SYMPTOM_NORMALIZATION.items():
                if en == symptom:
                    fr_name = fr
                    break
            symptoms_fr.append(fr_name if fr_name else symptom.replace("_", " "))
    
        # Formater la réponse
        response = f"""
     ✅ **Analyse terminée**

     **📋 Symptômes détectés:** {len(symptoms)}
     {chr(10).join([f"  • {s}" for s in symptoms_fr])}

     ---

     **🔍 Diagnostic probable:** {disease}
     **📊 Niveau de confiance:** {confidence:.1f}%

     **👨‍⚕️ Spécialiste recommandé:** {specialist}

     ---

     ⚠️ **AVERTISSEMENT IMPORTANT:**
     - Cette analyse est **purement informative**
     - Elle ne remplace **jamais** une consultation médicale
     - Si vos symptômes persistent ou s'aggravent, consultez un médecin
     - **En cas d'urgence: appelez le 15 (SAMU) ou le 112**

     💡 **Prochaines étapes:**
     1. Prenez rendez-vous avec {specialist}
     2. Notez tous vos symptômes et leur durée
     3. Mentionnez vos antécédents médicaux
     4. Apportez vos résultats d'analyses si vous en avez
         """
    
        return response


