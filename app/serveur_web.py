from functools import wraps
from pathlib import Path
import csv
import io
import sqlite3

from flask import Flask, Response, abort, redirect, render_template, request, session, url_for

from app.authentification import (
    CHEMIN_BASE_DEFAUT,
    ROLE_ADMIN,
    ROLE_COORDINATEUR,
    ROLE_SOIGNANT,
    initialiser_authentification,
    verifier_identifiants,
)
from app.scenario_demo import (
    assurer_donnees_demo,
    creer_tables_minimales,
    executer_pipeline,
    ouvrir_connexion,
)
from app.synchronisation.synchronisation_locale import (
    charger_etat_synchronisation,
    synchronisation_est_obsolete,
    synchroniser,
)


def preparer_base_application(chemin_base):
    """
    Prepare les tables necessaires au tableau de bord.
    """
    connexion = ouvrir_connexion(chemin_base)

    try:
        creer_tables_minimales(connexion)
        assurer_donnees_demo(connexion)
    finally:
        connexion.close()

    initialiser_authentification(chemin_base)


def lire_valeur(connexion, requete, parametres=(), defaut=0):
    """
    Execute une requete scalaire avec valeur par defaut.
    """
    try:
        ligne = connexion.execute(requete, parametres).fetchone()

        if ligne is None:
            return defaut

        valeur = ligne[0]
        return defaut if valeur is None else valeur

    except sqlite3.Error:
        return defaut


def statistiques_soignant(chemin_base):
    """
    Donnees visibles par le soignant : patients et analyses individuelles.
    """
    connexion = ouvrir_connexion(chemin_base)

    try:
        creer_tables_minimales(connexion)
        assurer_donnees_demo(connexion)

        total_patients = lire_valeur(connexion, "SELECT COUNT(*) FROM patient")
        total_analyses = lire_valeur(connexion, "SELECT COUNT(*) FROM analyse_eeg")
        total_urgents = lire_valeur(connexion, "SELECT COUNT(*) FROM analyse_eeg WHERE categorie = 'URGENT'")
        total_moderes = lire_valeur(connexion, "SELECT COUNT(*) FROM analyse_eeg WHERE categorie = 'MODÉRÉ'")

        dernieres_analyses = connexion.execute(
            """
            SELECT
                p.nom AS patient,
                p.localisation AS localisation,
                a.score AS score,
                a.categorie AS categorie,
                a.recommandation AS recommandation
            FROM analyse_eeg a
            JOIN dossier_medical d ON d.id = a.dossier_id
            JOIN patient p ON p.id = d.patient_id
            ORDER BY a.id DESC
            LIMIT 5
            """
        ).fetchall()

        return {
            "total_patients": total_patients,
            "total_analyses": total_analyses,
            "total_urgents": total_urgents,
            "total_moderes": total_moderes,
            "dernieres_analyses": [dict(ligne) for ligne in dernieres_analyses],
        }

    except sqlite3.Error:
        return {
            "total_patients": 0,
            "total_analyses": 0,
            "total_urgents": 0,
            "total_moderes": 0,
            "dernieres_analyses": [],
        }

    finally:
        connexion.close()


