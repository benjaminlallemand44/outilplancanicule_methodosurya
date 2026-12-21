"""Questionnaire usagers V1.0 (20/12/2026) : import CSV, aller-retour, questions conditionnelles, synthèse en
effectifs, matrice de correspondance M-01 à M-22 de la note de SURYA du 20/12/2026 et partie « Ressenti des usagers »
du PDF. Le questionnaire ne modifie aucun statut."""
from __future__ import annotations

import copy
import csv
import re
import io
import json

import pytest

import sorties
from cas_base import RACINE, moteur
from surya.moteur import REFERENTIEL
from surya import questionnaire as QU
from surya.rapport import generer_pdf

MODELE = (RACINE / "surya" / "exemple_questionnaires.csv").read_bytes()
EXEMPLE = json.loads((RACINE / "surya" / "exemple.json").read_text(encoding="utf-8"))
OPT = {q["code"]: q.get("options") for q in QU.QUESTIONS}


# ------------------------------------------------------------------ import CSV
def test_modele_vide_et_exemple():
    assert QU.lire_csv(QU.modele_csv()) == ([], [])
    reps, av = QU.lire_csv(MODELE)
    assert len(reps) == 14 and av == []


def _csv(lignes, sep=";", entetes=None):
    out = io.StringIO()
    w = csv.writer(out, delimiter=sep)
    w.writerow(entetes or list(lignes[0]))
    for l in lignes:
        w.writerow([l.get(h, "") for h in (entetes or list(lignes[0]))])
    return out.getvalue()


R1 = {"Q1": "Classe", "Q4": "Chaude", "Q5": "Inconfortable", "Q11": "Stores intérieurs ; Rideaux", "Q12": "Rarement",
      "Q13": "Elles gênent la ventilation ou l'aération (claquent, bloquent l'ouverture des fenêtres) ; Je n'y pense pas",
      "Q24": "Trop chaud l'après-midi ; « vraiment »"}
ATTENDU_R1 = {"Q1": "Classe", "Q4": "Chaude", "Q5": "Inconfortable", "Q11": ["Stores intérieurs", "Rideaux"],
              "Q12": "Rarement",
              "Q13": ["Elles gênent la ventilation ou l'aération (claquent, bloquent l'ouverture des fenêtres)",
                      "Je n'y pense pas"], "Q24": "Trop chaud l'après-midi ; « vraiment »"}


@pytest.mark.parametrize("sep", [";", ","])
@pytest.mark.parametrize("bom", [False, True])
def test_separateurs_et_bom(sep, bom):
    texte = _csv([R1], sep)
    contenu = ("﻿" + texte).encode("utf-8") if bom else texte.encode("utf-8")
    assert QU.lire_csv(contenu) == ([ATTENDU_R1], [])


@pytest.mark.parametrize("forme", ["{c} - {lib}", "{c}. {lib}", "{c}", "{c} {lib}", "{cl}"])
def test_entetes_avec_libelle_separateur_virgule(forme):
    """En-têtes « Q4 - libellé » (export de formulaire en ligne) avec le séparateur « , »."""
    ent = [forme.format(c=q["code"], lib=q["libelle"], cl=q["code"].lower()) for q in QU.QUESTIONS]
    lignes = [{e: R1.get(q["code"], "") for e, q in zip(ent, QU.QUESTIONS)}]
    assert QU.lire_csv(_csv(lignes, ",", ent)) == ([ATTENDU_R1], [])


@pytest.mark.parametrize("forme", ["{c} - {lib}", "{c}. {lib}"])
def test_entetes_avec_libelle_separateur_point_virgule(forme):
    ent = [forme.format(c=q["code"], lib=q["libelle"]) for q in QU.QUESTIONS]
    lignes = [{e: R1.get(q["code"], "") for e, q in zip(ent, QU.QUESTIONS)}]
    assert QU.lire_csv(_csv(lignes, ";", ent)) == ([ATTENDU_R1], [])


def test_colonnes_desordre_manquantes():
    ent = ["Q24", "Q13", "horodatage", "Q4", "Q11", "Q12", "Q1", "Q5"]
    r, av = QU.lire_csv(_csv([dict(R1, horodatage="2026-06-01 10:00")], ";", ent))
    assert r == [dict(ATTENDU_R1, horodatage="2026-06-01 10:00")] and av == []


