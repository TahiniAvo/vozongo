from datetime import datetime
from pathlib import Path
import re
import unicodedata

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def _nettoyer_nom_fichier(valeur):
    """
    Transforme un nom patient en nom de fichier simple et portable.
    """
    texte = str(valeur).strip().lower()
    texte = unicodedata.normalize("NFKD", texte)
    texte = "".join(caractere for caractere in texte if not unicodedata.combining(caractere))
    texte = re.sub(r"[^a-z0-9_-]+", "_", texte)
    texte = texte.strip("_")

    return texte or "patient"


def _dessiner_ligne(rapport, gauche, droite, y):
    rapport.line(gauche, y, droite, y)


def _ecrire_texte(rapport, texte, x, y, taille=10, gras=False):
    police = "Helvetica-Bold" if gras else "Helvetica"
    rapport.setFont(police, taille)
    rapport.drawString(x, y, str(texte))


def exporter_pdf(
    patient,
    score,
    categorie,
    recommandation,
    neurologues=None,
    dossier_sortie="exports",
    note=None,
):
    """
    Genere un rapport PDF local pour une analyse EEG Vozongo.

    Contenu:
    - entete Vozongo 2035
    - informations patient
    - score EEG, categorie, recommandation
    - neurologues proches si necessaire
    - avertissement medical
    """
    if patient is None:
        raise ValueError("Le patient ne peut pas etre None.")

    if categorie is None or recommandation is None:
        raise ValueError("La categorie et la recommandation sont obligatoires.")

    score = float(score)

    if score < 0 or score > 100:
        raise ValueError("Le score doit etre compris entre 0 et 100.")

    neurologues = neurologues or []

    dossier = Path(dossier_sortie)
    dossier.mkdir(parents=True, exist_ok=True)

    identifiant_patient = patient.get("id") or patient.get("patient_id") or patient.get("nom") or "patient"
    nom_patient = patient.get("nom", "Patient inconnu")
    ville_patient = patient.get("localisation") or patient.get("ville") or patient.get("adresse") or "Non renseignee"
    contact_patient = patient.get("contact", "Non renseigne")

    horodatage = datetime.now().strftime("%Y%m%d_%H%M%S")
    nom_fichier = f"rapport_{_nettoyer_nom_fichier(identifiant_patient)}_{horodatage}.pdf"
    chemin_pdf = dossier / nom_fichier

    rapport = canvas.Canvas(str(chemin_pdf), pagesize=A4, pageCompression=0)
    largeur_page, hauteur_page = A4

    marge_gauche = 50
    marge_droite = largeur_page - 50
    y = hauteur_page - 60

    _ecrire_texte(rapport, "VOZONGO 2035", marge_gauche, y, taille=18, gras=True)
    y -= 22
    _ecrire_texte(
        rapport,
        "Rapport local d'aide au triage neurologique",
        marge_gauche,
        y,
        taille=11,
    )

    y -= 18
    _ecrire_texte(
        rapport,
        f"Date de generation : {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        marge_gauche,
        y,
        taille=9,
    )

    y -= 18
    _dessiner_ligne(rapport, marge_gauche, marge_droite, y)

    y -= 35
    _ecrire_texte(rapport, "1. Informations patient", marge_gauche, y, taille=13, gras=True)

    y -= 22
    _ecrire_texte(rapport, f"Identifiant : {identifiant_patient}", marge_gauche, y)
    y -= 18
    _ecrire_texte(rapport, f"Nom : {nom_patient}", marge_gauche, y)
    y -= 18
    _ecrire_texte(rapport, f"Localisation : {ville_patient}", marge_gauche, y)
    y -= 18
    _ecrire_texte(rapport, f"Contact : {contact_patient}", marge_gauche, y)

    y -= 32
    _ecrire_texte(rapport, "2. Resultat de l'analyse EEG", marge_gauche, y, taille=13, gras=True)

    y -= 22
    _ecrire_texte(rapport, f"Score de severite : {score:.2f} / 100", marge_gauche, y)
    y -= 18
    _ecrire_texte(rapport, f"Categorie de triage : {categorie}", marge_gauche, y)
    y -= 18
    _ecrire_texte(rapport, f"Recommandation : {recommandation}", marge_gauche, y)

    if note:
        y -= 18
        _ecrire_texte(rapport, f"Note clinique : {note}", marge_gauche, y)

    y -= 32
    _ecrire_texte(rapport, "3. Neurologues suggeres", marge_gauche, y, taille=13, gras=True)

    y -= 22

    if neurologues:
        for index, neurologue in enumerate(neurologues, start=1):
            if y < 120:
                rapport.showPage()
                y = hauteur_page - 60

            nom = neurologue.get("nom", "Neurologue non renseigne")
            ville = neurologue.get("ville", "Ville non renseignee")
            contact = neurologue.get("contact", "Contact non renseigne")
            distance = neurologue.get("distance_km", "Distance non renseignee")

            chemin = neurologue.get("chemin", [])
            chemin_texte = " -> ".join(chemin) if chemin else "Chemin non renseigne"

            _ecrire_texte(
                rapport,
                f"{index}. {nom} - {ville} - {distance} km - {contact}",
                marge_gauche,
                y,
            )
            y -= 16
            _ecrire_texte(rapport, f"   Chemin : {chemin_texte}", marge_gauche, y, taille=9)
            y -= 18
    else:
        _ecrire_texte(
            rapport,
            "Aucun neurologue affiche pour ce cas ou aucune suggestion disponible.",
            marge_gauche,
            y,
        )

    y = 90
    _dessiner_ligne(rapport, marge_gauche, marge_droite, y)

    y -= 22
    _ecrire_texte(rapport, "Avertissement important", marge_gauche, y, taille=11, gras=True)
    y -= 16
    _ecrire_texte(
        rapport,
        "Vozongo n'est pas un outil de diagnostic medical. La decision finale reste humaine.",
        marge_gauche,
        y,
        taille=9,
    )
    y -= 14
    _ecrire_texte(
        rapport,
        "Ce rapport sert uniquement d'aide au triage et a l'orientation du patient.",
        marge_gauche,
        y,
        taille=9,
    )

    rapport.save()

    return str(chemin_pdf)
