"""Script pratique pour créer la base SQLite locale et charger les données demo."""

from __future__ import annotations

import sys
from pathlib import Path


RACINE_PROJET = Path(__file__).resolve().parents[1]
if str(RACINE_PROJET) not in sys.path:
    sys.path.insert(0, str(RACINE_PROJET))

from app.base_donnees import (  # noqa: E402
    CHEMIN_BASE_DEFAUT,
    compter_lignes,
    initialiser_base,
    inserer_donnees_demo,
    obtenir_connexion,
)


def main() -> None:
    """Initialise la base et affiche un résumé vérifiable."""
    chemin_base = initialiser_base(CHEMIN_BASE_DEFAUT)
    resultat = inserer_donnees_demo(chemin_base)

    with obtenir_connexion(chemin_base) as connexion:
        total_patients = compter_lignes(connexion, "patient")
        total_dossiers = compter_lignes(connexion, "dossier_medical")
        total_neurologues = compter_lignes(connexion, "neurologue")

    print("Base SQLite Vozongo initialisée")
    print(f"Chemin : {chemin_base}")
    print(f"Patients ajoutés maintenant : {resultat['patients_crees']}")
    print(f"Neurologues ajoutés maintenant : {resultat['neurologues_crees']}")
    print(f"Total patients : {total_patients}")
    print(f"Total dossiers médicaux : {total_dossiers}")
    print(f"Total neurologues : {total_neurologues}")


if __name__ == "__main__":
    main()
