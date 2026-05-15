# VOZONGO 2035

Systeme d'aide au triage neurologique en zone rurale de Madagascar.

## Description

Vozongo 2035 est un prototype local-first. Il permet de simuler une analyse EEG, de calculer un score de severite, de classer le patient en trois categories, de suggerer des neurologues proches pour les cas urgents ou moderes, puis de generer un rapport PDF.

Le systeme ne remplace pas un neurologue. Il sert uniquement d'aide au triage et a l'orientation.

## Technologies utilisees

- Python
- SQLite
- NumPy
- ReportLab
- HTML / CSS / JavaScript
- unittest

## Structure du projet

vozongo_2035/
  app/web/
    index.html
    style.css
    script.js
  modules/
    analyse_eeg/
    base_donnees/
    export/
    geographie/
    recherche/
    synchronisation/
    triage/
  donnees/
  exports/
  app/
  tests/
  main.py
  requirements.txt
  README.md

## Installation

Commande :

    python -m pip install -r requirements.txt

## Lancer le scenario terminal

Commande :

    python -m app

Ou directement :

    python app\\scenario_demo.py

## Lancer le site web local

Commande :

    python -m http.server 8000

Puis ouvrir :

    http://localhost:8000/app/web/index.html

## Lancer tous les tests

Commande :

    python -m unittest discover -s tests

## Modules principaux

- modules/analyse_eeg/ : generation EEG synthetique, Segment Tree, score
- modules/triage/ : Binary Heap et classification
- modules/geographie/ : Dijkstra et suggestion de neurologues
- modules/recherche/ : Trie, Hash Table, Boyer-Moore
- app/base_donnees/ : SQLite locale
- app/export/ : generation PDF locale
- app/synchronisation/ : synchronisation locale simulee
- app/web/ : interface web statique

## Scenario de demonstration conseille

1. Ouvrir le site web local.
2. Choisir RAKOTO Jean.
3. Lancer une analyse EEG urgente.
4. Montrer le score et la categorie URGENT.
5. Montrer les neurologues suggeres.
6. Utiliser le bouton impression pour produire un resume.
7. Lancer python -m app pour montrer la generation reelle du PDF.
8. Lancer python -m unittest discover -s tests.

## Limite importante

Les signaux EEG sont synthetiques. Le prototype demontre une architecture et des algorithmes, mais ne constitue pas une validation medicale reelle.


## Structure réelle vs structure déclarée

Cette section explique la correspondance entre la structure du projet et la structure annoncée dans le cahier des normes.

| Dossier | Rôle réel | Correspondance avec la structure déclarée |
|---|---|---|
| `app/` | Point d'entrée Python, scénario de démonstration et interface web additionnelle dans `app/web/` | Correspond à `app/` : point d'entrée de l'application et interface utilisateur |
| `modules/analyse_eeg/` | Génération EEG synthétique, Segment Tree, calcul du score | Correspond à `modules/analyse_eeg/` |
| `modules/triage/` | Binary Heap et classification STABLE / MODÉRÉ / URGENT | Correspond à `modules/triage/` |
| `modules/recherche/` | Trie, Hash Table, Boyer-Moore | Correspond à `modules/recherche/` |
| `modules/geographie/` | Graphe routier et Dijkstra | Correspond à `modules/geographie/` |
| `app/base_donnees/` | Gestion SQLite locale | Ajout technique justifié par la base locale décrite dans le projet |
| `app/export/` | Génération PDF locale | Ajout technique justifié par l'export PDF décrit dans le projet |
| `app/synchronisation/` | Synchronisation locale simulée | Ajout technique justifié par la synchronisation optionnelle décrite dans le projet |
| `donnees/` | Base SQLite et données locales | Correspond à `donnees/` |
| `exports/` | Rapports PDF générés | Correspond à `exports/` |
| `tests/` | Tests unitaires et tests d'intégration | Correspond à `tests/` |
| `docs/` | Documents de soutenance, cahier des charges, normes, UML, guides | Dossier documentaire conservé pour centraliser les livrables écrits |

Remarque : les dossiers `captures/` et `livrable/` ont été déplacés dans `docs/_archive/` car ils sont des artefacts de remise et non des dossiers de code.


## Point d'entrée officiel

Le point d'entrée officiel du projet est désormais :

    python -m app

Le fichier `main.py` est conservé uniquement comme raccourci de compatibilité.
La logique réelle de démonstration se trouve dans :

    app/scenario_demo.py


## Structure stricte après restructuration

Le dossier `modules/` contient maintenant uniquement les modules algorithmiques déclarés dans le cahier des normes :

| Dossier | Rôle |
|---|---|
| `modules/analyse_eeg/` | Génération EEG synthétique, Segment Tree, calcul du score |
| `modules/triage/` | Binary Heap et classification |
| `modules/recherche/` | Trie, Hash Table, Boyer-Moore |
| `modules/geographie/` | Graphe routier et Dijkstra |

Les services techniques nécessaires au fonctionnement de l'application sont placés dans `app/` :

| Dossier | Rôle |
|---|---|
| `app/base_donnees/` | Accès SQLite local |
| `app/export/` | Génération PDF |
| `app/synchronisation/` | Synchronisation locale simulée |
| `app/web/` | Interface web statique additionnelle |

Cette organisation garde le squelette principal conforme au document tout en conservant les services nécessaires au prototype.

## Workflow SQLite connecté

Le scénario principal ne se limite plus à des données codées en dur. Le flux terminal relie maintenant la base locale SQLite :

1. ouverture ou création de `donnees/vozongo.sqlite` ;
2. insertion contrôlée des patients de démonstration ;
3. création ou récupération du dossier médical ;
4. analyse EEG synthétique ;
5. enregistrement du score, de la catégorie et de la recommandation dans `analyse_eeg` ;
6. génération du PDF ;
7. enregistrement du chemin du PDF dans `export_pdf` ;
8. récupération de l'historique du patient.

Commande officielle :

    python -m app

## Benchmarks baseline vs optimisé

Le projet contient un script de mesure pour comparer les versions naïves et optimisées des structures algorithmiques.

Commande :

    python -m app.benchmark_optimisation

Le script génère :

- `docs/BENCHMARK_BASELINE_OPTIMISE.md`
- `donnees/resultats_benchmark.json`

Ces fichiers documentent le protocole de test, le temps moyen, le pic mémoire, la complexité et le gain observé.

## Interface web avec authentification

Le projet contient maintenant une interface Flask minimale avec authentification réelle par SQLite.

Commande :

    python -m app.serveur_web

Puis ouvrir :

    http://127.0.0.1:5000/connexion

Comptes de démonstration :

- Soignant : `soignant@vozongo.local` / `1234`
- Coordinateur : `coordinateur@vozongo.local` / `1234`
- Admin : `admin@vozongo.local` / `1234`

Les mots de passe sont simples pour la démonstration, mais ils sont stockés sous forme de hash dans SQLite.

## Flux web officiel avec rôles

L'application web réelle se lance avec :

    python -m app.serveur_web

URL :

    http://127.0.0.1:5000/connexion

Après connexion :

- `SOIGNANT` → `/soignant`
- `COORDINATEUR` → `/coordinateur`
- `ADMIN` → `/admin`

Le soignant peut lancer une analyse EEG depuis le navigateur. Cette action appelle le vrai pipeline Python, enregistre le résultat dans SQLite et génère un PDF.

Le coordinateur voit uniquement des statistiques anonymes et peut exporter un CSV.

L'administrateur peut tester la synchronisation locale simulée.

Documentation détaillée :

    docs/GUIDE_AUTHENTIFICATION_ROLES.md
