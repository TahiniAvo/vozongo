from datetime import datetime, timedelta
from pathlib import Path
import json


CHEMIN_SYNC_DEFAUT = Path("donnees") / "synchronisation_locale.json"


NEUROLOGUES_SERVEUR_SIMULE = [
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
        "nom": "Dr RAKOTO Jean",
        "ville": "Mahajanga",
        "contact": "034 00 000 04",
        "disponible": True,
    },
]


def charger_etat_synchronisation(chemin=CHEMIN_SYNC_DEFAUT):
    """
    Charge l'etat local de synchronisation.

    Si aucun fichier n'existe encore, on retourne un etat vide.
    """
    chemin = Path(chemin)

    if not chemin.exists():
        return {
            "derniere_synchronisation": None,
            "neurologues": [],
            "statistiques_envoyees": {},
        }

    with chemin.open("r", encoding="utf-8") as fichier:
        return json.load(fichier)


def sauvegarder_etat_synchronisation(etat, chemin=CHEMIN_SYNC_DEFAUT):
    """
    Sauvegarde l'etat de synchronisation dans un fichier JSON local.
    """
    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)

    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(etat, fichier, ensure_ascii=False, indent=4)

    return chemin


def agreger_categories(analyses):
    """
    Agrege les resultats de triage sans envoyer de donnees personnelles.

    Entree attendue:
    [
        {"categorie": "URGENT"},
        {"categorie": "STABLE"}
    ]
    """
    statistiques = {
        "URGENT": 0,
        "MODÉRÉ": 0,
        "STABLE": 0,
    }

    for analyse in analyses:
        categorie = analyse.get("categorie")

        if categorie in statistiques:
            statistiques[categorie] += 1

    return statistiques


def synchroniser(analyses_locales=None, connexion_disponible=True, chemin=CHEMIN_SYNC_DEFAUT):
    """
    Simule une synchronisation avec un serveur central.

    Aucun vrai serveur n'est utilise.
    - Si connexion_disponible vaut False, la synchronisation echoue proprement.
    - Si connexion_disponible vaut True, on met a jour la liste locale des neurologues
      et on simule l'envoi de statistiques anonymisees.
    """
    analyses_locales = analyses_locales or []

    etat = charger_etat_synchronisation(chemin)

    if not connexion_disponible:
        return {
            "succes": False,
            "message": "Connexion indisponible. Les donnees locales restent utilisables.",
            "etat": etat,
        }

    statistiques = agreger_categories(analyses_locales)

    etat = {
        "derniere_synchronisation": datetime.now().isoformat(timespec="seconds"),
        "neurologues": NEUROLOGUES_SERVEUR_SIMULE,
        "statistiques_envoyees": statistiques,
    }

    sauvegarder_etat_synchronisation(etat, chemin)

    return {
        "succes": True,
        "message": "Synchronisation locale simulee avec succes.",
        "etat": etat,
    }


def synchronisation_est_obsolete(chemin=CHEMIN_SYNC_DEFAUT, delai_jours=7):
    """
    Indique si la derniere synchronisation depasse le delai autorise.
    """
    etat = charger_etat_synchronisation(chemin)
    date_texte = etat.get("derniere_synchronisation")

    if not date_texte:
        return True

    derniere_date = datetime.fromisoformat(date_texte)
    return datetime.now() - derniere_date > timedelta(days=delai_jours)


def creer_etat_obsolete_pour_test(chemin=CHEMIN_SYNC_DEFAUT, jours=10):
    """
    Cree volontairement un fichier de synchronisation ancien pour tester l'alerte.
    """
    etat = {
        "derniere_synchronisation": (datetime.now() - timedelta(days=jours)).isoformat(timespec="seconds"),
        "neurologues": [],
        "statistiques_envoyees": {},
    }

    sauvegarder_etat_synchronisation(etat, chemin)

    return etat
