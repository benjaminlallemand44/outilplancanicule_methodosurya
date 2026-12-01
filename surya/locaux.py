"""Création de plusieurs locaux semblables à partir d'un local déjà saisi (T2 des pistes d'évolution).

Cas d'usage : une école dont les classes sont toutes sur la même façade. On saisit une classe complète, puis on
crée les autres d'un coup : tout est copié du modèle (murs, baies, plafond, équipements…), sauf ce qui varie d'un
local à l'autre et se corrige dans un tableau (nom, type, niveau, surface, effectif, orientation de chaque mur).
Les copies sont indépendantes : modifier le modèle ensuite ne les change pas.
"""
from __future__ import annotations

import copy
import uuid

# colonne du tableau -> code de la question (les murs sont ajoutés à part : « Mur 1 », « Mur 2 »…)
COLONNES = {"Nom": "L-01", "Type": "L-02", "Niveau": "L-09", "Surface (m²)": "L-03", "Effectif": "L-04"}
NON_COPIES = ("_id", "observations")  # propres au local d'origine
MAX_LOCAUX = 40


def colonnes_murs(modele: dict) -> list[str]:
    return [f"Mur {k}" for k in range(1, len(modele.get("murs") or []) + 1)]


def lignes_par_defaut(modele: dict, nombre: int, base: str) -> list[dict]:
    """Une ligne par local à créer, pré-remplie avec les valeurs du modèle et des noms numérotés."""
    nombre = max(1, min(int(nombre), MAX_LOCAUX))
    murs = modele.get("murs") or []
    lignes = []
    for k in range(1, nombre + 1):
        ligne = {col: modele.get(code) for col, code in COLONNES.items()}
        ligne["Nom"] = f"{base.strip() or 'Local'} {k}"
        for n, col in enumerate(colonnes_murs(modele)):
            ligne[col] = murs[n].get("orientation")
        lignes.append(ligne)
    return lignes


def _vide(v) -> bool:
    return v is None or v == "" or (isinstance(v, float) and v != v)  # NaN venu du tableau


def creer_semblables(modele: dict, lignes: list[dict]) -> list[dict]:
    """Nouveaux locaux, copies indépendantes du modèle corrigées par les lignes du tableau."""
    nouveaux = []
    for ligne in lignes[:MAX_LOCAUX]:
        x = {k: copy.deepcopy(v) for k, v in modele.items() if k not in NON_COPIES}
        x["_id"] = uuid.uuid4().hex[:8]
        for col, code in COLONNES.items():
            v = ligne.get(col)
            if _vide(v):
                x.pop(code, None)
            elif code in ("L-03", "L-04"):
                x[code] = float(v) if code == "L-03" else int(v)
            else:
                x[code] = str(v).strip()
        for n, col in enumerate(colonnes_murs(modele)):
            v = ligne.get(col)
            if _vide(v):
                x["murs"][n].pop("orientation", None)
            else:
                x["murs"][n]["orientation"] = str(v)
        nouveaux.append(x)
    return nouveaux
