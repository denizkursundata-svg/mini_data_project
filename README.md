# Mini-projet d'analyse de ventes (Python, Pandas et SQL)

## Objectif

Exercice d'apprentissage qui construit un petit jeu de donnees de ventes avec Pandas, le charge dans une base SQLite en memoire, puis execute une requete SQL pour calculer des indicateurs par categorie.

Ce projet utilise des donnees d'exemple definies dans le code. Il ne s'agit pas d'une ingestion depuis une source externe ni d'un pipeline automatise en production.

## Technologies

- Python 3.10+
- Pandas
- SQLite (bibliotheque standard Python)
- SQL
- unittest (tests de la bibliotheque standard)

## Structure

```text
mini_data_project/
├── analyse.sql
├── script.py
├── requirements.txt
├── tests/
│   └── test_pipeline.py
└── README.md
```

## Installation

```bash
python -m venv .venv
```

Windows: `.venv\Scripts\activate`

macOS / Linux: `source .venv/bin/activate`

Puis :

```bash
python -m pip install -r requirements.txt
```

## Execution

```bash
python script.py
```

Le script cree cinq ventes d'exemple, les charge dans SQLite en memoire, execute `analyse.sql` et affiche le nombre de ventes, le panier moyen et le chiffre d'affaires par categorie.

## Tests

Depuis la racine du depot :

```bash
python -m unittest discover -s tests -v
```

Les tests verifient les colonnes du jeu de donnees et l'execution de la requete SQL.

## Limites connues

- Les donnees sont codees en dur dans `script.py`.
- La base est en memoire et disparait a la fin du programme.
- Le projet est un exercice pedagogique, sans orchestration ni source de donnees externe.
