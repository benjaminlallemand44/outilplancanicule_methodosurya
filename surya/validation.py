"""Contrôle et normalisation d'une saisie importée (JSON ou Excel).

Un fichier retouché à la main ou un Excel saisi hors des listes peut contenir des nombres en texte
(« 2,5 »), des réponses hors liste (« oui »), des valeurs négatives ou hors bornes. ``valider`` :

* convertit ce qui peut l'être sans ambiguïté (« 2,5 » → 2.5, « oui » → « Oui ») ;
* retire ce qui ne peut pas l'être : la question redevient sans réponse, donc « donnée manquante »
  (« Sous réserve »), jamais une réponse fausse ;
* renvoie la liste des corrections, à afficher à l'utilisateur.
"""
from __future__ import annotations

import copy
import math
import re
import unicodedata

from . import questionnaire as QU
from .migration import migrer
from .moteur import CODES_TOITURE, NB_MURS_MAX, ORIENTATIONS, QUESTIONS_VERRIERE, REFERENTIEL, parametres
from .questions import PRECISION_TYPE_LOCAL, SURFACE_BATIMENT, option_aucun

BORNES = {"E-30": (0, 4)}  # bornes particulières ; tous les autres nombres doivent être positifs ou nuls


def _cle(s: str) -> str:
    s = unicodedata.normalize("NFKC", str(s)).lower().replace("’", "'").replace("...", "…")
    return re.sub(r"\s+", " ", s).strip()


def _option(v, options):
    """Option correspondante (à la casse, aux espaces et aux apostrophes près), ou None."""
    if v in options:
        return v
    k = _cle(v)
    return next((o for o in options if _cle(o) == k), None)


def nombre(v):
    """Nombre, ou texte « 2,5 » / « 60 » converti ; None si inexploitable."""
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return v if math.isfinite(v) else None  # NaN, Infinity : JSON non conforme (audit du 23/12/2026)
    try:
        x = float(str(v).strip().replace(" ", "").replace(" ", "").replace(",", "."))
    except ValueError:
        return None
    if not math.isfinite(x):
        return None
    return int(x) if x.is_integer() and re.fullmatch(r"\s*-?\d+\s*", str(v)) else x


def _questions(sections):
    return {q["code"]: q for s in sections for q in s["questions"]}


QUESTIONS = {
    "batiment": {**_questions(REFERENTIEL["batiment"]), "B-SURF": SURFACE_BATIMENT},
    "locaux": {**_questions(REFERENTIEL["locaux"]), "L-02-P": PRECISION_TYPE_LOCAL,
               "BA-18": {"code": "BA-18", "type": "nombre", "libelle": "Débit maximal de ventilation mécanique"},
               **{q["code"]: q for q in QUESTIONS_VERRIERE}},
    "espaces": _questions(REFERENTIEL["espaces"]),
}
MUR = {q["code"]: q for q in REFERENTIEL["mur"]}


def _valeur(q: dict, v, ou: str, notes: list[str]):
    """Valeur normalisée de la question ``q``, ou ``None`` pour la retirer."""
    code, typ = q["code"], q["type"]
    if v in (None, "", []):
        return None
    if typ == "choix":
        o = _option(v, q["options"]) if isinstance(v, str) else None
        if o is None:
            notes.append(f"{ou} : réponse « {v} » hors liste pour {code}, retirée (donnée manquante).")
        elif o != v:
            notes.append(f"{ou} : « {v} » lu comme « {o} » pour {code}.")
        return o
    if typ == "multi":
        vals = v if isinstance(v, list) else [x for x in re.split(r"\s*;\s*", str(v)) if x]
        bons = []
        for x in vals:
            o = _option(x, q["options"]) if isinstance(x, str) else None
            if o is None:
                notes.append(f"{ou} : option « {x} » hors liste pour {code}, retirée.")
            elif o not in bons:
                bons.append(o)
        aucun = option_aucun(q["options"])
        if aucun in bons and set(bons) - {aucun, "Je ne sais pas"}:  # « Aucun » exclusif (B6) : les réponses précises l'emportent
            notes.append(f"{ou} : « {aucun} » retiré pour {code}, incompatible avec les autres réponses cochées.")
            bons.remove(aucun)
        return [o for o in q["options"] if o in bons] or None
    if typ == "nombre":
        if code == "B-24" and isinstance(v, str) and _cle(v) == "inconnu":
            return "inconnu"
        x = nombre(v)
        bas, haut = BORNES.get(code, (0, None))
        if x is None:
            notes.append(f"{ou} : « {v} » n'est pas un nombre pour {code}, retiré (donnée manquante).")
            return None
        if x < bas or (haut is not None and x > haut):
            notes.append(f"{ou} : {code} = {v} hors des valeurs possibles, retiré (donnée manquante).")
            return None
        if x != v:
            notes.append(f"{ou} : « {v} » lu comme {x} pour {code}.")
        return x
    if typ == "case":
        return bool(v) or None
    return str(v).strip() or None


