def construire_table_mauvais_caractere(motif):
    """
    Construit la table de decalage de Boyer-Moore.
    Cette version utilise la regle du mauvais caractere.
    """
    table = {}

    for indice, caractere in enumerate(motif):
        table[caractere] = indice

    return table


def boyer_moore(texte, motif):
    """
    Recherche toutes les positions d'un motif dans un texte.

    Retourne la liste des indices ou le motif commence.
    """
    if texte is None or motif is None:
        raise ValueError("Le texte et le motif sont obligatoires.")

    texte = str(texte)
    motif = str(motif)

    if motif == "":
        return []

    taille_texte = len(texte)
    taille_motif = len(motif)

    if taille_motif > taille_texte:
        return []

    table = construire_table_mauvais_caractere(motif)
    positions = []

    decalage = 0

    while decalage <= taille_texte - taille_motif:
        indice_motif = taille_motif - 1

        while indice_motif >= 0 and motif[indice_motif] == texte[decalage + indice_motif]:
            indice_motif -= 1

        if indice_motif < 0:
            positions.append(decalage)
            decalage += taille_motif if taille_motif > 0 else 1
        else:
            caractere_texte = texte[decalage + indice_motif]
            dernier_indice = table.get(caractere_texte, -1)
            decalage += max(1, indice_motif - dernier_indice)

    return positions


def rechercher_boyer_moore(texte, motif):
    """
    Alias explicite pour rendre l'appel plus lisible dans le projet.
    """
    return boyer_moore(texte, motif)
