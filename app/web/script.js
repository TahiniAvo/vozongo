const patients = [
    {
        id: 1,
        nom: "RASOA Marie",
        localisation: "Antananarivo",
        contact: "034 00 000 10",
        profilDemo: "stable"
    },
    {
        id: 2,
        nom: "RAKOTO Jean",
        localisation: "Fenerive-Est",
        contact: "034 00 000 11",
        profilDemo: "urgent"
    },
    {
        id: 3,
        nom: "ANDRY Paul",
        localisation: "Antsirabe",
        contact: "034 00 000 12",
        profilDemo: "modere"
    }
];

const neurologues = [
    {
        nom: "Dr RAZAFY Noro",
        ville: "Antananarivo",
        contact: "034 00 000 01",
        disponible: true
    },
    {
        nom: "Dr RABE Hery",
        ville: "Toamasina",
        contact: "034 00 000 02",
        disponible: true
    },
    {
        nom: "Dr ANDRIAMASY Lova",
        ville: "Fianarantsoa",
        contact: "034 00 000 03",
        disponible: false
    },
    {
        nom: "Dr RAKOTO Jean",
        ville: "Mahajanga",
        contact: "034 00 000 04",
        disponible: true
    }
];

const grapheRoutes = {
    "Fenerive-Est": {
        "Toamasina": 103
    },
    "Toamasina": {
        "Fenerive-Est": 103,
        "Moramanga": 254
    },
    "Moramanga": {
        "Toamasina": 254,
        "Antananarivo": 116
    },
    "Antananarivo": {
        "Moramanga": 116,
        "Antsirabe": 169,
        "Mahajanga": 571
    },
    "Antsirabe": {
        "Antananarivo": 169,
        "Fianarantsoa": 240
    },
    "Fianarantsoa": {
        "Antsirabe": 240
    },
    "Mahajanga": {
        "Antananarivo": 571
    }
};

let dernierResultat = null;

function nombreAleatoireNormal() {
    let u = 0;
    let v = 0;

    while (u === 0) {
        u = Math.random();
    }

    while (v === 0) {
        v = Math.random();
    }

    return Math.sqrt(-2.0 * Math.log(u)) * Math.cos(2.0 * Math.PI * v);
}

function genererEeg(profil, duree = 3, frequence = 500) {
    const nombrePoints = duree * frequence;
    const signal = [];

    for (let indice = 0; indice < nombrePoints; indice++) {
        const temps = indice / frequence;

        const ondeDelta = Math.sin(2 * Math.PI * 2 * temps);
        const ondeAlpha = Math.sin(2 * Math.PI * 10 * temps);
        const ondeBeta = Math.sin(2 * Math.PI * 20 * temps);

        let valeur = 0;

        if (profil === "stable") {
            valeur =
                0.18 * ondeAlpha +
                0.06 * ondeDelta +
                0.04 * ondeBeta +
                0.04 * nombreAleatoireNormal();
        } else if (profil === "modere") {
            valeur =
                0.35 * ondeAlpha +
                0.12 * ondeDelta +
                0.10 * ondeBeta +
                0.12 * nombreAleatoireNormal();
        } else {
            valeur =
                0.75 * ondeAlpha +
                0.25 * ondeDelta +
                0.18 * ondeBeta +
                0.22 * nombreAleatoireNormal();
        }

        signal.push(valeur);
    }

    ajouterPicsControle(signal, profil, frequence);

    return signal;
}

function ajouterPicsControle(signal, profil, frequence) {
    let positions = [];
    let amplitudeMinimum = 0;
    let amplitudeMaximum = 0;
    let largeur = 0;

    if (profil === "modere") {
        positions = [0.25, 0.55, 0.75];
        amplitudeMinimum = 0.75;
        amplitudeMaximum = 1.10;
        largeur = Math.max(8, Math.floor(0.025 * frequence));
    }

    if (profil === "urgent") {
        positions = [0.12, 0.30, 0.52, 0.70, 0.88];
        amplitudeMinimum = 2.30;
        amplitudeMaximum = 3.60;
        largeur = Math.max(12, Math.floor(0.035 * frequence));
    }

    for (const proportion of positions) {
        const position = Math.floor(proportion * signal.length);
        const amplitude = amplitudeMinimum + Math.random() * (amplitudeMaximum - amplitudeMinimum);

        for (let decalage = 0; decalage < largeur; decalage++) {
            if (position + decalage < signal.length) {
                signal[position + decalage] += amplitude;
            }
        }
    }
}

class SegmentTree {
    constructor(donnees) {
        if (!donnees || donnees.length === 0) {
            throw new Error("Le SegmentTree doit recevoir une liste non vide.");
        }

        this.n = donnees.length;
        this.arbre = new Array(2 * this.n).fill(0);

        for (let indice = 0; indice < this.n; indice++) {
            this.arbre[this.n + indice] = donnees[indice];
        }

        for (let indice = this.n - 1; indice > 0; indice--) {
            this.arbre[indice] = Math.max(
                this.arbre[2 * indice],
                this.arbre[2 * indice + 1]
            );
        }
    }