def statistiques_coordinateur(chemin_base):
    """
    Donnees visibles par le coordinateur : uniquement statistiques anonymes.
    """
    connexion = ouvrir_connexion(chemin_base)

    try:
        creer_tables_minimales(connexion)

        total_analyses = lire_valeur(connexion, "SELECT COUNT(*) FROM analyse_eeg")
        total_urgents = lire_valeur(connexion, "SELECT COUNT(*) FROM analyse_eeg WHERE categorie = 'URGENT'")
        total_moderes = lire_valeur(connexion, "SELECT COUNT(*) FROM analyse_eeg WHERE categorie = 'MODÉRÉ'")
        total_stables = lire_valeur(connexion, "SELECT COUNT(*) FROM analyse_eeg WHERE categorie = 'STABLE'")

        repartition = connexion.execute(
            """
            SELECT
                p.localisation AS localisation,
                COUNT(a.id) AS total
            FROM analyse_eeg a
            JOIN dossier_medical d ON d.id = a.dossier_id
            JOIN patient p ON p.id = d.patient_id
            GROUP BY p.localisation
            ORDER BY total DESC
            """
        ).fetchall()

        return {
            "total_analyses": total_analyses,
            "total_urgents": total_urgents,
            "total_moderes": total_moderes,
            "total_stables": total_stables,
            "repartition": [dict(ligne) for ligne in repartition],
        }

    except sqlite3.Error:
        return {
            "total_analyses": 0,
            "total_urgents": 0,
            "total_moderes": 0,
            "total_stables": 0,
            "repartition": [],
        }

    finally:
        connexion.close()


def analyses_anonymes_pour_synchronisation(chemin_base):
    """
    Extrait uniquement les categories, sans identite patient.
    """
    connexion = ouvrir_connexion(chemin_base)

    try:
        creer_tables_minimales(connexion)

        lignes = connexion.execute(
            """
            SELECT categorie
            FROM analyse_eeg
            """
        ).fetchall()

        return [
            {
                "categorie": ligne["categorie"],
            }
            for ligne in lignes
        ]

    except sqlite3.Error:
        return []

    finally:
        connexion.close()


def informations_admin(chemin_base):
    """
    Donnees visibles par l'administrateur systeme.
    """
    etat_sync = charger_etat_synchronisation()
    obsolete = synchronisation_est_obsolete()

    return {
        "centre": "Poste de santé Fénérive-Est",
        "rayon_km": 900,
        "chemin_base": str(Path(chemin_base).resolve()),
        "derniere_synchronisation": etat_sync.get("derniere_synchronisation") or "Jamais",
        "sync_obsolete": obsolete,
        "neurologues_connus": len(etat_sync.get("neurologues", [])),
        "statistiques_envoyees": etat_sync.get("statistiques_envoyees", {}),
    }


def generer_csv_statistiques(statistiques):
    """
    Genere un CSV anonyme pour le coordinateur.
    """
    sortie = io.StringIO()
    redacteur = csv.writer(sortie, delimiter=";")

    redacteur.writerow(["type", "valeur"])
    redacteur.writerow(["total_analyses", statistiques["total_analyses"]])
    redacteur.writerow(["urgents", statistiques["total_urgents"]])
    redacteur.writerow(["moderes", statistiques["total_moderes"]])
    redacteur.writerow(["stables", statistiques["total_stables"]])
    redacteur.writerow([])
    redacteur.writerow(["localisation", "nombre_analyses"])

    for ligne in statistiques["repartition"]:
        redacteur.writerow([ligne["localisation"], ligne["total"]])

    return sortie.getvalue()


