from pathlib import Path
import json
import random
import time
import tracemalloc

from modules.analyse_eeg.segment_tree import SegmentTree
from modules.triage.triage_heap import TriageHeap
from modules.geographie.dijkstra import dijkstra, GRAPHE_ROUTES_MADAGASCAR
from modules.recherche.trie import Trie
from modules.recherche.table_hachage import TableHachage
from modules.recherche.boyer_moore import boyer_moore


RACINE_PROJET = Path(__file__).resolve().parents[1]
CHEMIN_RAPPORT = RACINE_PROJET / "docs" / "BENCHMARK_BASELINE_OPTIMISE.md"
CHEMIN_JSON = RACINE_PROJET / "donnees" / "resultats_benchmark.json"


def mesurer_execution(nom, fonction, repetitions=5):
    """
    Mesure le temps moyen et le pic memoire d'une fonction.

    Le but n'est pas d'obtenir une valeur universelle, mais de produire
    un protocole reproductible baseline vs optimise.
    """
    durees = []

    tracemalloc.start()

    for _ in range(repetitions):
        debut = time.perf_counter()
        fonction()
        fin = time.perf_counter()
        durees.append(fin - debut)

    _, memoire_pic = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "nom": nom,
        "temps_moyen_ms": round((sum(durees) / len(durees)) * 1000, 4),
        "memoire_pic_kio": round(memoire_pic / 1024, 4),
    }


def maximum_fenetres_naif(donnees, taille_fenetre, pas):
    """
    Baseline EEG : scan complet de chaque fenetre.
    """
    resultats = []

    for debut in range(0, len(donnees) - taille_fenetre + 1, pas):
        fin = debut + taille_fenetre
        resultats.append(max(donnees[debut:fin]))

    return resultats


def maximum_fenetres_segment_tree(donnees, taille_fenetre, pas):
    """
    Version optimisee EEG : Segment Tree + requetes d'intervalles.
    """
    arbre = SegmentTree(donnees)
    resultats = []

    for debut in range(0, len(donnees) - taille_fenetre + 1, pas):
        fin = debut + taille_fenetre - 1
        resultats.append(arbre.query_max(debut, fin))

    return resultats


def triage_naif(patients):
    """
    Baseline triage : retrier toute la liste a chaque extraction.
    """
    file_attente = list(patients)
    ordre = []

    while file_attente:
        file_attente.sort(key=lambda patient: patient["score"], reverse=True)
        ordre.append(file_attente.pop(0)["nom"])

    return ordre


def triage_avec_heap(patients):
    """
    Version optimisee triage : Binary Heap.
    """
    file_triage = TriageHeap()

    for patient in patients:
        file_triage.ajouter(patient["nom"], patient["score"])

    ordre = []

    while not file_triage.est_vide():
        ordre.append(file_triage.suivant()["patient"])

    return ordre


def distances_naives(graphe, depart):
    """
    Baseline geographie : relaxation naive de toutes les aretes.
    """
    distances = {ville: float("inf") for ville in graphe}
    distances[depart] = 0

    for _ in range(len(graphe) - 1):
        for ville, voisins in graphe.items():
            for voisin, distance_route in voisins.items():
                nouvelle_distance = distances[ville] + distance_route

                if nouvelle_distance < distances[voisin]:
                    distances[voisin] = nouvelle_distance

    return distances


def recherche_prefixe_naive(patients, prefixe):
    """
    Baseline recherche : scan lineaire des noms.
    """
    prefixe = prefixe.lower()

    return [
        patient
        for patient in patients
        if patient["nom"].lower().startswith(prefixe)
    ]


def recherche_prefixe_trie(patients, prefixe):
    """
    Version optimisee recherche : Trie.
    """
    arbre = Trie()

    for patient in patients:
        arbre.ajouter(patient["nom"], patient)

    return arbre.rechercher_prefixe(prefixe)


def recherche_identifiant_naive(dossiers, identifiants):
    """
    Baseline acces dossier : recherche lineaire.
    """
    resultats = []

    for identifiant in identifiants:
        dossier_trouve = None

        for dossier in dossiers:
            if dossier["id"] == identifiant:
                dossier_trouve = dossier
                break

        resultats.append(dossier_trouve)

    return resultats


def recherche_identifiant_hachage(dossiers, identifiants):
    """
    Version optimisee acces dossier : Table de Hachage.
    """
    table = TableHachage()

    for dossier in dossiers:
        table.ajouter(dossier["id"], dossier)

    return [
        table.obtenir(identifiant)
        for identifiant in identifiants
    ]


