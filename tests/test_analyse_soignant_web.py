import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.serveur_web import creer_application


class TestAnalyseSoignantWeb(unittest.TestCase):

    def setUp(self):
        self.dossier_temporaire = tempfile.TemporaryDirectory()
        self.chemin_base = Path(self.dossier_temporaire.name) / "vozongo_web.sqlite"

        self.application = creer_application(self.chemin_base)
        self.application.config["TESTING"] = True

        self.client = self.application.test_client()

    def tearDown(self):
        self.dossier_temporaire.cleanup()

    def connecter_soignant(self):
        return self.client.post(
            "/connexion",
            data={
                "email": "soignant@vozongo.local",
                "mot_de_passe": "1234",
            },
            follow_redirects=True,
        )

    def test_soignant_peut_lancer_analyse_urgente(self):
        self.connecter_soignant()

        reponse = self.client.post(
            "/soignant/analyser",
            data={
                "profil": "urgent",
            },
            follow_redirects=True,
        )

        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertIn("Résultat EEG", contenu)
        self.assertIn("URGENT", contenu)
        self.assertIn("Dossier SQLite", contenu)
        self.assertIn("Analyse SQLite", contenu)
        self.assertIn("Neurologues suggérés", contenu)
        self.assertIn("PDF généré", contenu)

    def test_soignant_peut_lancer_analyse_stable_sans_neurologue(self):
        self.connecter_soignant()

        reponse = self.client.post(
            "/soignant/analyser",
            data={
                "profil": "stable",
            },
            follow_redirects=True,
        )

        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertIn("STABLE", contenu)
        self.assertIn("Aucun neurologue suggéré", contenu)

    def test_coordinateur_ne_peut_pas_lancer_analyse(self):
        self.client.post(
            "/connexion",
            data={
                "email": "coordinateur@vozongo.local",
                "mot_de_passe": "1234",
            },
            follow_redirects=True,
        )

        reponse = self.client.post(
            "/soignant/analyser",
            data={
                "profil": "urgent",
            },
        )

        self.assertEqual(reponse.status_code, 403)


if __name__ == "__main__":
    unittest.main()