def test_colonne_inconnue_signalee():
    r, av = QU.lire_csv("Q4;Commentaire;Q99\nChaude;rien;x\n")
    assert r == [{"Q4": "Chaude"}] and av


def test_accents_apostrophes_casse():
    texte = ("Q4;Q13;Q18\nTRÈS CHAUDE;Elles gênent la ventilation ou l’aération (claquent, bloquent l’ouverture des "
             "fenêtres);Non, pour des raisons de sécurité (intrusion, nuisibles, pluie…)\n")
    r, av = QU.lire_csv(texte)
    # Q13 est masquée (Q11 absente) : retirée et signalée (correctif ANO-19)
    assert r[0]["Q4"] == "Très chaude" and r[0]["Q18"] == OPT["Q18"][1] and "Q13" not in r[0]
    assert len(av) == 1 and "Q13" in av[0]


def test_reponses_hors_liste_signalees():
    r, av = QU.lire_csv("Q4;Q11;Q20\nBrûlante;\"Rideaux ; Parasol\";Oui, un ventilateur d'appoint mobile\n")
    assert r == [{"Q11": ["Rideaux"], "Q20": ["Oui, un ventilateur d'appoint mobile"]}]
    assert len(av) == 2 and "Brûlante" in av[0] and "Parasol" in av[1]


def test_lignes_vides_fichier_vide_mauvais_fichier():
    assert QU.lire_csv("Q4;Q5\n\n;\nChaude;\n\n") == ([{"Q4": "Chaude"}], [])
    assert QU.lire_csv(b"") == ([], ["Fichier vide."])
    assert QU.lire_csv(b"   \n") == ([], ["Fichier vide."])
    for mauvais in (b"nom,age\nPaul,3\n", "\x00\x01\x02".encode(), b"<html><body>Q4</body></html>"):
        r, av = QU.lire_csv(mauvais)
        assert r == [] and av


@pytest.mark.parametrize("contenu", [b"Q4;Q5\rChaude;Confortable\r", "xlsx", "pdf"])
def test_import_sans_plantage(contenu):
    if contenu == "xlsx":
        contenu = (RACINE / "reference" / "outil_aide_test_methode.xlsx").read_bytes()
    elif contenu == "pdf":
        contenu = (RACINE / "reference" / "questionnaire_confort_v01_2026-11-11.pdf").read_bytes()
    r, av = QU.lire_csv(contenu)
    assert r or av


def test_points_de_suspension_reconnus():
    """« ... » au lieu de « … » à l'intérieur d'une option est reconnu (correctif ANO-25)."""
    r, av = QU.lire_csv("Q18\nNon, pour des raisons de sécurité (intrusion, nuisibles, pluie...)\n")
    assert r == [{"Q18": OPT["Q18"][1]}] and not av


def test_csv_excel_windows_1252():
    contenu = QU.vers_csv([{"Q4": "Très chaude", "Q5": "Légèrement inconfortable", "Q8": "Très souvent"}]).encode("cp1252")
    r, av = QU.lire_csv(contenu)
    assert r == [{"Q4": "Très chaude", "Q5": "Légèrement inconfortable", "Q8": "Très souvent"}]


def test_multi_option_avec_virgule_dans_un_csv_virgule():
    """Réponses multiples séparées par « ; » dont une option contient une virgule, dans un CSV « , »."""
    texte = ('Q11,Q12,Q13\n"Stores intérieurs",Jamais,"Elles gênent la ventilation ou l\'aération (claquent, bloquent '
             'l\'ouverture des fenêtres) ; Autre"\n')
    r, av = QU.lire_csv(texte)
    assert r[0]["Q13"] == [OPT["Q13"][3], "Autre"] and not av


# ------------------------------------------------------------------ aller-retour
def _reponse_complete(i=0):
    r = {}
    for q in QU.QUESTIONS:
        o = q.get("options")
        if q["type"] == "texte":
            r[q["code"]] = f"Texte {i} ; « guillemets », virgule\net retour"
        elif q["type"] == "choix":
            r[q["code"]] = o[i % len(o)]
        else:
            r[q["code"]] = [o[i % len(o)], o[(i + 2) % len(o)]] if len(o) > 2 else [o[0]]
    return {k: v for k, v in r.items() if QU.visible(k, r)}


