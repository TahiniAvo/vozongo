import numpy as np


def generer_eeg(profil="stable", duree=10, fs=500, graine=None):
    """
    Genere un signal EEG synthetique pour le prototype Vozongo.

    profils acceptes:
    - stable  : signal regulier, faible bruit
    - modere  : quelques pics d'amplitude
    - urgent  : pics forts et repetes

    Ce signal n'est pas un vrai EEG medical. Il sert uniquement aux tests
    algorithmiques du projet.
    """
    profils_valides = {"stable", "modere", "urgent"}

    if profil not in profils_valides:
        raise ValueError(
            f"Profil EEG invalide: {profil}. "
            f"Valeurs attendues: {sorted(profils_valides)}"
        )

    if duree <= 0:
        raise ValueError("La duree doit etre strictement positive.")

    if fs <= 0:
        raise ValueError("La frequence d'echantillonnage doit etre strictement positive.")

    generateur = np.random.default_rng(graine)

    nombre_points = int(duree * fs)
    temps = np.linspace(0, duree, nombre_points, endpoint=False)

    onde_delta = np.sin(2 * np.pi * 2 * temps)
    onde_alpha = np.sin(2 * np.pi * 10 * temps)
    onde_beta = np.sin(2 * np.pi * 20 * temps)

    if profil == "stable":
        signal = (
            0.18 * onde_alpha
            + 0.06 * onde_delta
            + 0.04 * onde_beta
            + 0.04 * generateur.normal(size=nombre_points)
        )

    elif profil == "modere":
        signal = (
            0.35 * onde_alpha
            + 0.12 * onde_delta
            + 0.10 * onde_beta
            + 0.12 * generateur.normal(size=nombre_points)
        )

        positions = [
            int(0.25 * nombre_points),
            int(0.55 * nombre_points),
            int(0.75 * nombre_points),
        ]

        largeur = max(8, int(0.025 * fs))

        for position in positions:
            signal[position:position + largeur] += generateur.uniform(0.75, 1.10)

    else:
        signal = (
            0.75 * onde_alpha
            + 0.25 * onde_delta
            + 0.18 * onde_beta
            + 0.22 * generateur.normal(size=nombre_points)
        )

        positions = [
            int(0.12 * nombre_points),
            int(0.30 * nombre_points),
            int(0.52 * nombre_points),
            int(0.70 * nombre_points),
            int(0.88 * nombre_points),
        ]

        largeur = max(12, int(0.035 * fs))

        for position in positions:
            signal[position:position + largeur] += generateur.uniform(2.30, 3.60)

    return signal