def _entite(d: dict, questions: dict, ou: str, notes: list[str], garder=("_id", "observations", "aucune_baie", "murs")):
    out = {}
    for k, v in (d or {}).items():
        if k in garder:
            out[k] = v
        elif k in questions:
            v2 = _valeur(questions[k], v, ou, notes)
            if v2 is not None:
                out[k] = v2
        else:
            notes.append(f"{ou} : champ « {k} » inconnu, ignoré.")
    return out


def _murs(murs, ou: str, notes: list[str]):
    if not isinstance(murs, list):
        return []
    if len(murs) > NB_MURS_MAX:
        notes.append(f"{ou} : {len(murs)} murs extérieurs ; seuls les {NB_MURS_MAX} premiers sont pris en compte.")
    out = []
    q_baies = MUR["MEX-08"]["options"]
    for i, m in enumerate(murs[:NB_MURS_MAX], start=1):
        m2 = {}
        if not isinstance(m, dict):  # structure abîmée : mur ignoré plutôt qu'un plantage
            notes.append(f"{ou}, mur {i} illisible : ignoré.")
            continue
        for k, v in m.items():
            if k == "baies":
                baies = {}
                if not isinstance(v, dict):
                    notes.append(f"{ou}, mur {i} : baies illisibles, ignorées.")
                    v = {}
                for t, n in v.items():
                    t2 = _option(t, q_baies)
                    if t2 is None:
                        notes.append(f"{ou}, mur {i} : type de baie « {t} » inconnu, ignoré.")
                        continue
                    if isinstance(n, str) and _cle(n) == "x":
                        baies[t2] = "x"
                        continue
                    x = nombre(n)
                    if x is None or x < 0:
                        notes.append(f"{ou}, mur {i} : nombre de baies « {n} » invalide pour {t2}, compté comme non relevé.")
                        baies[t2] = "x"
                    else:
                        baies[t2] = x
                if baies:
                    m2["baies"] = baies
            elif k in MUR:
                v2 = _valeur(MUR[k], v, f"{ou}, mur {i}", notes)
                if v2 is not None:
                    m2[k] = v2
        out.append(m2)
    return out


