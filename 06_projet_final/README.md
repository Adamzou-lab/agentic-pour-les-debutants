*Dernière mise à jour : 12/06/2026*

# 06. Projet final : ton assistant personnel

Le grand assemblage. Un assistant qui discute avec toi, fait des calculs exacts, sauvegarde tes notes dans un fichier, et se souvient de toute la conversation. Tout ce que tu as appris, dans un seul script.

## Ce que fait l'assistant

- **Répondre à tes questions**, directement, comme n'importe quel chatbot.
- **Faire des calculs** exacts grâce à un outil calculatrice (plus jamais de calcul de tête approximatif).
- **Sauvegarder des notes** dans un fichier texte (`mes_notes.txt`) quand tu lui demandes de retenir quelque chose.
- **Relire tes notes** quand tu lui poses une question dessus.
- **Se souvenir de la conversation** en cours : tu peux dire "et multiplie ça par deux" et il sait de quoi tu parles.

## Tout ce que tu as appris, au même endroit

| Brique du projet | Appris au chapitre |
|---|---|
| L'appel API et la clé dans `.env` | [01](../01_premier_appel_api/) |
| Le prompt système détaillé (rôle, objectif, contraintes) | [02](../02_agent_prompting/) |
| Les 3 outils déclarés au modèle, exécutés par notre code | [03](../03_tool_use/) |
| La boucle agentique avec garde-fou | [04](../04_boucle_react/) |
| La mémoire conversationnelle (l'historique des messages) | concept du [00](../00_kesako/), enfin implémenté |

L'analogie finale : le stagiaire a maintenant sa fiche de poste (prompt système), sa calculatrice et son carnet de notes (outils), sa discipline de travail (boucle), et il ne perd plus le fil de la conversation (mémoire). C'est un vrai assistant.

## La mémoire conversationnelle, enfin

Depuis le chapitre 01, chaque script repartait de zéro à chaque question. La solution est simple : une liste `historique` qui vit en dehors de la boucle de conversation. À chaque tour, on y ajoute ton message et la réponse complète de l'assistant, et on renvoie TOUTE la liste à l'API. Le modèle relit toute la conversation à chaque appel : voilà sa "mémoire". (C'est aussi pour ça que les très longues conversations coûtent plus cher : le modèle relit tout, à chaque fois.)

À ne pas confondre avec le fichier `mes_notes.txt` : l'historique est la mémoire courte (perdue quand tu fermes le script), le fichier est la mémoire longue (toujours là demain).

## Prérequis

- Avoir terminé les chapitres 01 à 04 (le 05 n'est pas nécessaire : on n'utilise pas de framework ici, juste le SDK Anthropic)
- Ta clé API dans `.env`, et les dépendances : `pip install anthropic python-dotenv`

## Faire tourner le projet

```bash
python agent_complet.py
```

Le script lance une conversation interactive dans le terminal :

- Tape ta question et appuie sur Entrée.
- Tape `quitter` pour sortir.
- Les notes sont sauvegardées dans `mes_notes.txt`, dans le dossier du script.

Exemples de choses à essayer :

```
Combien font 1847 * 23 ?
Note que je dois réviser le chapitre 4 demain.
Qu'est-ce qu'il y a dans mes notes ?
Et multiplie le résultat de tout à l'heure par 2.
```

## Comment c'est construit

1. **Le prompt système** définit le rôle (assistant personnel), les règles d'usage de chaque outil, et le ton.
2. **Trois outils** : `calculer(expression)`, `sauvegarder_note(contenu)` et `lire_notes()`. Les deux derniers écrivent et lisent un simple fichier texte : la mémoire longue de l'assistant.
3. **La boucle interne** (celle du chapitre 03) gère les demandes d'outils du modèle pour CHAQUE message, avec un garde-fou de 5 tours.
4. **La boucle externe** est la conversation : elle lit ta question au clavier, lance la boucle interne, affiche la réponse, et recommence. L'historique complet est conservé entre les tours.

Deux boucles imbriquées, donc : la conversation (toi et l'assistant), et à l'intérieur, la boucle agentique (l'assistant et ses outils). Prends une minute pour bien visualiser ça : c'est l'architecture de tous les assistants IA que tu utilises.

## Output attendu

Le fichier [`exemple_output.txt`](exemple_output.txt) montre une session complète avec plusieurs échanges : calcul, prise de note, relecture de note, et usage de la mémoire conversationnelle.

## Pour aller plus loin

Ce projet est une base. Quelques idées pour le faire grandir :

- Ajoute un outil `supprimer_notes()` (attention : demande confirmation dans le prompt système).
- Ajoute une vraie météo avec le module `requests` et une API météo gratuite.
- Sauvegarde aussi l'historique de conversation dans un fichier pour reprendre la discussion au prochain lancement.
- Reviens à la roadmap du [README principal](../README.md) pour la suite du parcours.

Félicitations : tu sais construire un agent IA. Pas l'utiliser, le CONSTRUIRE. C'est une compétence rare, et tu viens de l'acquérir en six chapitres.
