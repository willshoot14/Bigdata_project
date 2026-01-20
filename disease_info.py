# Base de connaissances sur les maladies

DISEASE_INFO = {
    "Flu": {
        "nom_fr": "Grippe",
        "description": "La grippe est une infection virale contagieuse des voies respiratoires causée par les virus influenza.",
        "duree": "7-10 jours",
        "gravite": "Modérée",
        "contagiosite": "Très contagieuse",
        "conseils": [
            "Restez bien hydraté (eau, tisanes, bouillons)",
            "Repos complet au lit recommandé",
            "Paracétamol pour réduire la fièvre",
            "Évitez les contacts pour ne pas contaminer",
            "Aérez régulièrement votre chambre"
        ],
        "quand_consulter": [
            "Fièvre persistante > 3 jours",
            "Difficultés respiratoires",
            "Douleur thoracique",
            "Confusion ou somnolence inhabituelle"
        ]
    },
    
    "Common Cold": {
        "nom_fr": "Rhume",
        "description": "Le rhume est une infection virale légère des voies respiratoires supérieures, très fréquente.",
        "duree": "7-14 jours",
        "gravite": "Légère",
        "contagiosite": "Modérément contagieuse",
        "conseils": [
            "Buvez beaucoup de liquides chauds",
            "Utilisez des mouchoirs jetables",
            "Lavez-vous les mains fréquemment",
            "Reposez-vous suffisamment",
            "Humidifiez l'air ambiant"
        ],
        "quand_consulter": [
            "Symptômes durant plus de 10 jours",
            "Fièvre élevée",
            "Douleur intense à l'oreille ou sinusale",
            "Difficultés respiratoires"
        ]
    },
    
    "Migraine": {
        "nom_fr": "Migraine",
        "description": "La migraine est un trouble neurologique caractérisé par des maux de tête intenses et récurrents.",
        "duree": "4 heures à 3 jours",
        "gravite": "Modérée à sévère",
        "contagiosite": "Non contagieuse",
        "conseils": [
            "Reposez-vous dans une pièce sombre et calme",
            "Appliquez une compresse froide sur le front",
            "Prenez vos médicaments anti-migraineux rapidement",
            "Évitez les écrans et la lumière vive",
            "Identifiez et évitez vos déclencheurs"
        ],
        "quand_consulter": [
            "Première migraine sévère",
            "Changement dans le pattern habituel",
            "Migraine accompagnée de troubles visuels nouveaux",
            "Douleur soudaine et intense (céphalée en coup de tonnerre)"
        ]
    },
    
    "Malaria": {
        "nom_fr": "Paludisme",
        "description": "Le paludisme est une maladie grave causée par des parasites transmis par les piqûres de moustiques.",
        "duree": "Variable, nécessite traitement",
        "gravite": "Sévère - peut être mortel",
        "contagiosite": "Non contagieuse entre humains",
        "conseils": [
            "⚠️ CONSULTATION URGENTE REQUISE",
            "Prenez les antipaludéens prescrits",
            "Restez bien hydraté",
            "Surveillez votre température",
            "Protection contre les moustiques"
        ],
        "quand_consulter": [
            "IMMÉDIATEMENT si suspicion de paludisme",
            "Retour de zone endémique avec fièvre",
            "Symptômes malgré prophylaxie",
            "Aggravation rapide des symptômes"
        ]
    },
    
    "Diabetes": {
        "nom_fr": "Diabète",
        "description": "Le diabète est une maladie chronique caractérisée par un excès de sucre dans le sang.",
        "duree": "Maladie chronique à vie",
        "gravite": "Sévère si non traité",
        "contagiosite": "Non contagieuse",
        "conseils": [
            "Suivez rigoureusement votre traitement",
            "Surveillez régulièrement votre glycémie",
            "Adoptez une alimentation équilibrée",
            "Pratiquez une activité physique régulière",
            "Consultez régulièrement votre endocrinologue"
        ],
        "quand_consulter": [
            "Glycémie très élevée ou très basse",
            "Symptômes de déshydratation sévère",
            "Plaies qui ne guérissent pas",
            "Troubles de la vision"
        ]
    },
    
    "Hypertension": {
        "nom_fr": "Hypertension artérielle",
        "description": "L'hypertension est une pression artérielle anormalement élevée de façon chronique.",
        "duree": "Maladie chronique",
        "gravite": "Sévère si non contrôlée",
        "contagiosite": "Non contagieuse",
        "conseils": [
            "Prenez votre traitement quotidiennement",
            "Réduisez votre consommation de sel",
            "Maintenez un poids santé",
            "Faites de l'exercice régulièrement",
            "Limitez l'alcool et évitez le tabac"
        ],
        "quand_consulter": [
            "Tension > 180/120",
            "Maux de tête sévères",
            "Douleur thoracique",
            "Troubles visuels"
        ]
    },
    
    "Pneumonia": {
        "nom_fr": "Pneumonie",
        "description": "La pneumonie est une infection des poumons qui enflamme les alvéoles pulmonaires.",
        "duree": "2-3 semaines avec traitement",
        "gravite": "Modérée à sévère",
        "contagiosite": "Peut être contagieuse",
        "conseils": [
            "⚠️ Traitement antibiotique souvent nécessaire",
            "Repos complet indispensable",
            "Hydratation abondante",
            "Ne pas arrêter les antibiotiques prématurément",
            "Surveiller la respiration"
        ],
        "quand_consulter": [
            "URGENCE si difficultés respiratoires sévères",
            "Fièvre élevée persistante",
            "Douleur thoracique",
            "Coloration bleutée des lèvres"
        ]
    },
    
    "Gastroenteritis": {
        "nom_fr": "Gastro-entérite",
        "description": "La gastro-entérite est une inflammation de l'estomac et des intestins, souvent d'origine virale.",
        "duree": "3-7 jours",
        "gravite": "Légère à modérée",
        "contagiosite": "Très contagieuse",
        "conseils": [
            "Réhydratation orale fréquente (SRO)",
            "Alimentation légère (riz, banane, pomme)",
            "Hygiène des mains rigoureuse",
            "Évitez les produits laitiers temporairement",
            "Repos digestif au début"
        ],
        "quand_consulter": [
            "Déshydratation sévère",
            "Sang dans les selles",
            "Fièvre élevée > 39°C",
            "Douleur abdominale intense",
            "Symptômes > 3 jours"
        ]
    }
}

def get_disease_info(disease_name):
    """
    Retourne les informations sur une maladie
    """
    return DISEASE_INFO.get(disease_name, None)