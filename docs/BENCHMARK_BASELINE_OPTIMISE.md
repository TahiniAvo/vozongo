# Benchmark baseline vs optimisé - Vozongo 2035

Ce rapport répond à l'exigence d'optimisation mesurée : baseline vs version optimisée.

Les mesures utilisent `time.perf_counter()` pour le temps et `tracemalloc` pour le pic mémoire.

## Tableau de synthèse

| Composant | Baseline | Optimisé | Temps baseline (ms) | Temps optimisé (ms) | Gain | Mémoire baseline (Kio) | Mémoire optimisée (Kio) | Complexité baseline | Complexité optimisée |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| Segment Tree - pics EEG | Scan naif par fenetre | SegmentTree query_max | 0.6605 | 12.7217 | 0.05x | 3.0 | 126.2812 | O(k * w) | O(n + k log n) |
| Binary Heap - triage | Tri repete de la file | TriageHeap | 46.699 | 5.9961 | 7.79x | 21.4688 | 274.6953 | O(n² log n) | O(n log n) |
| Dijkstra - neurologues | Relaxation naive | Dijkstra avec file de priorite | 0.1879 | 0.0479 | 3.92x | 0.5703 | 0.7344 | O(V * E) | O((V + E) log V) |
| Trie - recherche prefixe | Scan lineaire startswith | Trie rechercher_prefixe | 2.3361 | 39.8515 | 0.06x | 15.8857 | 1105.7217 | O(n * m) | O(p + r) |
| Hash Table - acces dossier | Recherche lineaire | TableHachage | 188.4866 | 1.468 | 128.4x | 9.75 | 432.3828 | O(n) | O(1) moyen |
| Boyer-Moore - recherche texte | Recherche naive | Boyer-Moore | 257.7861 | 52.8517 | 4.88x | 47.332 | 47.4844 | O(n * m) | Sous-lineaire en pratique |

## Interprétation

- Le Segment Tree évite de recalculer le maximum de chaque fenêtre par scan complet.
- Le Binary Heap évite de retrier toute la file de patients à chaque extraction.
- Dijkstra évite une relaxation naïve répétée sur tout le graphe.
- Le Trie structure la recherche par préfixe au lieu de parcourir tous les noms.
- La Table de Hachage permet un accès direct moyen en O(1).
- Boyer-Moore réduit le nombre de comparaisons en sautant des positions.

## Limite

Les mesures dépendent de la machine et de la taille des jeux de données. Le but est de prouver le protocole de comparaison et la compréhension des complexités.
