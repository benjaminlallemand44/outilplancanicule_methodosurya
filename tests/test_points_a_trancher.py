"""Vérifie que l'outil se comporte comme l'annonce docs/points_a_trancher.md (sans juger le choix).

Depuis la 0.6.0, le moteur suit les règles V3 du 20/12/2026, qui intègrent plusieurs points tranchés (B1, B3, B4,
F1, F9…) ; les tests ci-dessous décrivent le comportement V3 et signalent les écarts avec les accords d'équipe."""
from __future__ import annotations

from cas_base import DERNIER, SUPPR, donnees, evaluer, moteur, mur, solution
from surya.rapport import TYPES_ALERTE

R, AO, EP, SR, NR, NC = (moteur.RECOMMANDE, moteur.A_OPTIMISER, moteur.EN_PLACE, moteur.SOUS_RESERVE,
                         moteur.NON_RECOMMANDE, moteur.NON_CONCERNE)


def test_a3_debit_non_renseigne_sous_reserve():
    # annoncé « Sous réserve (VM-9) » : le statut est bon, mais la règle retenue est VM-7 (QM-01)
    assert evaluer(donnees(local={"BA-18": SUPPR}), "VM")[1] == SR


def test_b1_deux_murs_meme_orientation():
    """Orientations distinctes (B1, reprise dans la V3). Écart : la V3 classe le local mono-orienté « Non
    recommandé » (VN-10), l'accord d'équipe disait « Sous réserve » (signalé à SURYA)."""
    assert evaluer(donnees(local={"murs": [mur(), mur()]}), "VN")[:2] == ("VN-10", NR)
    assert evaluer(donnees(local={"murs": [mur(), mur(orientation="N")]}), "VN")[:2] == ("VN-7", R)


def test_b2_toiture_sans_bloc():
    for bat in ({"B-21": "Non"}, {"B-18": "Autre", "B-21": "Non"}, {"B-22": "Autre"}):
        x = moteur.calculer(donnees(bat=bat, local=DERNIER))["locaux"][0]
        s = solution(x, "Toiture")
        assert (s["statut"], s["blocs"]) == (SR, [])


def test_b3_terrasse_prioritaire():
    x = moteur.calculer(donnees(bat={"B-18": "Toiture-terrasse", "B-19": "Isolée", "B-20": 35}, local=DERNIER))["locaux"][0]
    assert solution(x, "Toiture")["blocs"] == ["TT"]


def test_b4_toiture_v3():
    """B4 (réponse SURYA, reprise dans la V3) : défauts TT-1 et CA-5, état et ancienneté de l'isolant pris en compte
    (B-23, B-27, B-30, B-31, B-33) ; insuffisance d'isolant « À optimiser » en combles comme en rampants."""
    x = moteur.calculer(donnees(bat={"B-18": "Toiture-terrasse", "B-19": SUPPR}, local=DERNIER))["locaux"][0]
    assert x["blocs"]["TT"]["regle"] == "TT-2" and x["blocs"]["TT"]["manquante"]
    ca = {"B-22": "Sous pente", "B-24": 25}
    assert evaluer(donnees(bat=ca, local=DERNIER), "CA")[:2] == ("CA-3", EP)
    assert evaluer(donnees(bat=dict(ca, **{"B-23": ["Tassée"], "B-33": "Plus de 10 ans"}), local=DERNIER), "CA")[:2] == \
        ("CA-4", AO)
    assert evaluer(donnees(bat=dict(ca, **{"B-27": "Oui", "B-33": "Plus de 10 ans"}), local=DERNIER), "CA")[:2] == ("CA-6", SR)
    assert evaluer(donnees(bat={"B-24": 29}, local=DERNIER), "CP")[:2] == ("CP-9", AO)
    assert evaluer(donnees(bat=dict(ca, **{"B-24": 19}), local=DERNIER), "CA")[:2] == ("CA-2", AO)


