# GUIDE STRUCTURE PROJET - VOZONGO 2035

Generation : 01/06/2026 16:37:34
Racine : C:\esmia\vozongo_2035

## 1. Structure du projet

vozongo_2035/
??? [D] app
?   ??? [F] __init__.py
??? [D] app/web
?   ??? [F] index.html
?   ??? [F] script.js
?   ??? [F] style.css
??? [D] captures
??? [D] docs
?   ??? [F] CHECKLIST_DEMO.md
?   ??? [F] SCENARIO_PRESENTATION.md
??? [D] donnees
?   ??? [F] vozongo.sqlite
??? [D] exports
?   ??? [F] rapport_2_20260601_161458.pdf
?   ??? [F] rapport_2_20260601_161545.pdf
?   ??? [F] rapport_2_20260601_161546 copy.pdf
?   ??? [F] rapport_2_20260601_161546.pdf
?   ??? [F] rapport_2_20260601_161848.pdf
?   ??? [F] rapport_2_20260601_161957.pdf
?   ??? [F] rapport_2_20260601_162702.pdf
?   ??? [F] rapport_2_20260601_162703.pdf
?   ??? [F] rapport_2_20260601_162755.pdf
?   ??? [F] rapport_2_20260601_162850.pdf
?   ??? [F] rapport_2_20260601_163312.pdf
?   ??? [F] rapport_2_20260601_163313.pdf
??? [D] livrable
?   ??? [D] VOZONGO_2035_FINAL
?   ?   ??? [D] app
?   ?   ?   ??? [F] __init__.py
?   ?   ??? [D] app/web
?   ?   ?   ??? [F] index.html
?   ?   ?   ??? [F] script.js
?   ?   ?   ??? [F] style.css
?   ?   ??? [D] captures
?   ?   ??? [D] docs
?   ?   ?   ??? [F] CHECKLIST_DEMO.md
?   ?   ?   ??? [F] SCENARIO_PRESENTATION.md
?   ?   ??? [D] donnees
?   ?   ?   ??? [F] vozongo.sqlite
?   ?   ??? [D] exports
?   ?   ?   ??? [F] rapport_2_20260601_161458.pdf
?   ?   ?   ??? [F] rapport_2_20260601_161545.pdf
?   ?   ?   ??? [F] rapport_2_20260601_161546 copy.pdf
?   ?   ?   ??? [F] rapport_2_20260601_161546.pdf
?   ?   ?   ??? [F] rapport_2_20260601_161848.pdf
?   ?   ?   ??? [F] rapport_2_20260601_161957.pdf
?   ?   ?   ??? [F] rapport_2_20260601_162702.pdf
?   ?   ?   ??? [F] rapport_2_20260601_162703.pdf
?   ?   ?   ??? [F] rapport_2_20260601_162755.pdf
?   ?   ?   ??? [F] rapport_2_20260601_162850.pdf
?   ?   ?   ??? [F] rapport_2_20260601_163312.pdf
?   ?   ?   ??? [F] rapport_2_20260601_163313.pdf
?   ?   ??? [D] modules
?   ?   ?   ??? [D] analyse_eeg
?   ?   ?   ?   ??? [F] __init__.py
?   ?   ?   ?   ??? [F] eeg_synthetique.py
?   ?   ?   ?   ??? [F] segment_tree.py
?   ?   ?   ??? [D] base_donnees
?   ?   ?   ?   ??? [F] __init__.py
?   ?   ?   ?   ??? [F] base_locale.py
?   ?   ?   ?   ??? [F] schema.sql
?   ?   ?   ??? [D] export
?   ?   ?   ?   ??? [F] __init__.py
?   ?   ?   ?   ??? [F] export_pdf.py
?   ?   ?   ??? [D] geographie
?   ?   ?   ?   ??? [F] __init__.py
?   ?   ?   ?   ??? [F] dijkstra.py
?   ?   ?   ??? [D] recherche
?   ?   ?   ?   ??? [F] __init__.py
?   ?   ?   ?   ??? [F] boyer_moore.py
?   ?   ?   ?   ??? [F] table_hachage.py
?   ?   ?   ?   ??? [F] trie.py
?   ?   ?   ??? [D] synchronisation
?   ?   ?   ?   ??? [F] __init__.py
?   ?   ?   ?   ??? [F] synchronisation_locale.py
?   ?   ?   ??? [D] triage
?   ?   ?   ?   ??? [F] __init__.py
?   ?   ?   ?   ??? [F] triage_heap.py
?   ?   ?   ??? [F] __init__.py
?   ?   ??? [D] scripts
?   ?   ?   ??? [F] __init__.py
?   ?   ?   ??? [F] initialiser_base.py
?   ?   ?   ??? [F] scenario_demo.py
?   ?   ??? [D] tests
?   ?   ?   ??? [F] test_analyse_eeg.py
?   ?   ?   ??? [F] test_base_donnees.py
?   ?   ?   ??? [F] test_export_pdf.py
?   ?   ?   ??? [F] test_geographie.py
?   ?   ?   ??? [F] test_interface_web.py
?   ?   ?   ??? [F] test_livrables_finaux.py
?   ?   ?   ??? [F] test_pipeline_integration.py
?   ?   ?   ??? [F] test_recherche.py
?   ?   ?   ??? [F] test_structure_document.py
?   ?   ?   ??? [F] test_synchronisation.py
?   ?   ?   ??? [F] test_triage.py
?   ?   ??? [F] .gitignore
?   ?   ??? [F] __init__.py
?   ?   ??? [F] CONCORDANCE_DOCUMENT.md
?   ?   ??? [F] main.py
?   ?   ??? [F] README.md
?   ?   ??? [F] requirements.txt
?   ??? [F] VOZONGO_2035_FINAL.zip
??? [D] modules
?   ??? [D] analyse_eeg
?   ?   ??? [F] __init__.py
?   ?   ??? [F] eeg_synthetique.py
?   ?   ??? [F] segment_tree.py
?   ??? [D] base_donnees
?   ?   ??? [F] __init__.py
?   ?   ??? [F] base_locale.py
?   ?   ??? [F] schema.sql
?   ??? [D] export
?   ?   ??? [F] __init__.py
?   ?   ??? [F] export_pdf.py
?   ??? [D] geographie
?   ?   ??? [F] __init__.py
?   ?   ??? [F] dijkstra.py
?   ??? [D] recherche
?   ?   ??? [F] __init__.py
?   ?   ??? [F] boyer_moore.py
?   ?   ??? [F] table_hachage.py
?   ?   ??? [F] trie.py
?   ??? [D] synchronisation
?   ?   ??? [F] __init__.py
?   ?   ??? [F] synchronisation_locale.py
?   ??? [D] triage
?   ?   ??? [F] __init__.py
?   ?   ??? [F] triage_heap.py
?   ??? [F] __init__.py
??? [D] scripts
?   ??? [F] __init__.py
?   ??? [F] initialiser_base.py
?   ??? [F] scenario_demo.py
??? [D] tests
?   ??? [F] test_analyse_eeg.py
?   ??? [F] test_base_donnees.py
?   ??? [F] test_export_pdf.py
?   ??? [F] test_geographie.py
?   ??? [F] test_interface_web.py
?   ??? [F] test_livrables_finaux.py
?   ??? [F] test_pipeline_integration.py
?   ??? [F] test_recherche.py
?   ??? [F] test_structure_document.py
?   ??? [F] test_synchronisation.py
?   ??? [F] test_triage.py
??? [F] .gitignore
??? [F] __init__.py
??? [F] CONCORDANCE_DOCUMENT.md
??? [F] main.py
??? [F] README.md
??? [F] requirements.txt