def test_aller_retour_usager_csv_import():
    for i in range(7):
        r = dict(_reponse_complete(i), horodatage="2026-06-0%d 10:00" % (i + 1))
        lu, av = QU.lire_csv(QU.vers_csv([r]).encode("utf-8-sig"))
        attendu = {k: (v.strip() if isinstance(v, str) else [o for o in OPT[k] if o in v])
                   for k, v in QU.normaliser(r).items()}
        assert lu == [attendu] and av == []


def test_export_reimport_synthese_identique():
    reps = QU.lire_csv(MODELE)[0]
    reps2 = QU.lire_csv(QU.vers_csv(reps).encode("utf-8-sig"))[0]
    assert QU.synthese(reps2) == QU.synthese(reps)


# ------------------------------------------------------------------ questions conditionnelles
@pytest.mark.parametrize("r,visibles", [
    ({}, {"Q12": False, "Q13": False, "Q14": False, "Q15": False, "Q17": True}),
    ({"Q11": ["Aucune"]}, {"Q12": False, "Q14": False, "Q15": False}),
    ({"Q11": ["Je ne sais pas"]}, {"Q12": False}),
    ({"Q11": ["Aucune", "Je ne sais pas"]}, {"Q12": False}),
    ({"Q11": ["Rideaux"]}, {"Q12": True, "Q13": True, "Q14": True, "Q15": True}),
    ({"Q11": ["Rideaux"], "Q12": "Souvent"}, {"Q13": True}),  # V1.0 : Q13 posée à tous ceux qui ont des protections
    ({}, {"Q9": False}), ({"Q8": "Jamais"}, {"Q9": False}), ({"Q8": "Rarement"}, {"Q9": True}),
    ({}, {"Q17b": True, "Q1-bis": True}),
    ({"Q16": ["Jamais"]}, {"Q17": True}),
    ({"Q16": ["Avant les cours"]}, {"Q17": True}),
    ({"Q16": ["Avant les cours", "Pendant les cours"]}, {"Q17": False}),
])
def test_visibilite(r, visibles):
    for code, v in visibles.items():
        assert QU.visible(code, r) == v, code


def test_reponse_masquee_ni_conservee_ni_comptee():
    r, _ = QU.lire_csv("Q11;Q12;Q15\nAucune;Jamais;Pas du tout efficaces\n")
    assert "Q12" not in r[0] and "Q15" not in r[0]


def test_reponse_masquee_non_comptee_dans_la_synthese():
    """La synthèse ne compte pas les réponses à des questions masquées (correctif ANO-19)."""
    reps = [{"Q11": ["Aucune"], "Q12": "Jamais"}] * 3
    assert QU.synthese(reps)["repartition"]["Q12"]["repondants"] == 0


# ------------------------------------------------------------------ questionnaire V1.0
def test_v1_questions_et_listes():
    """Questions de la V1.0 : Q1 et Q2 reprennent L-02 et L-09, Q3 le moment d'ensoleillement, Q1-bis et Q17b."""
    assert QU.COLONNES[:4] == ["Q1", "Q1-bis", "Q2", "Q3"] and "Q17b" in QU.COLONNES and len(QU.QUESTIONS) == 26
    assert "Bureau, salle des maîtres, salle de réunion" in OPT["Q1"]
    niveaux = next(q["options"] for t in REFERENTIEL["locaux"] for q in t["questions"] if q.get("code") == "L-09")
    assert OPT["Q2"] == niveaux
    assert OPT["Q3"] == ["Le matin", "Vers midi", "L'après-midi", "Jamais", "Je ne sais pas"]
    assert "Aucune difficulté" in OPT["Q13"] and OPT["Q20"][0] == "Non"
    assert "ni nom ni salle précise" in QU.PAR_CODE["Q24"]["libelle"]


def test_q1bis_seulement_avec_plusieurs_batiments():
    assert not QU.visible_batiments([]) and not QU.visible_batiments(["Bâtiment A"])
    assert QU.visible_batiments(["Bâtiment A", "Extension"])
    assert QU.options_q1bis(["A", " ", "B"]) == ["A", "B", "Je ne sais pas"]


