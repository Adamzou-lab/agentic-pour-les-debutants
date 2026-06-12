# ============================================================
# Chapitre 05 : le même agent qu'au chapitre 03,
# mais avec LangChain. Compare bloc par bloc !
# Lancer avec : python avec_langchain.py
# Prérequis : pip install langchain langchain-anthropic
# ============================================================

from dotenv import load_dotenv

# ChatAnthropic : le modèle Claude emballé dans l'interface LangChain.
from langchain_anthropic import ChatAnthropic

# @tool transforme une fonction Python en outil pour l'agent.
from langchain_core.tools import tool

# Le template de prompt et l'emplacement réservé au "brouillon" de l'agent.
from langchain_core.prompts import ChatPromptTemplate

# create_tool_calling_agent assemble l'agent,
# AgentExecutor fait tourner la boucle à notre place.
from langchain.agents import create_tool_calling_agent, AgentExecutor

# On charge la clé API depuis .env, comme dans tous les chapitres.
load_dotenv()

# ------------------------------------------------------------
# LES OUTILS.
# Au chapitre 03, on écrivait à la main un schéma JSON de 15 lignes
# par outil. Ici, le décorateur @tool lit la signature de la fonction
# et sa docstring, et génère ce schéma tout seul.
# ------------------------------------------------------------

@tool
def get_meteo(ville: str) -> str:
    """Donne la météo actuelle d'une ville. À utiliser dès que la
    question porte sur la météo."""
    meteo_fictive = {
        "toulouse": "21 degrés, grand soleil",
        "paris": "14 degrés, pluie fine",
        "marseille": "24 degrés, ciel dégagé, mistral léger",
    }
    return meteo_fictive.get(ville.lower(), f"Pas de données pour {ville}")


@tool
def calculer(expression: str) -> str:
    """Évalue une expression mathématique exacte, par exemple '847 * 392'.
    À utiliser pour tout calcul, même simple."""
    autorises = set("0123456789+-*/(). ")
    if not set(expression) <= autorises:
        return "Erreur : expression non autorisée"
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as erreur:
        return f"Erreur de calcul : {erreur}"


# La liste des outils : remplace notre dictionnaire FONCTIONS
# et notre liste de schémas OUTILS du chapitre 03, d'un coup.
outils = [get_meteo, calculer]

# ------------------------------------------------------------
# LE MODÈLE.
# Équivalent de notre client.messages.create(...) du chapitre 03,
# emballé dans l'interface standard de LangChain.
# ------------------------------------------------------------
modele = ChatAnthropic(
    model="claude-haiku-4-5",
    max_tokens=1000,
)

# ------------------------------------------------------------
# LE PROMPT.
# Trois emplacements :
# - system : les instructions (notre prompt système du chapitre 02)
# - input : la question de l'utilisateur
# - agent_scratchpad : le "brouillon" où LangChain insère tout seul
#   les appels d'outils passés et leurs résultats. C'est notre liste
#   messages du chapitre 03, gérée automatiquement.
# ------------------------------------------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", "Tu es un assistant utile. Utilise les outils à ta "
               "disposition quand c'est pertinent. Réponds en français."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# ------------------------------------------------------------
# L'AGENT ET SA BOUCLE.
# create_tool_calling_agent assemble modèle + outils + prompt.
# AgentExecutor, c'est NOTRE boucle while du chapitre 03 :
# appeler le modèle, détecter les demandes d'outils, exécuter,
# renvoyer les résultats, recommencer jusqu'à la réponse finale.
# ------------------------------------------------------------
agent = create_tool_calling_agent(modele, outils, prompt)

executor = AgentExecutor(
    agent=agent,
    tools=outils,
    # verbose=True affiche la boucle en direct : indispensable
    # pour reconnaître ce qu'on a codé à la main aux chapitres 03 et 04.
    verbose=True,
    # Le garde-fou : notre MAX_TOURS du chapitre 04.
    max_iterations=5,
)

# ------------------------------------------------------------
# ON TESTE : les deux mêmes questions qu'au chapitre 03.
# ------------------------------------------------------------
for question in ["Quel temps fait-il à Toulouse ?",
                 "Combien font 847 * 392 ?"]:
    print(f"\nQuestion : {question}")
    resultat = executor.invoke({"input": question})

    # Avec Claude, la sortie peut être une liste de blocs de contenu
    # (comme reponse.content au chapitre 03) : on en extrait le texte.
    sortie = resultat["output"]
    if isinstance(sortie, list):
        sortie = "".join(bloc["text"] for bloc in sortie
                         if bloc.get("type") == "text")
    print(f"Réponse finale : {sortie}")