    queryMax(gauche, droite) {
        if (gauche < 0 || droite >= this.n || gauche > droite) {
            throw new Error("Intervalle invalide pour le SegmentTree.");
        }

        gauche += this.n;
        droite += this.n;

        let resultat = -Infinity;

        while (gauche <= droite) {
            if (gauche % 2 === 1) {
                resultat = Math.max(resultat, this.arbre[gauche]);
                gauche++;
            }

            if (droite % 2 === 0) {
                resultat = Math.max(resultat, this.arbre[droite]);
                droite--;
            }

            gauche = Math.floor(gauche / 2);
            droite = Math.floor(droite / 2);
        }

        return resultat;
    }
}

function analyserSignal(signal, frequence = 500) {
    const donneesAbsolues = signal.map((valeur) => Math.floor(Math.abs(valeur) * 1000));
    const arbre = new SegmentTree(donneesAbsolues);

    const tailleFenetre = Math.max(1, Math.floor(frequence / 2));
    const pas = Math.max(1, Math.floor(tailleFenetre / 3));

    const pics = [];

    for (let debut = 0; debut <= donneesAbsolues.length - tailleFenetre; debut += pas) {
        const fin = debut + tailleFenetre - 1;
        pics.push(arbre.queryMax(debut, fin));
    }

    const picMax = Math.max(...pics);
    const moyennePics = moyenne(pics);
    const variationPics = ecartType(pics);

    let score = 100 * (
        0.45 * Math.min(picMax / 3000, 1) +
        0.35 * Math.min(moyennePics / 1000, 1) +
        0.20 * Math.min(variationPics / 800, 1)
    );

    score = Math.min(score, 100);

    return {
        score: Number(score.toFixed(2)),
        pics: pics
    };
}

function moyenne(valeurs) {
    return valeurs.reduce((somme, valeur) => somme + valeur, 0) / valeurs.length;
}

function ecartType(valeurs) {
    const moyenneValeurs = moyenne(valeurs);
    const variance = moyenne(
        valeurs.map((valeur) => Math.pow(valeur - moyenneValeurs, 2))
    );

    return Math.sqrt(variance);
}

function classer(score) {
    if (score >= 65) {
        return {
            categorie: "URGENT",
            recommandation: "Consultation spécialisée recommandée dans les 48 heures."
        };
    }

    if (score >= 35) {
        return {
            categorie: "MODÉRÉ",
            recommandation: "Consultation spécialisée recommandée dans les 2 semaines."
        };
    }

    return {
        categorie: "STABLE",
        recommandation: "Suivi local préventif recommandé toutes les 4 semaines."
    };
}

function dijkstra(graphe, depart) {
    const distances = {};
    const visites = new Set();

    for (const ville of Object.keys(graphe)) {
        distances[ville] = Infinity;
    }

    distances[depart] = 0;

    while (visites.size < Object.keys(graphe).length) {
        let villeCourante = null;
        let distanceMinimale = Infinity;

        for (const ville of Object.keys(distances)) {
            if (!visites.has(ville) && distances[ville] < distanceMinimale) {
                villeCourante = ville;
                distanceMinimale = distances[ville];
            }
        }

        if (villeCourante === null) {
            break;
        }

        visites.add(villeCourante);

        for (const [voisine, distanceRoute] of Object.entries(graphe[villeCourante] || {})) {
            const nouvelleDistance = distances[villeCourante] + distanceRoute;

            if (nouvelleDistance < distances[voisine]) {
                distances[voisine] = nouvelleDistance;
            }
        }
    }

    return distances;
}

function suggererNeurologues(villeDepart, rayonKm = 900) {
    const distances = dijkstra(grapheRoutes, villeDepart);

    return neurologues
        .filter((neurologue) => neurologue.disponible)
        .filter((neurologue) => distances[neurologue.ville] !== undefined)
        .filter((neurologue) => distances[neurologue.ville] <= rayonKm)
        .map((neurologue) => ({
            ...neurologue,
            distanceKm: distances[neurologue.ville]
        }))
        .sort((a, b) => a.distanceKm - b.distanceKm);
}

function remplirPatients() {
    const selectPatient = document.getElementById("patient");
    selectPatient.innerHTML = "";

    for (const patient of patients) {
        const option = document.createElement("option");
        option.value = patient.id;
        option.textContent = `${patient.nom} - ${patient.localisation}`;
        selectPatient.appendChild(option);
    }

    afficherPatient();
}

function obtenirPatientSelectionne() {
    const identifiant = Number(document.getElementById("patient").value);
    return patients.find((patient) => patient.id === identifiant);
}

