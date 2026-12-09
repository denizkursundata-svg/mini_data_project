# Mini-projet d'analyse de ventes (Python, Pandas et SQL)

## Objectif

Exercice d'apprentissage qui construit un petit jeu de donnees de ventes avec Pandas, le charge dans une base SQLite en memoire, puis execute une requete SQL pour calculer des indicateurs par categorie.

Ce projet utilise des donnees d'exemple definies dans le code. Il ne s'agit pas d'une ingestion depuis une source externe ni d'un pipeline automatise en production.

## Technologies

- Python 3.10+
- Pandas
- SQLite (bibliotheque standard Python)
- SQL

## Structure

```text
mini_data_project/
├── analyse.sql
├── script.py
├── requirements.txt
└── README.md
```

## Installation

Creer et activer un environnement virtuel, puis installer les dependances :

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## Execution

Depuis le dossier du projet :

```bash
python script.py
```

Le script cree cinq ventes d'exemple, les charge dans SQLite en memoire, execute `analyse.sql` et affiche le nombre de ventes, le panier moyen et le chiffre d'affaires par categorie.

## Limites connues

- Les donnees sont codees en dur dans `script.py`.
- La base est en memoire et disparait a la fin du programme.
- Le projet est un exercice pedagogique, sans orchestration ni tests automatises pour le moment.