def test_b5_fenetre_de_toit_et_veranda_partagent_les_reponses():
    loc = {"MEX-14": "Oui", "MEX-15": ["Fenêtre de toit (type Velux)", "Véranda"], "MEX-16": "Non",
           "MEX-18": ["Store extérieur"], "MEX-19": "Hors service ou dégradée", "MEX-20": "Marque et modèle identifiables",
           "MEX-21": "Oui", "MEX-22": "Oui", "MEX-24": "Oui"}
    x = moteur.calculer(donnees(local=loc))["locaux"][0]
    # B5 : la verrière a sa propre série ; sans elle, la protection de la verrière reste à renseigner
    assert x["blocs"]["FT"]["regle"] == "FT-2" and x["blocs"]["VV"]["manquante"]
    x = moteur.calculer(donnees(local=dict(loc, **{"MEX-16-V": "Non", "MEX-18-V": ["Store extérieur"],
                                                   "MEX-19-V": "Hors service ou dégradée"})))["locaux"][0]
    assert (x["blocs"]["FT"]["regle"], x["blocs"]["VV"]["regle"], x["blocs"]["VVE"]["regle"]) == ("FT-2", "VV-2", "VVE-4")


def test_b7_regle_indeterminee_masque_les_suivantes():
    d = donnees(local={"murs": [mur(MEX_07=SUPPR), mur(orientation="SO", MEX_07="Faible")]})
    assert evaluer(d, "PH")[:3] == ("PH-1", SR, True)


def test_b8_nu_exterieur_avec_debord():
    d = donnees(local={"murs": [mur(MEX_04="Nu extérieur", MEX_05=SUPPR, MEX_07="Faible")]})
    assert evaluer(d, "PV")[:2] == ("PV-8", R)


def test_b9_sous_sol_traite_comme_un_etage():
    assert evaluer(donnees(local={"L-09": "Sous-sol"}, fac={"S": {"F-03": "Non"}}), "PV")[:2] == ("PV-5", SR)


def test_b11_mutualisation_sans_rattachement():
    from cas_base import LOCAL, fusion
    rdc = fusion(LOCAL, {"L-09": "RDC", "L-01": "Local d'en face"})
    x = moteur.calculer(donnees(locaux=[rdc]))["espaces"][0]
    assert "OA-AL1" in {a for s in x["solutions"] for a in s["alertes"]}


def test_b12_occupation_et_effectif_adultes():
    assert evaluer(donnees(local={"L-02": "Salle polyvalente", "L-03": 10, "L-04": 50}), "CO")[:2] == ("CO-3", EP)
    # EX-AL divise par E-06, adultes compris : 60 m² pour 70 élèves + 10 adultes → 0,75 < 0,8
    assert moteur.calculer(donnees(espace={"E-14": 60, "E-06": 80}))["espaces"][0]["EX-AL"] == 1


def test_b13_br_al_si_brasseurs_envisages_et_d1_types():
    """Appliqué le 15/12/2026 : BR-AL seulement si les brasseurs sont envisagés."""
    x = moteur.calculer(donnees(local={"PL-03": 2.0}))["locaux"][0]
    s = solution(x, "Mise en place de brasseurs d'air plafonniers")
    assert s["statut"] == NR and s["alertes"] == []
    x = moteur.calculer(donnees())["locaux"][0]
    s = solution(x, "Mise en place de brasseurs d'air plafonniers")
    assert s["statut"] in (R, SR, AO) and s["alertes"] == ["BR-AL"]
    assert TYPES_ALERTE == {"BR-AL": "VA", "VN-AL1": "VA", "VN-AL2": "INFO", "VN-AL3": "INFO", "VM-AL": "INFO", "AM-AL": "AL", "VV-AL": "AL",
                            "EX-AL": "INFO", "OA-AL1": "INFO", "OA-AL2": "AL", "OA-AL3": "AL", "PR-AL1": "AL",
                            "PR-AL2": "AL", "PR-AL3": "AL", "PR-AL4": "INFO"}


def test_c4_c6_c7():
    from surya.questions import SECTIONS_LOCAL
    codes = [q["code"] for s in SECTIONS_LOCAL for q in s["questions"]]
    assert "MEX-27" in codes and "MEX-25b" not in codes  # V3 : MEX-25b devient MEX-27
    f = {q["code"]: q["options"] for q in moteur.REFERENTIEL["facades"]}
    assert "Non évalué" in f["F-05"] and all("Non évalué" not in f[k] for k in ("F-02", "F-03", "F-04"))
    assert moteur.NB_MURS_MAX == 8  # C6 tranché le 21/12/2026 : 8 murs au plus