def test_csv_entetes_v1():
    r, av = QU.lire_csv("Q1-bis;Q17b;Q2\nExtension;Oui;Dernier niveau\n")
    assert r == [{"Q1-bis": "Extension", "Q17b": "Oui", "Q2": "Dernier niveau"}] and not av
    r, av = QU.lire_csv("Q1 bis - Dans quel bâtiment;Q17b - Certaines fenêtres\nA;Non\n")
    assert r == [{"Q1-bis": "A", "Q17b": "Non"}] and not av


def test_anciennes_reponses_converties_ou_retirees():
    """Réponses enregistrées avant la V1.0 : Q20 convertie ; Q1 (texte libre), Q2 (étages), Q3 (orientation) retirées
    si elles ne figurent pas dans les nouvelles listes ; anciens en-têtes Q11.a à Q11.d lus comme Q12 à Q15."""
    assert QU.normaliser({"Q20": ["Climatiseur mobile", "Aucun"]})["Q20"] == ["Oui, un climatiseur mobile"]
    assert QU.normaliser({"Q20": ["Autre équipement"]}).get("Q20") is None
    r = QU.normaliser({"Q1": "Salle de classe 2", "Q2": "1er étage", "Q3": "Sud", "Q4": "Chaude"})
    assert r == {"Q4": "Chaude"}
    assert QU.normaliser({"Q2": "RDC"}) == {"Q2": "RDC"}
    assert QU.lire_csv("Q11;Q11.a;Q11.d\nRideaux;Jamais;Peu efficaces\n")[0] == \
        [{"Q11": ["Rideaux"], "Q12": "Jamais", "Q15": "Peu efficaces"}]
    assert QU.code_affiche("Q12") == "Q12"


# ------------------------------------------------------------------ synthèse en effectifs
JEU = [
    {"Q2": "Dernier niveau", "Q4": "Très chaude", "Q5": "Inconfortable", "Q6": "Plus froide", "Q7": "Peu tolérable",
     "Q8": "Souvent", "Q9": "Assez gênant", "Q10": "Souvent", "Q18": "Oui", "Q21": "Très souvent",
     "Q22": ["Toute la journée"], "Q23": "Très gênant", "Q11": ["Stores intérieurs"], "Q12": "Jamais",
     "Q15": "Peu efficaces", "Q20": ["Non"]},
    {"Q2": "RDC", "Q4": "Chaude", "Q5": "Légèrement inconfortable", "Q6": "Légèrement plus froide", "Q8": "Très souvent",
     "Q9": "Légèrement gênant", "Q10": "Parfois", "Q18": "Non, les fenêtres ne le permettent pas", "Q21": "Souvent",
     "Q22": ["En début d'après-midi"], "Q11": ["Stores intérieurs"], "Q12": "Souvent", "Q15": "Très efficaces"},
    {"Q2": "RDC", "Q4": "Ni chaude ni froide", "Q5": "Confortable", "Q6": "Inchangée", "Q8": "Jamais", "Q10": "Jamais",
     "Q18": "Je ne sais pas", "Q21": "Rarement", "Q22": ["Dès l'arrivée le matin"], "Q11": ["Aucune"]},
    {"Q4": "Légèrement chaude", "Q5": "Très inconfortable", "Q8": "Parfois", "Q9": "Extrêmement gênant",
     "Q10": "Très souvent", "Q18": "Non, pour des raisons de sécurité (intrusion, nuisibles, pluie…)", "Q21": "Parfois",
     "Q22": ["En fin de matinée", "En fin d'après-midi"], "Q11": ["Rideaux"], "Q12": "Rarement",
     "Q15": "Je ne sais pas / je ne les utilise pas", "Q20": ["Oui, un climatiseur mobile"]},
    {"Q4": "Très froide", "Q6": "Beaucoup plus chaude", "Q8": "Très souvent", "Q9": "Très gênant", "Q21": "Jamais",
     "Q24": "RAS"},
    {"Q1": "Bureau, salle des maîtres, salle de réunion"},
]


