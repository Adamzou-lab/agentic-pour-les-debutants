# ============================================================
# Chapitre 01 : ton premier appel à l'API Claude.
# Lancer avec : python premier_appel.py
# Prérequis : un fichier .env contenant ANTHROPIC_API_KEY=ta_clé
# ============================================================

# load_dotenv sait lire un fichier .env et charger son contenu
# dans les variables d'environnement du programme.
from dotenv import load_dotenv

# Anthropic est le client officiel : il s'occupe de toute la
# communication réseau avec les serveurs d'Anthropic.
from anthropic import Anthropic

# On lit le fichier .env : après cette ligne, la variable
# ANTHROPIC_API_KEY existe dans l'environnement du programme.
load_dotenv()

# On crée le client. Pas besoin de lui passer la clé :
# il la cherche tout seul dans l'environnement.
client = Anthropic()

# C'est ICI que ton script contacte les serveurs d'Anthropic.
reponse = client.messages.create(
    # Le modèle interrogé : Haiku est le plus rapide et le moins cher.
    model="claude-haiku-4-5",
    # Longueur maximale de la réponse, en tokens (morceaux de mots).
    # C'est un plafond de sécurité, pas une cible.
    max_tokens=300,
    # La conversation : une liste de messages. role="user" = toi.
    messages=[
        {
            "role": "user",
            "content": "Explique-moi en 3 phrases ce qu'est un agent IA, "
                       "comme si j'avais 10 ans. Réponds en texte brut, "
                       "sans mise en forme.",
        }
    ],
)

# La réponse arrive sous forme de liste de blocs de contenu.
# Pour un échange simple, le premier bloc contient le texte.
print("Réponse de Claude :")
print()
print(reponse.content[0].text)

# Bonus : combien ça a coûté ? L'objet usage compte les tokens.
print()
print(f"Tokens utilisés : {reponse.usage.input_tokens} en entrée, "
      f"{reponse.usage.output_tokens} en sortie.")