## 2. Fichiers necessaires pour comprendre le projet

### README.md
- Statut : OK
- Role : Point d'entree documentaire
- Pourquoi regarder ce fichier : Explique comment installer, lancer le site, lancer les tests et comprendre les modules.

### main.py
- Statut : OK
- Role : Point d'entree terminal
- Pourquoi regarder ce fichier : Lance le scenario complet urgent : EEG, score, triage, Dijkstra, PDF.

### requirements.txt
- Statut : OK
- Role : Dependances Python
- Pourquoi regarder ce fichier : Liste les bibliotheques a installer : numpy et reportlab.

### .gitignore
- Statut : OK
- Role : Nettoyage projet
- Pourquoi regarder ce fichier : Evite d'envoyer les caches Python, environnements virtuels, PDF generes et bases locales temporaires.

### CONCORDANCE_DOCUMENT.md
- Statut : OK
- Role : Alignement avec le document soumis
- Pourquoi regarder ce fichier : Document utile pour verifier que les noms du code correspondent au rapport deja rendu.

### docs/CHECKLIST_DEMO.md
- Statut : OK
- Role : Checklist soutenance
- Pourquoi regarder ce fichier : Liste les captures a faire : interface, tests, PDF, scenario terminal, structure.

### docs/SCENARIO_PRESENTATION.md
- Statut : OK
- Role : Texte de presentation
- Pourquoi regarder ce fichier : Aide a presenter clairement le prototype en quelques minutes.

