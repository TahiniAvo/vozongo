import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.serveur_web import creer_application


class TestTableauxBordRoles(unittest.TestCase):

    def creer_client(self):
        self.dossier_temporaire = tempfile.TemporaryDirectory()
        chemin_base = Path(self.dossier_temporaire.name) / "vozongo_web.sqlite"

        application = creer_application(chemin_base)
        application.config["TESTING"] = True

        return application.test_client()

    def tearDown(self):
        if hasattr(self, "dossier_temporaire"):
            self.dossier_temporaire.cleanup()

    def connecter(self, client, email):
        return client.post(
            "/connexion",
            data={
                "email": email,
                "mot_de_passe": "1234",
            },
            follow_redirects=True,
        )

    def test_soignant_voit_tableau_soignant(self):
        client = self.creer_client()
        reponse = self.connecter(client, "soignant@vozongo.local")

        contenu = reponse.get_data(as_text=True)

        self.assertIn("Espace soignant", contenu)
        self.assertIn("Nouvelle analyse EEG", contenu)
        self.assertIn("Patients", contenu)

    def test_coordinateur_voit_statistiques_anonymes(self):
        client = self.creer_client()
        reponse = self.connecter(client, "coordinateur@vozongo.local")

        contenu = reponse.get_data(as_text=True)

        self.assertIn("Espace coordinateur régional", contenu)
        self.assertIn("statistiques agrégées", contenu.lower())
        self.assertNotIn("034 00 000", contenu)

    def test_admin_voit_configuration(self):
        client = self.creer_client()
        reponse = self.connecter(client, "admin@vozongo.local")

        contenu = reponse.get_data(as_text=True)

        self.assertIn("Espace administrateur système", contenu)
        self.assertIn("Configuration du centre", contenu)
        self.assertIn("Synchronisation", contenu)

    def test_admin_ne_peut_pas_ouvrir_tableau_soignant(self):
        client = self.creer_client()
        self.connecter(client, "admin@vozongo.local")

        reponse = client.get("/soignant")

        self.assertEqual(reponse.status_code, 403)


if __name__ == "__main__":
    unittest.main()
