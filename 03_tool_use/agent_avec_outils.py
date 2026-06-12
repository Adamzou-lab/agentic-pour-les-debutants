# ============================================================
# Chapitre 03 : un agent avec deux outils.
# Le modèle DEMANDE un outil, ton code l'EXÉCUTE.
# Lancer avec : python agent_avec_outils.py
# ============================================================

from dotenv import load_dotenv
from anthropic import Anthropic

# On charge la clé API et on crée le client, comme d'habitude.
load_dotenv()
client = Anthropic()

# ------------------------------------------------------------
# ÉTAPE 1 : nos vraies fonctions Python.
# Ce sont des fonctions tout à fait ordinaires.
# ------------------------------------------------------------

def get_meteo(ville):
    """Retourne une météo fictive pour une ville donnée."""
    # Une vraie appli appellerait un service météo ici.
    # Pour apprendre, des données inventées suffisent :
    # c'est le mécanisme qui compte, pas la donnée.
    meteo_fictive = {
        "toulouse": "21 degrés, grand soleil",
        "paris": "14 degrés, pluie fine",
        "marseille": "24 degrés, ciel dégagé, mistral léger",
    }
    # .lower() pour accepter "Toulouse" comme "toulouse".
    return meteo_fictive.get(ville.lower(), f"Pas de données pour {ville}")


def calculer(expression):
    """Évalue une expression mathématique simple, par exemple '847 * 392'."""
    # Sécurité : on n'accepte que chiffres, opérateurs et parenthèses.
    # Sans ce filtre, eval() exécuterait n'importe quel code Python :
    # ne JAMAIS passer du texte non vérifié à eval().
    autorises = set("0123456789+-*/(). ")
    if not set(expression) <= autorises:
        return "Erreur : expression non autorisée"
    try:
        # eval() calcule l'expression ; le dictionnaire vide interdit
        # l'accès aux fonctions Python intégrées.
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as erreur:
        return f"Erreur de calcul : {erreur}"


# ------------------------------------------------------------
# ÉTAPE 2 : on déclare les outils au modèle.
# C'est une simple description au format JSON Schema :
# le nom, à quoi sert l'outil, et quels paramètres il attend.
# Le modèle lit ces descriptions pour choisir le bon outil.
# ------------------------------------------------------------
OUTILS = [
    {
        "name": "get_meteo",
        "description": "Donne la météo actuelle d'une ville. "
                       "Utilise cet outil dès que la question porte sur la météo.",
        "input_schema": {
            "type": "object",
            "properties": {
                "ville": {
                    "type": "string",
                    "description": "Le nom de la ville, par exemple Toulouse",
                }
            },
            "required": ["ville"],
        },
    },
    {
        "name": "calculer",
        "description": "Évalue une expression mathématique exacte. "
                       "Utilise cet outil pour tout calcul, même simple : "
                       "ne calcule jamais de tête.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "L'expression à calculer, par exemple '847 * 392'",
                }
            },
            "required": ["expression"],
        },
    },
]

# Petit annuaire : le nom déclaré au modèle -> la vraie fonction Python.
FONCTIONS = {
    "get_meteo": get_meteo,
    "calculer": calculer,
}


# ------------------------------------------------------------
# ÉTAPE 3 : la boucle demande / exécution / résultat.
# ------------------------------------------------------------

def poser_question(question):
    """Envoie une question à l'agent et gère ses demandes d'outils."""
    print(f"Question : {question}")

    # L'historique de la conversation, qu'on va enrichir au fil des échanges.
    messages = [{"role": "user", "content": question}]

    # On boucle tant que le modèle demande des outils.
    while True:
        # L'appel API : la nouveauté est le paramètre tools.
        reponse = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=1000,
            tools=OUTILS,
            messages=messages,
        )

        # stop_reason indique pourquoi le modèle s'est arrêté :
        # "tool_use" = il attend qu'on exécute un outil
        # "end_turn" = il a fini, c'est sa réponse finale
        if reponse.stop_reason != "tool_use":
            # Réponse finale : on l'affiche et on sort de la boucle.
            for bloc in reponse.content:
                if bloc.type == "text":
                    print(f"Réponse finale : {bloc.text}")
            print("-" * 60)
            return

        # Le modèle demande un (ou plusieurs) outil(s).
        # On ajoute d'abord sa demande à l'historique, telle quelle.
        messages.append({"role": "assistant", "content": reponse.content})

        # Puis on exécute chaque outil demandé.
        resultats = []
        for bloc in reponse.content:
            if bloc.type == "tool_use":
                print(f"  -> L'agent demande l'outil {bloc.name} "
                      f"avec les paramètres {bloc.input}")

                # On retrouve la vraie fonction et on l'exécute
                # avec les paramètres choisis par le modèle.
                fonction = FONCTIONS[bloc.name]
                resultat = fonction(**bloc.input)
                print(f"  <- Résultat : {resultat}")

                # On prépare le bloc tool_result : il doit porter
                # l'identifiant de la demande (tool_use_id) pour que
                # le modèle sache à quelle demande il correspond.
                resultats.append({
                    "type": "tool_result",
                    "tool_use_id": bloc.id,
                    "content": resultat,
                })

        # On renvoie les résultats au modèle (rôle user, blocs tool_result),
        # et la boucle repart : il va lire les résultats et conclure.
        messages.append({"role": "user", "content": resultats})


# ------------------------------------------------------------
# ÉTAPE 4 : on teste. L'agent choisit le bon outil tout seul.
# ------------------------------------------------------------
poser_question("Quel temps fait-il à Toulouse ?")
poser_question("Combien font 847 * 392 ?")
