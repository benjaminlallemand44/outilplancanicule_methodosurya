"""Saisies aléatoires au format des règles V3 (version 0.6.0), pour les invariants du moteur.

Même principe que ``fuzz_excel.tirage`` (qui reste au format 0.5.0 pour la comparaison avec l'Excel de calcul) :
réponses tirées au hasard dans le référentiel courant, ou profils « sans contrainte » de ``cas_base`` légèrement
modifiés pour atteindre les règles de faible priorité. Ajoute les questions de mur V3 (MEX-38 à MEX-41) et,
parfois, des toitures supplémentaires.
"""
from __future__ import annotations

import copy

from cas_base import BATIMENT, ESPACE, FACADE, LOCAL, MUR, moteur
from fuzz_excel import _entite, _muter, _pref, _reponse
from surya.questions import QUESTIONS_TOITURE

R = moteur.REFERENTIEL
BASE_LOCAL = {k: v for k, v in LOCAL.items() if k not in ("L-01", "murs")}


def _mur(rnd) -> dict:
    m = {}
    for q in R["mur"]:
        if q["type"] == "baies":
            b = {t: rnd.choice([1, 2, 5, "x"]) for t in rnd.sample(q["options"], rnd.choice([0, 1, 1, 2, 3]))}
            if b:
                m["baies"] = b
        else:
            v = _reponse(q, rnd, 0.1, rnd.choice([None, 0, 1, 2]))
            if v is not None:
                m[q["code"]] = v
    return m


def _toitures_sup(rnd) -> list[dict]:
    if rnd.random() > 0.25:
        return []
    return [_entite([{"questions": QUESTIONS_TOITURE}], rnd, rnd.choice([0.05, 0.2])) for _ in range(rnd.choice([1, 1, 2]))]


def _tirage_libre(rnd) -> dict:
    bat = _entite(R["batiment"], rnd, rnd.choice([0.05, 0.15, 0.4]))
    if rnd.random() < 0.15:
        bat["B-24"] = "inconnu"
    facades = {}
    for o in moteur.ORIENTATIONS:
        f = {q["code"]: _reponse({**q, "type": "choix"}, rnd, 0.1, _pref(rnd)) for q in R["facades"][1:]}
        f = {k: v for k, v in f.items() if v is not None}
        if rnd.random() < 0.8:
            f["F-01"] = True
        facades[o] = f
    locaux = []
    for _ in range(10):
        pv = rnd.choice([0.05, 0.2, 0.5])
        l = _entite(R["locaux"], rnd, pv)
        l.pop("MEX-01", None)
        if rnd.random() > pv:
            l["BA-18"] = rnd.choice([0, 50, 200, 500, 1000, 5000])
        if l.get("BA-06") is not None and rnd.random() < 0.8:
            l["BA-06"] = rnd.choice([1, 2, 3, 4])
        if rnd.random() < 0.12:
            l["aucune_baie"] = True
        murs = [_mur(rnd) for _ in range(rnd.choice([0, 1, 1, 2, 2, 3, 4]))]
        while murs and not murs[-1]:
            murs.pop()
        if murs:
            l["murs"] = murs
        locaux.append(l)
    espaces = [_entite(R["espaces"], rnd, rnd.choice([0.05, 0.2, 0.5])) for _ in range(5)]
    return {"batiment": bat, "facades": facades, "locaux": locaux, "espaces": espaces}


def tirage(rnd) -> dict:
    d = _tirage_libre(rnd)
    if rnd.random() < 0.5:
        d["batiment"] = _muter(BATIMENT, R["batiment"], rnd)
    sup = _toitures_sup(rnd)
    if sup:
        d["batiment"]["toitures_sup"] = sup
    if rnd.random() < 0.5:
        d["facades"] = {o: dict(FACADE, **({"F-0%d" % rnd.randint(2, 5): rnd.choice(["Oui", "Non"])}
                                            if rnd.random() < 0.3 else {})) for o in moteur.ORIENTATIONS}
    for i in range(len(d["locaux"])):
        if rnd.random() < 0.5:
            l = _muter(BASE_LOCAL, R["locaux"], rnd)
            murs = [dict(copy.deepcopy(MUR), orientation=rnd.choice(moteur.ORIENTATIONS)) for _ in range(rnd.choice([1, 1, 2]))]
            if rnd.random() < 0.3:
                murs[0] = _mur(rnd) or murs[0]
            if rnd.random() < 0.5:
                murs[0] = (d["locaux"][i].get("murs") or murs)[0]
            l["murs"] = murs
            d["locaux"][i] = l
    for i in range(len(d["espaces"])):
        if rnd.random() < 0.5:
            d["espaces"][i] = _muter(ESPACE, R["espaces"], rnd)
    vus = set()
    for cle, code in (("locaux", "L-01"), ("espaces", "E-01")):  # noms tirés au hasard : rendus uniques
        for x in d[cle]:
            if x.get(code) and x[code] in vus:
                x[code] = f"{x[code]} bis{len(vus)}"
            vus.add(x.get(code))
    for l in d["locaux"]:  # diviseurs nuls : traités comme donnée invalide (PàT A4), écartés ici
        for k in ("L-03", "PL-03", "BA-09", "BA-06"):
            if l.get(k) == 0:
                l[k] = 1
    return d
