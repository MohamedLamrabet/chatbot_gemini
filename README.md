## Installer les bibliothèques nécessaires
python -m pip install flask google-genai python-dotenv

## Configurer la clé API Gemini
Créez un fichier `.env` à côté de `app.py` contenant :

```dotenv
GEMINI_API_KEY=VOTRE_CLE_API_ICI
```

Gardez ce fichier privé et ne le publiez pas dans Git.

## Lancer le chatbot
python app.py
