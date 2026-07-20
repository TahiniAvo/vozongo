"""Tests du module SQLite local."""

import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path


RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from app.base_donnees import (  # noqa: E402
    ajouter_dossier_medical,
    ajouter_patient,
    compter_lignes,
    enregistrer_analyse_eeg,
    initialiser_base,
    inserer_donnees_demo,
    lister_analyses_patient,
    lister_neurologues,
    lister_patients,
    obtenir_connexion,
    recuperer_patient,
)


class TestBaseDonnees(unittest.TestCase):
    """Valide les tables et les opérations minimales de persistance."""

    def setUp(self):
        self.dossier_temporaire = tempfile.TemporaryDirectory()
        self.chemin_base = Path(self.dossier_temporaire.name) / "test_vozongo.sqlite"
        initialiser_base(self.chemin_base)

    def tearDown(self):
        self.dossier_temporaire.cleanup()

    def test_tables_du_document_sont_creees(self):
        tables_attendues = {
            "patient",
            "dossier_medical",
            "analyse_eeg",
            "neurologue",
            "export_pdf",
        }

        with obtenir_connexion(self.chemin_base) as connexion:
            lignes = connexion.execute(
                """
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
                """
            ).fetchall()

        tables_obtenues = {ligne["name"] for ligne in lignes}
        self.assertTrue(tables_attendues.issubset(tables_obtenues))

    def test_donnees_demo_creent_trois_patients_et_trois_neurologues(self):
        resultat = inserer_donnees_demo(self.chemin_base)

        with obtenir_connexion(self.chemin_base) as connexion:
            total_patients = compter_lignes(connexion, "patient")
            total_dossiers = compter_lignes(connexion, "dossier_medical")
            total_neurologues = compter_lignes(connexion, "neurologue")

        self.assertEqual(resultat["patients_crees"], 3)
        self.assertEqual(resultat["neurologues_crees"], 3)
        self.assertEqual(total_patients, 3)
        self.assertEqual(total_dossiers, 3)
        self.assertEqual(total_neurologues, 3)

    def test_donnees_demo_ne_sont_pas_dupliquees_si_on_relance(self):
        inserer_donnees_demo(self.chemin_base)
        resultat = inserer_donnees_demo(self.chemin_base)

        with obtenir_connexion(self.chemin_base) as connexion:
            total_patients = compter_lignes(connexion, "patient")
            total_neurologues = compter_lignes(connexion, "neurologue")

        self.assertEqual(resultat["patients_crees"], 0)
        self.assertEqual(resultat["neurologues_crees"], 0)
        self.assertEqual(total_patients, 3)
        self.assertEqual(total_neurologues, 3)

    def test_patient_dossier_et_analyse_sont_enregistres(self):
        with obtenir_connexion(self.chemin_base) as connexion:
            patient_id = ajouter_patient(
                connexion,
                nom="TEST",
                prenom="Patient",
                sexe="Autre",
                ville="Fenerive-Est",
            )
            dossier_id = ajouter_dossier_medical(
                connexion,
                patient_id=patient_id,
                raison="Test de persistance",
                observations="Observation de test.",
            )
            analyse_id = enregistrer_analyse_eeg(
                connexion,
                dossier_id=dossier_id,
                score=78.4,
                categorie="URGENT",
                recommandation="Consultation spécialisée dans les 48h",
                resume_signal="Pics élevés détectés.",
            )

            patient = recuperer_patient(connexion, patient_id)
            analyses = lister_analyses_patient(connexion, patient_id)

        self.assertIsInstance(analyse_id, int)
        self.assertEqual(patient["nom"], "TEST")
        self.assertEqual(len(analyses), 1)
        self.assertEqual(analyses[0]["categorie"], "URGENT")
        self.assertAlmostEqual(analyses[0]["score"], 78.4)

    def test_cles_etrangeres_refusent_un_dossier_sans_patient(self):
        with obtenir_connexion(self.chemin_base) as connexion:
            with self.assertRaises(sqlite3.IntegrityError):
                ajouter_dossier_medical(
                    connexion,
                    patient_id=999,
                    raison="Patient inexistant",
                )

    def test_listes_patient_et_neurologues_sont_lisibles(self):
        inserer_donnees_demo(self.chemin_base)

        with obtenir_connexion(self.chemin_base) as connexion:
            patients = lister_patients(connexion)
            neurologues = lister_neurologues(connexion)

        noms_patients = {patient["nom"] for patient in patients}
        villes_neurologues = {neurologue["ville"] for neurologue in neurologues}

        self.assertIn("RASOA", noms_patients)
        self.assertIn("RAKOTO", noms_patients)
        self.assertIn("ANDRY", noms_patients)
        self.assertIn("Antananarivo", villes_neurologues)
        self.assertIn("Toamasina", villes_neurologues)


if __name__ == "__main__":
    unittest.main()
