import heapq


GRAPHE_ROUTES_MADAGASCAR = {
    "Fenerive-Est": {
        "Toamasina": 103,
    },
    "Toamasina": {
        "Fenerive-Est": 103,
        "Moramanga": 254,
    },
    "Moramanga": {
        "Toamasina": 254,
        "Antananarivo": 116,
    },
    "Antananarivo": {
        "Moramanga": 116,
        "Antsirabe": 169,
        "Mahajanga": 571,
    },
    "Antsirabe": {
        "Antananarivo": 169,
        "Fianarantsoa": 240,
    },
    "Fianarantsoa": {
        "Antsirabe": 240,
    },
    "Antsiranana": {
        "Ambilobe": 138,
    },
    "Ambilobe": {
        "Antsiranana": 138,
        "Mahajanga": 536,
    },
    "Mahajanga": {
        "Ambilobe": 536,
        "Antananarivo": 571,
    },
}


NEUROLOGUES_DEMO = [
    {
        "nom": "Dr RAZAFY Noro",
        "ville": "Antananarivo",
        "contact": "034 00 000 01",
        "disponible": True,
    },
    {
        "nom": "Dr RABE Hery",
        "ville": "Toamasina",
        "contact": "034 00 000 02",
        "disponible": True,
    },
    {
        "nom": "Dr ANDRIAMASY Lova",
        "ville": "Fianarantsoa",
        "contact": "034 00 000 03",
        "disponible": False,
    },
    {
        "nom": "Dr RAKOTO Jean",
        "ville": "Mahajanga",
        "contact": "034 00 000 04",
        "disponible": True,
    },
]


def dijkstra(graphe, depart):
    """
    Calcule les plus courtes distances depuis une ville de depart.

    Le graphe est represente par un dictionnaire:
    {
        "VilleA": {"VilleB": distance},
        "VilleB": {"VilleA": distance}
    }

    Retourne:
    - distances: distance minimale vers chaque ville
    - predecesseurs: ville precedente pour reconstruire le chemin
    """
    if depart not in graphe:
        raise ValueError(f"Ville de depart inconnue: {depart}")

    distances = {ville: float("inf") for ville in graphe}
    predecesseurs = {ville: None for ville in graphe}

    distances[depart] = 0

    file_priorite = [(0, depart)]

    while file_priorite:
        distance_actuelle, ville_actuelle = heapq.heappop(file_priorite)

        if distance_actuelle > distances[ville_actuelle]:
            continue

        for ville_voisine, distance_route in graphe[ville_actuelle].items():
            nouvelle_distance = distance_actuelle + distance_route

            if nouvelle_distance < distances[ville_voisine]:
                distances[ville_voisine] = nouvelle_distance
                predecesseurs[ville_voisine] = ville_actuelle
                heapq.heappush(file_priorite, (nouvelle_distance, ville_voisine))

    return distances, predecesseurs


def reconstruire_chemin(predecesseurs, depart, arrivee):
    """
    Reconstruit le chemin obtenu apres Dijkstra.
    """
    if depart == arrivee:
        return [depart]

    chemin = []
    ville_courante = arrivee

    while ville_courante is not None:
        chemin.append(ville_courante)

        if ville_courante == depart:
            break

        ville_courante = predecesseurs.get(ville_courante)

    chemin.reverse()

    if not chemin or chemin[0] != depart:
        return []

    return chemin


def suggerer_neurologues(
    ville_depart,
    neurologues=None,
    rayon_km=900,
    graphe=None,
):
    """
    Suggere les neurologues disponibles les plus proches.

    Cette fonction reste locale et ne depend d'aucune API internet.
    Elle correspond au principe local-first du projet Vozongo.
    """
    if neurologues is None:
        neurologues = NEUROLOGUES_DEMO

    if graphe is None:
        graphe = GRAPHE_ROUTES_MADAGASCAR

    if rayon_km <= 0:
        raise ValueError("Le rayon de recherche doit etre strictement positif.")

    distances, predecesseurs = dijkstra(graphe, ville_depart)

    resultats = []

    for neurologue in neurologues:
        if not neurologue.get("disponible", False):
            continue

        ville_neurologue = neurologue.get("ville")

        if ville_neurologue not in distances:
            continue

        distance = distances[ville_neurologue]

        if distance == float("inf") or distance > rayon_km:
            continue

        chemin = reconstruire_chemin(
            predecesseurs,
            ville_depart,
            ville_neurologue,
        )

        resultats.append(
            {
                "nom": neurologue["nom"],
                "ville": ville_neurologue,
                "contact": neurologue["contact"],
                "distance_km": distance,
                "chemin": chemin,
            }
        )

    resultats.sort(key=lambda element: element["distance_km"])

    return resultats