function afficherPatient() {
    const patient = obtenirPatientSelectionne();

    if (!patient) {
        return;
    }

    document.getElementById("profilEeg").value = patient.profilDemo;

    document.getElementById("detailsPatient").innerHTML = `
        <strong>${patient.nom}</strong><br>
        Localisation : ${patient.localisation}<br>
        Contact : ${patient.contact}<br>
        Profil démo : ${patient.profilDemo}
    `;
}

function ajouterPatient() {
    const nom = document.getElementById("nomPatient").value.trim();
    const localisation = document.getElementById("villePatient").value.trim();
    const contact = document.getElementById("contactPatient").value.trim();

    if (!nom || !localisation) {
        alert("Le nom et la localisation sont obligatoires.");
        return;
    }

    const nouveauPatient = {
        id: patients.length + 1,
        nom: nom,
        localisation: localisation,
        contact: contact || "Non renseigné",
        profilDemo: "stable"
    };

    patients.push(nouveauPatient);

    document.getElementById("nomPatient").value = "";
    document.getElementById("villePatient").value = "";
    document.getElementById("contactPatient").value = "";

    remplirPatients();
    document.getElementById("patient").value = nouveauPatient.id;
    afficherPatient();
}

function lancerAnalyse() {
    const patient = obtenirPatientSelectionne();
    const profil = document.getElementById("profilEeg").value;

    const signal = genererEeg(profil);
    const analyse = analyserSignal(signal);
    const triage = classer(analyse.score);

    let suggestions = [];

    if (triage.categorie === "URGENT" || triage.categorie === "MODÉRÉ") {
        suggestions = suggererNeurologues(patient.localisation);
    }

    dernierResultat = {
        patient: patient,
        profil: profil,
        score: analyse.score,
        categorie: triage.categorie,
        recommandation: triage.recommandation,
        neurologues: suggestions
    };

    afficherResultat();
    afficherNeurologues();
    preparerRapport();
}

function afficherResultat() {
    const zone = document.getElementById("resultatAnalyse");

    zone.className = "resultat";

    if (dernierResultat.categorie === "URGENT") {
        zone.classList.add("urgent");
    } else if (dernierResultat.categorie === "MODÉRÉ") {
        zone.classList.add("modere");
    } else {
        zone.classList.add("stable");
    }

    zone.innerHTML = `
        <strong>Score :</strong> ${dernierResultat.score} / 100<br>
        <strong>Catégorie :</strong> ${dernierResultat.categorie}<br>
        <strong>Recommandation :</strong> ${dernierResultat.recommandation}
    `;
}

function afficherNeurologues() {
    const zone = document.getElementById("listeNeurologues");

    if (!dernierResultat || dernierResultat.neurologues.length === 0) {
        zone.textContent = "Aucune suggestion affichée pour ce cas.";
        return;
    }

    zone.innerHTML = dernierResultat.neurologues
        .map((neurologue) => `
            <div class="neurologue">
                <strong>${neurologue.nom}</strong><br>
                Ville : ${neurologue.ville}<br>
                Distance : ${neurologue.distanceKm} km<br>
                Contact : ${neurologue.contact}
            </div>
        `)
        .join("");
}

function preparerRapport() {
    const lignesNeurologues = dernierResultat.neurologues.length
        ? dernierResultat.neurologues
            .map((n) => `- ${n.nom}, ${n.ville}, ${n.distanceKm} km, ${n.contact}`)
            .join("\n")
        : "Aucune suggestion affichée.";

    const rapport = `
VOZONGO 2035
Rapport local d'aide au triage neurologique

Patient
- Nom : ${dernierResultat.patient.nom}
- Localisation : ${dernierResultat.patient.localisation}
- Contact : ${dernierResultat.patient.contact}

Résultat EEG
- Profil synthétique : ${dernierResultat.profil}
- Score : ${dernierResultat.score} / 100
- Catégorie : ${dernierResultat.categorie}
- Recommandation : ${dernierResultat.recommandation}

Neurologues suggérés
${lignesNeurologues}

Avertissement
Vozongo n'est pas un outil de diagnostic médical. La décision finale reste humaine.
`.trim();

    document.getElementById("rapportTexte").textContent = rapport;
}

function imprimerRapport() {
    if (!dernierResultat) {
        alert("Lancez d'abord une analyse.");
        return;
    }

    window.print();
}

document.addEventListener("DOMContentLoaded", () => {
    remplirPatients();

    document.getElementById("patient").addEventListener("change", afficherPatient);
    document.getElementById("boutonAjouterPatient").addEventListener("click", ajouterPatient);
    document.getElementById("boutonAnalyser").addEventListener("click", lancerAnalyse);
    document.getElementById("boutonImprimer").addEventListener("click", imprimerRapport);
});