def test_synthese_recalculee_a_la_main():
    s = QU.synthese(JEU)
    assert s["repondants"] == 6
    assert s["reference"]["Q4"] == {"moyenne": pytest.approx((3 + 2 + 0 + 1 - 3) / 5), "sur": 5}
    assert s["reference"]["Q6"] == {"moyenne": pytest.approx((-2 - 1 + 0 + 3) / 4), "sur": 4}
    assert s["repartition"]["Q22"]["repondants"] == 4 and s["repartition"]["Q22"]["comptes"]["Toute la journée"] == 1
    assert s["remarques"] == ["RAS"]
    reps = [QU.nettoyer(r) for r in JEU]
    assert QU.effectif(reps, "M-01") == {"nb": 3, "sur": 5}   # Q9 au moins assez gênant parmi les répondants à Q8
    assert QU.effectif(reps, "M-10") == {"nb": 2, "sur": 4}
    assert QU.effectif(reps, "M-22") == {"nb": 3, "sur": 5}   # R1, R2 (chaude), R4 (très inconfortable)
    assert QU.en_clair({"nb": 3, "sur": 5}) == "3 répondants sur 5" and QU.en_clair({"nb": 1, "sur": 1}) == "1 répondant sur 1"


def test_pdf_en_effectifs_sans_pourcentage():
    d = dict(copy.deepcopy(EXEMPLE), questionnaires=JEU)
    t = " ".join(sorties.texte(generer_pdf(d)).split())
    assert "ne modifie aucun statut" in t and "6 répondant(s)" in t
    assert "3 répondants sur 5" in t
    assert "Indicateur de cohérence" in t and "constat" in t
    partie = t[t.index("Ressenti des usagers"):t.index("Pistes d'action")]
    assert not re.search(r"\d+ ?%", partie)  # effectifs, jamais de pourcentage


# ------------------------------------------------------------------ matrice de correspondance (note SURYA)
def _res(locaux_statuts, etats=None):
    """Résultat d'audit construit : une liste de {solution: statut} par local."""
    noms = [s["solution"] for s in moteur.calculer({"locaux": [{}]})["locaux"][0]["solutions"]]
    loc = []
    for st in locaux_statuts:
        loc.append({"solutions": [{"solution": n, "statut": st.get(n, moteur.NON_CONCERNE)} for n in noms],
                    "etats": etats or {}})
    return {"locaux": loc, "espaces": []}


def _ligne(m, ident):
    return next(l for l in m["lignes"] if l["id"] == ident)


PV_R = {"Protections verticales": moteur.RECOMMANDE}
PV_EP = {"Protections verticales": moteur.EN_PLACE}
PV_NR = {"Protections verticales": moteur.NON_RECOMMANDE, "Films solaires": moteur.NON_RECOMMANDE}
FILMS_SEULS = {"Protections verticales": moteur.NON_RECOMMANDE, "Films solaires": moteur.RECOMMANDE}
GENE = {"Q8": "Souvent", "Q9": "Assez gênant"}
PAS_GENE = {"Q8": "Jamais"}
VN_R = {"Par ventilation naturelle nocturne": moteur.RECOMMANDE}
VN_NR = {"Par ventilation naturelle nocturne": moteur.NON_RECOMMANDE,
         "Par ventilation mécanique nocturne": moteur.NON_RECOMMANDE,
         "Mise en place de brasseurs d'air plafonniers": moteur.NON_RECOMMANDE}
FERMEES = {"Q18": "Non, pour des raisons de sécurité (intrusion, nuisibles, pluie…)"}


def test_matrice_22_lignes_dans_l_ordre():
    m = QU.matrice([GENE], _res([PV_R]))
    assert [l["id"] for l in m["lignes"]] == [f"M-{k:02d}" for k in range(1, 23)]
    assert {l["resultat"] for l in m["lignes"]} <= {QU.CONFIRME, QU.ECART, QU.NON_PERCU, QU.NON_EVALUABLE, QU.RIEN}
    assert all(set(l["effets"]) <= set(QU.EFFETS) for l in m["lignes"])


@pytest.mark.parametrize("reps,audit,attendu", [
    ([GENE], [PV_R], QU.CONFIRME),                    # une seule réponse suffit : pas de nombre minimal
    ([GENE, PAS_GENE, PAS_GENE], [PV_NR], QU.ECART),  # ressenti sans préconisation : alerte
    ([PAS_GENE], [PV_R], QU.NON_PERCU),               # préconisation sans ressenti : pas une incohérence
    ([PAS_GENE], [PV_NR], QU.RIEN),
    ([{"Q4": "Chaude"}], [PV_R], QU.NON_EVALUABLE),   # pas de réponse sur la question
    ([GENE], [{}], QU.NON_EVALUABLE),                 # aucune solution évaluée
    ([GENE], [], QU.NON_EVALUABLE),
])
def test_m01(reps, audit, attendu):
    l = _ligne(QU.matrice(reps, _res(audit)), "M-01")
    assert l["resultat"] == attendu
    assert (QU.CONFIRMATION in l["effets"]) == (attendu == QU.CONFIRME)
    assert (QU.ALERTE in l["effets"]) == (attendu == QU.ECART)


