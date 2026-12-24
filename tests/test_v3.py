"""Nouveautés des règles V3 du 20/12/2026 (version 0.6.0 de l'outil)."""
from __future__ import annotations

from cas_base import BATIMENT, DERNIER, donnees, evaluer, moteur, mur, solution
from surya.migration import migrer
from surya.validation import valider

R, AO, EP, SR, NR, NC = (moteur.RECOMMANDE, moteur.A_OPTIMISER, moteur.EN_PLACE, moteur.SOUS_RESERVE,
                         moteur.NON_RECOMMANDE, moteur.NON_CONCERNE)
TERRASSE_OK = {"B-18": "Toiture-terrasse", "B-19": "Isolée", "B-20": 35, "B-30": "Bon état", "B-31": "Moins de 10 ans",
               "B-32": "Non", "B-21": "Non"}


# ------------------------------------------------------------------ migration des saisies 0.5.0
def test_migration_mex29_vers_mex38_par_mur():
    ancien = {"batiment": {"B-29": 900}, "locaux": [{
        "MEX-29": ["Volets roulants", "Casquette, débord ou balcon"], "MEX-25b": ["Grilles"],
        "L-02": "Classe", "murs": [{"orientation": "S"}, {"orientation": "N"}]}],
        "espaces": [{"E-32": "Pleine terre ou sol fondable"}]}
    d = migrer(ancien)
    assert d["batiment"] == {"B-SURF": 900}
    l = d["locaux"][0]
    assert "MEX-29" not in l and "MEX-25b" not in l and l["MEX-27"] == ["Grilles"]
    assert [m["MEX-38"] for m in l["murs"]] == [["Volet roulant"], ["Volet roulant"]]
    assert d["espaces"][0]["E-32"].startswith("Sol sur terrain naturel")
    assert migrer(d) == d  # idempotente (conversion en place)


def test_validation_applique_la_migration():
    propre, _ = valider({"batiment": {"B-29": 1500}, "locaux": [{"L-01": "A", "MEX-29": ["Stores"],
                                                                 "murs": [{"orientation": "S"}]}]})
    assert propre["batiment"]["B-SURF"] == 1500
    assert propre["locaux"][0]["murs"][0]["MEX-38"] == ["Store extérieur (toile, store vénitien, store banne)"]


# ------------------------------------------------------------------ toitures multiples
def test_toitures_multiples_statut_le_plus_defavorable():
    une = donnees(bat=TERRASSE_OK, local=DERNIER)
    assert solution(moteur.calculer(une)["locaux"][0], "Toiture")["statut"] == EP
    deux = donnees(bat=dict(TERRASSE_OK, toitures_sup=[{"B-18": "Toiture-terrasse", "B-19": "Non isolée", "B-32": "Non",
                                                            "B-21": "Non"}]), local=DERNIER)
    x = moteur.calculer(deux)["locaux"][0]
    s = solution(x, "Toiture")
    assert s["statut"] == R  # TT-1 (toiture 2) l'emporte sur TT-2 (toiture 1)
    assert x["blocs"]["TT·2"]["regle"] == "TT-1"
    trois = donnees(bat=dict(TERRASSE_OK, toitures_sup=[{"B-18": "Toiture-terrasse", "B-19": "Non isolée", "B-32": "Non",
                                                          "B-21": "Non"},
                                                         {"B-18": "Fibrociment", "B-19": "Non isolée", "B-21": "Non"}]),
                    local=DERNIER)
    assert solution(moteur.calculer(trois)["locaux"][0], "Toiture")["statut"] == SR  # TT-4 (fibrociment avant 1997)


def test_toitures_multiples_sans_effet_hors_dernier_niveau():
    d = donnees(bat=dict(TERRASSE_OK, toitures_sup=[{"B-18": "Fibrociment"}]))
    assert solution(moteur.calculer(d)["locaux"][0], "Toiture")["statut"] == NC


def test_validation_des_toitures_supplementaires():
    propre, _ = valider(donnees(bat=dict(TERRASSE_OK, toitures_sup=[{"B-18": "Bac acier", "B-19": "Isolée", "B-20": "12"}])))
    t = propre["batiment"]["toitures_sup"][0]
    assert t["B-18"] == "Bac acier" and t["B-20"] == 12


# ------------------------------------------------------------------ amiante (AM-AL)
def test_alerte_generale_amiante():
    assert moteur.calculer(donnees())["alertes_batiment"] == []  # B-34 = Oui dans le profil
    assert moteur.calculer(donnees(bat={"B-34": "Non"}))["alertes_batiment"] == ["AM-AL"]
    assert moteur.calculer(donnees(bat={"B-34": "Non", "B-01": "Après 1997"}))["alertes_batiment"] == []
    sans_date = {k: v for k, v in BATIMENT.items() if k not in ("B-01", "B-34")}
    assert moteur.calculer(donnees(bat=None) | {"batiment": sans_date})["alertes_batiment"] == ["AM-AL"]


