"""Questionnaire : sections et questions (textes issus de l'Excel) et conditions d'affichage.

Une question masquée correspond à l'état « #SO » (sans objet) du moteur : les conditions
ci-dessous reprennent les « - si … : » de la colonne Question des onglets de saisie.
"""
from __future__ import annotations

import copy

from .moteur import FAUX_PLAFONDS, PRESENT, QUESTIONS_VERRIERE, REFERENTIEL, a, deux_familles_plafond

# Questions d'information ajoutées après les retours du terrain (non utilisées par les règles)
SURFACE_BATIMENT = {"code": "B-29", "type": "nombre", "unite": "m²", "info": True,
                    "libelle": "Surface totale du bâtiment"}  # T19
PRECISION_TYPE_LOCAL = {"code": "L-02-P", "type": "texte", "info": True,
                        "libelle": "Préciser le type de local"}  # T20, si L-02 = Autre

SECTIONS_BATIMENT = copy.deepcopy(REFERENTIEL["batiment"])
SECTIONS_BATIMENT[0]["questions"].append(SURFACE_BATIMENT)
SECTIONS_ESPACE = REFERENTIEL["espaces"]
QUESTIONS_FACADE = REFERENTIEL["facades"]  # F-01 (façade décrite) puis F-02 à F-05
QUESTIONS_MUR = REFERENTIEL["mur"]

# BA-18 est utilisée par les règles VM-7, VM-9 et VM-10 mais n'a pas de ligne de saisie
# dans l'Excel (référence #REF!) : la question est ajoutée ici.
SECTIONS_LOCAL = copy.deepcopy([s for s in REFERENTIEL["locaux"] if s["titre"] != "Baies en façade"])
for _s in SECTIONS_LOCAL:
    for _i, _q in enumerate(_s["questions"]):
        if _q["code"] == "BA-15":
            _s["questions"].insert(_i + 1, {
                "code": "BA-18", "type": "nombre", "unite": "m³/h", "info": False,
                "libelle": "Débit maximal de ventilation mécanique du local"})
            break

for _s in SECTIONS_LOCAL:
    _codes = [q["code"] for q in _s["questions"]]
    if "L-02" in _codes:
        _s["questions"].insert(_codes.index("L-02") + 1, PRECISION_TYPE_LOCAL)

# B5 : seconde série de questions pour les verrières, quand le local a aussi des fenêtres de toit
for _s in SECTIONS_LOCAL:
    for _q in QUESTIONS_VERRIERE:
        codes = [q["code"] for q in _s["questions"]]
        if _q["apres"] in codes:
            _s["questions"].insert(codes.index(_q["apres"]) + 1, {k: v for k, v in _q.items() if k != "apres"})

# C4 : deux questions portaient le code MEX-25 dans l'Excel ; affichées MEX-25-a et MEX-25-b (le code interne,
# celui des fichiers enregistrés, ne change pas)
AUCUN = ("Aucun", "Aucune")


def option_aucun(options) -> str | None:
    """Option « Aucun » / « Aucune » d'une question à choix multiple, exclusive des autres (B6)."""
    return next((o for o in options if o in AUCUN), None)


CODES_AFFICHES = {"MEX-25": "MEX-25-a", "MEX-25b": "MEX-25-b"}


def code_affiche(code: str) -> str:
    return CODES_AFFICHES.get(code, code)


# Libellé précisé quand la série est dédoublée (B5) : MEX-16, MEX-18 et MEX-19 portent alors sur les fenêtres de toit
PRECISION_FENETRES_DE_TOIT = " (fenêtres de toit, lanterneaux, voûtes)"


def libelle(q: dict, d: dict) -> str:
    if q["code"] in ("MEX-16", "MEX-18", "MEX-19") and deux_familles_plafond(d.get("MEX-15")):
        return q["libelle"] + PRECISION_FENETRES_DE_TOIT
    return q["libelle"]


