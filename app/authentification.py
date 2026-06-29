from pathlib import Path
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash


RACINE_PROJET = Path(__file__).resolve().parents[1]
CHEMIN_BASE_DEFAUT = RACINE_PROJET / "donnees" / "vozongo.sqlite"

ROLE_SOIGNANT = "SOIGNANT"
ROLE_COORDINATEUR = "COORDINATEUR"
ROLE_ADMIN = "ADMIN"

ROLES_VALIDES = {
    ROLE_SOIGNANT,
    ROLE_COORDINATEUR,
    ROLE_ADMIN,
}


UTILISATEURS_DEMO = [
    {
        "nom": "Utilisateur Soignant",
        "email": "soignant@vozongo.local",
        "mot_de_passe": "1234",
        "role": ROLE_SOIGNANT,
    },
    {
        "nom": "Coordinateur Regional",
        "email": "coordinateur@vozongo.local",
        "mot_de_passe": "1234",
        "role": ROLE_COORDINATEUR,
    },
    {
        "nom": "Administrateur Systeme",
        "email": "admin@vozongo.local",
        "mot_de_passe": "1234",
        "role": ROLE_ADMIN,
    },
]


def ouvrir_connexion_auth(chemin_base=CHEMIN_BASE_DEFAUT):
    """
    Ouvre la base SQLite utilisee pour l'authentification.
    """
    chemin = Path(chemin_base)
    chemin.parent.mkdir(parents=True, exist_ok=True)

    connexion = sqlite3.connect(chemin)
    connexion.row_factory = sqlite3.Row
    connexion.execute("PRAGMA foreign_keys = ON")

    return connexion


def creer_table_utilisateur(connexion):
    """
    Cree la table utilisateur si elle n'existe pas.
    """
    connexion.execute(
        """
        CREATE TABLE IF NOT EXISTS utilisateur (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            mot_de_passe_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('SOIGNANT', 'COORDINATEUR', 'ADMIN')),
            actif INTEGER NOT NULL DEFAULT 1,
            date_creation TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connexion.commit()


def ajouter_utilisateur(connexion, nom, email, mot_de_passe, role):
    """
    Ajoute un utilisateur si son email n'existe pas encore.
    """
    if role not in ROLES_VALIDES:
        raise ValueError(f"Role invalide: {role}")

    mot_de_passe_hash = generate_password_hash(mot_de_passe)

    connexion.execute(
        """
        INSERT OR IGNORE INTO utilisateur
        (nom, email, mot_de_passe_hash, role, actif)
        VALUES (?, ?, ?, ?, 1)
        """,
        (nom, email.lower().strip(), mot_de_passe_hash, role),
    )
    connexion.commit()


def initialiser_authentification(chemin_base=CHEMIN_BASE_DEFAUT):
    """
    Initialise la table utilisateur et les comptes de demonstration.
    """
    connexion = ouvrir_connexion_auth(chemin_base)

    try:
        creer_table_utilisateur(connexion)

        for utilisateur in UTILISATEURS_DEMO:
            ajouter_utilisateur(
                connexion=connexion,
                nom=utilisateur["nom"],
                email=utilisateur["email"],
                mot_de_passe=utilisateur["mot_de_passe"],
                role=utilisateur["role"],
            )

    finally:
        connexion.close()


def chercher_utilisateur_par_email(connexion, email):
    """
    Cherche un utilisateur actif par email.
    """
    ligne = connexion.execute(
        """
        SELECT id, nom, email, mot_de_passe_hash, role, actif
        FROM utilisateur
        WHERE email = ? AND actif = 1
        """,
        (email.lower().strip(),),
    ).fetchone()

    return dict(ligne) if ligne else None


def chercher_utilisateur_par_id(connexion, identifiant):
    """
    Cherche un utilisateur actif par identifiant.
    """
    ligne = connexion.execute(
        """
        SELECT id, nom, email, role, actif
        FROM utilisateur
        WHERE id = ? AND actif = 1
        """,
        (identifiant,),
    ).fetchone()

    return dict(ligne) if ligne else None


def verifier_identifiants(email, mot_de_passe, chemin_base=CHEMIN_BASE_DEFAUT):
    """
    Verifie email + mot de passe.

    Retourne un dictionnaire utilisateur sans le hash si les identifiants
    sont corrects, sinon retourne None.
    """
    connexion = ouvrir_connexion_auth(chemin_base)

    try:
        creer_table_utilisateur(connexion)
        utilisateur = chercher_utilisateur_par_email(connexion, email)

        if utilisateur is None:
            return None

        if not check_password_hash(utilisateur["mot_de_passe_hash"], mot_de_passe):
            return None

        return {
            "id": utilisateur["id"],
            "nom": utilisateur["nom"],
            "email": utilisateur["email"],
            "role": utilisateur["role"],
        }

    finally:
        connexion.close()


def charger_utilisateur_session(identifiant, chemin_base=CHEMIN_BASE_DEFAUT):
    """
    Recharge l'utilisateur depuis son identifiant de session.
    """
    connexion = ouvrir_connexion_auth(chemin_base)

    try:
        creer_table_utilisateur(connexion)
        return chercher_utilisateur_par_id(connexion, identifiant)

    finally:
        connexion.close()
