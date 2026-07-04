# Interface web additionnelle

Ce dossier contient une interface web statique ajoutée au prototype Vozongo 2035.

Elle ne remplace pas le point d'entrée Python déclaré dans `app/`.
Elle sert uniquement de couche de démonstration visuelle.

Lancement depuis la racine du projet :

    python -m http.server 8000

Puis ouvrir :

    http://localhost:8000/app/web/index.html

Cette interface fonctionne avec HTML, CSS et JavaScript uniquement.
Elle ne dépend pas d'un serveur Flask ou d'une API externe.
