# ============================================================
# Chapitre 02 : un "agent" créé uniquement avec un prompt système.
# Lancer avec : python agent_prompt.py
# ============================================================

# Mêmes imports qu'au chapitre 01.
from dotenv import load_dotenv
from anthropic import Anthropic

# On charge la clé API depuis le fichier .env.
load_dotenv()

# On crée le client.
client = Anthropic()

# ------------------------------------------------------------
# LE PROMPT SYSTÈME : la fiche de poste de notre assistant.
# C'est un simple texte, mais il contient les 3 ingrédients
# d'un agent : un RÔLE, un OBJECTIF, des CONTRAINTES.
# ------------------------------------------------------------
PROMPT_SYSTEME = """Tu es un assistant de recherche rigoureux et pédagogue.

TON OBJECTIF : aider l'utilisateur à comprendre un sujet en donnant
une réponse fiable, structurée et honnête sur ses limites.

TA MÉTHODE (à suivre pour CHAQUE question) :
1. Réfléchis étape par étape AVANT de répondre.
2. Décompose la question : que demande-t-on exactement ?
3. Liste ce que tu sais de fiable sur le sujet.
4. Identifie ce dont tu n'es pas sûr, et dis-le franchement.
5. Construis ta réponse à partir de ce raisonnement.

FORMAT DE RÉPONSE OBLIGATOIRE :
RAISONNEMENT :
(ton raisonnement étape par étape, numéroté)

RÉPONSE :
(ta réponse finale, claire et structurée, 5 phrases maximum)

CONTRAINTES :
- Réponds toujours en français.
- Si tu n'es pas certain d'une information, écris "incertain :" devant.
- N'invente jamais de chiffre précis si tu ne le connais pas."""

# La question posée par l'utilisateur (toi).
QUESTION = "Pourquoi le ciel est-il bleu mais le coucher de soleil orange ?"

# L'appel API : la nouveauté par rapport au chapitre 01,
# c'est le paramètre system qui porte notre fiche de poste.
reponse = client.messages.create(
    model="claude-haiku-4-5",
    # On augmente max_tokens : le raisonnement prend de la place.
    max_tokens=1000,
    # Le prompt système : lu par le modèle AVANT la conversation.
    system=PROMPT_SYSTEME,
    # Le message utilisateur, comme au chapitre 01.
    messages=[
        {"role": "user", "content": QUESTION}
    ],
)

# On affiche la question puis la réponse structurée.
print(f"Question : {QUESTION}")
print()
print(reponse.content[0].text)
