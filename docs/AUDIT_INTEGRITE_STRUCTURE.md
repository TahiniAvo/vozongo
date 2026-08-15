# Audit integrite structure - Vozongo 2035

Racine : `C:\esmia\vozongo_2035`

## Succes

- Dossier racine OK : app/
- Dossier racine OK : modules/
- Dossier racine OK : donnees/
- Dossier racine OK : exports/
- Dossier racine OK : tests/
- Dossier racine OK : docs/
- Fichier racine OK : README.md
- Fichier racine OK : requirements.txt
- Fichier racine OK : main.py
- Fichier racine OK : .gitignore
- Module declare present : modules/analyse_eeg/
- Module declare present : modules/triage/
- Module declare present : modules/recherche/
- Module declare present : modules/geographie/
- Fichier app OK : app/__init__.py
- Fichier app OK : app/__main__.py
- Fichier app OK : app/scenario_demo.py
- Fichier app OK : app/initialiser_base.py
- Fichier app OK : app/base_donnees/base_locale.py
- Fichier app OK : app/base_donnees/__init__.py
- Fichier app OK : app/export/export_pdf.py
- Fichier app OK : app/export/__init__.py
- Fichier app OK : app/synchronisation/synchronisation_locale.py
- Fichier app OK : app/synchronisation/__init__.py
- Fichier app OK : app/web/index.html
- Fichier app OK : app/web/style.css
- Fichier app OK : app/web/script.js
- Fichier app OK : app/web/README.md
- Schema SQL OK : donnees/schema.sql
- Test present : tests/test_analyse_eeg.py
- Test present : tests/test_base_donnees.py
- Test present : tests/test_export_pdf.py
- Test present : tests/test_geographie.py
- Test present : tests/test_interface_web.py
- Test present : tests/test_livrables_finaux.py
- Test present : tests/test_pipeline_integration.py
- Test present : tests/test_recherche.py
- Test present : tests/test_structure_document.py
- Test present : tests/test_synchronisation.py
- Test present : tests/test_triage.py
- Import OK : app.__main__
- Nom importable OK : app.__main__.main
- Import OK : app.scenario_demo
- Nom importable OK : app.scenario_demo.executer_pipeline
- Nom importable OK : app.scenario_demo.afficher_resultat
- Import OK : app.base_donnees
- Nom importable OK : app.base_donnees.initialiser_base
- Nom importable OK : app.base_donnees.ajouter_patient
- Import OK : app.export
- Nom importable OK : app.export.exporter_pdf
- Import OK : app.synchronisation
- Nom importable OK : app.synchronisation.synchroniser
- Nom importable OK : app.synchronisation.agreger_categories
- Import OK : modules.analyse_eeg.eeg_synthetique
- Nom importable OK : modules.analyse_eeg.eeg_synthetique.generer_eeg
- Import OK : modules.analyse_eeg.segment_tree
- Nom importable OK : modules.analyse_eeg.segment_tree.SegmentTree
- Nom importable OK : modules.analyse_eeg.segment_tree.analyser_signal
- Import OK : modules.triage.triage_heap
- Nom importable OK : modules.triage.triage_heap.TriageHeap
- Nom importable OK : modules.triage.triage_heap.classer
- Import OK : modules.geographie.dijkstra
- Nom importable OK : modules.geographie.dijkstra.dijkstra
- Nom importable OK : modules.geographie.dijkstra.suggerer_neurologues
- Import OK : modules.recherche.trie
- Nom importable OK : modules.recherche.trie.Trie
- Import OK : modules.recherche.table_hachage
- Nom importable OK : modules.recherche.table_hachage.TableHachage
- Nom importable OK : modules.recherche.table_hachage.HashTable
- Import OK : modules.recherche.boyer_moore
- Nom importable OK : modules.recherche.boyer_moore.boyer_moore
- Nom importable OK : modules.recherche.boyer_moore.rechercher_boyer_moore
- Pipeline urgent OK : categorie URGENT
- Pipeline urgent OK : score >= 65
- Pipeline urgent OK : neurologues proposes

## Avertissements

- Ancienne reference detectee dans docs\CHECKLIST_DEMO.md : app/web
- Ancienne reference detectee dans docs\GUIDE_STRUCTURE_PROJET.md : app/web
- Ancienne reference detectee dans docs\RAPPORT_REFERENCES_STRUCTURE.md : app/web

## Erreurs

- modules/ contient des elements non declares : ['__pycache__']
