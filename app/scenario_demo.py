from datetime import datetime
from pathlib import Path
import sqlite3

from modules.analyse_eeg.eeg_synthetique import generer_eeg
from modules.analyse_eeg.segment_tree import analyser_signal
from modules.triage.triage_heap import classer
from modules.geographie.dijkstra import suggerer_neurologues
from app.export.export_pdf import exporter_pdf


RACINE_PROJET = Path(__file__).resolve().parents[1]
CHEMIN_BASE_DEFAUT = RACINE_PROJET / "donnees" / "vozongo.sqlite"


PATIENTS_DEMO = {
    "stable": {
        "id": 1,
        "nom": "RASOA Marie",
        "localisation": "Antananarivo",
        "contact": "034 00 000 10",
    },
    "modere": {
        "id": 3,
        "nom": "ANDRY Paul",
        "localisation": "Antsirabe",
        "contact": "034 00 000 12",
    },
    "urgent": {
        "id": 2,
        "nom": "RAKOTO Jean",
        "localisation": "Fenerive-Est",
        "contact": "034 00 000 11",
    },
}


NEUROLOGUES_DEMO_SQLITE = [
    {
        "id": 1,
        "nom": "Dr RAZAFY Noro",
        "ville": "Antananarivo",
        "contact": "034 00 000 01",
        "disponible": 1,
    },
    {
        "id": 2,
        "nom": "Dr RABE Hery",
        "ville": "Toamasina",
        "contact": "034 00 000 02",
        "disponible": 1,
    },
    {
        "id": 3,
        "nom": "Dr ANDRIAMASY Lova",
        "ville": "Fianarantsoa",
        "contact": "034 00 000 03",
        "disponible": 0,
    },
    {
        "id": 4,
        "nom": "Dr RAKOTO Jean",
        "ville": "Mahajanga",
        "contact": "034 00 000 04",
        "disponible": 1,
    },
]


def ouvrir_connexion(chemin_base=CHEMIN_BASE_DEFAUT):
    """
    Ouvre une connexion SQLite locale.
    """
    chemin = Path(chemin_base)
    chemin.parent.mkdir(parents=True, exist_ok=True)

    connexion = sqlite3.connect(chemin)
    connexion.row_factory = sqlite3.Row
    connexion.execute("PRAGMA foreign_keys = ON")

    return connexion


def creer_tables_minimales(connexion):
    """
    Cree les tables minimales si elles n'existent pas encore.

    Le fichier donnees/schema.sql reste la reference documentaire, mais cette
    fonction rend le scenario executable meme si la base n'a pas encore ete creee.
    """
    connexion.executescript(
        """
        CREATE TABLE IF NOT EXISTS patient (
            id INTEGER PRIMARY KEY,
            nom TEXT NOT NULL,
            localisation TEXT,
            contact TEXT
        );

        CREATE TABLE IF NOT EXISTS dossier_medical (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            motif_consultation TEXT,
            observations TEXT,
            date_creation TEXT,
            FOREIGN KEY (patient_id) REFERENCES patient(id)
        );

        CREATE TABLE IF NOT EXISTS analyse_eeg (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dossier_id INTEGER NOT NULL,
            score REAL NOT NULL,
            categorie TEXT NOT NULL,
            recommandation TEXT NOT NULL,
            resume_signal TEXT,
            nombre_pics INTEGER,
            date_analyse TEXT,
            FOREIGN KEY (dossier_id) REFERENCES dossier_medical(id)
        );

        CREATE TABLE IF NOT EXISTS neurologue (
            id INTEGER PRIMARY KEY,
            nom TEXT NOT NULL,
            ville TEXT,
            contact TEXT,
            disponible INTEGER DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS export_pdf (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            analyse_id INTEGER,
            chemin_fichier TEXT NOT NULL,
            date_generation TEXT,
            FOREIGN KEY (analyse_id) REFERENCES analyse_eeg(id)
        );
        """
    )

    connexion.commit()


def obtenir_colonnes(connexion, table):
    """
    Retourne les colonnes disponibles dans une table SQLite.
    """
    lignes = connexion.execute(f"PRAGMA table_info({table})").fetchall()
    return {ligne["name"] for ligne in lignes}


def inserer_ligne(connexion, table, valeurs, ignorer=False):
    """
    Insere une ligne en ne gardant que les colonnes reellement presentes.

    Cette fonction permet de rester compatible si le schema exact evolue
    legerement pendant la restructuration.
    """
    colonnes = obtenir_colonnes(connexion, table)
    donnees = {
        cle: valeur
        for cle, valeur in valeurs.items()
        if cle in colonnes
    }

    if not donnees:
        raise ValueError(f"Aucune colonne compatible pour la table {table}.")

    noms_colonnes = list(donnees.keys())
    marqueurs = ", ".join(["?"] * len(noms_colonnes))
    noms_sql = ", ".join(noms_colonnes)

    mode = "INSERT OR IGNORE" if ignorer else "INSERT"
    sql = f"{mode} INTO {table} ({noms_sql}) VALUES ({marqueurs})"

    curseur = connexion.execute(sql, [donnees[colonne] for colonne in noms_colonnes])
    connexion.commit()

    return curseur.lastrowid


