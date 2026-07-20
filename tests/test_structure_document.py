"""Tests de structure alignés avec le rapport soumis."""

import importlib
import sys
import unittest
from pathlib import Path


RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))


class TestStructureDocument(unittest.TestCase):
    """Vérifie que la structure correspond aux sections du rapport."""

    def test_dossiers_du_rapport_existent(self):
        dossiers = [
            "app",
            "modules/analyse_eeg",
            "modules/triage",
            "modules/recherche",
            "modules/geographie",
            "app/base_donnees",
            "app/synchronisation",
            "exports",
            "tests",
            "donnees",
        ]

        for dossier in dossiers:
            with self.subTest(dossier=dossier):
                self.assertTrue((RACINE / dossier).exists())

    def test_fichiers_de_code_cites_en_annexe_existent(self):
        fichiers = [
            "modules/analyse_eeg/segment_tree.py",
            "modules/analyse_eeg/eeg_synthetique.py",
            "modules/triage/triage_heap.py",
            "modules/geographie/dijkstra.py",
            "app/export/export_pdf.py",
            "donnees/schema.sql",
            "app/base_donnees/base_locale.py",
            "app/initialiser_base.py",
        ]

        for fichier in fichiers:
            with self.subTest(fichier=fichier):
                self.assertTrue((RACINE / fichier).exists())

    def test_noms_de_classes_et_fonctions_du_document_sont_importables(self):
        segment_tree = importlib.import_module("modules.analyse_eeg.segment_tree")
        eeg_synthetique = importlib.import_module("modules.analyse_eeg.eeg_synthetique")
        triage_heap = importlib.import_module("modules.triage.triage_heap")
        dijkstra = importlib.import_module("modules.geographie.dijkstra")
        export_pdf = importlib.import_module("app.export.export_pdf")
        base_locale = importlib.import_module("app.base_donnees.base_locale")

        self.assertTrue(hasattr(segment_tree, "SegmentTree"))
        self.assertTrue(hasattr(segment_tree, "analyser_signal"))
        self.assertTrue(hasattr(eeg_synthetique, "generer_eeg"))
        self.assertTrue(hasattr(triage_heap, "TriageHeap"))
        self.assertTrue(hasattr(triage_heap, "classer"))
        self.assertTrue(hasattr(dijkstra, "dijkstra"))
        self.assertTrue(hasattr(dijkstra, "suggerer_neurologues"))
        self.assertTrue(hasattr(export_pdf, "exporter_pdf"))
        self.assertTrue(hasattr(base_locale, "initialiser_base"))
        self.assertTrue(hasattr(base_locale, "inserer_donnees_demo"))


if __name__ == "__main__":
    unittest.main()

