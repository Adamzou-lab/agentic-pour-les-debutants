# Contribuer

Merci de vouloir améliorer ce repo. Voici comment faire, selon ce que tu veux apporter.

## Signaler une erreur

Tu as repéré une faute, un script qui plante, un output qui ne correspond pas ?

1. Va dans l'onglet **Issues** du repo.
2. Clique sur **New issue** et choisis le template **Bug report**.
3. Remplis tous les champs : chapitre concerné, ton OS, ta version de Python, la commande exécutée, ce que tu as obtenu et ce que tu attendais.

Plus ton rapport est précis, plus vite on corrige.

## Proposer un nouveau chapitre

Une idée de concept à expliquer ?

1. Va dans l'onglet **Issues**.
2. Choisis le template **Nouveau chapitre**.
3. Décris le titre proposé, le concept, pourquoi il est utile pour un débutant, et l'exemple concret que tu envisages.

On en discute dans l'issue avant que tu écrives quoi que ce soit : ça évite de travailler pour rien.

## Soumettre du contenu

Une fois ton idée validée dans une issue :

1. **Fork** le repo sur ton compte GitHub.
2. Crée une branche nommée `chapitre/nom-du-chapitre` (par exemple `chapitre/multi-agents`).
3. Copie le dossier `_template_chapitre/` et renomme-le selon la convention ci-dessous.
4. Écris ton contenu en suivant la structure du template.
5. Ouvre une **Pull Request** avec une description claire de ce que tu apportes.

## Convention de nommage des dossiers

Chaque chapitre est un dossier nommé `XX_nom_en_minuscules` :

- `XX` : numéro du chapitre sur deux chiffres (07, 08, ...)
- `nom_en_minuscules` : des mots en minuscules séparés par des underscores, sans accents

Exemples valides : `07_memoire_rag`, `08_multi_agents`. Exemples invalides : `7-Mémoire`, `chapitre_rag`.

## Le template de chapitre

Le dossier [`_template_chapitre/`](_template_chapitre/) contient la structure exacte à copier :

- `README.md` : le modèle avec toutes les sections obligatoires
- `exemple.py` : un script Python qui fonctionne tel quel
- `exemple_output.txt` : le vrai output terminal de ton script (pas une description)

## Règles de style

- Tout en français, tutoiement partout.
- Zéro jargon sans explication immédiate dans la même phrase.
- Chaque concept difficile est accompagné d'une analogie du quotidien.
- Chaque script doit tourner tel quel avec `python nom_fichier.py`.
- Date chaque README avec le format `*Dernière mise à jour : JJ/MM/AAAA*`.
