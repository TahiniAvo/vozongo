import unittest
import sys
from pathlib import Path

import numpy as np


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from modules.analyse_eeg.eeg_synthetique import generer_eeg
from modules.analyse_eeg.segment_tree import SegmentTree, analyser_signal


class TestAnalyseEEG(unittest.TestCase):

    def test_generer_eeg_produit_la_bonne_taille(self):
        signal = generer_eeg(profil="stable", duree=3, fs=500, graine=42)

        self.assertEqual(len(signal), 1500)

    def test_generer_eeg_est_reproductible_avec_une_graine(self):
        signal_1 = generer_eeg(profil="modere", duree=3, fs=500, graine=123)
        signal_2 = generer_eeg(profil="modere", duree=3, fs=500, graine=123)

        self.assertTrue(np.allclose(signal_1, signal_2))

    def test_generer_eeg_refuse_un_profil_inconnu(self):
        with self.assertRaises(ValueError):
            generer_eeg(profil="grave", duree=3, fs=500)

    def test_segment_tree_retourne_le_maximum_sur_intervalle(self):
        donnees = [3, 1, 9, 4, 8, 2]
        arbre = SegmentTree(donnees)

        self.assertEqual(arbre.query_max(1, 3), 9)
        self.assertEqual(arbre.requete_max(3, 5), 8)

    def test_signal_stable_donne_score_stable(self):
        signal = generer_eeg(profil="stable", duree=3, fs=500, graine=42)
        score, pics = analyser_signal(signal, fs=500)

        self.assertLess(score, 35)
        self.assertGreater(len(pics), 0)

    def test_signal_modere_donne_score_modere(self):
        signal = generer_eeg(profil="modere", duree=3, fs=500, graine=42)
        score, pics = analyser_signal(signal, fs=500)

        self.assertGreaterEqual(score, 35)
        self.assertLess(score, 65)
        self.assertGreater(len(pics), 0)

    def test_signal_urgent_donne_score_urgent(self):
        signal = generer_eeg(profil="urgent", duree=3, fs=500, graine=42)
        score, pics = analyser_signal(signal, fs=500)

        self.assertGreaterEqual(score, 65)
        self.assertLessEqual(score, 100)
        self.assertGreater(len(pics), 0)


if __name__ == "__main__":
    unittest.main()
