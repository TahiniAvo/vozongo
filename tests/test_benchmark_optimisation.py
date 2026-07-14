import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from app.benchmark_optimisation import executer_benchmarks, generer_rapport


class TestBenchmarkOptimisation(unittest.TestCase):

    def test_benchmark_genere_six_comparaisons(self):
        comparaisons = executer_benchmarks()

        self.assertEqual(len(comparaisons), 6)

        composants = [
            comparaison["composant"]
            for comparaison in comparaisons
        ]

        self.assertIn("Segment Tree - pics EEG", composants)
        self.assertIn("Binary Heap - triage", composants)
        self.assertIn("Dijkstra - neurologues", composants)
        self.assertIn("Trie - recherche prefixe", composants)
        self.assertIn("Hash Table - acces dossier", composants)
        self.assertIn("Boyer-Moore - recherche texte", composants)

        for comparaison in comparaisons:
            self.assertIn("baseline", comparaison)
            self.assertIn("optimise", comparaison)
            self.assertIn("gain_vitesse", comparaison)
            self.assertGreaterEqual(comparaison["baseline"]["temps_moyen_ms"], 0)
            self.assertGreaterEqual(comparaison["optimise"]["temps_moyen_ms"], 0)

    def test_rapport_benchmark_est_genere(self):
        comparaisons = executer_benchmarks()
        chemin_rapport = generer_rapport(comparaisons)

        self.assertTrue(chemin_rapport.exists())

        contenu = chemin_rapport.read_text(encoding="utf-8")

        self.assertIn("Benchmark baseline vs optimisé", contenu)
        self.assertIn("Segment Tree", contenu)
        self.assertIn("Binary Heap", contenu)
        self.assertIn("Boyer-Moore", contenu)
        self.assertIn("Tableau de synthèse", contenu)


if __name__ == "__main__":
    unittest.main()
