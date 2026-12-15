"""Corrections tirées du compte rendu d'un diagnostic complet (docs/pistes_d_evolution.md, section 2 quater).

T26 (portes extérieures comptées comme ouvrants) et T29 (préau en bac acier) ne sont pas traités : décision de
l'équipe du 15/12/2026.
"""
from __future__ import annotations

import copy
import re

from cas_base import RACINE, donnees, moteur
import sorties
from surya import coherence as COH
from surya.questions import SECTIONS_ESPACE
from surya.rapport import _codes_alertes, generer_pdf


def test_t12_libelle_e32_support_du_sol():
    q = next(q for s in SECTIONS_ESPACE for q in s["questions"] if q["code"] == "E-32")
    assert q["libelle"].startswith("Support du sol de la cour")
    assert "Pleine terre ou sol fondable" in q["options"]  # options inchangées : audits existants compatibles


def test_t12_t24_t32_aides_a_la_saisie():
    src = (RACINE / "app.py").read_text(encoding="utf-8")
    aides = src[src.index("AIDES = {"):src.index("st.set_page_config")]
    for code, mot in (("E-32", "enrobé"), ("BA-18", "Laisser vide"), ("L-11", "direction"), ("PL-05", "soulever une dalle")):
        assert f'"{code}":' in aides and mot in aides, code


def test_t27_locaux_au_releve_identique():
    d = donnees()
    a = d["locaux"][0]
    d["locaux"] = [dict(a, **{"L-01": "Salle 1"}), dict(copy.deepcopy(a), **{"L-01": "Salle 2"}),
                   dict(copy.deepcopy(a), **{"L-01": "Salle 3", "L-02": "BCD"})]
    assert COH.locaux_identiques(d["locaux"]) == [(0, 1)]
    msgs = [m for c, i, m in COH.avertissements(d) if c == "locaux"]
    assert len(msgs) == 1 and "Salle 1" in msgs[0] and "L-10" in msgs[0]
    assert COH.locaux_identiques([{"L-01": "A"}, {"L-01": "B"}]) == []  # locaux à peine commencés


def test_t28_zero_ombre_avec_preau():
    e = {"E-09": "0 %", "E-10": ["Préau, auvent"], "E-14": 120}
    assert COH.avertissements_espace(e) and "Préau" in COH.avertissements_espace(e)[0]
    assert COH.avertissements_espace({"E-09": "0 %", "E-10": ["Aucune"], "E-14": 5})
    assert not COH.avertissements_espace({"E-09": "0 %", "E-10": ["Aucune"]})
    assert not COH.avertissements_espace({"E-09": "Entre 25 et 50 %", "E-10": ["Préau, auvent"], "E-14": 120})


def test_t30_ex_al_et_pr_al4_regroupees():
    d = donnees(espace={"E-14": 10})
    x = moteur.calculer(d)["espaces"][0]
    assert x.get("EX-AL") == 1 and any("PR-AL4" in s["alertes"] for s in x["solutions"])
    codes = _codes_alertes(x)
    assert "EX-AL" in codes and "PR-AL4" not in codes
    t = " ".join(sorties.texte(generer_pdf(d)).split())
    annexe = t[t.index("Annexe D — Alertes"):]
    annexe = annexe[:annexe.index("Annexe E")]
    assert "EX-AL" in annexe and "PR-AL4" not in annexe


def test_t31_surface_arrondie_dans_le_plan():
    from surya import plan
    src = (RACINE / "surya" / "plan.py").read_text(encoding="utf-8")
    assert "round(b['surface'])" in src
    d = donnees(local={"L-03": 52.55, "L-01": "Salle 1 RDC avec un nom assez long"})
    assert plan  # le module se charge
    assert "53 m²" in " ".join(sorties.texte(generer_pdf(d)).split())


def test_t31_justifications_non_tronquees():
    src = (RACINE / "surya" / "rapport.py").read_text(encoding="utf-8")
    assert not re.search(r"_court\(_motif|_court\(REGLES", src)