def test_alerte_amiante_dans_le_compte_rendu():
    import sorties
    from surya.rapport import generer_pdf
    t = sorties.texte(generer_pdf(donnees(bat={"B-34": "Non"})))
    assert "AM-AL" in t and "tout le bâtiment" in t


# ------------------------------------------------------------------ ventilation et protections (V3)
def test_vn11_procedure_et_vn_al3():
    sans = moteur.calculer(donnees(local={"murs": [mur(), mur(orientation="N")]}))["locaux"][0]
    s = solution(sans, "Par ventilation naturelle nocturne")
    assert s["statut"] == R and "VN-AL3" in s["alertes"]
    avec = moteur.calculer(donnees(bat={"B-29": "Oui"}, local={"murs": [mur(), mur(orientation="N")]}))["locaux"][0]
    s = solution(avec, "Par ventilation naturelle nocturne")
    assert (avec["blocs"]["VN"]["regle"], s["statut"]) == ("VN-11", EP) and s["alertes"] == []


def test_mex41_seuil_un_metre_cinquante():
    assert evaluer(donnees(local={"murs": [mur(MEX_41=1.5)]}), "VN")[:2] == ("VN-10", NR)
    assert evaluer(donnees(local={"murs": [mur(MEX_41=1.51)]}), "VN")[:2] == ("VN-12", R)
    assert evaluer(donnees(local={"murs": [mur(MEX_41=None)]}), "VN")[1] == SR  # hauteur à mesurer


def test_etat_des_protections_non_evalue():
    """Méthode V2.1 : PV-15 est supprimée ; le doute reste traité par la règle générale (donnée inconnue : sous réserve)."""
    assert "PV-15" not in moteur.REGLES
    m = mur(MEX_38=["Brise-soleil orientable"], MEX_39="Oui", MEX_40="Non évalué")
    assert evaluer(donnees(local={"murs": [m]}), "PV")[:3] == ("PV-14", SR, True)
    volets = mur(MEX_38=["Volet roulant"], MEX_39="Oui", MEX_40="Non évalué")  # à optimiser quel que soit leur état
    assert evaluer(donnees(local={"murs": [volets]}), "PV")[:3] == ("PV-13", AO, False)


def test_vm_al_absence_de_ventilation_mecanique():
    """Méthode V2.1 : alerte d'information quand le local n'a pas de ventilation mécanique ; statut inchangé."""
    def vm(**kw):
        return solution(moteur.calculer(donnees(**kw))["locaux"][0], "Par ventilation mécanique nocturne")
    s = vm(bat={"B-09": "Non"})
    assert s["statut"] == NR and s["alertes"] == ["VM-AL"]
    assert vm(bat={"B-09": "Oui"}, local={"BA-15": "Non"})["alertes"] == ["VM-AL"]
    assert vm(bat={"B-09": "Oui"}, local={"BA-15": "Oui"})["alertes"] == []


def test_equation_1_plusieurs_brasseurs():
    """Équation 1 du document de méthode : diamètre / √(surface / nombre), et non diamètre / (√surface / nombre)."""
    bp = {"BA-05": "Présent et fonctionnel", "BA-06": 4, "BA-09": 120, "BA-11": "Oui", "BA-12": 250, "BA-13": 200,
          "BA-14": 350, "L-03": 60}
    assert evaluer(donnees(local=bp), "BP")[:2] == ("BP-5", EP)  # 1,2 / √15 = 0,31
    assert evaluer(donnees(local=dict(bp, **{"BA-06": 1, "BA-09": 150})), "BP")[:2] == ("BP-4", AO)  # 1,5 / √60 = 0,19


def test_definitions_de_toutes_les_solutions():
    from surya.definitions import DEFINITIONS
    d = donnees()
    d["espaces"] = d.get("espaces") or [{}]
    res = moteur.calculer(d)
    assert {b for x in res["locaux"] + res["espaces"] for b in x["blocs"]} <= set(DEFINITIONS) | {"TO"}  # TO : local hors dernier niveau


def test_films_au_nord_choix_d_interpretation():
    """Point signalé à SURYA : un local sans baie exposée (nord seul) n'a pas PV-10 « en place » par vacuité."""
    regle, statut, _, _ = evaluer(donnees(local={"murs": [mur(orientation="N")]}), "PV")
    assert regle != "PV-10"