def valider(donnees: dict) -> tuple[dict, list[str]]:
    """Saisie normalisée et liste des corrections apportées."""
    notes = []
    if not isinstance(donnees, dict):  # fichier qui n'est pas une saisie : rien d'exploitable
        notes.append("Saisie illisible : ignorée.")
        donnees = {}
    d = migrer(copy.deepcopy(donnees))
    a = d.get("audit")  # C2-03 : identification de l'audit, textes courts seulement
    if a is not None and not isinstance(a, dict):
        notes.append("Bloc « audit » (identification) illisible : ignoré.")
    out = {"audit": {str(k): str(v)[:300] for k, v in (a if isinstance(a, dict) else {}).items()
                     if isinstance(v, (str, int, float)) and not isinstance(v, bool)
                     and k not in ("batiments_questionnaire", "jours_chauds")}}
    a = a if isinstance(a, dict) else {}
    if isinstance(a.get("batiments_questionnaire"), list):  # Q1-bis : noms d'usage des bâtiments
        bats = [str(x).strip()[:60] for x in a["batiments_questionnaire"] if isinstance(x, str) and x.strip()][:20]
        if bats:
            out["audit"]["batiments_questionnaire"] = bats
    jc = a.get("jours_chauds")
    if isinstance(jc, (int, float)) and not isinstance(jc, bool) and 0 <= jc <= 366:
        out["audit"]["jours_chauds"] = int(jc)
    b = d.get("batiment") if isinstance(d.get("batiment"), dict) else {}
    out["batiment"] = _entite({k: v for k, v in b.items() if k != "toitures_sup"}, QUESTIONS["batiment"], "Bâtiment",
                              notes, garder=())
    q_toit = {k: q for k, q in QUESTIONS["batiment"].items() if k in CODES_TOITURE}
    sup = b.get("toitures_sup")
    if isinstance(sup, list):  # toitures 2 et suivantes (V3)
        toits = [_entite(t, q_toit, f"Toiture {i}", notes, garder=()) for i, t in enumerate(sup, start=2) if isinstance(t, dict)]
        if toits:
            out["batiment"]["toitures_sup"] = toits
    elif sup is not None:
        notes.append("Bloc « toitures_sup » (toitures supplémentaires) illisible : ignoré.")
    facades = {}
    q_fac = {q["code"]: q for q in REFERENTIEL["facades"][1:]}
    for o, f in (d.get("facades") if isinstance(d.get("facades"), dict) else {}).items():
        if o not in ORIENTATIONS:
            notes.append(f"Façade « {o} » inconnue, ignorée.")
            continue
        if not isinstance(f, dict):
            notes.append(f"Façade {o} illisible : ignorée.")
            continue
        f2 = {"F-01": True} if (f or {}).get("F-01") else {}
        for k, v in (f or {}).items():
            if k in q_fac:
                v2 = _valeur({**q_fac[k], "type": "choix"}, v, f"Façade {o}", notes)
                if v2 is not None:
                    f2[k] = v2
        facades[o] = f2
    out["facades"] = facades
    for cle, nom in (("locaux", "Local"), ("espaces", "Espace")):
        liste = []
        brut = d.get(cle) or []
        if not isinstance(brut, list):  # structure abîmée : bloc ignoré plutôt qu'un plantage
            notes.append(f"Bloc « {cle} » illisible : ignoré.")
            brut = []
        for i, x in enumerate(brut, start=1):
            if not isinstance(x, dict):
                notes.append(f"{nom} {i} illisible : ignoré.")
                continue
            ou = f"{nom} {i}" + (f" « {x.get('L-01') or x.get('E-01')} »" if (x.get("L-01") or x.get("E-01")) else "")
            x2 = _entite(x, QUESTIONS[cle], ou, notes)
            if "murs" in x2:
                x2["murs"] = _murs(x2["murs"], ou, notes)
            liste.append(x2)
        out[cle] = liste
    params = {}
    for k, v in (d.get("parametres") if isinstance(d.get("parametres"), dict) else {}).items():
        x = nombre(v)
        if k not in parametres(None):
            notes.append(f"Seuil « {k} » inconnu, ignoré.")
        elif x is None:
            notes.append(f"Seuil {k} = « {v} » n'est pas un nombre : valeur de la méthode conservée.")
        else:
            params[k] = x
    out["parametres"] = params
    reps = []
    brut = d.get("questionnaires") if isinstance(d.get("questionnaires"), list) else []
    for i, r in enumerate(brut, start=1):
        if not isinstance(r, dict):
            notes.append(f"Questionnaire {i} illisible : ignoré.")
            continue
        r2 = {k: v for k, v in r.items() if k in ("_id", "source", "horodatage") and isinstance(v, str)}
        for k, v in QU.normaliser(r).items():  # réponses antérieures au questionnaire V1.0 converties
            if k in QU.PAR_CODE:
                v2 = _valeur(QU.PAR_CODE[k], v, f"Questionnaire {i}", notes)
                if v2 is not None:
                    r2[k] = v2
        reps.append(r2)
    out["questionnaires"] = reps
    if d.get("photos"):
        from .photos import valider as valider_photos
        out["photos"] = valider_photos(d["photos"], notes)
    if d.get("diagnostic_externe"):
        from .travaux import valider_externe
        out["diagnostic_externe"], n_e = valider_externe(d["diagnostic_externe"])
        notes += n_e
    if d.get("travaux"):
        from .travaux import valider_saisie
        out["travaux"], n_t = valider_saisie(d["travaux"])
        notes += n_t
    return out, notes
