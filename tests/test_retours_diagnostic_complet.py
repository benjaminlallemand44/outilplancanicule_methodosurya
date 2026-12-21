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
    # V3 : nouvelle option ; les anciennes réponses sont converties à l'ouverture (surya/migration.py)
    assert "Sol sur terrain naturel (terre, gazon, enrobé ou pavés)" in q["options"]
    from surya.migration import migrer
    assert migrer({"espaces": [{"E-32": "Pleine terre ou sol fondable"}]})["espaces"][0]["E-32"] == q["options"][0]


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


# ------------------------------------------------------------------ T19, T20, T23 (accord de l'utilisateur, 15/12/2026)
def test_t19_surface_totale_du_batiment_pour_information():
    from surya.questions import SECTIONS_BATIMENT
    from surya.validation import valider
    # code B-SURF depuis la 0.6.0 : B-29 est désormais une question SURYA (procédure d'ouverture nocturne)
    q = next(q for q in SECTIONS_BATIMENT[0]["questions"] if q["code"] == "B-SURF")
    assert q["info"] and q["type"] == "nombre"
    d = donnees(bat={"B-SURF": 1200})
    propre, _ = valider(d)
    assert propre["batiment"]["B-SURF"] == 1200
    assert moteur.calculer(d)["locaux"][0]["solutions"] == moteur.calculer(donnees())["locaux"][0]["solutions"]
    assert "B-SURF" not in moteur.REFERENTIEL["batiment"][0]["questions"].__repr__()  # référentiel SURYA intact
    ancien, _ = valider(donnees(bat={"B-29": 1200}))  # saisie 0.5.0 : surface sous B-29
    assert ancien["batiment"]["B-SURF"] == 1200 and "B-29" not in ancien["batiment"]


def test_t20_preciser_le_type_de_local_si_autre():
    from surya.questions import SECTIONS_LOCAL, visible
    from surya.validation import valider
    codes = [q["code"] for s in SECTIONS_LOCAL for q in s["questions"]]
    assert codes.index("L-02-P") == codes.index("L-02") + 1
    assert visible("L-02-P", {}, {"L-02": "Autre"}, {}) and not visible("L-02-P", {}, {"L-02": "Classe"}, {})
    propre, _ = valider(donnees(local={"L-02": "Autre", "L-02-P": "Salle informatique"}))
    assert propre["locaux"][0]["L-02-P"] == "Salle informatique"


def test_t23_libelles_mex34_mex35_et_aide():
    from surya.questions import SECTIONS_LOCAL
    q = {q["code"]: q for s in SECTIONS_LOCAL for q in s["questions"]}
    assert q["MEX-34"]["libelle"].startswith("La porte du local donne-t-elle sur un couloir ou un local voisin")
    assert q["MEX-34"]["options"] == ["Oui", "Non", "Non évalué"]
    assert "laisser passer l'air" in q["MEX-35"]["libelle"]
    assert '"MEX-34": "Sert à savoir si l\'air peut traverser' in (RACINE / "app.py").read_text(encoding="utf-8")
