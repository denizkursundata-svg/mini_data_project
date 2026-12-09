import sqlite3
import unittest
from pathlib import Path

import pandas as pd

from script import create_sample_data, run_analysis


class SalesPipelineTests(unittest.TestCase):
    def test_sample_data_has_expected_columns(self):
        data = create_sample_data()
        self.assertEqual(
            list(data.columns),
            ["id_vente", "categorie", "montant", "date_vente"],
        )
        self.assertEqual(len(data), 5)

    def test_sql_analysis_runs_against_sample_data(self):
        data = create_sample_data()
        with sqlite3.connect(":memory:") as connection:
            data.to_sql("ventes", connection, index=False)
            result = run_analysis(
                connection, Path(__file__).resolve().parents[1] / "analyse.sql"
            )

        self.assertEqual(len(result), 3)
        self.assertIn("chiffre_affaires_total", result.columns)
        self.assertEqual(result.iloc[0]["categorie"], "Electronique")


if __name__ == "__main__":
    unittest.main()