def test_m01_exposition_q3():
    """Confirmation sur l'exposition concernée : soleil l'après-midi -> locaux ayant un mur à l'ouest."""
    res = _res([PV_R, PV_NR])
    d = {"locaux": [{"murs": [{"orientation": "E"}]}, {"murs": [{"orientation": "O"}]}]}
    l = _ligne(QU.matrice([dict(GENE, Q3=["L'après-midi"])], res, d), "M-01")
    assert l["resultat"] == QU.ECART and "après-midi" in l["audit"]
    l = _ligne(QU.matrice([dict(GENE, Q3=["Le matin"])], res, d), "M-01")
    assert l["resultat"] == QU.CONFIRME


def test_m02_films_seuls():
    assert _ligne(QU.matrice([GENE], _res([FILMS_SEULS])), "M-02")["resultat"] == QU.ECART
    assert _ligne(QU.matrice([GENE], _res([PV_R])), "M-02")["resultat"] == QU.CONFIRME


def test_m03_levier_et_alerte_si_en_place():
    peu = {"Q11": ["Stores intérieurs"], "Q12": "Rarement"}
    l = _ligne(QU.matrice([peu], _res([PV_EP])), "M-03")
    assert l["resultat"] == QU.ECART and set(l["effets"]) == {QU.LEVIER, QU.ALERTE}
    l = _ligne(QU.matrice([peu], _res([PV_R])), "M-03")
    assert l["resultat"] == QU.RIEN and l["effets"] == [QU.LEVIER]


def test_m04_m11_points_a_verifier():
    m = QU.matrice([{"Q11": ["Stores ou volets extérieurs"], "Q13": ["Elles sont en panne ou cassées"],
                     "Q17b": "Oui"}], _res([PV_EP]))
    assert _ligne(m, "M-04")["effets"] == [QU.POINT_A_VERIFIER] and _ligne(m, "M-11")["effets"] == [QU.POINT_A_VERIFIER]
    assert _ligne(m, "M-04")["resultat"] == QU.RIEN  # le statut reste donné par la grille, sur constat de l'auditeur


def test_m10_condition_prealable():
    assert _ligne(QU.matrice([FERMEES], _res([VN_R])), "M-10")["resultat"] == QU.ECART
    assert _ligne(QU.matrice([FERMEES], _res([VN_NR])), "M-10")["resultat"] == QU.RIEN


def test_m14_information_procedure():
    l = _ligne(QU.matrice([{"Q16": ["Le soir en partant"]}], _res([VN_R]), {"batiment": {"B-29": "Non"}}), "M-14")
    assert l["effets"] == [QU.INFORMATION] and "formaliser" in l["commentaire"]


def test_m21_climatiseur_mobile_alerte_sobriete():
    l = _ligne(QU.matrice([{"Q20": ["Oui, un climatiseur mobile"]}], _res([PV_R])), "M-21")
    assert set(l["effets"]) == {QU.POINT_A_VERIFIER, QU.ALERTE} and "sobriété" in l["commentaire"]
    l = _ligne(QU.matrice([{"Q20": ["Oui, un climatiseur fixe"]}], _res([PV_R])), "M-21")
    assert l["effets"] == [QU.POINT_A_VERIFIER]


def test_m22_alerte_si_aucune_solution_a_engager():
    inconfort = {"Q5": "Très inconfortable"}
    assert _ligne(QU.matrice([inconfort], _res([PV_EP])), "M-22")["resultat"] == QU.ECART
    assert _ligne(QU.matrice([inconfort], _res([PV_R])), "M-22")["resultat"] == QU.CONFIRME


