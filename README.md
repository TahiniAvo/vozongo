# Vozongo

Systeme d'aide au triage medical. Le but c'est d'aider a prioriser les patients et d'analyser des donnees EEG.

## Algorithmes

- Triage avec un heap (file de priorite).
- Plus court chemin avec Dijkstra pour la geographie.
- Recherche avec Boyer-Moore et table de hachage.

## Comment lancer

`ash
pip install -r requirements.txt
python main.py
`",
",


Il y a beaucoup de tests dans le dossier tests. La base de donnees est en SQLite et il y a un systeme de synchronisation locale. Les rapports peuvent etre exportes en PDF.
