import numpy as np


class SegmentTree:
    """
    Structure Segment Tree pour retrouver rapidement le maximum
    d'un signal sur un intervalle donne.

    Dans Vozongo, elle sert a trouver les pics d'amplitude EEG par fenetre.
    """

    def __init__(self, donnees):
        if donnees is None or len(donnees) == 0:
            raise ValueError("Le SegmentTree doit recevoir une liste non vide.")

        self.n = len(donnees)
        self.arbre = [0] * (2 * self.n)

        for indice, valeur in enumerate(donnees):
            self.arbre[self.n + indice] = valeur

        for indice in range(self.n - 1, 0, -1):
            self.arbre[indice] = max(
                self.arbre[2 * indice],
                self.arbre[2 * indice + 1],
            )

    def query_max(self, gauche, droite):
        """
        Retourne le maximum entre les indices gauche et droite inclus.
        Nom conserve pour rester proche du code visible dans le document.
        """
        if gauche < 0 or droite >= self.n or gauche > droite:
            raise ValueError("Intervalle invalide pour la requete SegmentTree.")

        gauche += self.n
        droite += self.n
        resultat = float("-inf")

        while gauche <= droite:
            if gauche % 2 == 1:
                resultat = max(resultat, self.arbre[gauche])
                gauche += 1

            if droite % 2 == 0:
                resultat = max(resultat, self.arbre[droite])
                droite -= 1

            gauche //= 2
            droite //= 2

        return resultat

    def requete_max(self, gauche, droite):
        """
        Alias francais garde pour rendre le code plus lisible.
        """
        return self.query_max(gauche, droite)


def analyser_signal(signal, fs=500):
    """
    Analyse un signal EEG et retourne:
    - un score de severite entre 0 et 100
    - la liste des pics detectes par fenetre

    La logique suit le document:
    valeur absolue du signal, decoupage en fenetres, detection des pics,
    puis calcul d'un score avec pic maximum, moyenne et variation.
    """
    if signal is None:
        raise ValueError("Le signal EEG ne peut pas etre None.")

    donnees = np.asarray(signal, dtype=float)

    if donnees.size == 0:
        raise ValueError("Le signal EEG ne peut pas etre vide.")

    if np.isnan(donnees).any() or np.isinf(donnees).any():
        raise ValueError("Le signal EEG contient des valeurs invalides.")

    if fs <= 0:
        raise ValueError("La frequence d'echantillonnage doit etre positive.")

    donnees_absolues = (np.abs(donnees) * 1000).astype(int).tolist()

    arbre = SegmentTree(donnees_absolues)

    taille_fenetre = max(1, fs // 2)
    pas = max(1, taille_fenetre // 3)

    pics = []

    for debut in range(0, len(donnees_absolues) - taille_fenetre + 1, pas):
        fin = debut + taille_fenetre - 1
        pic = arbre.query_max(debut, fin)
        pics.append(pic)

    if not pics:
        pics.append(max(donnees_absolues))

    pic_max = max(pics)
    moyenne_pics = float(np.mean(pics))
    variation_pics = float(np.std(pics))

    score = 100 * (
        0.45 * min(pic_max / 3000, 1)
        + 0.35 * min(moyenne_pics / 1000, 1)
        + 0.20 * min(variation_pics / 800, 1)
    )

    score = min(score, 100)

    return round(score, 2), pics
