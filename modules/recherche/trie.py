class NoeudTrie:
    """
    Noeud interne du Trie.
    Chaque noeud contient ses enfants et les patients termines a ce niveau.
    """

    def __init__(self):
        self.enfants = {}
        self.patients = []


class Trie:
    """
    Trie pour rechercher rapidement les patients par prefixe de nom.

    Exemple:
    - "RA" peut retrouver RASOA Marie et RAKOTO Jean.
    """

    def __init__(self):
        self.racine = NoeudTrie()

    def ajouter(self, nom, patient):
        if not nom:
            raise ValueError("Le nom ne peut pas etre vide.")

        noeud = self.racine
        nom_normalise = self._normaliser(nom)

        for caractere in nom_normalise:
            if caractere not in noeud.enfants:
                noeud.enfants[caractere] = NoeudTrie()

            noeud = noeud.enfants[caractere]

        noeud.patients.append(patient)

    def rechercher_prefixe(self, prefixe):
        if prefixe is None:
            raise ValueError("Le prefixe ne peut pas etre None.")

        noeud = self.racine
        prefixe_normalise = self._normaliser(prefixe)

        for caractere in prefixe_normalise:
            if caractere not in noeud.enfants:
                return []

            noeud = noeud.enfants[caractere]

        return self._collecter_patients(noeud)

    def _collecter_patients(self, noeud):
        resultats = list(noeud.patients)

        for enfant in noeud.enfants.values():
            resultats.extend(self._collecter_patients(enfant))

        return resultats

    def _normaliser(self, texte):
        return str(texte).strip().lower()
