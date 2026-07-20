import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.serveur_web import creer_application


class TestActionsCoordinateurAdmin(unittest.TestCase):

    def setUp(self):
        self.dossier_temporaire = tempfile.TemporaryDirectory()
        self.chemin_base = Path(self.dossier_temporaire.name) / "vozongo_web.sqlite"

        self.application = creer_application(self.chemin_base)
        self.application.config["TESTING"] = True

        self.client = self.application.test_client()

    def tearDown(self):
        self.dossier_temporaire.cleanup()

    def connecter(self, email):
        return self.client.post(
            "/connexion",
            data={
                "email": email,
                "mot_de_passe": "1234",
            },
            follow_redirects=True,
        )

    def test_coordinateur_peut_exporter_csv_anonyme(self):
        self.connecter("coordinateur@vozongo.local")

        reponse = self.client.get("/coordinateur/export")
        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertIn("text/csv", reponse.content_type)
        self.assertIn("total_analyses", contenu)
        self.assertIn("localisation", contenu)

        self.assertNotIn("034 00 000", contenu)
        self.assertNotIn("RASOA Marie", contenu)
        self.assertNotIn("RAKOTO Jean", contenu)

    def test_soignant_ne_peut_pas_exporter_statistiques_coordinateur(self):
        self.connecter("soignant@vozongo.local")

        reponse = self.client.get("/coordinateur/export")

        self.assertEqual(reponse.status_code, 403)

    def test_admin_peut_lancer_synchronisation(self):
        self.connecter("admin@vozongo.local")

        reponse = self.client.post("/admin/synchroniser", follow_redirects=True)
        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertIn("Synchronisation", contenu)
        self.assertIn("simulee", contenu.lower())

    def test_coordinateur_ne_peut_pas_lancer_synchronisation_admin(self):
        self.connecter("coordinateur@vozongo.local")

        reponse = self.client.post("/admin/synchroniser")

        self.assertEqual(reponse.status_code, 403)


if __name__ == "__main__":
    unittest.main()
