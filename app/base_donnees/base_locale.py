"""Gestion de la base SQLite locale de Vozongo 2035.

Ce module correspond à la partie "Base locale SQLite" du document soumis.
Il conserve les tables visibles dans le rapport : patient, dossier_medical,
analyse_eeg, neurologue et export_pdf.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any


RACINE_PROJET = Path(__file__).resolve().parents[2]
CHEMIN_BASE_DEFAUT = RACINE_PROJET / "donnees" / "vozongo.sqlite"
CHEMIN_SCHEMA = Path(__file__).resolve().parents[2] / "donnees" / "schema.sql"


class ConnexionSQLiteVozongo(sqlite3.Connection):
    """Connexion SQLite qui se ferme vraiment a la sortie du bloc with.

    Sous Windows, un fichier SQLite temporaire ne peut pas etre supprime
    si la connexion est encore ouverte. Cette classe force la fermeture.
    """

    def __exit__(self, type_exception, valeur_exception, trace):
        try:
            return super().__exit__(type_exception, valeur_exception, trace)
        finally:
            self.close()



def obtenir_connexion(chemin_base: str | Path = CHEMIN_BASE_DEFAUT) -> sqlite3.Connection:
    """Ouvre une connexion SQLite avec les clés étrangères activées."""
    chemin = Path(chemin_base)
    chemin.parent.mkdir(parents=True, exist_ok=True)

    connexion = sqlite3.connect(chemin, factory=ConnexionSQLiteVozongo)
    connexion.row_factory = sqlite3.Row
    connexion.execute("PRAGMA foreign_keys = ON")
    return connexion


def initialiser_base(chemin_base: str | Path = CHEMIN_BASE_DEFAUT) -> Path:
    """Crée les tables SQLite à partir du fichier schema.sql."""
    chemin = Path(chemin_base)

    with obtenir_connexion(chemin) as connexion:
        schema = CHEMIN_SCHEMA.read_text(encoding="utf-8")
        connexion.executescript(schema)
        connexion.commit()

    return chemin


def ligne_vers_dictionnaire(ligne: sqlite3.Row | None) -> dict[str, Any] | None:
    """Convertit une ligne SQLite en dictionnaire Python."""
    if ligne is None:
        return None
    return dict(ligne)


def ajouter_patient(
    connexion: sqlite3.Connection,
    nom: str,
    prenom: str,
    date_naissance: str | None = None,
    sexe: str | None = None,
    telephone: str | None = None,
    email: str | None = None,
    adresse: str | None = None,
    ville: str | None = None,
) -> int:
    """Ajoute un patient et retourne son identifiant."""
    curseur = connexion.execute(
        """
        INSERT INTO patient
            (nom, prenom, date_naissance, sexe, telephone, email, adresse, ville)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (nom, prenom, date_naissance, sexe, telephone, email, adresse, ville),
    )
    connexion.commit()
    return int(curseur.lastrowid)


def ajouter_dossier_medical(
    connexion: sqlite3.Connection,
    patient_id: int,
    raison: str,
    observations: str | None = None,
) -> int:
    """Ajoute un dossier médical rattaché à un patient."""
    curseur = connexion.execute(
        """
        INSERT INTO dossier_medical (patient_id, raison, observations)
        VALUES (?, ?, ?)
        """,
        (patient_id, raison, observations),
    )
    connexion.commit()
    return int(curseur.lastrowid)


def enregistrer_analyse_eeg(
    connexion: sqlite3.Connection,
    dossier_id: int,
    score: float,
    categorie: str,
    recommandation: str,
    resume_signal: str | None = None,
) -> int:
    """Enregistre le résultat d'une analyse EEG dans l'historique local."""
    curseur = connexion.execute(
        """
        INSERT INTO analyse_eeg
            (dossier_id, score, categorie, recommandation, resume_signal)
        VALUES (?, ?, ?, ?, ?)
        """,
        (dossier_id, score, categorie, recommandation, resume_signal),
    )
    connexion.commit()
    return int(curseur.lastrowid)


