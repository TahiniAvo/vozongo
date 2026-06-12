-- Schéma SQLite aligné avec le document soumis.

CREATE TABLE IF NOT EXISTS patient (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    date_naissance DATE,
    sexe TEXT CHECK(sexe IN ('H', 'F', 'Autre')),
    telephone TEXT,
    email TEXT,
    adresse TEXT,
    ville TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS dossier_medical (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL REFERENCES patient(id),
    raison TEXT NOT NULL,
    observations TEXT,
    date_creation DATETIME DEFAULT CURRENT_TIMESTAMP,
    date_maj DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS analyse_eeg (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dossier_id INTEGER NOT NULL REFERENCES dossier_medical(id),
    score REAL NOT NULL,
    categorie TEXT NOT NULL,
    recommandation TEXT NOT NULL,
    resume_signal TEXT,
    date_analyse DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS neurologue (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT,
    telephone TEXT,
    email TEXT,
    ville TEXT NOT NULL,
    disponibilite TEXT,
    synced_at DATETIME
);

CREATE TABLE IF NOT EXISTS export_pdf (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dossier_id INTEGER NOT NULL REFERENCES dossier_medical(id),
    chemin_fichier TEXT NOT NULL,
    date_generation DATETIME DEFAULT CURRENT_TIMESTAMP
);