def test_m17_par_partie_de_batiment():
    chaud = {"Q2": "Dernier niveau", "Q4": "Très chaude", "Q5": "Très inconfortable"}
    frais = {"Q2": "RDC", "Q4": "Ni chaude ni froide", "Q5": "Confortable"}
    d = {"locaux": [{"L-09": "Dernier niveau"}, {"L-09": "RDC"}]}
    l = _ligne(QU.matrice([chaud, frais], _res([{"Toiture": moteur.RECOMMANDE}, {}]), d), "M-17")
    assert l["resultat"] == QU.CONFIRME and "Dernier niveau" in l["audit"]
    l = _ligne(QU.matrice([chaud, frais], _res([{}, PV_R]), d), "M-17")
    assert l["resultat"] == QU.ECART
    assert _ligne(QU.matrice([chaud], _res([PV_R]), d), "M-17")["resultat"] == QU.NON_EVALUABLE


def test_sous_reserve_faute_de_donnees_non_comptes():
    """« Non évaluable » si l'audit est trop incomplet : les « Sous réserve » faute de données ne comptent pas."""
    res = moteur.calculer({"locaux": [{}]})
    for x in res["locaux"]:
        for s in x["solutions"]:
            if QU.faute_de_donnees(x, s):
                assert s["statut"] == moteur.SOUS_RESERVE
    assert _ligne(QU.matrice([GENE], res), "M-01")["resultat"] == QU.NON_EVALUABLE


def test_aucun_statut_modifie():
    res = moteur.calculer(EXEMPLE)
    avant = copy.deepcopy(res)
    QU.matrice(QU.lire_csv(MODELE)[0], res, EXEMPLE)
    assert res == avant


def test_indicateur_en_clair():
    m = QU.matrice(QU.lire_csv(MODELE)[0], moteur.calculer(EXEMPLE), EXEMPLE)
    assert m["evalues"] == m["confirmes"] + m["ecarts"] + m["non_percus"]
    t = QU.texte_indicateur(m)
    assert t.startswith(f"Indicateur de cohérence : {m['confirmes']} constat") and f"sur {m['evalues']}" in t
    assert "écart" in t and "non perçu" in t and "%" not in t
    assert QU.texte_indicateur(QU.matrice([], _res([PV_R]))) == "Indicateur de cohérence : aucun constat évalué."


def test_confirmations_par_solution():
    m = QU.matrice([GENE], _res([PV_R]))
    c = QU.confirmations_par_solution(m)
    assert c["Protections verticales"][0].startswith("gêne liée à l'ensoleillement direct (1 répondant sur 1)")


def test_preparation_visite():
    reps = [{"Q11": ["Stores ou volets extérieurs"], "Q13": ["Elles sont en panne ou cassées"], "Q17b": "Oui",
             "Q18": "Non, les fenêtres ne le permettent pas", "Q20": ["Oui, un ventilateur d'appoint mobile"]},
            {"Q17b": "Non", "Q20": ["Non"]}]
    sujets = {p["sujet"]: p["texte"] for p in QU.preparation_visite(reps)}
    assert sujets["Protections solaires déclarées en panne ou difficiles à manœuvrer"] == "1 répondant sur 1"
    assert sujets["Fenêtres impossibles à ouvrir ou bloquées"] == "1 répondant sur 2"
    assert "Fenêtres qui ne peuvent pas rester ouvertes la nuit ou le week-end" in sujets
    assert sujets["Équipements de rafraîchissement d'appoint ou fixes déclarés"] == "1 répondant sur 2"
    assert QU.preparation_visite([]) == []


def test_export_statistique_anonyme():
    d = dict(copy.deepcopy(EXEMPLE))
    d["audit"] = dict(d.get("audit") or {}, jours_chauds=12)
    reps = [{"Q1-bis": "Extension", "Q2": "RDC", "Q3": ["Vers midi"], "Q4": "Très chaude", "Q24": "Salle de M. X"}]
    texte = QU.export_statistique(reps, d)
    lignes = list(csv.reader(io.StringIO(texte), delimiter=";"))
    assert lignes[0][:5] == ["periode_construction", "type_toiture", "jours_chauds_ete", "niveau_Q2", "exposition_Q3"]
    assert lignes[1][2:6] == ["12", "RDC", "Vers midi", "3"]
    assert "Extension" not in texte and "M. X" not in texte


def test_export_reimport_matrice_identique():
    reps = QU.lire_csv(MODELE)[0]
    reps2 = QU.lire_csv(QU.vers_csv(reps).encode("utf-8-sig"))[0]
    res = moteur.calculer(EXEMPLE)
    assert QU.matrice(reps2, res, EXEMPLE) == QU.matrice(reps, res, EXEMPLE)
