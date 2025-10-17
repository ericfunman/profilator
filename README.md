# Profilator - Extracteur de Commentaires YouTube

Une application web Python pour extraire les commentaires YouTube et les sauvegarder dans un fichier texte.

## Fonctionnalités
- Recherche de vidéos YouTube pertinentes
- Extraction des commentaires des 20 premières vidéos
- **Filtrage automatique** : suppression des commentaires trop courts (<10 caractères) et des spams (liens, "subscribe", etc.)
- Sauvegarde des commentaires dans un fichier texte avec timestamp
- Interface web simple avec Streamlit

## Configuration
1. **Clé API YouTube Data v3 (gratuite)** :
   - Allez sur https://console.developers.google.com/
   - Créez un projet ou sélectionnez-en un existant
   - Activez "YouTube Data API v3"
   - Créez des credentials (API Key)
   - **Quota gratuit** : 10 000 unités par jour (suffisant pour ~100 recherches)

2. **Configurez la clé dans `.env`** :
   ```
   YOUTUBE_API_KEY=votre_clé_youtube
   ```

## Installation
```bash
pip install -r requirements.txt
```

**Note** : Si vous rencontrez des erreurs SSL lors de l'installation de `google-api-python-client`, installez-le manuellement :
```bash
pip install google-api-python-client --trusted-host pypi.org --trusted-host files.pythonhosted.org
```

## Utilisation
```bash
streamlit run profilator/main.py
```

Entrez un terme de recherche (ex: "robot tondeuse") et cliquez sur "Extraire les commentaires". Les commentaires seront automatiquement filtrés et sauvegardés dans un fichier texte avec un timestamp.

## Structure du Projet
- `profilator/` - Code principal
- `profilator/main.py` - Application Streamlit d'extraction des commentaires
- `requirements.txt` - Dépendances (streamlit, google-api-python-client)
- `.env` - Clé API YouTube (à créer)
- `.gitignore` - Ignore les fichiers sensibles et générés
- `tests/` - Tests unitaires