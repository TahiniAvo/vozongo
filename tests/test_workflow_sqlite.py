import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.scenario_demo import executer_pipeline, recuperer_historique_patient


class TestWorkflowSQLite(unittest.TestCase):

    def test_pipeline_enregistre_analyse_dans_sqlite(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin_base = Path(dossier_temporaire) / "vozongo_test.sqlite"

            resultat = executer_pipeline(
                profil="urgent",
                creer_pdf=False,
                chemin_base=chemin_base,
                enregistrer_sqlite=True,
            )

            self.assertTrue(chemin_base.exists())
            self.assertEqual(resultat["categorie"], "URGENT")
            self.assertIsNotNone(resultat["dossier_id"])
            self.assertIsNotNone(resultat["analyse_id"])
            self.assertGreaterEqual(len(resultat["historique"]), 1)

    def test_historique_patient_est_relisible_depuis_sqlite(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin_base = Path(dossier_temporaire) / "vozongo_test.sqlite"

            resultat = executer_pipeline(
                profil="modere",
                creer_pdf=False,
                chemin_base=chemin_base,
                enregistrer_sqlite=True,
            )

            patient_id = resultat["patient"]["id"]
            historique = recuperer_historique_patient(patient_id, chemin_base)

            self.assertGreaterEqual(len(historique), 1)
            self.assertEqual(historique[0]["categorie"], "MODÉRÉ")

    def test_pipeline_enregistre_chemin_pdf_si_export_demande(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin_base = Path(dossier_temporaire) / "vozongo_test.sqlite"
            dossier_exports = Path(dossier_temporaire) / "exports"

            resultat = executer_pipeline(
                profil="urgent",
                creer_pdf=True,
                chemin_base=chemin_base,
                dossier_sortie=dossier_exports,
                enregistrer_sqlite=True,
            )

            self.assertIsNotNone(resultat["chemin_pdf"])
            self.assertIsNotNone(resultat["export_id"])
            self.assertTrue(Path(resultat["chemin_pdf"]).exists())


if __name__ == "__main__":
    unittest.main()