def recherche_texte_naive(texte, motif):
    """
    Baseline recherche texte : comparaison directe a chaque position.
    """
    positions = []
    taille_texte = len(texte)
    taille_motif = len(motif)

    for indice in range(taille_texte - taille_motif + 1):
        if texte[indice:indice + taille_motif] == motif:
            positions.append(indice)

    return positions


def generer_donnees():
    """
    Genere des donnees deterministes pour comparer les versions.
    """
    random.seed(2035)

    signal = [
        random.randint(0, 4000)
        for _ in range(8000)
    ]

    patients_triage = [
        {
            "nom": f"Patient {indice}",
            "score": random.uniform(0, 100),
        }
        for indice in range(900)
    ]

    noms = [
        "RASOA Marie",
        "RAKOTO Jean",
        "RABE Clara",
        "ANDRIA Lova",
        "RANDRIA Hery",
        "RAKOTONIRINA Paul",
        "ANDRIAMANANTENA Zo",
        "RANAIVO Lala",
    ]

    patients_recherche = [
        {
            "id": indice,
            "nom": random.choice(noms) + f" {indice}",
        }
        for indice in range(2500)
    ]

    dossiers = [
        {
            "id": indice,
            "patient": f"Patient {indice}",
            "categorie": random.choice(["STABLE", "MODÉRÉ", "URGENT"]),
        }
        for indice in range(6000)
    ]

    identifiants = [
        random.randint(0, 5999)
        for _ in range(1200)
    ]

    note_clinique = (
        "patient stable sans signe urgent. "
        "convulsions observees pendant la nuit. "
        "maux de tete persistants. "
        "orientation neurologique si aggravation. "
    ) * 1200

    return {
        "signal": signal,
        "patients_triage": patients_triage,
        "patients_recherche": patients_recherche,
        "dossiers": dossiers,
        "identifiants": identifiants,
        "note_clinique": note_clinique.lower(),
    }


def calculer_gain(resultat_baseline, resultat_optimise):
    """
    Calcule le rapport temps baseline / temps optimise.
    """
    temps_baseline = resultat_baseline["temps_moyen_ms"]
    temps_optimise = resultat_optimise["temps_moyen_ms"]

    if temps_optimise <= 0:
        return "inf"

    return round(temps_baseline / temps_optimise, 2)


def executer_benchmarks():
    """
    Execute les comparaisons baseline vs optimise.
    """
    donnees = generer_donnees()

    taille_fenetre = 250
    pas = 80

    comparaisons = [
        {
            "composant": "Segment Tree - pics EEG",
            "baseline": mesurer_execution(
                "Scan naif par fenetre",
                lambda: maximum_fenetres_naif(donnees["signal"], taille_fenetre, pas),
            ),
            "optimise": mesurer_execution(
                "SegmentTree query_max",
                lambda: maximum_fenetres_segment_tree(donnees["signal"], taille_fenetre, pas),
            ),
            "complexite_baseline": "O(k * w)",
            "complexite_optimisee": "O(n + k log n)",
        },
        {
            "composant": "Binary Heap - triage",
            "baseline": mesurer_execution(
                "Tri repete de la file",
                lambda: triage_naif(donnees["patients_triage"]),
            ),
            "optimise": mesurer_execution(
                "TriageHeap",
                lambda: triage_avec_heap(donnees["patients_triage"]),
            ),
            "complexite_baseline": "O(n² log n)",
            "complexite_optimisee": "O(n log n)",
        },
        {
            "composant": "Dijkstra - neurologues",
            "baseline": mesurer_execution(
                "Relaxation naive",
                lambda: distances_naives(GRAPHE_ROUTES_MADAGASCAR, "Fenerive-Est"),
                repetitions=20,
            ),
            "optimise": mesurer_execution(
                "Dijkstra avec file de priorite",
                lambda: dijkstra(GRAPHE_ROUTES_MADAGASCAR, "Fenerive-Est"),
                repetitions=20,
            ),
            "complexite_baseline": "O(V * E)",
            "complexite_optimisee": "O((V + E) log V)",
        },
        {
            "composant": "Trie - recherche prefixe",
            "baseline": mesurer_execution(
                "Scan lineaire startswith",
                lambda: recherche_prefixe_naive(donnees["patients_recherche"], "RA"),
            ),
            "optimise": mesurer_execution(
                "Trie rechercher_prefixe",
                lambda: recherche_prefixe_trie(donnees["patients_recherche"], "RA"),
            ),
            "complexite_baseline": "O(n * m)",
            "complexite_optimisee": "O(p + r)",
        },
        {
            "composant": "Hash Table - acces dossier",
            "baseline": mesurer_execution(
                "Recherche lineaire",
                lambda: recherche_identifiant_naive(donnees["dossiers"], donnees["identifiants"]),
            ),
            "optimise": mesurer_execution(
                "TableHachage",
                lambda: recherche_identifiant_hachage(donnees["dossiers"], donnees["identifiants"]),
            ),
            "complexite_baseline": "O(n)",
            "complexite_optimisee": "O(1) moyen",
        },
        {
            "composant": "Boyer-Moore - recherche texte",
            "baseline": mesurer_execution(
                "Recherche naive",
                lambda: recherche_texte_naive(donnees["note_clinique"], "convulsions"),
            ),
            "optimise": mesurer_execution(
                "Boyer-Moore",
                lambda: boyer_moore(donnees["note_clinique"], "convulsions"),
            ),
            "complexite_baseline": "O(n * m)",
            "complexite_optimisee": "Sous-lineaire en pratique",
        },
    ]

    for comparaison in comparaisons:
        comparaison["gain_vitesse"] = calculer_gain(
            comparaison["baseline"],
            comparaison["optimise"],
        )

    return comparaisons


