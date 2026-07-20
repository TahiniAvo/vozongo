import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.scenario_demo import executer_pipeline


class TestPipelineIntegration(unittest.TestCase):

    def test_pipeline_stable_ne_propose_pas_de_neurologue(self):
        resultat = executer_pipeline(profil="stable", creer_pdf=False)

        self.assertEqual(resultat["categorie"], "STABLE")
        self.assertLess(resultat["score"], 35)
        self.assertEqual(resultat["neurologues"], [])
        self.assertGreater(resultat["nombre_pics"], 0)

    def test_pipeline_modere_propose_des_neurologues(self):
        resultat = executer_pipeline(profil="modere", creer_pdf=False)

        self.assertEqual(resultat["categorie"], "MODÉRÉ")
        self.assertGreaterEqual(resultat["score"], 35)
        self.assertLess(resultat["score"], 65)
        self.assertGreater(len(resultat["neurologues"]), 0)

    def test_pipeline_urgent_propose_des_neurologues(self):
        resultat = executer_pipeline(profil="urgent", creer_pdf=False)

        self.assertEqual(resultat["categorie"], "URGENT")
        self.assertGreaterEqual(resultat["score"], 65)
        self.assertGreater(len(resultat["neurologues"]), 0)

    def test_pipeline_genere_un_pdf(self):
        resultat = executer_pipeline(profil="urgent", creer_pdf=True)

        chemin_pdf = Path(resultat["chemin_pdf"])

        self.assertTrue(chemin_pdf.exists())
        self.assertEqual(chemin_pdf.suffix, ".pdf")
        self.assertGreater(chemin_pdf.stat().st_size, 1000)


if __name__ == "__main__":
    unittest.main()


