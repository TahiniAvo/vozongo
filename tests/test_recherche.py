import unittest
import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]

if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))


from modules.recherche.trie import Trie
from modules.recherche.table_hachage import TableHachage, HashTable
from modules.recherche.boyer_moore import boyer_moore, rechercher_boyer_moore


class TestRecherche(unittest.TestCase):

    def test_trie_recherche_par_prefixe(self):
        trie = Trie()

        patient_1 = {"id": 1, "nom": "RASOA Marie"}
        patient_2 = {"id": 2, "nom": "RAKOTO Jean"}
        patient_3 = {"id": 3, "nom": "ANDRY Paul"}

        trie.ajouter(patient_1["nom"], patient_1)
        trie.ajouter(patient_2["nom"], patient_2)
        trie.ajouter(patient_3["nom"], patient_3)

        resultats = trie.rechercher_prefixe("RA")
        noms = [patient["nom"] for patient in resultats]

        self.assertIn("RASOA Marie", noms)
        self.assertIn("RAKOTO Jean", noms)
        self.assertNotIn("ANDRY Paul", noms)

    def test_trie_retourne_liste_vide_si_aucun_resultat(self):
        trie = Trie()
        trie.ajouter("RASOA Marie", {"id": 1, "nom": "RASOA Marie"})

        self.assertEqual(trie.rechercher_prefixe("ZZ"), [])

    def test_table_hachage_acces_direct_par_id(self):
        table = TableHachage()

        dossier = {
            "id": 10,
            "patient": "RAKOTO Jean",
            "categorie": "URGENT",
        }

        table.ajouter(10, dossier)

        self.assertTrue(table.contient(10))
        self.assertEqual(table.obtenir(10)["patient"], "RAKOTO Jean")
        self.assertEqual(table.taille(), 1)

    def test_hash_table_alias_fonctionne(self):
        table = HashTable()
        table.ajouter("P001", {"nom": "RASOA Marie"})

        self.assertEqual(table.obtenir("P001")["nom"], "RASOA Marie")

    def test_table_hachage_supprimer(self):
        table = TableHachage()
        table.ajouter(1, {"nom": "ANDRY Paul"})

        self.assertTrue(table.supprimer(1))
        self.assertFalse(table.contient(1))
        self.assertFalse(table.supprimer(1))

    def test_boyer_moore_trouve_motif_dans_note(self):
        note = "Patient avec convulsions et maux de tete persistants."
        positions = boyer_moore(note.lower(), "convulsions")

        self.assertEqual(positions, [13])

    def test_boyer_moore_retourne_liste_vide_si_absent(self):
        note = "Patient stable sans signe urgent."
        positions = rechercher_boyer_moore(note.lower(), "convulsions")

        self.assertEqual(positions, [])


if __name__ == "__main__":
    unittest.main()
