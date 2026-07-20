from pathlib import Path
import importlib
import sys


RACINE = Path(__file__).resolve().parents[1]


def auditer_web():
    erreurs = []

    fichiers_attendus = [
        "app/authentification.py",
        "app/serveur_web.py",
        "app/templates/connexion.html",
        "app/templates/base.html",
        "app/templates/soignant.html",
        "app/templates/coordinateur.html",
        "app/templates/admin.html",
        "app/static/auth.css",
        "docs/GUIDE_AUTHENTIFICATION_ROLES.md",
    ]

    for fichier in fichiers_attendus:
        if not (RACINE / fichier).exists():
            erreurs.append(f"Fichier manquant : {fichier}")

    if str(RACINE) not in sys.path:
        sys.path.insert(0, str(RACINE))

    imports = [
        "app.authentification",
        "app.serveur_web",
        "app.scenario_demo",
        "app.synchronisation.synchronisation_locale",
    ]

    for nom_module in imports:
        try:
            importlib.import_module(nom_module)
        except Exception as erreur:
            erreurs.append(f"Import impossible : {nom_module} -> {type(erreur).__name__}: {erreur}")

    return erreurs


if __name__ == "__main__":
    erreurs = auditer_web()

    if erreurs:
        print("AUDIT WEB : A CORRIGER")
        for erreur in erreurs:
            print("-", erreur)
        raise SystemExit(1)

    print("AUDIT WEB : OK")
