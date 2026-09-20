# Concordance entre le document soumis et le code

| Élément du document | Fichier dans le projet | Nom conservé |
|---|---|---|
| Segment Tree | `modules/analyse_eeg/segment_tree.py` | `SegmentTree`, `analyser_signal()` |
| EEG synthétique | `modules/analyse_eeg/eeg_synthetique.py` | `generer_eeg()` |
| Binary Heap | `modules/triage/triage_heap.py` | `TriageHeap`, `classer()` |
| Dijkstra | `modules/geographie/dijkstra.py` | `dijkstra()`, `suggerer_neurologues()` |
| Export PDF | `app/export/export_pdf.py` | `exporter_pdf()` |
| Base locale SQLite | `donnees/schema.sql`, `app/base_donnees/base_locale.py` | `patient`, `dossier_medical`, `analyse_eeg`, `neurologue`, `export_pdf` |

Principe : les améliorations sont internes, mais les noms visibles dans le rapport restent stables pour éviter une incohérence avec le document déjà soumis.
