# Guide authentification et rôles - Vozongo 2035

## Objectif

L'application web Vozongo 2035 utilise une authentification réelle avec SQLite et Flask.

Le but est de séparer les responsabilités selon les acteurs du CDC :

- Soignant : patient, EEG, triage, PDF, neurologues.
- Coordinateur régional : statistiques anonymes uniquement.
- Administrateur système : configuration et synchronisation.

## Commande de lancement web

Depuis la racine du projet :

    python -m app.serveur_web

Puis ouvrir :

    http://127.0.0.1:5000/connexion

## Comptes de démonstration

| Rôle | Email | Mot de passe |
|---|---|---|
| Soignant | soignant@vozongo.local | 1234 |
| Coordinateur | coordinateur@vozongo.local | 1234 |
| Admin | admin@vozongo.local | 1234 |

Les mots de passe sont simples pour la démonstration, mais stockés sous forme de hash dans SQLite.

## Matrice d'accès

| Fonctionnalité | Soignant | Coordinateur | Admin |
|---|---:|---:|---:|
| Connexion | Oui | Oui | Oui |
| Analyse EEG | Oui | Non | Non |
| Voir patient individuel | Oui | Non | Non |
| Historique patient | Oui | Non | Non |
| Neurologues suggérés | Oui | Non | Non |
| PDF patient | Oui | Non | Non |
| Statistiques anonymes | Non | Oui | Non |
| Export CSV statistique | Non | Oui | Non |
| Configuration centre | Non | Non | Oui |
| Synchronisation locale | Non | Non | Oui |

## Sécurité pédagogique

Ce prototype protège les routes par rôle :

- `/soignant` réservé au rôle SOIGNANT.
- `/coordinateur` réservé au rôle COORDINATEUR.
- `/admin` réservé au rôle ADMIN.

Un utilisateur connecté avec un mauvais rôle reçoit une erreur 403.

## Synchronisation

La synchronisation reste locale et simulée. Elle utilise le module :

    app/synchronisation/synchronisation_locale.py

Elle envoie uniquement des statistiques anonymisées, pas les noms des patients.
