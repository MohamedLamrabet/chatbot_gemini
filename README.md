# Chatbot Gemini

Une petite application web Flask qui utilise l'API Gemini.

## Prérequis

- Python 3.10 ou version ultérieure
- Une clé API Gemini
- Un terminal : Terminal sous Ubuntu, ou PowerShell / Invite de commandes sous Windows 11

## 1. Ouvrir le projet

Clonez le dépôt, ou téléchargez-le et ouvrez un terminal dans son dossier.

### Ubuntu

```bash
cd chemin/vers/chatbot_gemini
```

### Windows 11 (PowerShell)

```powershell
cd C:\chemin\vers\chatbot_gemini
```

## 2. Créer et activer un environnement virtuel

L'environnement virtuel est recommandé afin d'isoler les bibliothèques du projet.

### Ubuntu

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Si la commande `venv` n'est pas disponible :

```bash
sudo apt install python3-venv
```

### Windows 11 (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si PowerShell refuse l'exécution du script d'activation, exécutez ceci une seule fois pour votre compte, puis rouvrez PowerShell :

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Avec l'Invite de commandes (`cmd.exe`), utilisez plutôt :

```bat
.venv\Scripts\activate.bat
```

## 3. Installer les bibliothèques nécessaires

### Ubuntu

```bash
python3 -m pip install flask google-genai python-dotenv
```

### Windows 11

```powershell
py -m pip install flask google-genai python-dotenv
```

## 4. Configurer la clé API Gemini

Créez un fichier nommé `.env` à la racine du projet, à côté de `app.py`, contenant :

```dotenv
GEMINI_API_KEY=VOTRE_CLE_API_ICI
```

Gardez ce fichier privé : ne le publiez jamais dans Git.

## 5. Lancer le chatbot

### Ubuntu

```bash
python3 app.py
```

### Windows 11

```powershell
py app.py
```

Ouvrez ensuite l'adresse indiquée dans le terminal — normalement [http://127.0.0.1:5000](http://127.0.0.1:5000) — dans votre navigateur.

## Arrêter l'application

Dans le terminal qui exécute Flask, appuyez sur `Ctrl+C`.

Pour quitter l'environnement virtuel, utilisez :

```bash
deactivate
```