### app/scenario_demo.py
- Statut : OK
- Role : Scenario de demonstration
- Pourquoi regarder ce fichier : Assemble les modules : generation EEG, analyse, triage, neurologues, PDF.

### app/initialiser_base.py
- Statut : OK
- Role : Initialisation SQLite
- Pourquoi regarder ce fichier : Cree ou prepare la base locale avec les tables et donnees de demonstration.

### app/web/index.html
- Statut : OK
- Role : Interface web
- Pourquoi regarder ce fichier : Structure visible du site : patient, analyse EEG, neurologues, rapport imprimable.

### app/web/style.css
- Statut : OK
- Role : Style web
- Pourquoi regarder ce fichier : Controle l'apparence du site. C'est le fichier principal a modifier pour le design.

### app/web/script.js
- Statut : OK
- Role : Logique web
- Pourquoi regarder ce fichier : Simule cote navigateur le flux patient, EEG, score, triage, neurologues et rapport.

### modules/analyse_eeg/eeg_synthetique.py
- Statut : OK
- Role : Generation EEG
- Pourquoi regarder ce fichier : Contient generer_eeg(), qui cree les profils stable, modere et urgent.

### modules/analyse_eeg/segment_tree.py
- Statut : OK
- Role : Analyse EEG
- Pourquoi regarder ce fichier : Contient SegmentTree et analyser_signal() pour detecter les pics et calculer le score.

### modules/triage/triage_heap.py
- Statut : OK
- Role : Triage
- Pourquoi regarder ce fichier : Contient TriageHeap et classer() pour categoriser STABLE, MODERE, URGENT.

### modules/geographie/dijkstra.py
- Statut : OK
- Role : Suggestion neurologues
- Pourquoi regarder ce fichier : Contient le graphe des routes, dijkstra() et suggerer_neurologues().

### modules/recherche/trie.py
- Statut : OK
- Role : Recherche par nom
- Pourquoi regarder ce fichier : Trie utilise pour rechercher les patients par prefixe.

### modules/recherche/table_hachage.py
- Statut : OK
- Role : Acces direct
- Pourquoi regarder ce fichier : TableHachage / HashTable pour acceder rapidement a un dossier par identifiant.

### modules/recherche/boyer_moore.py
- Statut : OK
- Role : Recherche textuelle
- Pourquoi regarder ce fichier : Boyer-Moore pour chercher un mot dans les notes cliniques.

### donnees/schema.sql
- Statut : OK
- Role : Schema SQLite
- Pourquoi regarder ce fichier : Decrit les tables patient, dossier_medical, analyse_eeg, neurologue, export_pdf.

### app/base_donnees/base_locale.py
- Statut : OK
- Role : Acces SQLite
- Pourquoi regarder ce fichier : Fonctions de creation, insertion et lecture de la base locale.

