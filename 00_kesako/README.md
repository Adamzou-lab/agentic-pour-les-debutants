*Dernière mise à jour : 12/06/2026*

# 00. C'est quoi un agent IA ?

Avant d'écrire la moindre ligne de code, mettons-nous d'accord sur les mots. Ce chapitre se lit en dix minutes, sans ordinateur, et tout le reste du repo s'appuie dessus.

## Le concept en une phrase

Un agent IA, c'est un modèle de langage à qui on a donné des outils et le droit de s'en servir en boucle jusqu'à atteindre un objectif.

## LLM contre agent : l'analogie du stagiaire

Un LLM (Large Language Model, un grand modèle de langage : le programme qui prédit du texte, comme Claude ou GPT) seul, c'est un stagiaire ultra-brillant enfermé dans une pièce sans téléphone ni ordinateur. Pose-lui une question à travers la porte, il te répond avec tout ce qu'il sait. Mais il ne peut RIEN faire d'autre :

- Il ne connaît pas la météo d'aujourd'hui (il n'a pas de fenêtre).
- Il ne peut pas envoyer d'email (il n'a pas de téléphone).
- Il ne peut pas vérifier un calcul compliqué (il n'a pas de calculatrice).
- Il oublie tout dès que tu fermes la porte (il n'a pas de carnet).

Un agent, c'est ce même stagiaire à qui tu donnes un téléphone, un accès internet et une calculatrice. Soudain il peut chercher, vérifier, agir. Même cerveau, capacités complètement différentes.

## C'est quoi un "outil" pour un agent ?

Un outil (tool en anglais), c'est une fonction que ton code met à disposition du modèle : chercher la météo, faire un calcul, lire un fichier, envoyer un message.

Analogie : tu donnes un téléphone au stagiaire. Attention au détail important : le stagiaire ne compose pas le numéro lui-même. Il te dit "appelle ce numéro et dis-moi ce qu'on te répond", et c'est TOI qui passes l'appel. Avec un agent c'est pareil : le modèle demande "exécute la fonction meteo avec le paramètre Toulouse", ton code Python l'exécute, et tu lui renvoies le résultat. Le modèle décide, ton code agit. Tu verras ça en pratique au chapitre 03.

## C'est quoi la mémoire d'un agent ?

Un LLM n'a aucune mémoire entre deux appels : chaque question repart de zéro.

Analogie : le stagiaire a une excellente mémoire pendant la conversation, mais dès que tu quittes la pièce, il oublie tout. La solution ? Lui donner un carnet de notes. Avant chaque nouvelle question, il relit son carnet ; après chaque réponse, il y note l'essentiel. En pratique, la "mémoire" d'un agent, c'est ton code qui renvoie l'historique des messages précédents à chaque appel (tu verras ça au chapitre 06), ou qui sauvegarde des infos dans un fichier.

## C'est quoi une boucle agentique ?

C'est le cœur du sujet. Un agent ne répond pas d'un coup : il réfléchit, agit, observe le résultat, et recommence jusqu'à ce que l'objectif soit atteint.

Analogie : le bon stagiaire ne rend pas son rapport directement. Il rédige un brouillon, le relit, repère une erreur, vérifie un chiffre sur internet, corrige, relit encore, et seulement ensuite il te le rend. Cette boucle "je réfléchis, j'agis, je regarde le résultat, je recommence", c'est la boucle agentique :

```
                +------------------+
                |     OBJECTIF     |
                | "Quel temps à    |
                |  Toulouse ?"     |
                +--------+---------+
                         |
                         v
                +------------------+
        +------>|    REFLEXION     |
        |       | "Il me faut la   |
        |       |  météo, j'ai un  |
        |       |  outil pour ça"  |
        |       +--------+---------+
        |                |
        |                v
        |       +------------------+
        |       |      ACTION      |
        |       | appeler l'outil  |
        |       | meteo("Toulouse")|
        |       +--------+---------+
        |                |
        |                v
        |       +------------------+
        |       |   OBSERVATION    |
        |       | "21 degrés,      |
        |       |  ensoleillé"     |
        |       +--------+---------+
        |                |
        +----------------+
         on reboucle tant que
         l'objectif n'est pas atteint,
         puis l'agent donne sa
         REPONSE FINALE
```

Tu coderas cette boucle toi-même, à la main, au chapitre 04. C'est le moment où tout devient clair.

## C'est quoi un système multi-agent ?

Parfois une tâche est trop grosse pour un seul agent. On en fait alors travailler plusieurs ensemble, chacun avec sa spécialité.

Analogie : au lieu d'un stagiaire, tu embauches une équipe : un stagiaire qui fait les recherches, un qui rédige, un qui relit, et un chef de projet qui distribue les tâches et assemble le résultat final. Le chef de projet est lui-même un agent : son outil à lui, c'est les autres agents.

C'est un sujet avancé qu'on ne couvre pas encore dans ce repo (voir la roadmap), mais maintenant tu sais ce que le mot veut dire.

## Récapitulatif

| Terme | Analogie | Définition |
|-------|----------|------------|
| LLM | Stagiaire enfermé sans téléphone | Modèle qui génère du texte, sans accès au monde |
| Outil | Le téléphone qu'on lui donne | Fonction que ton code exécute à la demande du modèle |
| Mémoire | Son carnet de notes | Historique ou fichier que ton code lui redonne |
| Boucle agentique | Il vérifie son travail avant de rendre | Réflexion, action, observation, en boucle |
| Multi-agent | Une équipe avec un chef de projet | Plusieurs agents spécialisés qui collaborent |

## La suite

Direction le [chapitre 01](../01_premier_appel_api/) : tu vas créer ta clé API et parler à Claude depuis Python pour la première fois.
