import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.authentification import (
    ROLE_ADMIN,
    ROLE_COORDINATEUR,
    ROLE_SOIGNANT,
    initialiser_authentification,
    verifier_identifiants,
)
from app.serveur_web import creer_application


class TestAuthentification(unittest.TestCase):

    def test_initialiser_authentification_cree_comptes_demo(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin_base = Path(dossier_temporaire) / "auth.sqlite"

            initialiser_authentification(chemin_base)

            soignant = verifier_identifiants(
                "soignant@vozongo.local",
                "1234",
                chemin_base,
            )

            self.assertIsNotNone(soignant)
            self.assertEqual(soignant["role"], ROLE_SOIGNANT)

    def test_refuse_mauvais_mot_de_passe(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin_base = Path(dossier_temporaire) / "auth.sqlite"

            initialiser_authentification(chemin_base)

            utilisateur = verifier_identifiants(
                "soignant@vozongo.local",
                "mauvais",
                chemin_base,
            )

            self.assertIsNone(utilisateur)

    def test_redirection_selon_role(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin_base = Path(dossier_temporaire) / "auth.sqlite"
            application = creer_application(chemin_base)
            application.config["TESTING"] = True

            client = application.test_client()

            cas = [
                ("soignant@vozongo.local", ROLE_SOIGNANT, "/soignant"),
                ("coordinateur@vozongo.local", ROLE_COORDINATEUR, "/coordinateur"),
                ("admin@vozongo.local", ROLE_ADMIN, "/admin"),
            ]

            for email, _, chemin_attendu in cas:
                with self.subTest(email=email):
                    reponse = client.post(
                        "/connexion",
                        data={
                            "email": email,
                            "mot_de_passe": "1234",
                        },
                        follow_redirects=False,
                    )

                    self.assertEqual(reponse.status_code, 302)
                    self.assertIn(chemin_attendu, reponse.headers["Location"])

                    client.get("/deconnexion")

    def test_acces_interdit_si_mauvais_role(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin_base = Path(dossier_temporaire) / "auth.sqlite"
            application = creer_application(chemin_base)
            application.config["TESTING"] = True

            client = application.test_client()

            client.post(
                "/connexion",
                data={
                    "email": "coordinateur@vozongo.local",
                    "mot_de_passe": "1234",
                },
            )

            reponse = client.get("/soignant")

            self.assertEqual(reponse.status_code, 403)


if __name__ == "__main__":
    unittest.main()
