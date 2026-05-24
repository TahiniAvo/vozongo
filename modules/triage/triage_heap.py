import heapq
from itertools import count


def classer(score):
    """
    Transforme un score de severite en categorie de triage.

    Seuils conserves selon le document:
    - score >= 65 : URGENT
    - score >= 35 : MODERE
    - sinon       : STABLE
    """
    if score is None:
        raise ValueError("Le score ne peut pas etre None.")

    score = float(score)

    if score < 0 or score > 100:
        raise ValueError("Le score doit etre compris entre 0 et 100.")

    if score >= 65:
        return (
            "URGENT",
            "Consultation specialisee recommandee dans les 48 heures."
        )

    if score >= 35:
        return (
            "MODÉRÉ",
            "Consultation specialisee recommandee dans les 2 semaines."
        )

    return (
        "STABLE",
        "Suivi local preventif recommande toutes les 4 semaines."
    )


class TriageHeap:
    """
    File de priorite basee sur un Binary Heap.

    Python utilise naturellement un tas minimum avec heapq.
    Pour obtenir un comportement de tas maximum, on insere le score en negatif.
    Ainsi, le score le plus eleve sort en premier.
    """

    def __init__(self):
        self.file = []
        self.compteur = count()

    def ajouter(self, patient, score):
        """
        Ajoute un patient dans la file de triage.

        Le compteur conserve un ordre stable si deux patients ont le meme score.
        """
        if patient is None:
            raise ValueError("Le patient ne peut pas etre None.")

        score = float(score)

        if score < 0 or score > 100:
            raise ValueError("Le score doit etre compris entre 0 et 100.")

        ordre_arrivee = next(self.compteur)
        categorie, recommandation = classer(score)

        element = (
            -score,
            ordre_arrivee,
            {
                "patient": patient,
                "score": score,
                "categorie": categorie,
                "recommandation": recommandation,
            },
        )

        heapq.heappush(self.file, element)

    def suivant(self):
        """
        Retire et retourne le patient prioritaire.

        Retourne None si la file est vide.
        """
        if self.est_vide():
            return None

        _, _, donnees_patient = heapq.heappop(self.file)
        return donnees_patient

    def est_vide(self):
        """
        Indique si la file de triage est vide.
        """
        return len(self.file) == 0

    def taille(self):
        """
        Retourne le nombre de patients en attente.
        """
        return len(self.file)
