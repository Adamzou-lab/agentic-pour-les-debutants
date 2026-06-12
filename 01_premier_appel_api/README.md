*Dernière mise à jour : 12/06/2026*

# 01. Ton premier appel API

Dans ce chapitre, tu vas parler à Claude depuis un script Python. C'est le "Hello World" de l'IA : trente lignes, et à la fin tu as un programme qui discute avec un modèle de langage.

## Le concept en une phrase

Une API (Application Programming Interface, une interface de programmation : une porte d'entrée pour que deux programmes se parlent) permet à ton script Python d'envoyer une question aux serveurs d'Anthropic et de recevoir la réponse de Claude.

## L'analogie

Le stagiaire du chapitre 00 ne travaille pas chez toi : il est dans les bureaux d'Anthropic. L'API, c'est le standard téléphonique qui te permet de le joindre. Ta clé API, c'est ton badge d'accès : elle prouve que c'est bien toi qui appelles (et c'est toi qui paies la communication, quelques centimes par appel).

## Prérequis

- Python 3.9 ou plus récent installé
- Savoir ouvrir un terminal et taper une commande

## Guide pas à pas

### 1. Crée un compte sur console.anthropic.com

Va sur [console.anthropic.com](https://console.anthropic.com) et crée un compte. C'est la console développeur d'Anthropic : l'endroit où tu gères tes clés et ton crédit. Il te faudra ajouter un petit crédit (5 dollars suffisent largement pour tout le repo : chaque exemple coûte une fraction de centime).

### 2. Génère une clé API

Dans la console, va dans **API Keys**, clique sur **Create Key**, donne-lui un nom (par exemple `apprentissage`). La clé ressemble à `sk-ant-api03-...`.

Important : la clé ne s'affiche qu'une seule fois. Copie-la tout de suite. Et ne la partage JAMAIS : quiconque possède ta clé peut consommer ton crédit.

### 3. Crée le fichier .env

Dans le dossier de ce repo, crée un fichier nommé exactement `.env` (avec le point au début) et mets-y une seule ligne :

```
ANTHROPIC_API_KEY=ta_clé_copiée_à_l_étape_2
```

Pourquoi un fichier à part ? Pour ne jamais écrire la clé dans le code. Le fichier `.gitignore` du repo empêche `.env` d'être envoyé sur GitHub : ta clé reste sur ta machine.

### 4. Installe les dépendances

```bash
pip install anthropic python-dotenv
```

- `anthropic` : le SDK officiel (Software Development Kit, une boîte à outils de code fournie par Anthropic) pour parler à l'API sans écrire les requêtes à la main.
- `python-dotenv` : une petite bibliothèque qui lit ton fichier `.env`.

### 5. Comprends le code

Ouvre [`premier_appel.py`](premier_appel.py). Voici ce qu'il fait, bloc par bloc :

1. **Les imports** : on charge `load_dotenv` (pour lire `.env`) et `Anthropic` (le client qui parle à l'API).
2. **`load_dotenv()`** : lit ton fichier `.env` et place `ANTHROPIC_API_KEY` dans l'environnement du programme.
3. **`client = Anthropic()`** : crée le client. Il trouve tout seul la clé dans l'environnement, pas besoin de la lui passer.
4. **`client.messages.create(...)`** : LE moment où ton script contacte les serveurs d'Anthropic. Trois paramètres essentiels :
   - `model` : quel modèle interroger. On utilise `claude-haiku-4-5`, le plus rapide et le moins cher, parfait pour apprendre.
   - `max_tokens` : la longueur maximale de la réponse. Un token est un morceau de mot (environ 3 ou 4 caractères en français) ; c'est l'unité de facturation.
   - `messages` : la liste des messages de la conversation. Chaque message a un `role` (`user` pour toi, `assistant` pour Claude) et un `content` (le texte).
5. **`reponse.content[0].text`** : la réponse arrive sous forme de liste de blocs ; on prend le texte du premier bloc et on l'affiche.

### 6. Lance le script

```bash
python premier_appel.py
```

Tu devrais voir une réponse semblable à [`exemple_output.txt`](exemple_output.txt). Le texte exact varie d'un appel à l'autre : un LLM ne donne jamais deux fois exactement la même réponse, c'est normal.

### 7. Erreurs classiques et solutions

| Erreur affichée | Cause | Solution |
|---|---|---|
| `authentication_error` ou `invalid x-api-key` | Clé invalide ou mal copiée | Vérifie la ligne dans `.env` : pas d'espace, pas de guillemets, la clé complète |
| `ModuleNotFoundError: No module named 'anthropic'` | Module non installé | Relance `pip install anthropic python-dotenv` (dans le bon environnement Python) |
| `credit balance is too low` ou `rate_limit_error` | Quota dépassé ou crédit épuisé | Ajoute du crédit dans la console, ou attends une minute si c'est une limite de débit |
| `Could not resolve authentication method` | Le fichier `.env` n'est pas trouvé | Vérifie que `.env` est dans le même dossier que là où tu lances la commande |
| `not_found_error` sur le modèle | Faute de frappe dans le nom du modèle | Le nom exact est `claude-haiku-4-5` |

## Output attendu

Voir [`exemple_output.txt`](exemple_output.txt).

## Pour aller plus loin

- Change la question dans `messages` et relance.
- Passe `max_tokens` à 50 et observe la réponse coupée en plein élan.
- Ajoute un deuxième appel à la suite du premier : tu constateras que Claude ne se souvient pas du premier échange. C'est exactement le problème de mémoire qu'on résoudra au chapitre 06.

## La suite

Au [chapitre 02](../02_agent_prompting/), tu vas découvrir qu'un simple prompt bien construit peut déjà transformer ce perroquet savant en quelque chose qui ressemble à un agent.
