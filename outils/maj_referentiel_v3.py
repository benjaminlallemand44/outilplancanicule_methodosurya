"""Mise à jour du référentiel de l'outil avec le tableau V3 de SURYA (version 0.6.0, 21/12/2026).

Script exécuté une fois, conservé pour traçabilité : il régénère les règles depuis l'onglet « Règles » de
``reference/entrants_et_regles_V3_2026-12-20.xlsx`` et applique les changements de questions de la V3.
Usage : ``python outils/maj_referentiel_v3.py surya/referentiel.json reference/entrants_et_regles_V3_2026-12-20.xlsx``
(sur le référentiel de la 0.5.0, voir ``archives/moteur_0_5_0/referentiel.json``).
"""
import json, re, sys, openpyxl
REF, XL = sys.argv[1], sys.argv[2]
ref = json.load(open(REF, encoding="utf-8"))
wb = openpyxl.load_workbook(XL)

# ---------------------------------------------------------------- règles
v3 = {}
for r in wb["Règles"].iter_rows(min_row=4, values_only=True):
    if r[0] and re.match(r"^[A-Z]+-", str(r[0])) and r[3]:
        v3[str(r[0]).strip()] = r
anciennes = ref["regles"]
nouvelles = {}
for code, r in v3.items():
    alerte = r[3] == "Alerte"
    q = (r[4] or "").strip()
    nouvelles[code] = {"statut": None if alerte else r[3].strip(), "alerte": alerte,
                       "regle": str(r[2]).strip(), "condition": str(r[5] or "").strip(),
                       "questions": "" if q in ("-", "") else q}
    if not alerte:
        nouvelles[code]["ordre"] = int(r[1])
nouvelles["TO-0"] = anciennes["TO-0"]  # règle propre à l'outil (local hors dernier niveau)
ref["regles"] = nouvelles
ref["version"] = "Règles de faisabilité (version 0.3 du 19/12/2026, modifiée le 20/12/2026)"

# ---------------------------------------------------------------- paramètres
if not any(p["nom"] == "P_OUVRANT_H" for p in ref["parametres"]):
    ref["parametres"].append({"nom": "P_OUVRANT_H", "valeur": 1.5, "unite": "m",
                              "signification": "Hauteur d'ouvrant au-delà de laquelle une ventilation mono-orientée est recommandée",
                              "regles": "VN-12"})

# ---------------------------------------------------------------- questions
def sec(partie, titre):
    return next(s for s in ref[partie] if s["titre"] == titre)

def trouver(code):
    for partie in ("batiment", "locaux", "espaces"):
        for s in ref[partie]:
            for i, q in enumerate(s["questions"]):
                if q["code"] == code:
                    return s, i, q
    raise KeyError(code)

def inserer_apres(code, nouvelle):
    s, i, _ = trouver(code)
    if not any(q["code"] == nouvelle["code"] for q in s["questions"]):
        s["questions"].insert(i + 1, nouvelle)

def retirer(code):
    try:
        s, i, _ = trouver(code)
        s["questions"].pop(i)
    except KeyError:
        pass

OUI_NON_NE = ["Oui", "Non", "Non évalué"]
# Bâtiment
inserer_apres("B-01", {"code": "B-34", "libelle": "L'absence d'amiante a-t-elle été confirmée (repérage amiante ou dossier technique amiante consulté) ?",
                       "info": False, "type": "choix", "options": OUI_NON_NE})
inserer_apres("B-08", {"code": "B-29", "libelle": "Une procédure d'ouverture nocturne des baies existe-t-elle et est-elle appliquée lors des épisodes de chaleur ?",
                       "info": False, "type": "choix", "options": OUI_NON_NE})
s = sec("batiment", "Inertie et combles")
s["titre"] = "Inertie et toitures"
if s["questions"][0]["code"] != "B-17":
    s["questions"].insert(0, {"code": "B-17", "libelle": "Part des murs intérieurs en maçonnerie lourde", "info": True,
                              "type": "choix", "options": ["1/3 des murs", "2/3 des murs", "La quasi-totalité", "Non évalué"]})
trouver("B-18")[2]["options"] = ["Toiture-terrasse", "Toiture à pentes (tuiles, ardoises, zinc)", "Bac acier", "Fibrociment", "Autre"]
inserer_apres("B-20", {"code": "B-30", "libelle": "État de l'isolant de la toiture", "info": False, "type": "choix",
                       "options": ["Bon état", "Mauvais état (humide, tassé, dégradé ou discontinu)", "Non évalué"]})