### app/export/export_pdf.py
- Statut : OK
- Role : Export PDF
- Pourquoi regarder ce fichier : Contient exporter_pdf(), qui genere le rapport local Vozongo.

### app/synchronisation/synchronisation_locale.py
- Statut : OK
- Role : Synchronisation simulee
- Pourquoi regarder ce fichier : Simule une synchronisation locale sans vrai serveur : JSON, neurologues, statistiques anonymes.

### donnees/vozongo.sqlite
- Statut : OK
- Role : Base locale generee
- Pourquoi regarder ce fichier : Base SQLite de demonstration. Peut etre regeneree si elle est supprimee.

### donnees/synchronisation_locale.json
- Statut : MANQUANT
- Role : Etat de synchronisation genere
- Pourquoi regarder ce fichier : Fichier JSON cree par la synchronisation simulee. Peut etre supprime sans casser le code.

### tests/
- Statut : OK
- Role : Validation
- Pourquoi regarder ce fichier : Contient les tests unitaires. Tout changement important doit avoir son test.

### exports/
- Statut : OK
- Role : PDF generes
- Pourquoi regarder ce fichier : Contient les rapports PDF produits par python -m app ou exporter_pdf().

## 3. Comment les modules sont synchronises entre eux

Flux principal :

1. main.py lance app/scenario_demo.py.
2. scenario_demo.py choisit un patient de demonstration.
3. modules/analyse_eeg/eeg_synthetique.py genere un signal EEG synthetique.
4. modules/analyse_eeg/segment_tree.py analyse le signal avec SegmentTree et produit un score.
5. modules/triage/triage_heap.py classe le score en STABLE, MODERE ou URGENT.
6. Si le cas est MODERE ou URGENT, modules/geographie/dijkstra.py suggere des neurologues.
7. app/export/export_pdf.py genere un rapport PDF dans exports/.
8. app/base_donnees/base_locale.py gere la base SQLite locale.
9. app/synchronisation/synchronisation_locale.py simule la synchronisation serveur avec un fichier JSON.
10. app/web/ fournit une interface web statique separee, facile a modifier.

## 4. Regles pour modifier sans casser le projet

- Pour modifier le design du site : modifier app/web/style.css.
- Pour modifier les textes ou blocs visibles du site : modifier app/web/index.html.
- Pour modifier le comportement du site : modifier app/web/script.js.
- Pour modifier le calcul EEG Python : modifier modules/analyse_eeg/eeg_synthetique.py ou segment_tree.py.
- Pour modifier les seuils de triage : modifier modules/triage/triage_heap.py, fonction classer().
- Pour modifier les neurologues ou les routes : modifier modules/geographie/dijkstra.py.
- Pour modifier la base SQLite : modifier donnees/schema.sql puis base_locale.py si necessaire.
- Pour modifier le PDF : modifier app/export/export_pdf.py.
- Pour modifier la synchronisation simulee : modifier app/synchronisation/synchronisation_locale.py.
- Pour ajouter une nouvelle fonctionnalite : creer un fichier dans modules/<domaine>/ puis ajouter un test dans tests/.
- Ne pas modifier les fichiers __pycache__ ou .pyc : ils sont generes automatiquement.
- Ne pas considerer exports/*.pdf comme du code : ce sont des fichiers generes.
- Apres chaque modification : lancer python -m unittest discover -s tests.

## 5. Commandes importantes

Installer les dependances :
    python -m pip install -r requirements.txt

Lancer le scenario terminal :
    python -m app

Lancer les tests :
    python -m unittest discover -s tests

Lancer le site local :
    python -m http.server 8000
Puis ouvrir :
    http://localhost:8000/app/web/index.html

## 6. Fichiers generes que l'on peut supprimer sans danger

- __pycache__/
- *.pyc
- exports/*.pdf
- livrable/VOZONGO_2035_FINAL.zip
- donnees/synchronisation_locale.json

Attention : donnees/vozongo.sqlite peut etre regeneree, mais si elle contient vos donnees de demo actuelles, faites une copie avant suppression.




