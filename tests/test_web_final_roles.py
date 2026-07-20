import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.serveur_web import creer_application


class TestWebFinalRoles(unittest.TestCase):

    def setUp(self):
        self.dossier_temporaire = tempfile.TemporaryDirectory()
        self.chemin_base = Path(self.dossier_temporaire.name) / "vozongo_web_final.sqlite"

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

    def test_page_accueil_redirige_vers_connexion_si_non_connecte(self):
        reponse = self.client.get("/", follow_redirects=False)

        self.assertEqual(reponse.status_code, 302)
        self.assertIn("/connexion", reponse.headers["Location"])

    def test_connexion_refuse_identifiants_invalides(self):
        reponse = self.client.post(
            "/connexion",
            data={
                "email": "soignant@vozongo.local",
                "mot_de_passe": "erreur",
            },
            follow_redirects=True,
        )

        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertIn("Email ou mot de passe incorrect", contenu)

    def test_soignant_accede_uniquement_a_son_espace(self):
        self.connecter("soignant@vozongo.local")

        self.assertEqual(self.client.get("/soignant").status_code, 200)
        self.assertEqual(self.client.get("/coordinateur").status_code, 403)
        self.assertEqual(self.client.get("/admin").status_code, 403)

    def test_coordinateur_accede_uniquement_a_son_espace(self):
        self.connecter("coordinateur@vozongo.local")

        self.assertEqual(self.client.get("/coordinateur").status_code, 200)
        self.assertEqual(self.client.get("/soignant").status_code, 403)
        self.assertEqual(self.client.get("/admin").status_code, 403)

    def test_admin_accede_uniquement_a_son_espace(self):
        self.connecter("admin@vozongo.local")

        self.assertEqual(self.client.get("/admin").status_code, 200)
        self.assertEqual(self.client.get("/soignant").status_code, 403)
        self.assertEqual(self.client.get("/coordinateur").status_code, 403)

    def test_soignant_lance_analyse_et_genere_resultat(self):
        self.connecter("soignant@vozongo.local")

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
        self.assertIn("PDF généré", contenu)
        self.assertIn("Dossier SQLite", contenu)

    def test_coordinateur_ne_voit_pas_identites_patient(self):
        self.connecter("coordinateur@vozongo.local")

        reponse = self.client.get("/coordinateur")
        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertNotIn("RASOA Marie", contenu)
        self.assertNotIn("RAKOTO Jean", contenu)
        self.assertNotIn("034 00 000", contenu)

    def test_coordinateur_exporte_csv_anonyme(self):
        self.connecter("coordinateur@vozongo.local")

        reponse = self.client.get("/coordinateur/export")
        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertIn("text/csv", reponse.content_type)
        self.assertIn("total_analyses", contenu)
        self.assertNotIn("RASOA Marie", contenu)
        self.assertNotIn("034 00 000", contenu)

    def test_admin_lance_synchronisation(self):
        self.connecter("admin@vozongo.local")

        reponse = self.client.post("/admin/synchroniser", follow_redirects=True)
        contenu = reponse.get_data(as_text=True)

        self.assertEqual(reponse.status_code, 200)
        self.assertIn("Synchronisation", contenu)
        self.assertIn("simulee", contenu.lower())


if __name__ == "__main__":
    unittest.main()