def assurer_donnees_demo(connexion):
    """
    Insere les patients et neurologues de demonstration sans duplication.
    """
    for patient in PATIENTS_DEMO.values():
        inserer_ligne(
            connexion,
            "patient",
            {
                "id": patient["id"],
                "nom": patient["nom"],
                "localisation": patient["localisation"],
                "ville": patient["localisation"],
                "contact": patient["contact"],
                "date_creation": datetime.now().isoformat(timespec="seconds"),
            },
            ignorer=True,
        )

    for neurologue in NEUROLOGUES_DEMO_SQLITE:
        inserer_ligne(
            connexion,
            "neurologue",
            {
                "id": neurologue["id"],
                "nom": neurologue["nom"],
                "ville": neurologue["ville"],
                "localisation": neurologue["ville"],
                "contact": neurologue["contact"],
                "disponible": neurologue["disponible"],
            },
            ignorer=True,
        )


def obtenir_patient_demo(connexion, profil):
    """
    Recupere un patient de demo depuis SQLite.

    Si la ligne n'existe pas encore, elle est inseree par assurer_donnees_demo().
    """
    if profil not in PATIENTS_DEMO:
        raise ValueError("Profil invalide. Valeurs attendues: stable, modere, urgent.")

    patient_reference = PATIENTS_DEMO[profil]
    ligne = connexion.execute(
        "SELECT * FROM patient WHERE id = ?",
        (patient_reference["id"],),
    ).fetchone()

    if ligne is None:
        return patient_reference

    donnees = dict(ligne)

    return {
        "id": donnees.get("id", patient_reference["id"]),
        "nom": donnees.get("nom", patient_reference["nom"]),
        "localisation": donnees.get("localisation") or donnees.get("ville") or patient_reference["localisation"],
        "contact": donnees.get("contact", patient_reference["contact"]),
    }