def ajouter_neurologue(
    connexion: sqlite3.Connection,
    nom: str,
    prenom: str | None,
    telephone: str,
    email: str | None,
    ville: str,
    disponibilite: str,
) -> int:
    """Ajoute un neurologue dans la liste locale synchronisable."""
    curseur = connexion.execute(
        """
        INSERT INTO neurologue
            (nom, prenom, telephone, email, ville, disponibilite, synced_at)
        VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        """,
        (nom, prenom, telephone, email, ville, disponibilite),
    )
    connexion.commit()
    return int(curseur.lastrowid)


def enregistrer_export_pdf(
    connexion: sqlite3.Connection,
    dossier_id: int,
    chemin_fichier: str,
) -> int:
    """Mémorise le chemin d'un PDF généré localement."""
    curseur = connexion.execute(
        """
        INSERT INTO export_pdf (dossier_id, chemin_fichier)
        VALUES (?, ?)
        """,
        (dossier_id, chemin_fichier),
    )
    connexion.commit()
    return int(curseur.lastrowid)


def lister_patients(connexion: sqlite3.Connection) -> list[dict[str, Any]]:
    """Retourne les patients enregistrés, du plus récent au plus ancien."""
    lignes = connexion.execute(
        """
        SELECT id, nom, prenom, date_naissance, sexe, telephone, email, adresse, ville, created_at
        FROM patient
        ORDER BY id DESC
        """
    ).fetchall()
    return [dict(ligne) for ligne in lignes]


def recuperer_patient(connexion: sqlite3.Connection, patient_id: int) -> dict[str, Any] | None:
    """Retourne un patient par son identifiant."""
    ligne = connexion.execute(
        """
        SELECT id, nom, prenom, date_naissance, sexe, telephone, email, adresse, ville, created_at
        FROM patient
        WHERE id = ?
        """,
        (patient_id,),
    ).fetchone()
    return ligne_vers_dictionnaire(ligne)


def lister_neurologues(connexion: sqlite3.Connection) -> list[dict[str, Any]]:
    """Retourne la liste locale des neurologues."""
    lignes = connexion.execute(
        """
        SELECT id, nom, prenom, telephone, email, ville, disponibilite, synced_at
        FROM neurologue
        ORDER BY ville, nom
        """
    ).fetchall()
    return [dict(ligne) for ligne in lignes]


def lister_analyses_patient(connexion: sqlite3.Connection, patient_id: int) -> list[dict[str, Any]]:
    """Retourne l'historique des analyses EEG d'un patient."""
    lignes = connexion.execute(
        """
        SELECT
            analyse_eeg.id,
            analyse_eeg.score,
            analyse_eeg.categorie,
            analyse_eeg.recommandation,
            analyse_eeg.resume_signal,
            analyse_eeg.date_analyse,
            dossier_medical.raison,
            dossier_medical.observations
        FROM analyse_eeg
        JOIN dossier_medical ON dossier_medical.id = analyse_eeg.dossier_id
        WHERE dossier_medical.patient_id = ?
        ORDER BY analyse_eeg.date_analyse DESC, analyse_eeg.id DESC
        """,
        (patient_id,),
    ).fetchall()
    return [dict(ligne) for ligne in lignes]


def patient_existe(connexion: sqlite3.Connection, nom: str, prenom: str) -> bool:
    """Vérifie si un patient de démonstration existe déjà."""
    ligne = connexion.execute(
        """
        SELECT id FROM patient
        WHERE LOWER(nom) = LOWER(?) AND LOWER(prenom) = LOWER(?)
        LIMIT 1
        """,
        (nom, prenom),
    ).fetchone()
    return ligne is not None


def neurologue_existe(connexion: sqlite3.Connection, nom: str, ville: str) -> bool:
    """Vérifie si un neurologue de démonstration existe déjà."""
    ligne = connexion.execute(
        """
        SELECT id FROM neurologue
        WHERE LOWER(nom) = LOWER(?) AND LOWER(ville) = LOWER(?)
        LIMIT 1
        """,
        (nom, ville),
    ).fetchone()
    return ligne is not None


