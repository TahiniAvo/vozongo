import unittest
from pathlib import Path


class TestLivrablesFinaux(unittest.TestCase):

    def setUp(self):
        self.racine = Path(__file__).resolve().parents[1]

    def test_readme_existe_et_contient_commandes_utiles(self):
        chemin = self.racine / "README.md"

        self.assertTrue(chemin.exists())

        contenu = chemin.read_text(encoding="utf-8")

        self.assertIn("python -m app", contenu)
        self.assertIn("python -m unittest discover -s tests", contenu)
        self.assertIn("app/web/index.html", contenu)

    def test_app_est_le_point_entree_officiel(self):
        chemin = self.racine / "app" / "__main__.py"

        self.assertTrue(chemin.exists())

        contenu = chemin.read_text(encoding="utf-8")

        self.assertIn("executer_pipeline", contenu)
        self.assertIn("afficher_resultat", contenu)
        self.assertIn("def main", contenu)

    def test_main_reste_un_raccourci_compatible(self):
        chemin = self.racine / "main.py"

        self.assertTrue(chemin.exists())

        contenu = chemin.read_text(encoding="utf-8")

        self.assertIn("from app.__main__ import main", contenu)

    def test_gitignore_existe(self):
        chemin = self.racine / ".gitignore"

        self.assertTrue(chemin.exists())

        contenu = chemin.read_text(encoding="utf-8")

        self.assertIn("__pycache__/", contenu)
        self.assertIn("exports/*.pdf", contenu)

    def test_fichiers_essentiels_presents(self):
        fichiers = [
            "app/__main__.py",
            "app/scenario_demo.py",
            "app/initialiser_base.py",
            "app/web/index.html",
            "app/web/script.js",
            "modules/analyse_eeg/eeg_synthetique.py",
            "modules/analyse_eeg/segment_tree.py",
            "modules/triage/triage_heap.py",
            "modules/geographie/dijkstra.py",
            "modules/recherche/trie.py",
            "modules/recherche/table_hachage.py",
            "modules/recherche/boyer_moore.py",
            "app/export/export_pdf.py",
            "app/base_donnees/base_locale.py",
            "app/synchronisation/synchronisation_locale.py",
        ]

        for fichier in fichiers:
            self.assertTrue((self.racine / fichier).exists(), fichier)


if __name__ == "__main__":
    unittest.main()
