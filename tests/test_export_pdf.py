import tempfile
import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.export.export_pdf import exporter_pdf


class TestExportPDF(unittest.TestCase):

    def test_exporter_pdf_cree_un_fichier_pdf(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            patient = {
                "id": 1,
                "nom": "RAKOTO Jean",
                "localisation": "Fenerive-Est",
                "contact": "034 00 000 10",
            }

            neurologues = [
                {
                    "nom": "Dr RABE Hery",
                    "ville": "Toamasina",
                    "contact": "034 00 000 02",
                    "distance_km": 103,
                    "chemin": ["Fenerive-Est", "Toamasina"],
                }
            ]

            chemin_pdf = exporter_pdf(
                patient=patient,
                score=82.5,
                categorie="URGENT",
                recommandation="Consultation specialisee recommandee dans les 48 heures.",
                neurologues=neurologues,
                dossier_sortie=dossier_temporaire,
                note="Convulsions observees.",
            )

            fichier = Path(chemin_pdf)

            self.assertTrue(fichier.exists())
            self.assertEqual(fichier.suffix, ".pdf")
            self.assertGreater(fichier.stat().st_size, 1000)

            contenu = fichier.read_bytes()
            self.assertTrue(contenu.startswith(b"%PDF"))
            self.assertIn(b"VOZONGO 2035", contenu)
            self.assertIn(b"RAKOTO Jean", contenu)
            self.assertIn(b"URGENT", contenu)

    def test_exporter_pdf_refuse_score_invalide(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            patient = {
                "id": 2,
                "nom": "RASOA Marie",
                "localisation": "Antananarivo",
            }

            with self.assertRaises(ValueError):
                exporter_pdf(
                    patient=patient,
                    score=150,
                    categorie="URGENT",
                    recommandation="Consultation rapide.",
                    dossier_sortie=dossier_temporaire,
                )

    def test_exporter_pdf_fonctionne_sans_neurologue(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            patient = {
                "id": 3,
                "nom": "RASOA Marie",
                "localisation": "Antananarivo",
            }

            chemin_pdf = exporter_pdf(
                patient=patient,
                score=22,
                categorie="STABLE",
                recommandation="Suivi local preventif recommande toutes les 4 semaines.",
                neurologues=[],
                dossier_sortie=dossier_temporaire,
            )

            self.assertTrue(Path(chemin_pdf).exists())


if __name__ == "__main__":
    unittest.main()
