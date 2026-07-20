import unittest
from pathlib import Path


class TestInterfaceWeb(unittest.TestCase):

    def setUp(self):
        self.racine = Path(__file__).resolve().parents[1]
        self.index = self.racine / "app" / "web" / "index.html"
        self.style = self.racine / "app" / "web" / "style.css"
        self.script = self.racine / "app" / "web" / "script.js"

    def test_fichiers_interface_web_existent(self):
        self.assertTrue(self.index.exists())
        self.assertTrue(self.style.exists())
        self.assertTrue(self.script.exists())

    def test_interface_ne_contient_pas_tkinter_ni_flask(self):
        contenu = (
            self.index.read_text(encoding="utf-8")
            + self.style.read_text(encoding="utf-8")
            + self.script.read_text(encoding="utf-8")
        ).lower()

        self.assertNotIn("tkinter", contenu)
        self.assertNotIn("flask", contenu)

    def test_interface_contient_flux_principal(self):
        contenu = self.script.read_text(encoding="utf-8")

        mots_cles = [
            "genererEeg",
            "SegmentTree",
            "analyserSignal",
            "classer",
            "dijkstra",
            "suggererNeurologues",
            "preparerRapport",
        ]

        for mot in mots_cles:
            self.assertIn(mot, contenu)


if __name__ == "__main__":
    unittest.main()
