import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.synchronisation.synchronisation_locale import (
    charger_etat_synchronisation,
    sauvegarder_etat_synchronisation,
    agreger_categories,
    synchroniser,
    synchronisation_est_obsolete,
    creer_etat_obsolete_pour_test,
)


class TestSynchronisationLocale(unittest.TestCase):

    def test_charger_etat_retourne_etat_vide_si_fichier_absent(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin = Path(dossier_temporaire) / "sync.json"

            etat = charger_etat_synchronisation(chemin)

            self.assertIsNone(etat["derniere_synchronisation"])
            self.assertEqual(etat["neurologues"], [])
            self.assertEqual(etat["statistiques_envoyees"], {})

    def test_sauvegarder_etat_cree_un_fichier_json(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin = Path(dossier_temporaire) / "sync.json"

            etat = {
                "derniere_synchronisation": "2026-06-01T10:00:00",
                "neurologues": [],
                "statistiques_envoyees": {"URGENT": 1},
            }

            sauvegarder_etat_synchronisation(etat, chemin)
            etat_recharge = charger_etat_synchronisation(chemin)

            self.assertTrue(chemin.exists())
            self.assertEqual(etat_recharge["statistiques_envoyees"]["URGENT"], 1)

    def test_agreger_categories_anonymise_les_resultats(self):
        analyses = [
            {"patient": "RAKOTO Jean", "categorie": "URGENT"},
            {"patient": "RASOA Marie", "categorie": "STABLE"},
            {"patient": "ANDRY Paul", "categorie": "MODÉRÉ"},
            {"patient": "Autre", "categorie": "URGENT"},
        ]

        statistiques = agreger_categories(analyses)

        self.assertEqual(statistiques["URGENT"], 2)
        self.assertEqual(statistiques["MODÉRÉ"], 1)
        self.assertEqual(statistiques["STABLE"], 1)
        self.assertNotIn("RAKOTO Jean", statistiques)

    def test_synchroniser_reussit_si_connexion_disponible(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin = Path(dossier_temporaire) / "sync.json"

            resultat = synchroniser(
                analyses_locales=[
                    {"categorie": "URGENT"},
                    {"categorie": "STABLE"},
                ],
                connexion_disponible=True,
                chemin=chemin,
            )

            self.assertTrue(resultat["succes"])
            self.assertTrue(chemin.exists())
            self.assertGreater(len(resultat["etat"]["neurologues"]), 0)
            self.assertEqual(resultat["etat"]["statistiques_envoyees"]["URGENT"], 1)

    def test_synchroniser_echoue_proprement_sans_connexion(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin = Path(dossier_temporaire) / "sync.json"

            resultat = synchroniser(
                analyses_locales=[{"categorie": "URGENT"}],
                connexion_disponible=False,
                chemin=chemin,
            )

            self.assertFalse(resultat["succes"])
            self.assertIn("Connexion indisponible", resultat["message"])
            self.assertFalse(chemin.exists())

    def test_synchronisation_est_obsolete_si_aucune_date(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin = Path(dossier_temporaire) / "sync.json"

            self.assertTrue(synchronisation_est_obsolete(chemin))

    def test_synchronisation_est_obsolete_si_ancienne(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            chemin = Path(dossier_temporaire) / "sync.json"

            creer_etat_obsolete_pour_test(chemin, jours=10)

            self.assertTrue(synchronisation_est_obsolete(chemin, delai_jours=7))


if __name__ == "__main__":
    unittest.main()