def inserer_donnees_demo(chemin_base: str | Path = CHEMIN_BASE_DEFAUT) -> dict[str, int]:
    """Insère les patients et neurologues de démonstration sans doublonner."""
    initialiser_base(chemin_base)

    patients_crees = 0
    neurologues_crees = 0

    patients_demo = [
        {
            "nom": "RASOA",
            "prenom": "Marie",
            "date_naissance": "1990-04-10",
            "sexe": "F",
            "telephone": "+261 34 11 000 01",
            "email": "rasoa.marie@example.mg",
            "adresse": "Fokontany Ampasimbe",
            "ville": "Fenerive-Est",
            "raison": "Maux de tête persistants",
            "observations": "Profil de démonstration stable.",
        },
        {
            "nom": "RAKOTO",
            "prenom": "Jean",
            "date_naissance": "1985-08-21",
            "sexe": "H",
            "telephone": "+261 34 11 000 02",
            "email": "rakoto.jean@example.mg",
            "adresse": "Quartier Tanambao",
            "ville": "Fenerive-Est",
            "raison": "Convulsions répétées",
            "observations": "Profil de démonstration urgent.",
        },
        {
            "nom": "ANDRY",
            "prenom": "Paul",
            "date_naissance": "1978-12-03",
            "sexe": "H",
            "telephone": "+261 34 11 000 03",
            "email": "andry.paul@example.mg",
            "adresse": "Centre ville",
            "ville": "Antsiranana",
            "raison": "Troubles de mémoire récents",
            "observations": "Profil de démonstration modéré.",
        },
    ]

    neurologues_demo = [
        {
            "nom": "RANAIVO",
            "prenom": "Hery",
            "telephone": "+261 34 20 120 10",
            "email": "hery.ranaivo@example.mg",
            "ville": "Toamasina",
            "disponibilite": "Disponible cette semaine",
        },
        {
            "nom": "RAZAFY",
            "prenom": "Mina",
            "telephone": "+261 34 20 120 20",
            "email": "mina.razafy@example.mg",
            "ville": "Antananarivo",
            "disponibilite": "Consultation sous 48h",
        },
        {
            "nom": "SOLO",
            "prenom": "Ando",
            "telephone": "+261 34 20 120 30",
            "email": "ando.solo@example.mg",
            "ville": "Mahajanga",
            "disponibilite": "Disponible sur rendez-vous",
        },
    ]

    with obtenir_connexion(chemin_base) as connexion:
        for patient in patients_demo:
            if patient_existe(connexion, patient["nom"], patient["prenom"]):
                continue

            patient_id = ajouter_patient(
                connexion,
                nom=patient["nom"],
                prenom=patient["prenom"],
                date_naissance=patient["date_naissance"],
                sexe=patient["sexe"],
                telephone=patient["telephone"],
                email=patient["email"],
                adresse=patient["adresse"],
                ville=patient["ville"],
            )
            ajouter_dossier_medical(
                connexion,
                patient_id=patient_id,
                raison=patient["raison"],
                observations=patient["observations"],
            )
            patients_crees += 1

        for neurologue in neurologues_demo:
            if neurologue_existe(connexion, neurologue["nom"], neurologue["ville"]):
                continue

            ajouter_neurologue(
                connexion,
                nom=neurologue["nom"],
                prenom=neurologue["prenom"],
                telephone=neurologue["telephone"],
                email=neurologue["email"],
                ville=neurologue["ville"],
                disponibilite=neurologue["disponibilite"],
            )
            neurologues_crees += 1

    return {
        "patients_crees": patients_crees,
        "neurologues_crees": neurologues_crees,
    }


def compter_lignes(connexion: sqlite3.Connection, table: str) -> int:
    """Compte les lignes d'une table connue du projet."""
    tables_autorisees = {"patient", "dossier_medical", "analyse_eeg", "neurologue", "export_pdf"}
    if table not in tables_autorisees:
        raise ValueError(f"Table non autorisée : {table}")

    ligne = connexion.execute(f"SELECT COUNT(*) AS total FROM {table}").fetchone()
    return int(ligne["total"])
