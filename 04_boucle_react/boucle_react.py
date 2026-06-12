# ============================================================
# Chapitre 04 : la boucle ReAct codée à la main.
# Pensée -> Action -> Observation -> Pensée -> ... -> Réponse finale
# Lancer avec : python boucle_react.py
# ============================================================

# re sert à chercher un motif dans du texte (expression régulière) :
# on s'en servira pour extraire "Action : outil[paramètre]".
import re

from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

# ------------------------------------------------------------
# Nos outils : les mêmes idées qu'au chapitre 03.
# ------------------------------------------------------------

def get_meteo(ville):
    """Météo fictive d'une ville."""
    meteo_fictive = {
        "toulouse": "21 degrés, grand soleil",
        "paris": "14 degrés, pluie fine",
        "marseille": "24 degrés, ciel dégagé",
    }
    return meteo_fictive.get(ville.lower(), f"Pas de données pour {ville}")


def calculer(expression):
    """Évalue une expression mathématique simple."""
    autorises = set("0123456789+-*/(). ")
    if not set(expression) <= autorises:
        return "Erreur : expression non autorisée"
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as erreur:
        return f"Erreur de calcul : {erreur}"


OUTILS = {"get_meteo": get_meteo, "calculer": calculer}

# ------------------------------------------------------------
# Le prompt système : on explique le protocole ReAct au modèle.
# Tout est là : le format Pensée / Action, et l'interdiction
# d'inventer l'Observation (c'est nous qui la fournissons).
# ------------------------------------------------------------
PROMPT_SYSTEME = """Tu es un agent qui résout des problèmes en raisonnant
étape par étape, avec des outils.

OUTILS DISPONIBLES :
- get_meteo[ville] : donne la météo actuelle d'une ville
- calculer[expression] : évalue une expression mathématique, ex : calculer[21 * 2]

PROTOCOLE STRICT, à suivre à la lettre :
1. Écris "Pensée :" suivi de ton raisonnement sur la prochaine étape.
2. Puis écris "Action :" suivi de l'outil au format nom_outil[paramètre].
3. ARRÊTE-TOI là. N'écris JAMAIS l'Observation toi-même :
   elle te sera fournie.
4. Quand tu as assez d'informations pour répondre, écris
   "Réponse finale :" suivi de ta réponse, au lieu d'une Action.

Une seule Action par tour. Réponds en français."""

# Le séquence d'arrêt : dès que le modèle s'apprête à écrire
# "Observation :", l'API coupe la génération. C'est notre garantie
# qu'il ne peut pas inventer le résultat de l'outil.
SEQUENCE_ARRET = "Observation :"

# Garde-fou : nombre maximal de tours de boucle.
# Sans lui, un agent perdu peut boucler (et facturer) à l'infini.
MAX_TOURS = 5


def extraire_action(texte):
    """Cherche 'Action : outil[paramètre]' dans le texte du modèle.

    Retourne (nom_outil, parametre), ou (None, None) si pas d'action.
    """
    # Le motif : "Action", deux-points, un nom, des crochets autour
    # du paramètre. \s* tolère les espaces, (\w+) capture le nom,
    # (.*?) capture le paramètre.
    correspondance = re.search(r"Action\s*:\s*(\w+)\[(.*?)\]", texte)
    if correspondance:
        return correspondance.group(1), correspondance.group(2)
    return None, None


def lancer_agent(question):
    """Fait tourner la boucle ReAct complète sur une question."""
    print(f"Question : {question}")
    print("=" * 60)

    # L'historique de la conversation. On y empilera les réponses
    # du modèle et nos observations, tour après tour.
    messages = [{"role": "user", "content": question}]

    for tour in range(1, MAX_TOURS + 1):
        print(f"--- Tour {tour} ---")

        # L'appel API. stop_sequences coupe la génération
        # juste avant que le modèle n'écrive "Observation :".
        reponse = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=500,
            system=PROMPT_SYSTEME,
            stop_sequences=[SEQUENCE_ARRET],
            messages=messages,
        )

        # Le texte généré pendant ce tour (Pensée + Action,
        # ou Pensée + Réponse finale).
        texte = reponse.content[0].text.strip()
        print(texte)

        # Cas 1 : le modèle a donné sa réponse finale. Terminé.
        if "Réponse finale" in texte:
            print("=" * 60)
            return

        # Cas 2 : le modèle demande une action. On l'extrait.
        nom_outil, parametre = extraire_action(texte)

        if nom_outil is None or nom_outil not in OUTILS:
            # Le modèle n'a pas respecté le protocole : on le lui dit
            # via l'observation, et la boucle lui redonne la main.
            observation = ("Erreur : aucune action valide trouvée. "
                           "Respecte le format Action : outil[paramètre]")
        else:
            # On exécute la vraie fonction Python.
            observation = OUTILS[nom_outil](parametre)

        print(f"Observation : {observation}")

        # On empile dans l'historique :
        # 1. ce que le modèle a écrit (rôle assistant),
        # 2. notre observation (rôle user).
        # Au prochain tour, il relira tout ça et continuera.
        messages.append({"role": "assistant", "content": texte})
        messages.append({"role": "user",
                         "content": f"Observation : {observation}"})

    # Si on sort de la boucle par épuisement des tours :
    print(f"Arrêt : limite de {MAX_TOURS} tours atteinte.")
    print("=" * 60)


# Une question qui force l'agent à enchaîner DEUX actions :
# d'abord la météo (pour obtenir 21 degrés), puis un calcul.
lancer_agent("Quelle est la température à Toulouse, et combien cela "
             "fait-il en Fahrenheit ? (formule : F = C * 9/5 + 32)")
