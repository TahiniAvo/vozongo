import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from modules.geographie.dijkstra import (
    GRAPHE_ROUTES_MADAGASCAR,
    dijkstra,
    reconstruire_chemin,
    suggerer_neurologues,
)


class TestDijkstraNeurologues(unittest.TestCase):

    def test_dijkstra_calcule_distance_fenerive_toamasina(self):
        distances, _ = dijkstra(GRAPHE_ROUTES_MADAGASCAR, "Fenerive-Est")

        self.assertEqual(distances["Toamasina"], 103)

    def test_dijkstra_calcule_distance_fenerive_antananarivo(self):
        distances, _ = dijkstra(GRAPHE_ROUTES_MADAGASCAR, "Fenerive-Est")

        self.assertEqual(distances["Antananarivo"], 473)

    def test_reconstruire_chemin_vers_antananarivo(self):
        distances, predecesseurs = dijkstra(
            GRAPHE_ROUTES_MADAGASCAR,
            "Fenerive-Est",
        )

        chemin = reconstruire_chemin(
            predecesseurs,
            "Fenerive-Est",
            "Antananarivo",
        )

        self.assertEqual(
            chemin,
            ["Fenerive-Est", "Toamasina", "Moramanga", "Antananarivo"],
        )
        self.assertEqual(distances["Antananarivo"], 473)

    def test_suggerer_neurologues_trie_par_distance(self):
        resultats = suggerer_neurologues("Fenerive-Est", rayon_km=900)

        self.assertGreaterEqual(len(resultats), 2)
        self.assertEqual(resultats[0]["ville"], "Toamasina")
        self.assertLessEqual(
            resultats[0]["distance_km"],
            resultats[1]["distance_km"],
        )

    def test_suggerer_neurologues_ignore_indisponibles(self):
        resultats = suggerer_neurologues("Antsirabe", rayon_km=500)
        villes = [neurologue["ville"] for neurologue in resultats]

        self.assertNotIn("Fianarantsoa", villes)

    def test_dijkstra_refuse_ville_inconnue(self):
        with self.assertRaises(ValueError):
            dijkstra(GRAPHE_ROUTES_MADAGASCAR, "Ville Inconnue")


if __name__ == "__main__":
    unittest.main()
