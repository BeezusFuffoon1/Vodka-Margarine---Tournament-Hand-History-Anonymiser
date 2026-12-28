import importlib.machinery
import importlib.util
from pathlib import Path
import unittest


APP_PATH = (
    Path(__file__).resolve().parents[1]
    / "Vodka Margarine - Tournament Hand History Anonymiser.pyw"
)
LOADER = importlib.machinery.SourceFileLoader("pokerstars_anonymiser", str(APP_PATH))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
anonymiser = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(anonymiser)


class TransformDocsTests(unittest.TestCase):
    def test_detects_stud_hero_without_requested_by_header(self):
        text = """PokerStars Hand #123: Tournament #456, Razz Limit
Table '456 1' 6-max
Seat 1: Opponent (500 in chips)
Seat 2: Hero+Name (500 in chips)
Dealt to Opponent [As]
Dealt to Hero+Name [5c 9s Kh]
Hero+Name: folds
"""

        result = anonymiser.transform_docs(
            [(None, text)],
            {"anon_names": True, "anon_ids": False, "anon_dates": False},
        )[0][2]

        self.assertIn("Seat 1: Villain1 (500 in chips)", result)
        self.assertIn("Seat 2: Hero (500 in chips)", result)
        self.assertIn("Dealt to Hero [5c 9s Kh]", result)
        self.assertNotIn("Hero+Name", result)

    def test_reuses_tournament_id_across_documents_and_filename(self):
        docs = [
            (
                Path("456.txt"),
                "PokerStars Hand #123: Tournament #456\nTable '456 1' 6-max\n",
            ),
            (
                Path("second.txt"),
                "PokerStars Hand #124: tournament #456\nTable '456 2' 6-max\n",
            ),
        ]

        results = anonymiser.transform_docs(
            docs,
            {"anon_names": False, "anon_ids": True, "anon_dates": False},
        )

        self.assertEqual(results[0][1], "900000001.txt")
        self.assertIn("Hand #100000001: Tournament #900000001", results[0][2])
        self.assertIn("Table '900000001 1' 6-max", results[0][2])
        self.assertIn("Hand #100000002: tournament #900000001", results[1][2])
        self.assertIn("Table '900000001 2' 6-max", results[1][2])


if __name__ == "__main__":
    unittest.main()
