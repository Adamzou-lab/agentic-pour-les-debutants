*Dernière mise à jour : 12/06/2026*

# 04. La boucle ReAct : coder un agent à la main

Le chapitre le plus important du repo. On code la boucle agentique nous-mêmes, sans aucune aide, pour comprendre ce que les frameworks font en cachette.

## Le concept en une phrase

ReAct (contraction de Reasoning + Acting, "raisonner + agir") est un pattern où le modèle écrit explicitement sa pensée (Thought), choisit une action (Action), reçoit le résultat (Observation), et recommence jusqu'à pouvoir donner sa réponse finale.

## L'analogie

Le stagiaire tient un carnet et s'impose une discipline stricte. Pour chaque mission, il écrit dans son carnet :

```
Pensée : il me faut la météo de Toulouse, j'ai un service météo.
Action : demander la météo de Toulouse.
Observation : 21 degrés, grand soleil.
Pensée : j'ai tout ce qu'il me faut, je peux répondre.
Réponse finale : il fait 21 degrés et grand soleil à Toulouse.
```

Écrire ses pensées avant d'agir, c'est ce qui empêche le stagiaire de foncer tête baissée. Et pour nous qui lisons le carnet par-dessus son épaule, c'est ce qui rend l'agent transparent : on voit exactement pourquoi il fait chaque action.

## La différence avec le chapitre 03

Au chapitre 03, le mécanisme de choix d'outil était intégré à l'API (les blocs `tool_use`). Pratique, mais magique : on ne voit pas le raisonnement. Ici on fait tout à la main, en texte brut :

- On explique le protocole au modèle dans le prompt système ("écris Pensée:, puis Action:, et attends").
- On lit sa réponse texte et on en extrait l'action demandée nous-mêmes.
- On exécute, on renvoie l'observation, et on reboucle.

Aucune fonctionnalité spéciale de l'API : juste du texte et une boucle `while`. Si tu comprends ce chapitre, tu comprends TOUS les agents, quel que soit le framework.

## Prérequis

- Avoir terminé le [chapitre 03](../03_tool_use/)

## La boucle, pas à pas

1. **Le protocole.** Le prompt système impose un format strict : le modèle doit écrire `Pensée :` (son raisonnement), puis `Action : nom_outil[paramètre]`, puis S'ARRÊTER. Il n'a pas le droit d'inventer l'observation : c'est nous qui la fournirons.

2. **L'arrêt forcé.** Comment empêcher le modèle de continuer à écrire et d'halluciner l'observation ? Avec le paramètre `stop_sequences` de l'API : on lui dit de couper la génération dès que le texte `Observation :` apparaît. Le modèle s'arrête net, la main repasse à notre code.

3. **L'extraction de l'action.** Notre code lit le texte généré et en extrait, avec une expression régulière (une recherche de motif dans du texte), le nom de l'outil et son paramètre. Par exemple `Action : get_meteo[Toulouse]` devient `outil="get_meteo"` et `parametre="Toulouse"`.

4. **L'exécution et l'observation.** On appelle la vraie fonction Python, et on renvoie le résultat au modèle sous la forme `Observation : 21 degrés, grand soleil`, en l'ajoutant à la conversation.

5. **On reboucle.** Le modèle lit l'observation, écrit une nouvelle pensée, et soit demande une autre action, soit écrit `Réponse finale :`. Quand notre code détecte `Réponse finale :`, la boucle s'arrête.

6. **Le garde-fou.** Un agent peut boucler à l'infini (mauvaise pensée, mauvaise action, mauvaise observation, et rebelote). On limite donc le nombre de tours (`MAX_TOURS = 5`). Tous les frameworks sérieux ont ce garde-fou.

## Le code

Le script complet est dans [`boucle_react.py`](boucle_react.py), commenté ligne par ligne. Il pose une question qui oblige l'agent à enchaîner DEUX actions : récupérer une température, puis faire un calcul avec.

```bash
python boucle_react.py
```

## Output attendu

Voir [`exemple_output.txt`](exemple_output.txt) : tu y verras chaque Pensée, chaque Action et chaque Observation, exactement comme dans le carnet du stagiaire.

## Pour aller plus loin

- Mets `MAX_TOURS = 1` et observe l'agent se faire couper en plein travail.
- Ajoute un outil `longueur[mot]` qui retourne le nombre de lettres d'un mot, et pose une question qui l'utilise.
- Compare avec le chapitre 03 : quels sont les avantages de chaque approche ? (Indice : le tool use natif est plus fiable pour extraire les paramètres ; ReAct en texte brut marche avec n'importe quel modèle et montre le raisonnement.)

## La suite

Maintenant que tu as construit la boucle à la main, tu as le droit d'utiliser un framework qui la construit pour toi : direction le [chapitre 05](../05_frameworks/).
