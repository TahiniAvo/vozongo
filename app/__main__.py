"""
Lancement officiel du prototype Vozongo 2035.

Commande :

    python -m app
"""

from app.scenario_demo import executer_pipeline, afficher_resultat


def main():
    """Lance le sc?nario principal de d?monstration."""
    resultat = executer_pipeline(profil="urgent", creer_pdf=True)
    afficher_resultat(resultat)


if __name__ == "__main__":
    main()
