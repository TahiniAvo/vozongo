class TableHachage:
    """
    Table de hachage simple pour acces direct aux dossiers par identifiant.

    En Python, dict est deja une table de hachage efficace.
    Cette classe l'encapsule pour rendre le choix algorithmique visible.
    """

    def __init__(self):
        self.donnees = {}

    def ajouter(self, identifiant, dossier):
        if identifiant is None:
            raise ValueError("L'identifiant ne peut pas etre None.")

        self.donnees[identifiant] = dossier

    def obtenir(self, identifiant):
        return self.donnees.get(identifiant)

    def supprimer(self, identifiant):
        if identifiant in self.donnees:
            del self.donnees[identifiant]
            return True

        return False

    def contient(self, identifiant):
        return identifiant in self.donnees

    def taille(self):
        return len(self.donnees)


HashTable = TableHachage