def creer_application(chemin_base=CHEMIN_BASE_DEFAUT):
    """
    Cree l'application web Flask de Vozongo.
    """
    application = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
    )

    application.config["SECRET_KEY"] = "vozongo-2035-cle-demo"
    application.config["CHEMIN_BASE"] = str(Path(chemin_base))

    preparer_base_application(application.config["CHEMIN_BASE"])

    def utilisateur_connecte():
        return session.get("utilisateur")

    def route_selon_role(role):
        if role == ROLE_SOIGNANT:
            return "tableau_soignant"

        if role == ROLE_COORDINATEUR:
            return "tableau_coordinateur"

        if role == ROLE_ADMIN:
            return "tableau_admin"

        return "connexion"

    def role_requis(*roles_autorises):
        def decorateur(fonction):
            @wraps(fonction)
            def enveloppe(*args, **kwargs):
                utilisateur = utilisateur_connecte()

                if utilisateur is None:
                    return redirect(url_for("connexion"))

                if utilisateur.get("role") not in roles_autorises:
                    abort(403)

                return fonction(*args, **kwargs)

            return enveloppe

        return decorateur

    @application.route("/")
    def accueil():
        utilisateur = utilisateur_connecte()

        if utilisateur is None:
            return redirect(url_for("connexion"))

        return redirect(url_for(route_selon_role(utilisateur["role"])))

    @application.route("/connexion", methods=["GET", "POST"])
    def connexion():
        erreur = None

        if request.method == "POST":
            email = request.form.get("email", "")
            mot_de_passe = request.form.get("mot_de_passe", "")

            utilisateur = verifier_identifiants(
                email=email,
                mot_de_passe=mot_de_passe,
                chemin_base=application.config["CHEMIN_BASE"],
            )

            if utilisateur is None:
                erreur = "Email ou mot de passe incorrect."
            else:
                session.clear()
                session["utilisateur"] = utilisateur
                return redirect(url_for(route_selon_role(utilisateur["role"])))

        return render_template("connexion.html", erreur=erreur)

    @application.route("/deconnexion")
    def deconnexion():
        session.clear()
        return redirect(url_for("connexion"))

    @application.route("/soignant")
    @role_requis(ROLE_SOIGNANT)
    def tableau_soignant():
        return render_template(
            "soignant.html",
            utilisateur=utilisateur_connecte(),
            statistiques=statistiques_soignant(application.config["CHEMIN_BASE"]),
            resultat=None,
        )

    @application.route("/soignant/analyser", methods=["POST"])
    @role_requis(ROLE_SOIGNANT)
    def analyser_soignant():
        profil = request.form.get("profil", "urgent")

        if profil not in {"stable", "modere", "urgent"}:
            profil = "urgent"

        resultat = executer_pipeline(
            profil=profil,
            creer_pdf=True,
            chemin_base=application.config["CHEMIN_BASE"],
            dossier_sortie="exports",
            enregistrer_sqlite=True,
        )

        return render_template(
            "soignant.html",
            utilisateur=utilisateur_connecte(),
            statistiques=statistiques_soignant(application.config["CHEMIN_BASE"]),
            resultat=resultat,
        )

    @application.route("/coordinateur")
    @role_requis(ROLE_COORDINATEUR)
    def tableau_coordinateur():
        return render_template(
            "coordinateur.html",
            utilisateur=utilisateur_connecte(),
            statistiques=statistiques_coordinateur(application.config["CHEMIN_BASE"]),
        )

    @application.route("/coordinateur/export")
    @role_requis(ROLE_COORDINATEUR)
    def exporter_statistiques_coordinateur():
        statistiques = statistiques_coordinateur(application.config["CHEMIN_BASE"])
        contenu_csv = generer_csv_statistiques(statistiques)

        return Response(
            contenu_csv,
            mimetype="text/csv",
            headers={
                "Content-Disposition": "attachment; filename=statistiques_vozongo.csv"
            },
        )

    @application.route("/admin")
    @role_requis(ROLE_ADMIN)
    def tableau_admin():
        return render_template(
            "admin.html",
            utilisateur=utilisateur_connecte(),
            informations=informations_admin(application.config["CHEMIN_BASE"]),
            message_sync=None,
        )

    @application.route("/admin/synchroniser", methods=["POST"])
    @role_requis(ROLE_ADMIN)
    def synchroniser_admin():
        analyses = analyses_anonymes_pour_synchronisation(application.config["CHEMIN_BASE"])

        resultat_sync = synchroniser(
            analyses_locales=analyses,
            connexion_disponible=True,
        )

        return render_template(
            "admin.html",
            utilisateur=utilisateur_connecte(),
            informations=informations_admin(application.config["CHEMIN_BASE"]),
            message_sync=resultat_sync["message"],
        )

    return application


application = creer_application()


if __name__ == "__main__":
    application.run(host="127.0.0.1", port=5000, debug=False)
