import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd


def create_sample_data() -> pd.DataFrame:
    """Build the small sample dataset used by this learning exercise."""
    return pd.DataFrame(
        {
            "id_vente": [1, 2, 3, 4, 5],
            "categorie": [
                "Electronique",
                "Livres",
                "Electronique",
                "Vetements",
                "Livres",
            ],
            "montant": [299.99, 15.50, 120.00, 45.00, 22.00],
            "date_vente": [
                "2026-02-10",
                "2026-02-12",
                "2026-03-01",
                "2026-03-05",
                "2026-03-10",
            ],
        }
    )


def run_analysis(connection: sqlite3.Connection, query_path: Path) -> pd.DataFrame:
    """Execute the SQL analysis file and return its result."""
    query = query_path.read_text(encoding="utf-8")
    return pd.read_sql_query(query, connection)


def main() -> None:
    print("Demarrage du mini-projet d'analyse...")
    data = create_sample_data()

    with closing(sqlite3.connect(":memory:")) as connection:
        data.to_sql("ventes", connection, index=False, if_exists="replace")
        result = run_analysis(connection, Path(__file__).with_name("analyse.sql"))

    print("\nResultats de l'analyse SQL :")
    print(result)


if __name__ == "__main__":
    main()
