CHECKLIST DES CAPTURES - VOZONGO 2035

A faire avant la soutenance :

1. Capture structure du projet
   - Ouvrir le dossier C:\esmia\vozongo_2035
   - Montrer app/web, modules, tests, scripts, exports, donnees

2. Capture des tests
   - Commande :
     python -m unittest discover -s tests
   - Capturer le resultat OK

3. Capture du scenario terminal
   - Commande :
     python -m app
   - Capturer le patient urgent, le score, la categorie, les neurologues et le chemin PDF

4. Capture du PDF genere
   - Ouvrir le dernier fichier PDF dans exports
   - Capturer le rapport Vozongo 2035

5. Capture de l'interface web
   - Ouvrir app/web/index.html
   - Montrer la page d'accueil

6. Capture analyse stable
   - Choisir RASOA Marie
   - Profil stable
   - Lancer l'analyse
   - Capturer le resultat STABLE

7. Capture analyse urgente
   - Choisir RAKOTO Jean
   - Profil urgent
   - Lancer l'analyse
   - Capturer le resultat URGENT et les neurologues suggeres

8. Capture base de donnees
   - Montrer donnees/vozongo.sqlite ou donnees/schema.sql
   - Objectif : prouver la presence de la base locale SQLite

9. Capture README
   - Montrer les commandes principales :
     python -m app
     python -m unittest discover -s tests
     python -m http.server 8000

Ordre conseille pendant la demo :
1. Site web
2. Analyse urgente
3. Neurologues suggeres
4. Terminal python -m app
5. PDF genere
6. Tests OK




