*Dernière mise à jour : 12/06/2026*

# 03. Tool use : donner des outils à ton agent

C'est ici que le LLM devient vraiment un agent : on lui donne une calculatrice et un accès météo, et il décide TOUT SEUL quand s'en servir.

## Le concept en une phrase

Le tool use (aussi appelé function calling, "appel de fonction") permet au modèle de demander l'exécution d'une fonction de ton code, avec les bons paramètres, quand il juge en avoir besoin.

## L'analogie

Tu donnes une calculatrice au stagiaire. Mais souviens-toi du chapitre 00 : le stagiaire est dans une pièce fermée, il te parle à travers la porte. Il ne peut pas appuyer lui-même sur les touches. Ce qui se passe vraiment :

1. Tu lui dis : "voici les outils à ta disposition : une calculatrice et un service météo, demande et je les utiliserai pour toi".
2. Tu poses ta question : "combien font 847 fois 392 ?"
3. Le stagiaire répond : "utilise la calculatrice avec 847 * 392 s'il te plaît".
4. TOI, tu tapes le calcul et tu lui donnes le résultat : "332024".
5. Le stagiaire te donne alors sa réponse finale : "847 fois 392 font 332 024".

Retiens bien : le modèle DEMANDE, ton code EXÉCUTE. Le modèle ne touche jamais directement à rien. C'est à la fois la grande force (tu contrôles tout ce qui s'exécute) et la mécanique fondamentale de tous les agents.

## La différence avec le chapitre 02

Au chapitre 02, l'assistant raisonnait bien mais ne pouvait rien vérifier : si tu lui demandais 847 fois 392, il répondait de tête (et se trompait souvent). Maintenant il peut agir sur le monde extérieur via tes fonctions. Sur le schéma du chapitre 00, on vient d'ajouter les cases ACTION et OBSERVATION.

## Prérequis

- Avoir terminé les chapitres [01](../01_premier_appel_api/) et [02](../02_agent_prompting/)

## Le cycle du tool use, pas à pas

1. **Tu déclares les outils.** Pour chaque outil, tu fournis au modèle : un nom (`calculer`), une description ("évalue une expression mathématique") et la liste des paramètres attendus. Cette description est cruciale : c'est elle que le modèle lit pour décider quel outil utiliser.

2. **Le modèle décide.** Tu envoies la question avec la liste des outils. Si le modèle veut un outil, sa réponse contient un bloc spécial `tool_use` avec le nom de l'outil et les paramètres choisis. Le champ `stop_reason` de la réponse vaut alors `"tool_use"` : c'est le signal "j'attends que tu exécutes".

3. **Ton code exécute.** Tu lis le nom et les paramètres, tu appelles ta vraie fonction Python, tu récupères le résultat. C'est du Python ordinaire.

4. **Tu renvoies le résultat.** Tu rajoutes à la conversation un message contenant un bloc `tool_result` avec le résultat, et tu rappelles l'API. Le modèle lit le résultat et formule sa réponse finale (ou demande un autre outil, et on recommence).

Ce cycle demande / exécution / résultat est une boucle : notre script utilise un `while` qui tourne tant que le modèle demande des outils. C'est déjà une mini boucle agentique, qu'on disséquera au chapitre 04.

## Le code

Le script [`agent_avec_outils.py`](agent_avec_outils.py) donne deux outils à l'agent :

- `get_meteo(ville)` : retourne une météo fictive (pas besoin de vrai service météo pour apprendre, c'est le mécanisme qui compte)
- `calculer(expression)` : évalue une expression mathématique

Puis il pose deux questions : une qui nécessite la météo, une qui nécessite un calcul. L'agent choisit le bon outil tout seul, sans qu'on lui dise lequel.

```bash
python agent_avec_outils.py
```

## Output attendu

Voir [`exemple_output.txt`](exemple_output.txt). Tu y verras, pour chaque question, l'outil que le modèle a choisi, les paramètres qu'il a envoyés, et sa réponse finale.

## Pour aller plus loin

- Pose une question qui ne nécessite aucun outil ("dis bonjour") : le modèle répond directement, sans bloc `tool_use`.
- Pose une question qui nécessite les DEUX outils ("quelle est la météo à Toulouse, et combien font 21 * 2 ?").
- Ajoute un troisième outil `get_heure()` qui retourne l'heure actuelle (`datetime.now()`).

## La suite

Au [chapitre 04](../04_boucle_react/), on ouvre le capot : tu vas coder toi-même la boucle complète Réflexion / Action / Observation, pour comprendre ce que les frameworks feront ensuite à ta place.
