"""
Raccourci de compatibilit?.

Le point d'entr?e officiel du projet est :

    python -m app

Ce fichier est conserv? uniquement pour permettre aussi :

    python main.py
"""

from app.__main__ import main


if __name__ == "__main__":
    main()