def obtenir_ou_creer_dossier(connexion, patient_id):
    """
    Retourne le dernier dossier medical du patient ou en cree un nouveau.
    """
    ligne = connexion.execute(
        """
        SELECT id
        FROM dossier_medical
        WHERE patient_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (patient_id,),
    ).fetchone()

    if ligne is not None:
        return ligne["id"]

    return inserer_ligne(
        connexion,
        "dossier_medical",
        {
            "patient_id": patient_id,
            "motif_consultation": "Analyse EEG synthetique de demonstration",
            "raison_consultation": "Analyse EEG synthetique de demonstration",
            "observations": "Dossier cree automatiquement par le scenario SQLite.",
            "date_creation": datetime.now().isoformat(timespec="seconds"),
        },
        ignorer=False,
    )


def enregistrer_analyse(connexion, dossier_id, score, categorie, recommandation, pics):
    """
    Enregistre le resultat EEG dans la table analyse_eeg.
    """
    resume_signal = f"{len(pics)} pics detectes. Pic maximal: {max(pics) if pics else 0}."

    return inserer_ligne(
        connexion,
        "analyse_eeg",
        {
            "dossier_id": dossier_id,
            "score": score,
            "categorie": categorie,
            "recommandation": recommandation,
            "resume_signal": resume_signal,
            "nombre_pics": len(pics),
            "date_analyse": datetime.now().isoformat(timespec="seconds"),
        },
        ignorer=False,
    )


def enregistrer_export_pdf(connexion, analyse_id, chemin_pdf):
    """
    Enregistre le chemin du rapport PDF genere.

    Compatibilite schema:
    - certains schemas utilisent analyse_id;
    - certains schemas exigent aussi dossier_id en NOT NULL.
    On recupere donc dossier_id depuis analyse_eeg si analyse_id est fourni.
    """
    if not chemin_pdf:
        return None

    dossier_id = None

    if analyse_id is not None:
        ligne = connexion.execute(
            "SELECT dossier_id FROM analyse_eeg WHERE id = ?",
            (analyse_id,),
        ).fetchone()

        if ligne is not None:
            dossier_id = ligne["dossier_id"]

    return inserer_ligne(
        connexion,
        "export_pdf",
        {
            "analyse_id": analyse_id,
            "dossier_id": dossier_id,
            "chemin_fichier": str(chemin_pdf),
            "chemin": str(chemin_pdf),
            "chemin_pdf": str(chemin_pdf),
            "fichier_pdf": str(chemin_pdf),
            "date_generation": datetime.now().isoformat(timespec="seconds"),
        },
        ignorer=False,
    )



def recuperer_historique_patient(patient_id, chemin_base=CHEMIN_BASE_DEFAUT):
    """
    Recupere l'historique EEG d'un patient depuis SQLite.
    """
    connexion = ouvrir_connexion(chemin_base)

    try:
        creer_tables_minimales(connexion)

        colonnes_analyse = obtenir_colonnes(connexion, "analyse_eeg")

        date_expression = "a.date_analyse" if "date_analyse" in colonnes_analyse else "NULL"
        score_expression = "a.score" if "score" in colonnes_analyse else "NULL"
        categorie_expression = "a.categorie" if "categorie" in colonnes_analyse else "NULL"
        recommandation_expression = "a.recommandation" if "recommandation" in colonnes_analyse else "NULL"

        lignes = connexion.execute(
            f"""
            SELECT
                {date_expression} AS date_analyse,
                {score_expression} AS score,
                {categorie_expression} AS categorie,
                {recommandation_expression} AS recommandation
            FROM analyse_eeg a
            JOIN dossier_medical d ON d.id = a.dossier_id
            WHERE d.patient_id = ?
            ORDER BY a.id DESC
            """,
            (patient_id,),
        ).fetchall()

        return [dict(ligne) for ligne in lignes]

    finally:
        connexion.close()


def executer_pipeline(
    profil="urgent",
    creer_pdf=True,
    chemin_base=CHEMIN_BASE_DEFAUT,
    dossier_sortie="exports",
    enregistrer_sqlite=True,
):
    """
    Execute le scenario complet Vozongo en reliant maintenant SQLite au workflow.

    Flux:
    1. Initialiser la base SQLite.
    2. Charger le patient depuis SQLite.
    3. Generer un EEG synthetique.
    4. Analyser avec Segment Tree.
    5. Classer avec la logique de triage.
    6. Suggérer les neurologues avec Dijkstra.
    7. Enregistrer l'analyse dans SQLite.
    8. Exporter le PDF et enregistrer son chemin.
    9. Relire l'historique patient depuis SQLite.
    """
    connexion = ouvrir_connexion(chemin_base)

    try:
        creer_tables_minimales(connexion)
        assurer_donnees_demo(connexion)

        patient = obtenir_patient_demo(connexion, profil)
        dossier_id = obtenir_ou_creer_dossier(connexion, patient["id"])

        signal = generer_eeg(
            profil=profil,
            duree=3,
            fs=500,
            graine=42,
        )

        score, pics = analyser_signal(signal, fs=500)
        categorie, recommandation = classer(score)

        neurologues = []

        if categorie in ("URGENT", "MODÉRÉ"):
            neurologues = suggerer_neurologues(
                ville_depart=patient["localisation"],
                rayon_km=900,
            )

        analyse_id = None
        export_id = None

        if enregistrer_sqlite:
            analyse_id = enregistrer_analyse(
                connexion,
                dossier_id,
                score,
                categorie,
                recommandation,
                pics,
            )

        chemin_pdf = None

        if creer_pdf:
            chemin_pdf = exporter_pdf(
                patient=patient,
                score=score,
                categorie=categorie,
                recommandation=recommandation,
                neurologues=neurologues,
                dossier_sortie=dossier_sortie,
                note="Scenario de demonstration genere automatiquement.",
            )

            if enregistrer_sqlite and analyse_id is not None:
                export_id = enregistrer_export_pdf(connexion, analyse_id, chemin_pdf)

        historique = recuperer_historique_patient(patient["id"], chemin_base)

        return {
            "patient": patient,
            "profil": profil,
            "score": score,
            "categorie": categorie,
            "recommandation": recommandation,
            "nombre_pics": len(pics),
            "neurologues": neurologues,
            "chemin_pdf": chemin_pdf,
            "chemin_base": str(Path(chemin_base)),
            "dossier_id": dossier_id,
            "analyse_id": analyse_id,
            "export_id": export_id,
            "historique": historique,
        }

    finally:
        connexion.close()


def afficher_resultat(resultat):
    """
    Affiche le resultat du pipeline dans le terminal.
    """
    patient = resultat["patient"]

    print("=" * 60)
    print("VOZONGO 2035 - SCENARIO DE DEMONSTRATION")
    print("=" * 60)
    print(f"Patient       : {patient['nom']}")
    print(f"Localisation  : {patient['localisation']}")
    print(f"Profil EEG    : {resultat['profil']}")
    print(f"Score         : {resultat['score']} / 100")
    print(f"Categorie     : {resultat['categorie']}")
    print(f"Recommandation: {resultat['recommandation']}")
    print(f"Pics detectes : {resultat['nombre_pics']}")
    print(f"Dossier SQLite: {resultat.get('dossier_id')}")
    print(f"Analyse SQLite: {resultat.get('analyse_id')}")
    print(f"Historique    : {len(resultat.get('historique', []))} analyse(s)")

    print("-" * 60)
    print("Neurologues suggeres")

    if resultat["neurologues"]:
        for neurologue in resultat["neurologues"]:
            print(
                f"- {neurologue['nom']} | "
                f"{neurologue['ville']} | "
                f"{neurologue['distance_km']} km | "
                f"{neurologue['contact']}"
            )
    else:
        print("Aucune suggestion affichee pour ce cas.")

    print("-" * 60)

    if resultat["chemin_pdf"]:
        print(f"PDF genere    : {Path(resultat['chemin_pdf']).resolve()}")
    else:
        print("PDF genere    : Non demande")

    print(f"Base SQLite   : {Path(resultat['chemin_base']).resolve()}")
    print("=" * 60)


if __name__ == "__main__":
    resultat_demo = executer_pipeline(profil="urgent", creer_pdf=True)
    afficher_resultat(resultat_demo)
