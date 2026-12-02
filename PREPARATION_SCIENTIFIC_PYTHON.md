# ICTP – Scientific Python

## 1. Présentation

Ce dépôt contient les éléments de préparation au cours
**Scientific Python – ICTP Earth System Physics Diploma 2026**.

Ce document présente la configuration de l'environnement
de travail sous Ubuntu Linux : Git, GitHub, SSH, Conda
et JupyterLab.

## 2. Git et connexion à GitHub

Git permet de suivre les modifications des fichiers et
de gérer les versions d'un projet.

### Vérifier Git

```bash
git --version
```

### Vérifier les clés SSH existantes

```bash
ls -la ~/.ssh
```

Une paire de clés Ed25519 était déjà disponible :
- `id_ed25519` : clé privée (à ne jamais partager).
- `id_ed25519.pub` : clé publique (à ajouter sur GitHub).

### Démarrer SSH Agent et charger la clé

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

SSH Agent conserve la clé chargée pour les connexions SSH.

### Tester la connexion à GitHub

```bash
ssh -T git@github.com
```

Résultat attendu :

```text
Hi kamtajordan! You've successfully authenticated,
but GitHub does not provide shell access.
```

Cette réponse confirme que l'authentification SSH fonctionne.

## 3. Clonage du dépôt ICTP

Le clonage permet de télécharger une copie locale
du dépôt distant GitHub.

```bash
cd ~
git clone git@github.com:ICTP/ScientificPython_ESPdiploma26.git
cd ScientificPython_ESPdiploma26
ls -la
```

Le dépôt a été cloné avec succès et contient initialement
un fichier `README.md`.

## 4. Conda et environnements Python

Conda permet de créer et gérer plusieurs environnements
Python indépendants.

### Vérifier Conda

```bash
conda --version
```

Version détectée : **26.5.3**

### Afficher les environnements disponibles

```bash
conda env list
```

Environnements disponibles :
- `base`
- `climate`
- `ggosss2026`
- `seaforward`

L'environnement habituellement utilisé pour la programmation
scientifique est `climate`.

### Activer cet environnement

```bash
conda activate climate
```

## 5. Installation et vérification de JupyterLab

JupyterLab permet de programmer en Python dans des notebooks
interactifs, d'exécuter du code et de visualiser des résultats.

JupyterLab était déjà installé dans l'environnement `climate`.

Version détectée : **4.5.9**

Vérification :

```bash
conda list jupyterlab
```

Le paquet `nb_conda_kernels` était absent au départ.
Il a été installé avec :

```bash
conda install -c conda-forge nb_conda_kernels
```

Version installée : **2.5.1**

Ce paquet permet à JupyterLab de détecter les différents
environnements Conda comme noyaux Python.

Vérification :

```bash
conda list nb_conda_kernels
```

## 6. Lancement de JupyterLab

Après avoir activé l'environnement `climate` :

```bash
conda activate climate
jupyter-lab
```

JupyterLab s'ouvre dans le navigateur à une adresse locale,
généralement `http://localhost:8888/lab`.

Les noyaux Python suivants sont disponibles :
- Python [conda env:base]
- Python [conda env:climate]
- Python [conda env:ggosss2026]
- Python [conda env:seaforward]

Pour travailler avec l'environnement habituel, sélectionner
**Python [conda env:climate]** dans la section Notebook.

Pour arrêter JupyterLab, utiliser `Ctrl + C` dans le terminal.

## 7. Résumé de la configuration

| Composant | État |
|---|---|
| Ubuntu Linux | Système utilisé |
| Git | Installé |
| GitHub SSH | Connexion réussie |
| Dépôt ICTP | Cloné |
| Conda 26.5.3 | Disponible |
| Environnement climate | Disponible |
| JupyterLab 4.5.9 | Installé |
| nb_conda_kernels 2.5.1 | Installé |
| JupyterLab | Lancé avec succès |

**Configuration réalisée pour le cours Scientific Python
de l'ICTP, année académique 2026–2027.**
