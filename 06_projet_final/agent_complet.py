# ============================================================
# Chapitre 06, projet final : un assistant personnel complet.
#
# Au menu, tout ce qu'on a appris :
#   - prompt système détaillé        (chapitre 02)
#   - outils : calculer, sauvegarder_note, lire_notes (chapitre 03)
#   - boucle agentique avec garde-fou (chapitre 04)
#   - mémoire conversationnelle      (l'historique des messages)
#
# Lancer avec : python agent_complet.py
# Tape "quitter" pour sortir.
# ============================================================

# os.path sert à construire le chemin du fichier de notes.
import os

# sys sert à détecter si le script est lancé dans un vrai terminal.
import sys

from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

# Le fichier de notes vit à côté du script, quel que soit
# le dossier depuis lequel on lance la commande.
FICHIER_NOTES = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "mes_notes.txt")


# ------------------------------------------------------------
# LES OUTILS (chapitre 03) : trois fonctions Python ordinaires.
# ------------------------------------------------------------

def calculer(expression):
    """Évalue une expression mathématique simple."""
    autorises = set("0123456789+-*/(). ")
    if not set(expression) <= autorises:
        return "Erreur : expression non autorisée"
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as erreur:
        return f"Erreur de calcul : {erreur}"


def sauvegarder_note(contenu):
    """Ajoute une note à la fin du fichier mes_notes.txt."""
    # Mode "a" comme append : on ajoute sans écraser l'existant.
    with open(FICHIER_NOTES, "a", encoding="utf-8") as fichier:
        fichier.write(f"- {contenu}\n")
    return f"Note sauvegardée : {contenu}"


def lire_notes():
    """Lit le contenu du fichier de notes."""
    # Si le fichier n'existe pas encore, on le dit simplement.
    if not os.path.exists(FICHIER_NOTES):
        return "Aucune note pour le moment."
    with open(FICHIER_NOTES, "r", encoding="utf-8") as fichier:
        contenu = fichier.read().strip()
    return contenu if contenu else "Aucune note pour le moment."


# ------------------------------------------------------------
# LES SCHÉMAS (chapitre 03) : on décrit les outils au modèle.
# ------------------------------------------------------------
OUTILS = [
    {
        "name": "calculer",
        "description": "Évalue une expression mathématique exacte. "
                       "À utiliser pour tout calcul : ne calcule jamais de tête.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "L'expression, par exemple '1847 * 23'",
                }
            },
            "required": ["expression"],
        },
    },
    {
        "name": "sauvegarder_note",
        "description": "Sauvegarde une note dans le fichier de notes de "
                       "l'utilisateur. À utiliser quand il demande de "
                       "retenir, noter ou mémoriser quelque chose.",
        "input_schema": {
            "type": "object",
            "properties": {
                "contenu": {
                    "type": "string",
                    "description": "Le texte de la note, court et clair",
                }
            },
            "required": ["contenu"],
        },
    },
    {
        "name": "lire_notes",
        "description": "Lit toutes les notes sauvegardées de l'utilisateur. "
                       "À utiliser quand il pose une question sur ses notes.",
        "input_schema": {
            "type": "object",
            "properties": {},
        },
    },
]

# L'annuaire nom -> vraie fonction, comme au chapitre 03.
FONCTIONS = {
    "calculer": calculer,
    "sauvegarder_note": sauvegarder_note,
    "lire_notes": lire_notes,
}

# ------------------------------------------------------------
# LE PROMPT SYSTÈME (chapitre 02) : rôle, objectif, contraintes.
# ------------------------------------------------------------
PROMPT_SYSTEME = """Tu es l'assistant personnel de l'utilisateur.

TON OBJECTIF : l'aider au quotidien en répondant à ses questions,
en faisant ses calculs et en gérant ses notes.

TES RÈGLES :
- Pour tout calcul, utilise TOUJOURS l'outil calculer, jamais de tête.
- Quand l'utilisateur demande de retenir ou noter quelque chose,
  utilise sauvegarder_note.
- Quand il pose une question sur ses notes, utilise d'abord lire_notes.
- Pour le reste, réponds directement, pas besoin d'outil.
- Réponds en français, en 1 à 3 phrases : tu es un assistant,
  pas un conférencier.
"""

# Garde-fou de la boucle agentique (chapitre 04).
MAX_TOURS_OUTILS = 5


# ------------------------------------------------------------
# LA BOUCLE AGENTIQUE (chapitres 03 et 04).
# Elle traite UN message utilisateur : elle laisse le modèle
# enchaîner les outils dont il a besoin, puis retourne sa
# réponse finale.
# ------------------------------------------------------------

def repondre(historique):
    """Fait tourner la boucle agentique sur l'historique courant.

    L'historique est modifié sur place : les demandes d'outils et
    leurs résultats y sont ajoutés, puis la réponse finale.
    Retourne le texte de la réponse finale.
    """
    for _ in range(MAX_TOURS_OUTILS):
        reponse = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=1000,
            system=PROMPT_SYSTEME,
            tools=OUTILS,
            # LA MÉMOIRE : on renvoie toute la conversation à chaque
            # appel. Le modèle relit tout, c'est ça, sa mémoire.
            messages=historique,
        )

        # On ajoute la réponse du modèle à l'historique, telle quelle
        # (elle peut contenir du texte ET des demandes d'outils).
        historique.append({"role": "assistant", "content": reponse.content})

        # Réponse finale ? On extrait le texte et on a terminé.
        if reponse.stop_reason != "tool_use":
            return "".join(bloc.text for bloc in reponse.content
                           if bloc.type == "text")

        # Sinon, le modèle demande des outils : on les exécute tous.
        resultats = []
        for bloc in reponse.content:
            if bloc.type == "tool_use":
                print(f"  [outil] {bloc.name}({bloc.input})")
                resultat = FONCTIONS[bloc.name](**bloc.input)
                resultats.append({
                    "type": "tool_result",
                    "tool_use_id": bloc.id,
                    "content": resultat,
                })

        # On renvoie les résultats, et la boucle repart.
        historique.append({"role": "user", "content": resultats})

    return "Désolé, je n'ai pas réussi à terminer (trop d'étapes)."


# ------------------------------------------------------------
# LA CONVERSATION : la boucle externe.
# Elle lit tes messages au clavier et entretient l'historique,
# c'est-à-dire la mémoire de l'assistant.
# ------------------------------------------------------------

def main():
    print("Assistant personnel. Tape 'quitter' pour sortir.")
    print("=" * 60)

    # LA liste qui sert de mémoire : elle survit d'un message
    # à l'autre, contrairement aux chapitres précédents.
    historique = []

    while True:
        # input() attend que tu tapes une ligne dans le terminal.
        try:
            message = input("Toi : ").strip()
        except EOFError:
            # Fin de l'entrée (utile quand on alimente le script
            # par un fichier) : on sort proprement.
            break

        # Si l'entrée vient d'un fichier et non du clavier, on affiche
        # le message pour que la transcription reste lisible.
        if not sys.stdin.isatty():
            print(message)

        # La porte de sortie.
        if message.lower() in ("quitter", "quit", "exit"):
            break
        if not message:
            continue

        # On ajoute ton message à la mémoire, puis on laisse
        # la boucle agentique faire son travail.
        historique.append({"role": "user", "content": message})
        texte = repondre(historique)
        print(f"Assistant : {texte}")
        print("-" * 60)

    print("À bientôt !")


# Ce garde classique signifie : ne lancer main() que si le fichier
# est exécuté directement (et pas importé depuis un autre script).
if __name__ == "__main__":
    main()
