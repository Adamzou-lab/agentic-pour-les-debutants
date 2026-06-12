*Dernière mise à jour : 12/06/2026*

# 05. Les frameworks : LangChain et compagnie

Tu as codé la boucle à la main au chapitre 04. Tu as donc gagné le droit d'utiliser un framework qui la code pour toi.

## Le concept en une phrase

Un framework d'agents (LangChain, LlamaIndex, CrewAI...) est une bibliothèque qui fournit toutes les briques qu'on a codées à la main dans les chapitres précédents : la boucle, la gestion des outils, l'historique, le parsing des réponses.

## L'analogie

Au chapitre 04, tu as construit ta voiture pièce par pièce : moteur, transmission, freins. Un framework, c'est acheter un kit assemblé : tu tournes la clé et ça roule. C'est plus rapide, mais si tu n'as jamais vu un moteur de ta vie, le jour où le kit tombe en panne (et il tombera en panne), tu es démuni. C'est exactement pour ça que ce chapitre arrive APRÈS les chapitres 03 et 04, et pas avant.

## Les frameworks principaux

| Framework | Spécialité | En une phrase |
|-----------|------------|---------------|
| LangChain | Généraliste | Le plus connu, des briques pour tout assembler |
| LlamaIndex | Données | Spécialisé dans la connexion des LLM à TES documents |
| CrewAI | Multi-agent | Spécialisé dans les équipes d'agents qui collaborent |

On utilise LangChain ici parce que c'est le plus répandu : tu le recroiseras forcément.

## Pourquoi avoir appris à la main d'abord ?

Parce que tout ce que LangChain fait, tu l'as déjà écrit toi-même :

| Ce que tu as codé | L'équivalent LangChain |
|---|---|
| Le dictionnaire `OUTILS` et les schémas JSON (chap. 03) | Le décorateur `@tool` |
| La boucle `while` demande / exécution / résultat (chap. 03 et 04) | `AgentExecutor` |
| L'empilement des messages dans l'historique | Le `agent_scratchpad` |
| Le garde-fou `MAX_TOURS` (chap. 04) | Le paramètre `max_iterations` |

Quand LangChain affichera ses logs, tu reconnaîtras chaque étape. C'est ça, la différence entre utiliser un outil et le subir.

## Prérequis

- Avoir terminé les chapitres [03](../03_tool_use/) et [04](../04_boucle_react/)
- Installer les dépendances du chapitre :

```bash
pip install langchain langchain-anthropic
```

## Explication pas à pas

1. **`@tool`.** On décore nos fonctions Python (`get_meteo`, `calculer`) avec `@tool` : LangChain lit la signature et la docstring (le commentaire sous la définition de la fonction) et génère tout seul le schéma JSON qu'on écrivait à la main au chapitre 03.

2. **`ChatAnthropic`.** L'objet qui représente le modèle. C'est l'équivalent de notre `client.messages.create(...)`, emballé dans l'interface standard de LangChain (le même code marcherait avec un autre fournisseur de modèle).

3. **Le prompt.** Un template avec trois emplacements : les instructions système, la question de l'utilisateur, et `agent_scratchpad`, le "brouillon de l'agent" où LangChain insère automatiquement les appels d'outils précédents et leurs résultats. C'est notre liste `messages` du chapitre 03, gérée pour nous.

4. **`create_tool_calling_agent` + `AgentExecutor`.** L'agent assemble modèle + outils + prompt. L'executor fait tourner LA boucle : il appelle le modèle, détecte les demandes d'outils, exécute, renvoie les résultats, et recommence jusqu'à la réponse finale. C'est mot pour mot notre `while` du chapitre 03.

5. **`verbose=True`.** On active les logs pour VOIR la boucle tourner. Compare avec l'output du chapitre 03 : ce sont les mêmes étapes.

## Le code

Le script [`avec_langchain.py`](avec_langchain.py) réimplémente exactement l'agent du chapitre 03 (mêmes outils, mêmes questions). Chaque bloc est commenté avec la correspondance explicite vers ce qu'on avait codé à la main.

```bash
python avec_langchain.py
```

## Output attendu

Voir [`exemple_output.txt`](exemple_output.txt). Les lignes `Invoking: ...` des logs LangChain correspondent à nos lignes "L'agent demande l'outil..." du chapitre 03.

## Faut-il toujours utiliser un framework ?

Non. Pour un agent simple (quelques outils, une boucle), le SDK Anthropic direct (chapitres 03 et 04) est souvent plus court, plus lisible et plus facile à déboguer. Un framework devient rentable quand tu veux changer de fournisseur de modèle facilement, brancher des dizaines d'intégrations toutes faites, ou utiliser des fonctionnalités avancées déjà câblées. Règle simple : commence sans framework, adopte-en un quand tu sens la douleur qu'il résout.

## Pour aller plus loin

- Mets `verbose=False` : magie noire à nouveau. Tu comprends pourquoi on a fait les chapitres 03 et 04 d'abord.
- Ajoute un troisième outil avec `@tool` : mesure à quel point c'est plus rapide qu'au chapitre 03.
- Jette un œil à la doc de CrewAI pour voir à quoi ressemble un framework multi-agent.

## La suite

Dernier chapitre : le [projet final](../06_projet_final/), un assistant personnel complet qui assemble tout ce que tu as appris.