# ------------------------------------------------------------------ décisions appliquées le 15/12/2026
def test_decisions_appliquees_et_mode_excel():
    """V3 : B1 et F1 font partie des règles (orientations distinctes, VM-9 avant le défaut) ; restent optionnelles
    les décisions d'outil B5, B13, F3 et F4. La comparaison avec l'Excel V1-2 utilise archives/moteur_0_5_0."""
    assert moteur.DECISIONS == {"B5", "B13", "F3", "F4"}
    d = donnees(local={"murs": [mur(), mur()]})
    assert moteur.calculer(d, decisions=frozenset())["locaux"][0]["blocs"]["VN"]["regle"] == "VN-10"
    assert moteur.calculer(d)["locaux"][0]["blocs"]["VN"]["regle"] == "VN-10"


def test_b5_series_fenetres_de_toit_et_verrieres():
    """Local avec les deux familles : la verrière a ses propres réponses (MEX-16-V, 18-V, 19-V)."""
    from surya.questions import QUESTIONS_VERRIERE, libelle, visible
    base = {"MEX-14": "Oui", "MEX-15": ["Fenêtre de toit (type Velux)", "Verrière"], "MEX-16": "Non",
            "MEX-18": ["Aucune"], "MEX-16-V": "Oui", "MEX-18-V": ["Store extérieur"], "MEX-19-V": "Bon état"}
    x = moteur.calculer(donnees(local=base))["locaux"][0]
    assert (x["blocs"]["VN"]["regle"], x["blocs"]["VV"]["regle"]) == ("VN-8", "VV-5")
    x0 = moteur.calculer(donnees(local=base), decisions=moteur.DECISIONS - {"B5"})["locaux"][0]
    assert x0["blocs"]["VV"]["regle"] != "VV-5"
    # questions : visibles seulement avec les deux familles, libellé précisé
    c = moteur.calculer(donnees(local=base))["locaux"][0]["etats"]
    assert all(visible(q["code"], c, base, {}) for q in QUESTIONS_VERRIERE)
    q16 = {"code": "MEX-16", "libelle": "Ouvrant"}
    assert "fenêtres de toit" in libelle(q16, base)
    seul = dict(base, **{"MEX-15": ["Verrière"]})
    c = moteur.calculer(donnees(local=seul))["locaux"][0]["etats"]
    assert not any(visible(q["code"], c, seul, {}) for q in QUESTIONS_VERRIERE)
    assert libelle(q16, seul) == "Ouvrant"


def test_f3_toiture_sous_reserve_si_type_inconnu():
    bat = {"B-18": SUPPR, "B-21": "Oui", "B-22": "En comble perdu"}
    x = moteur.calculer(donnees(bat=bat, local=DERNIER))["locaux"][0]
    s = solution(x, "Toiture")
    assert (s["statut"], s["blocs"], s["cas_inconnu"]) == (SR, [], True)
    x = moteur.calculer(donnees(bat=bat, local=DERNIER), decisions=frozenset())["locaux"][0]
    assert solution(x, "Toiture")["blocs"] == ["CP"]


def test_f4_alertes_ombrage_adosse_meme_si_donnee_manquante():
    d = donnees(espace={"E-21": SUPPR})
    x = moteur.calculer(d)["espaces"][0]
    s = solution(x, "Ombrage rapporté adossé au bâtiment")
    if s["statut"] == SR and x["blocs"]["OA"]["manquante"]:
        assert {"OA-AL2", "OA-AL3"} <= set(s["alertes"])
        x0 = moteur.calculer(d, decisions=frozenset())["espaces"][0]
        assert not {"OA-AL2", "OA-AL3"} & set(solution(x0, "Ombrage rapporté adossé au bâtiment")["alertes"])


def test_b6_aucun_exclusif_a_l_import():
    from surya.validation import valider
    d = donnees(local={"L-10": ["Aucun", "Ventilateur de plafond"]})
    from surya.questions import SECTIONS_LOCAL
    opts = next(q["options"] for s in SECTIONS_LOCAL for q in s["questions"] if q["code"] == "L-10")
    if "Ventilateur de plafond" not in opts:
        d["locaux"][0]["L-10"] = ["Aucun", next(o for o in opts if o != "Aucun")]
    propre, notes = valider(d)
    assert "Aucun" not in propre["locaux"][0]["L-10"] and any("« Aucun » retiré" in n for n in notes)
    propre, _ = valider(donnees(local={"L-10": ["Aucun"]}))
    assert propre["locaux"][0]["L-10"] == ["Aucun"]
