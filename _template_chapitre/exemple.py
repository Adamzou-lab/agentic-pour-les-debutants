# ============================================================
# Template de script pour un nouveau chapitre.
# Règles :
#   - le script doit tourner tel quel avec : python exemple.py
#   - chaque ligne (ou bloc) est commentée en français
#   - la clé API est chargée depuis .env, jamais écrite en dur
# ============================================================

# On importe os pour lire les variables d'environnement.
import os

# dotenv lit le fichier .env et charge son contenu en mémoire.
from dotenv import load_dotenv

# Le SDK officiel d'Anthropic pour parler à Claude.
from anthropic import Anthropic

# On charge le fichier .env (qui contient ANTHROPIC_API_KEY=...).
load_dotenv()

# On crée le client : il lit automatiquement la clé chargée ci-dessus.
client = Anthropic()

# ----- Ton exemple commence ici -----

reponse = client.messages.create(
    model="claude-haiku-4-5",      # le modèle utilisé partout dans ce repo
    max_tokens=500,                # longueur maximale de la réponse
    messages=[
        {"role": "user", "content": "Remplace-moi par ton exemple."}
    ],
)

# On affiche le texte de la réponse.
print(reponse.content[0].text)
