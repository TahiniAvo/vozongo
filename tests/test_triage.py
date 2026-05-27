import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from modules.triage.triage_heap import TriageHeap, classer


class TestTriageHeap(unittest.TestCase):

    def test_classer_score_stable(self):
        categorie, recommandation = classer(20)

        self.assertEqual(categorie, "STABLE")
        self.assertIn("4 semaines", recommandation)

    def test_classer_score_modere(self):
        categorie, recommandation = classer(50)

        self.assertEqual(categorie, "MODÉRÉ")
        self.assertIn("2 semaines", recommandation)

    def test_classer_score_urgent(self):
        categorie, recommandation = classer(80)

        self.assertEqual(categorie, "URGENT")
        self.assertIn("48 heures", recommandation)

    def test_classer_refuse_score_invalide(self):
        with self.assertRaises(ValueError):
            classer(130)

    def test_heap_sort_le_score_le_plus_eleve_en_premier(self):
        file_triage = TriageHeap()

        file_triage.ajouter("RASOA Marie", 22)
        file_triage.ajouter("RAKOTO Jean", 91)
        file_triage.ajouter("ANDRY Paul", 48)

        premier = file_triage.suivant()
        deuxieme = file_triage.suivant()
        troisieme = file_triage.suivant()

        self.assertEqual(premier["patient"], "RAKOTO Jean")
        self.assertEqual(premier["categorie"], "URGENT")

        self.assertEqual(deuxieme["patient"], "ANDRY Paul")
        self.assertEqual(deuxieme["categorie"], "MODÉRÉ")

        self.assertEqual(troisieme["patient"], "RASOA Marie")
        self.assertEqual(troisieme["categorie"], "STABLE")

    def test_heap_garde_ordre_arrivee_si_scores_egaux(self):
        file_triage = TriageHeap()

        file_triage.ajouter("Premier patient", 70)
        file_triage.ajouter("Deuxieme patient", 70)

        self.assertEqual(file_triage.suivant()["patient"], "Premier patient")
        self.assertEqual(file_triage.suivant()["patient"], "Deuxieme patient")

    def test_suivant_retourne_none_si_file_vide(self):
        file_triage = TriageHeap()

        self.assertTrue(file_triage.est_vide())
        self.assertIsNone(file_triage.suivant())


if __name__ == "__main__":
    unittest.main()