def generer_rapport(comparaisons):
    """
    Genere le rapport Markdown et le fichier JSON des resultats.
    """
    CHEMIN_RAPPORT.parent.mkdir(parents=True, exist_ok=True)
    CHEMIN_JSON.parent.mkdir(parents=True, exist_ok=True)

    lignes = [
        "# Benchmark baseline vs optimisé - Vozongo 2035",
        "",
        "Ce rapport répond à l'exigence d'optimisation mesurée : baseline vs version optimisée.",
        "",
        "Les mesures utilisent `time.perf_counter()` pour le temps et `tracemalloc` pour le pic mémoire.",
        "",
        "## Tableau de synthèse",
        "",
        "| Composant | Baseline | Optimisé | Temps baseline (ms) | Temps optimisé (ms) | Gain | Mémoire baseline (Kio) | Mémoire optimisée (Kio) | Complexité baseline | Complexité optimisée |",
        "|---|---|---|---:|---:|---:|---:|---:|---|---|",
    ]

    for comparaison in comparaisons:
        lignes.append(
            "| {composant} | {baseline_nom} | {optimise_nom} | {baseline_temps} | {optimise_temps} | {gain}x | {baseline_memoire} | {optimise_memoire} | {complexite_baseline} | {complexite_optimisee} |".format(
                composant=comparaison["composant"],
                baseline_nom=comparaison["baseline"]["nom"],
                optimise_nom=comparaison["optimise"]["nom"],
                baseline_temps=comparaison["baseline"]["temps_moyen_ms"],
                optimise_temps=comparaison["optimise"]["temps_moyen_ms"],
                gain=comparaison["gain_vitesse"],
                baseline_memoire=comparaison["baseline"]["memoire_pic_kio"],
                optimise_memoire=comparaison["optimise"]["memoire_pic_kio"],
                complexite_baseline=comparaison["complexite_baseline"],
                complexite_optimisee=comparaison["complexite_optimisee"],
            )
        )

    lignes.extend([
        "",
        "## Interprétation",
        "",
        "- Le Segment Tree évite de recalculer le maximum de chaque fenêtre par scan complet.",
        "- Le Binary Heap évite de retrier toute la file de patients à chaque extraction.",
        "- Dijkstra évite une relaxation naïve répétée sur tout le graphe.",
        "- Le Trie structure la recherche par préfixe au lieu de parcourir tous les noms.",
        "- La Table de Hachage permet un accès direct moyen en O(1).",
        "- Boyer-Moore réduit le nombre de comparaisons en sautant des positions.",
        "",
        "## Limite",
        "",
        "Les mesures dépendent de la machine et de la taille des jeux de données. Le but est de prouver le protocole de comparaison et la compréhension des complexités.",
        "",
    ])

    CHEMIN_RAPPORT.write_text("\n".join(lignes), encoding="utf-8")
    CHEMIN_JSON.write_text(json.dumps(comparaisons, ensure_ascii=False, indent=4), encoding="utf-8")

    return CHEMIN_RAPPORT


def main():
    comparaisons = executer_benchmarks()
    chemin_rapport = generer_rapport(comparaisons)

    print("=" * 60)
    print("BENCHMARK BASELINE VS OPTIMISE - VOZONGO 2035")
    print("=" * 60)

    for comparaison in comparaisons:
        print(
            f"{comparaison['composant']} : "
            f"{comparaison['baseline']['temps_moyen_ms']} ms -> "
            f"{comparaison['optimise']['temps_moyen_ms']} ms "
            f"(gain x{comparaison['gain_vitesse']})"
        )

    print("=" * 60)
    print(f"Rapport genere : {chemin_rapport}")
    print(f"JSON genere    : {CHEMIN_JSON}")


if __name__ == "__main__":
    main()