# code -> fonction(c, d, cb) : c = états calculés de l'entité, d = réponses saisies,
# cb = états du bâtiment. Une question absente du dictionnaire est toujours affichée.
VISIBLE = {
    "L-02-P": lambda c, d, cb: d.get("L-02") == "Autre",
    # Bâtiment
    "B-10": lambda c, d, cb: c["B-09"] == "Oui",
    "B-11": lambda c, d, cb: c["B-10"] == "Double flux",
    "B-12": lambda c, d, cb: c["B-11"] == "Oui",
    "B-13": lambda c, d, cb: c["B-09"] == "Oui",
    "B-14": lambda c, d, cb: c["B-09"] == "Oui",
    "B-15": lambda c, d, cb: c["B-09"] == "Oui",
    "B-16": lambda c, d, cb: c["B-15"] == "Oui",
    "B-19": lambda c, d, cb: c["B-18"] in ("Toiture-terrasse", "Bac acier ou fibro-ciment"),
    "B-20": lambda c, d, cb: c["B-19"] == "Isolée",
    "B-22": lambda c, d, cb: c["B-21"] == "Oui",
    "B-23": lambda c, d, cb: c["B-21"] == "Oui",
    "B-24": lambda c, d, cb: c["B-21"] == "Oui",
    "B-25": lambda c, d, cb: c["B-21"] == "Oui",
    "B-26": lambda c, d, cb: c["B-22"] == "En comble perdu",
    "B-27": lambda c, d, cb: c["B-21"] == "Oui",
    "B-28": lambda c, d, cb: c["B-22"] == "En comble perdu",
    # Locaux
    "MEX-15": lambda c, d, cb: c["MEX-14"] == "Oui",
    "MEX-16": lambda c, d, cb: c["MEX-14"] == "Oui",
    "MEX-17": lambda c, d, cb: c["MEX-16"] == "Oui",
    "MEX-18": lambda c, d, cb: c["MEX-14"] == "Oui",
    "MEX-19": lambda c, d, cb: c["MEX-18"] == "ok" and a(d.get("MEX-18"), "Volet extérieur", "Store extérieur", "Store intérieur"),
    "MEX-16-V": lambda c, d, cb: c["MEX-14"] == "Oui" and deux_familles_plafond(d.get("MEX-15")),
    "MEX-18-V": lambda c, d, cb: c["MEX-14"] == "Oui" and deux_familles_plafond(d.get("MEX-15")),
    "MEX-19-V": lambda c, d, cb: (c["MEX-14"] == "Oui" and deux_familles_plafond(d.get("MEX-15"))
                                  and a(d.get("MEX-18-V"), "Volet extérieur", "Store extérieur", "Store intérieur")),
    "MEX-20": lambda c, d, cb: c["MEX-15"] == "ok" and a(d.get("MEX-15"), "Fenêtre de toit (type Velux)"),
    "MEX-21": lambda c, d, cb: c["MEX-15"] == "ok" and a(d.get("MEX-15"), "Fenêtre de toit (type Velux)"),
    "MEX-22": lambda c, d, cb: c["MEX-15"] == "ok" and a(d.get("MEX-15"), "Verrière", "Véranda"),
    "MEX-24": lambda c, d, cb: c["MEX-15"] == "ok" and a(d.get("MEX-15"), "Véranda"),
    "MEX-25b": lambda c, d, cb: c["MEX-25"] == "Oui",
    "MEX-30": lambda c, d, cb: a(d.get("MEX-29"), "Volets roulants", "Stores"),
    "MEX-33": lambda c, d, cb: c["MEX-32"] in ("Sur toutes les baies", "Sur une partie des baies"),
    "MEX-35": lambda c, d, cb: c["MEX-34"] == "Oui",
    "MEX-37": lambda c, d, cb: cb["B-08"] == "Oui",
    "PL-02": lambda c, d, cb: c["PL-01"] in FAUX_PLAFONDS,
    "BA-03": lambda c, d, cb: c["BA-02"] in PRESENT,
    "BA-06": lambda c, d, cb: c["BA-05"] in PRESENT,
    "BA-09": lambda c, d, cb: c["BA-05"] in PRESENT,
    "BA-11": lambda c, d, cb: c["BA-05"] in PRESENT,
    "BA-12": lambda c, d, cb: c["BA-05"] in PRESENT,
    "BA-13": lambda c, d, cb: c["BA-05"] in PRESENT,
    "BA-14": lambda c, d, cb: isinstance(c["BA-06"], (int, float)) and c["BA-06"] >= 2,
    "BA-15": lambda c, d, cb: cb["B-09"] == "Oui",
    "BA-18": lambda c, d, cb: c["BA-15"] == "Oui",
    # Espaces extérieurs
    "E-07": lambda c, d, cb: a(d.get("E-04"), "Maternelle"),
    "E-12": lambda c, d, cb: a(d.get("E-10"), "Arbres"),
    "E-21": lambda c, d, cb: bool(d.get("E-20")) and not a(d.get("E-20"), "Aucune"),
    "E-22": lambda c, d, cb: bool(d.get("E-20")) and not a(d.get("E-20"), "Aucune"),
    "E-23": lambda c, d, cb: bool(d.get("E-20")) and not a(d.get("E-20"), "Aucune"),
    "E-24": lambda c, d, cb: bool(d.get("E-20")) and not a(d.get("E-20"), "Aucune"),
    "E-25": lambda c, d, cb: bool(d.get("E-20")) and not a(d.get("E-20"), "Aucune"),
    "E-26": lambda c, d, cb: a(d.get("E-02"), "Préau"),
    "E-27": lambda c, d, cb: c["E-26"] == "Polycarbonate ou verrière",
    "E-28": lambda c, d, cb: a(d.get("E-02"), "Préau"),
    "E-29": lambda c, d, cb: a(d.get("E-02"), "Préau"),
    "E-30": lambda c, d, cb: a(d.get("E-02"), "Préau"),
    "E-32": lambda c, d, cb: a(d.get("E-02"), "Cour de récréation"),
}


def visible(code: str, c: dict, d: dict, cb: dict) -> bool:
    f = VISIBLE.get(code)
    return True if f is None else bool(f(c, d, cb))


def avancement(sections, c, d, cb) -> tuple[int, int]:
    """(questions renseignées, questions affichées) pour une entité."""
    fait = total = 0
    for s in sections:
        for q in s["questions"]:
            if visible(q["code"], c, d, cb):
                total += 1
                fait += d.get(q["code"]) not in (None, "", [])
    return fait, total
