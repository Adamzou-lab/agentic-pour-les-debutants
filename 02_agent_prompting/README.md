*Dernière mise à jour : 12/06/2026*

# 02. L'agent prompting : un agent sans infrastructure

Avant de donner des outils à ton stagiaire, apprends à lui donner des consignes. Un prompt bien construit suffit déjà à faire se comporter un LLM comme un agent.

## Le concept en une phrase

L'agent prompting consiste à donner au modèle un rôle, un objectif et des contraintes dans le prompt système (le message d'instructions invisible pour l'utilisateur, que le modèle lit avant la conversation), pour structurer son comportement sans écrire une seule ligne de logique en plus.

## L'analogie

Premier jour de stage. Version 1 : tu dis au stagiaire "réponds aux questions des clients". Résultat imprévisible. Version 2 : tu lui donnes une fiche de poste : "Tu es assistant de recherche. Pour chaque question : commence par lister ce que tu sais, vérifie chaque point, puis rédige une réponse en trois parties. Si tu n'es pas sûr, dis-le." Même stagiaire, même cerveau, mais le travail devient structuré et fiable. Le prompt système, c'est cette fiche de poste.

## Prérequis

- Avoir terminé le [chapitre 01](../01_premier_appel_api/) (clé API dans `.env`, dépendances installées)

## Ce que tu vas apprendre

- Ce qu'est un prompt système et en quoi il diffère du message utilisateur
- Les trois ingrédients d'un prompt d'agent : rôle, objectif, contraintes
- Le chain-of-thought : demander au modèle de réfléchir étape par étape avant de répondre

## Explication pas à pas

1. **Le prompt système.** Dans l'appel API, le paramètre `system` est un message à part : l'utilisateur ne le voit pas, mais le modèle le lit en premier et s'y conforme. C'est là qu'on installe la fiche de poste.

2. **Le rôle.** "Tu es un assistant de recherche rigoureux." Donner un rôle au modèle oriente tout son comportement : vocabulaire, ton, niveau de détail. C'est la phrase la plus rentable de tout le prompt.

3. **L'objectif.** On dit explicitement ce que le modèle doit produire : "aider l'utilisateur à comprendre un sujet en donnant une réponse structurée et sourcée par ton raisonnement".

4. **Les contraintes.** Tout ce que le modèle doit faire ou éviter : répondre en français, suivre un format précis, admettre quand il ne sait pas. Un LLM suit remarquablement bien des contraintes écrites noir sur blanc.

5. **Le chain-of-thought.** Littéralement "chaîne de pensée" : on demande au modèle d'écrire son raisonnement étape par étape AVANT de donner sa conclusion. Comme le stagiaire qui pose son brouillon avant de rédiger, le modèle qui raisonne par écrit fait moins d'erreurs. Dans notre prompt, c'est la section RAISONNEMENT imposée avant la section REPONSE.

6. **Pourquoi c'est "presque" un agent.** Regarde le schéma du chapitre 00 : il y a déjà l'objectif et la réflexion. Mais il manque l'action et l'observation : notre assistant ne peut toujours rien vérifier dans le monde réel. C'est exactement ce qu'on ajoute au chapitre 03.

## Le code

Le script complet est dans [`agent_prompt.py`](agent_prompt.py), commenté ligne par ligne.

```bash
python agent_prompt.py
```

## Output attendu

Voir [`exemple_output.txt`](exemple_output.txt). Observe bien la structure imposée par le prompt : le modèle raisonne d'abord, répond ensuite. Le contenu exact varie d'un appel à l'autre, la structure non.

## Pour aller plus loin

- Supprime la section RAISONNEMENT du prompt système et compare la qualité des réponses.
- Change le rôle ("Tu es un poète", "Tu es un avocat") sans toucher au reste : observe à quel point tout change.
- Ajoute une contrainte absurde ("termine chaque réponse par une question") pour vérifier à quel point le modèle obéit au prompt système.

## La suite

Au [chapitre 03](../03_tool_use/), on donne enfin de vrais outils au stagiaire : une calculatrice et un accès météo.
