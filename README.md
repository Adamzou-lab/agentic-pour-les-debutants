![Dernière mise à jour](https://img.shields.io/badge/Derni%C3%A8re%20mise%20%C3%A0%20jour-12%2F06%2F2026-blue)

# Agentic pour les débutants

Tu sais écrire trois lignes de Python mais tu n'as jamais touché à l'IA ? Ce repo est fait pour toi. Pas de jargon, pas de maths, pas de prérequis cachés : on part de zéro et on construit un vrai agent IA, étape par étape.

## L'analogie du stagiaire

Imagine un stagiaire brillant, enfermé dans une pièce sans téléphone ni ordinateur. Il connaît énormément de choses, il raisonne bien, mais il ne peut rien faire d'autre que te répondre à travers la porte. Ça, c'est un LLM seul (un LLM, c'est un grand modèle de langage, le "cerveau" derrière ChatGPT ou Claude).

Maintenant, donne à ce même stagiaire un téléphone, un accès internet et une calculatrice. Il peut chercher des infos, vérifier ses calculs, agir sur le monde réel. Ça, c'est un agent.

Et si tu embauches toute une équipe de stagiaires avec un chef de projet qui distribue les tâches ? Ça, c'est un système multi-agent. Ce repo t'apprend à construire tout ça, dans l'ordre.

## Table des matières

| Chapitre | Sujet |
|----------|-------|
| [00. Kesako](00_kesako/) | C'est quoi un agent IA ? (zéro code) |
| [01. Premier appel API](01_premier_appel_api/) | Ton premier échange avec Claude en Python |
| [02. Agent prompting](02_agent_prompting/) | Transformer un LLM en agent avec un simple prompt |
| [03. Tool use](03_tool_use/) | Donner des outils à ton agent |
| [04. Boucle ReAct](04_boucle_react/) | Coder soi-même la boucle Réflexion / Action |
| [05. Frameworks](05_frameworks/) | Le même agent avec LangChain |
| [06. Projet final](06_projet_final/) | Un assistant personnel complet |

## Prérequis

Tu sais ce qu'est une variable Python ? Tu as déjà lancé un script avec `python mon_script.py` ? C'est suffisant. Tout le reste est expliqué au fur et à mesure.

Côté matériel : un ordinateur, Python 3.9 ou plus récent, et une connexion internet. Le chapitre 01 t'explique comment créer un compte API (les exemples coûtent quelques centimes au total, pas plus).

## Comment utiliser ce repo

1. Clone le repo : `git clone https://github.com/Adamzou-lab/agentic-pour-les-debutants.git`
2. Lis le chapitre [00_kesako](00_kesako/) : aucun code, juste les concepts.
3. Suis le chapitre [01_premier_appel_api](01_premier_appel_api/) de A à Z : il te guide pour créer ton compte, ta clé API et ton premier script.
4. Enchaîne les chapitres dans l'ordre : chacun s'appuie sur le précédent.
5. Lance chaque script toi-même et compare avec le fichier `exemple_output.txt` du chapitre.
6. Termine par le [projet final](06_projet_final/) qui assemble tout.

L'ordre compte vraiment : le chapitre 05 (frameworks) n'a de sens que si tu as compris les chapitres 03 et 04. Comprendre ce qui se passe sous le capot avant d'utiliser un kit tout fait, c'est toute la philosophie de ce repo.

## Roadmap

Disponible :

- [x] 00. C'est quoi un agent IA ?
- [x] 01. Premier appel API
- [x] 02. Agent prompting
- [x] 03. Tool use
- [x] 04. Boucle ReAct
- [x] 05. Frameworks (LangChain)
- [x] 06. Projet final

À venir :

- [ ] 07. La mémoire long terme (RAG expliqué simplement)
- [ ] 08. Les systèmes multi-agents
- [ ] 09. MCP, le protocole qui connecte les agents au monde
- [ ] 10. Déployer son agent sur un serveur

Une idée de chapitre ? Ouvre une issue avec le template "Nouveau chapitre".

## Contribuer

Les contributions sont les bienvenues : correction d'erreurs, nouveaux chapitres, améliorations des explications. Tout est expliqué dans [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Ce projet est sous licence MIT : tu peux l'utiliser, le copier, le modifier librement. Voir le fichier [LICENSE](LICENSE).