inserer_apres("B-30", {"code": "B-31", "libelle": "Ancienneté de pose de l'isolant de la toiture", "info": False, "type": "choix",
                       "options": ["Moins de 10 ans", "Plus de 10 ans", "Non connue"]})
inserer_apres("B-31", {"code": "B-32", "libelle": "Y a-t-il une suspicion d'amiante en toiture ?", "info": False, "type": "choix",
                       "options": OUI_NON_NE})
inserer_apres("B-24", {"code": "B-33", "libelle": "Ancienneté de pose de l'isolant (combles ou rampants)", "info": False, "type": "choix",
                       "options": ["Moins de 10 ans", "Plus de 10 ans", "Non connue"]})
# ordre de la V3 : B-33 puis B-25, B-26, B-27, B-28 (déjà dans cet ordre)

# Locaux
trouver("L-02")[2]["options"] = ["Classe", "Dortoir ou salle de repos", "Restauration, cuisine, office",
                                 "Salle de motricité, de sport ou d'activité physique, préau couvert",
                                 "Bureau, salle des maîtres, salle de réunion", "Circulation, hall", "Sanitaires",
                                 "Salle polyvalente", "BCD", "Autre"]
inserer_apres("L-04", {"code": "L-08", "libelle": "Charge interne forte", "info": True, "type": "choix", "options": ["Oui", "Non"]})
trouver("L-10")[2]["options"] = ["Copieurs, imprimantes", "Baies informatiques, serveurs", "Réfrigérateurs",
                                 "Appareils de cuisson", "Aucun", "Autre"]
for c in ("MEX-17", "MEX-21", "MEX-24"):
    trouver(c)[2]["info"] = True  # plus utilisées par les règles (FT-7 et VV-8 supprimées)
trouver("MEX-20")[2]["options"] = ["Marque et modèle identifiables", "Non identifiables"]
q = trouver("MEX-25b")[2] if any(q["code"] == "MEX-25b" for s in ref["locaux"] for q in s["questions"]) else None
if q:
    q["code"] = "MEX-27"
retirer("MEX-29")
trouver("MEX-34")[2]["libelle"] = ("La porte du local donne-t-elle sur un couloir ou un local voisin qui a une fenêtre "
                                   "ouvrable sur l'extérieur, pouvant elle aussi rester ouverte la nuit ?")
# Murs (par orientation)
codes_mur = [q["code"] for q in ref["mur"]]
i_baies = codes_mur.index("MEX-08")
for nq in [
    {"code": "MEX-38", "libelle": "Protections extérieures parallèles au vitrage sur les baies de ce mur", "info": False,
     "type": "multi", "options": ["Store extérieur (toile, store vénitien, store banne)", "Brise-soleil orientable",
                                  "Volet roulant", "Volet plein (battant, persienne pleine)", "Aucune", "Autre"]},
    {"code": "MEX-39", "libelle": "Toutes les baies de ce mur sont-elles équipées de cette protection ?", "info": False,
     "type": "choix", "options": ["Oui", "Non"]},
    {"code": "MEX-40", "libelle": "État des protections extérieures parallèles au vitrage de ce mur", "info": False,
     "type": "choix", "options": ["Bon état", "Hors service ou dégradée", "Non évalué"]},
]:
    if nq["code"] not in codes_mur:
        ref["mur"].insert(i_baies, nq)
        i_baies += 1
if "MEX-41" not in codes_mur:
    ref["mur"].append({"code": "MEX-41", "libelle": "Hauteur du plus grand ouvrant (fenêtre à la française, oscillo-battante, coulissante ou porte)",
                       "info": False, "type": "nombre", "unite": "m"})
# Espaces
trouver("E-32")[2]["options"] = ["Sol sur terrain naturel (terre, gazon, enrobé ou pavés)", "Dalle sur ouvrage ou parking souterrain",
                                 "Faible épaisseur de terre", "Non évalué"]
inserer_apres("E-32", {"code": "E-33", "libelle": "La cour a-t-elle été aménagée en cour « oasis » ?", "info": True,
                       "type": "choix", "options": ["Oui, sur l'ensemble de la cour", "Oui, en partie", "Non", "Non évalué"]})

for p in ref["parametres"]:  # CP-9 (0 < B-24 < 30) reprend le seuil des combles perdus
    if p["nom"] == "P_ISOL_COMBLE":
        p["regles"] = "CP-3, CP-9"

json.dump(ref, open(REF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(REF, "a", encoding="utf-8").write("\n")
print(len(ref["regles"]), "règles")
