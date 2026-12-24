"""Mise à jour du référentiel avec le document de méthode V2.1 de SURYA (version 0.9.0, 24/12/2026).

Script exécuté une fois, conservé pour traçabilité. Le tableau « Entrants et règles » V3 du 20/12/2026 n'a pas été
réédité par SURYA : là où il diffère du document de méthode V2.1, plus récent, le document prévaut.
Usage : ``python outils/maj_referentiel_v2_1.py surya/referentiel.json``
"""
import json
import sys

REF = sys.argv[1]
ref = json.load(open(REF, encoding="utf-8"))
R = ref["regles"]

# BP-4 : équation 1 du document de méthode (V02 et V2.1), racine sur le rapport surface / nombre
R["BP-4"]["regle"] = R["BP-4"]["regle"].replace("(√surface de la pièce / nombre de brasseurs)",
                                                "√(surface de la pièce / nombre de brasseurs)")
R["BP-4"]["condition"] = R["BP-4"]["condition"].replace("(√L-03 / BA-06)", "√(L-03 / BA-06)")
for p in ref["parametres"]:
    p["signification"] = p["signification"].replace("(√surface / nombre de brasseurs)", "√(surface / nombre de brasseurs)")

# PV-15 supprimée (état des protections non évalué) ; règles suivantes renumérotées 12 à 14
R.pop("PV-15", None)
R["PV-13"]["ordre"], R["PV-14"]["ordre"], R["PV-8"]["ordre"] = 12, 13, 14

# OC-5 : domaine de l'alerte complété
R["OC-5"]["regle"] = "La cour sert de voie d'accès des secours ou de livraison [AL - sécurité incendie / gestionnaire]"

# VM-AL : nouvelle alerte (le code est propre à l'outil, le document n'en donne pas)
alerte = {"statut": None, "alerte": True,
          "regle": "En l'absence de ventilation mécanique, il peut être pertinent d'étudier l'installation d'un tel système "
                   "afin d'améliorer la qualité de l'air. Celui-ci pourrait alors également contribuer à la décharge "
                   "thermique nocturne, sous réserve d'un dimensionnement adapté",
          "condition": "VM-1 vérifiée (B-09 = Non ou BA-15 = Non)", "questions": "B-09, BA-15"}
nouvelles = {}
for code, r in R.items():
    if code != "VM-AL":
        nouvelles[code] = r
    if code == "VM-11":
        nouvelles["VM-AL"] = alerte
ref["regles"] = nouvelles
ref["version"] = "Règles de faisabilité (tableau V3 du 20/12/2026, mis à jour selon la méthode V2.1 du 24/12/2026)"

json.dump(ref, open(REF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(REF, "a", encoding="utf-8").write("\n")
