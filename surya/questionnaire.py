"""Questionnaire usagers « confort estival » (version 1.0 du 20/12/2026) et exploitation des réponses.

Source : questionnaire V1.0 (``reference/questionnaire_usagers_V1-0_2026-12-20.xlsx``, onglets « Questionnaire »,
« Matrice » et « Effets ») et note de proposition de SURYA du 20/12/2026 « Questionnaire confort estival :
exploitation des réponses et lien avec les préconisations de l'audit » (version 1.0).

Principes de la note, appliqués ici :

* le questionnaire **ne modifie aucun statut** : les statuts restent ceux de la grille ;
* **pas de nombre minimal de réponses** : l'auditeur juge de la pertinence des réponses ;
* résultats en **effectifs** (« 5 répondants sur 7 »), jamais en pourcentages ;
* cinq types d'effets : confirmation, point à vérifier, alerte, levier d'usage (sensibilisation), information ;
* matrice de correspondance M-01 à M-22 ; résultat de chaque ligne : « Confirmé », « Écart à expliquer »,
  « Non perçu » ou « Non évaluable » ;
* indicateur exprimé en clair : « 3 constats confirmés sur 6, 2 écarts à expliquer, 1 non perçu » ;
* synthèse « points à regarder sur place » pour préparer la visite.

La note ne dit pas à partir de quelle réponse un répondant exprime un ressenti (par exemple « souvent » ou
« parfois ») : les correspondances retenues sont regroupées dans ``RESSENTIS`` et signalées comme choix de l'outil.

Format d'échange CSV : une ligne par répondant, une colonne par question (``Q1``, ``Q1-bis``, ``Q2``… ``Q17b``…
``Q24``), réponses multiples séparées par « ; ». Aucune dépendance à l'interface.
"""
from __future__ import annotations

import csv
import io
import re
from collections import Counter, defaultdict

from . import moteur

SEP_MULTI = " ; "
JAMAIS_SOUVENT = ["Jamais", "Rarement", "Parfois", "Souvent", "Très souvent"]
GENE = ["Pas du tout gênant", "Légèrement gênant", "Assez gênant", "Très gênant", "Extrêmement gênant"]
EFFICACITE = ["Pas du tout efficaces", "Peu efficaces", "Moyennement efficaces", "Plutôt efficaces",
              "Très efficaces", "Je ne sais pas / je ne les utilise pas"]
JE_NE_SAIS_PAS = "Je ne sais pas"

THEMES = {
    "a": "Identification du contexte",
    "b": "Ressenti thermique global (ISO 10551)",
    "c": "Gênes spécifiques",
    "d": "Pratiques d'adaptation actuelles",
    "e": "Fréquence et moments de l'inconfort",
    "f": "Remarques",
}

TYPES_SALLE = ["Classe", "Dortoir ou salle de repos", "Restauration, cuisine, office",
               "Salle de motricité, de sport ou d'activité physique, préau couvert",
               "Bureau, salle des maîtres, salle de réunion", "Circulation, hall", "Sanitaires", "Salle polyvalente",
               "BCD", "Autre"]
NIVEAUX = ["Sous-sol", "RDC", "Étage intermédiaire", "Dernier niveau", "RDC et dernier niveau (plain-pied)"]
MOMENTS_SOLEIL = ["Le matin", "Vers midi", "L'après-midi", "Jamais", JE_NE_SAIS_PAS]

QUESTIONS = [
    {"code": "Q1", "theme": "a", "type": "choix", "libelle": "Dans quel type de salle travaillez-vous principalement ?",
     "options": TYPES_SALLE},
    # Q1-bis : liste des bâtiments saisie par l'auditeur à la création du lien (``batiments``) ; type « texte »
    # pour l'échange de fichiers, choix dans la liste à l'écran.
    {"code": "Q1-bis", "theme": "a", "type": "texte", "batiments": True,
     "libelle": "Dans quel bâtiment se trouve cette salle ?"},
    {"code": "Q2", "theme": "a", "type": "choix", "libelle": "À quel niveau se trouve cette salle ?",
     "options": NIVEAUX},
    {"code": "Q3", "theme": "a", "type": "multi",
     "libelle": "À quel moment de la journée le soleil entre-t-il directement dans la salle ?",
     "options": MOMENTS_SOLEIL},
    {"code": "Q4", "theme": "b", "type": "choix",
     "libelle": "Dans la salle principalement occupée et de manière générale, comment ressentez-vous la température "
                "intérieure en période estivale (mois de mai, juin et septembre) ?",
     "options": ["Très froide", "Froide", "Légèrement froide", "Ni chaude ni froide", "Légèrement chaude", "Chaude",
                 "Très chaude"], "echelle": [-3, -2, -1, 0, 1, 2, 3]},
    {"code": "Q5", "theme": "b", "type": "choix",
     "libelle": "Dans la salle principalement occupée, comment jugeriez-vous l'ambiance thermique en période estivale ?",
     "options": ["Confortable", "Légèrement inconfortable", "Inconfortable", "Très inconfortable",
                 "Extrêmement inconfortable"], "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q6", "theme": "b", "type": "choix",
     "libelle": "En règle générale, dans la salle principalement occupée, en période estivale, préféreriez-vous que "
                "cette température intérieure soit :",
     "options": ["Beaucoup plus froide", "Plus froide", "Légèrement plus froide", "Inchangée", "Légèrement plus chaude",
                 "Plus chaude", "Beaucoup plus chaude"], "echelle": [-3, -2, -1, 0, 1, 2, 3]},
    {"code": "Q7", "theme": "b", "type": "choix",
     "libelle": "À votre avis, en période estivale, l'ambiance thermique dans la salle principalement occupée est-elle…",
     "options": ["Tolérable", "Plutôt tolérable", "Moyennement tolérable", "Peu tolérable", "Impossible à tolérer"],
     "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q8", "theme": "c", "type": "choix",
     "libelle": "Dans la salle principalement occupée, en période estivale, à quelle fréquence le soleil entre-t-il "
                "directement dans la salle (taches de soleil sur les tables, les élèves ou le tableau) ?",
     "options": JAMAIS_SOUVENT, "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q9", "theme": "c", "type": "choix",
     "libelle": "Lorsque cela se produit, à quel point est-ce gênant (chaleur, éblouissement, lisibilité du tableau "
                "ou des écrans) ?", "options": GENE, "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q10", "theme": "c", "type": "choix",
     "libelle": "En période estivale, à quelle fréquence l'air de la salle vous semble-t-il « lourd », stagnant ou "
                "confiné ?", "options": JAMAIS_SOUVENT, "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q11", "theme": "d", "type": "multi", "libelle": "De quelles protections solaires la salle dispose-t-elle ?",
     "options": ["Stores intérieurs", "Stores ou volets extérieurs", "Brise-soleil fixes", "Films sur vitrages",
                 "Rideaux", "Aucune", JE_NE_SAIS_PAS]},
    {"code": "Q12", "theme": "d", "type": "choix",
     "libelle": "En période estivale, à quelle fréquence utilisez-vous ces protections solaires ?",
     "options": JAMAIS_SOUVENT, "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q13", "theme": "d", "type": "multi",
     "libelle": "Rencontrez-vous des difficultés avec ces protections ? (plusieurs réponses possibles)",
     "options": ["Elles sont en panne ou cassées", "La commande est inaccessible ou difficile à manœuvrer",
                 "Elles assombrissent trop la salle (obligation d'allumer l'éclairage)",
                 "Elles gênent la ventilation ou l'aération (claquent, bloquent l'ouverture des fenêtres)",
                 "Elles sont gérées par une autre personne", "Je n'y pense pas", "Aucune difficulté", "Autre"]},
    {"code": "Q14", "theme": "d", "type": "choix", "libelle": "À quel moment les fermez-vous en général ?",
     "options": ["Dès l'arrivée le matin", "Lorsque le soleil arrive dans la salle", "À partir du moment où il fait chaud",
                 "En partant le soir", "Jamais"]},
    {"code": "Q15", "theme": "d", "type": "choix",
     "libelle": "Comment jugez-vous l'efficacité de ces protections solaires pour limiter la chaleur dans la salle ?",
     "options": EFFICACITE},
    {"code": "Q16", "theme": "d", "type": "multi",
     "libelle": "En période estivale, à quels moments ouvrez-vous les fenêtres ?",
     "options": ["Avant les cours", "Pendant les cours", "Pendant les récréations et intercours", "Le soir en partant",
                 "Jamais"]},
    {"code": "Q17", "theme": "d", "type": "multi",
     "libelle": "Si vous ouvrez peu ou pas les fenêtres, pour quelles raisons ?",
     "options": ["Bruit extérieur", "Sécurité (risque de chute, intrusion, consignes de l'établissement)",
                 "Fenêtres bloquées ou difficiles à manœuvrer", "Air extérieur plus chaud que l'air intérieur",
                 "Insectes, pollution, pollens", "Risque de pluie", "Courants d'air", "Autre"]},
    {"code": "Q17b", "theme": "d", "type": "choix",
     "libelle": "Certaines fenêtres de la salle sont-elles impossibles à ouvrir (poignée cassée, mécanisme bloqué, "
                "fenêtre condamnée) ?", "options": ["Oui", "Non", JE_NE_SAIS_PAS]},
    {"code": "Q18", "theme": "d", "type": "choix",
     "libelle": "Les fenêtres peuvent-elles rester ouvertes la nuit ou le week-end ?",
     "options": ["Oui", "Non, pour des raisons de sécurité (intrusion, nuisibles, pluie…)",
                 "Non, les fenêtres ne le permettent pas", JE_NE_SAIS_PAS]},
    {"code": "Q19", "theme": "d", "type": "choix",
     "libelle": "Comment jugez-vous l'efficacité de l'ouverture des fenêtres et portes pour diminuer la chaleur dans "
                "la salle ?", "options": EFFICACITE},
    {"code": "Q20", "theme": "d", "type": "multi",
     "libelle": "Utilisez-vous un équipement de rafraîchissement dans la salle ? (plusieurs réponses possibles)",
     "options": ["Non", "Oui, un ventilateur fixe (plafond, mural)", "Oui, un ventilateur d'appoint mobile",
                 "Oui, un climatiseur mobile", "Oui, un climatiseur fixe"]},
    {"code": "Q21", "theme": "e", "type": "choix",
     "libelle": "Dans la salle principalement occupée, en période estivale, à quelle fréquence avez-vous trop chaud ?",
     "options": JAMAIS_SOUVENT, "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q22", "theme": "e", "type": "multi",
     "libelle": "À quel moment de la journée la chaleur est-elle la plus gênante ?",
     "options": ["Dès l'arrivée le matin", "En fin de matinée", "En début d'après-midi", "En fin d'après-midi",
                 "Toute la journée"]},
    {"code": "Q23", "theme": "e", "type": "choix",
     "libelle": "En période estivale, la chaleur nuit-elle à votre travail ou à la concentration des élèves ?",
     "options": GENE, "echelle": [0, 1, 2, 3, 4]},
    {"code": "Q24", "theme": "f", "type": "texte",
     "libelle": "Remarques libres (facultatif). Merci de ne citer ni nom ni salle précise."},
]
PAR_CODE = {q["code"]: q for q in QUESTIONS}
COLONNES = [q["code"] for q in QUESTIONS]
AUCUN = {"Q11": "Aucune", "Q13": "Aucune difficulté", "Q20": "Non"}  # réponses exclusives (« Je ne sais pas » reste combinable)

# Réponses enregistrées avant la version 1.0 (questionnaire version 01 du 11/11/2026, outil 0.4.0 à 0.6.0).
# Q20 : libellés de l'outil 0.4.0 à 0.6.0 et de la version 01, ramenés à ceux de la V1.0. « Autre équipement »
# n'existe plus en V1.0 : retiré. Q1 (texte libre), Q2 (étages) et Q3 (orientation) ont changé de nature : les
# anciennes réponses qui ne figurent pas dans les nouvelles listes sont retirées à la lecture, sauf Q2 « RDC ».
ANCIENNES_Q20 = {"Aucun": "Non", "Ventilateur fixe (plafond, mural)": "Oui, un ventilateur fixe (plafond, mural)",
                 "Ventilateur d'appoint mobile": "Oui, un ventilateur d'appoint mobile",
                 "Climatiseur mobile": "Oui, un climatiseur mobile", "Climatiseur fixe": "Oui, un climatiseur fixe"}
ANCIENNES = {"Q13": {"Elles assombrissent trop le local (obligation d'allumer l'éclairage)":
                     "Elles assombrissent trop la salle (obligation d'allumer l'éclairage)"},
             "Q14": {"Lorsque le soleil arrive dans le local": "Lorsque le soleil arrive dans la salle"},
             "Q20": ANCIENNES_Q20}
# Anciens en-têtes CSV Q11.a à Q11.d (outil 0.4.0 à 0.6.0) : ce sont Q12 à Q15.
CODES_INTERNES = {"Q11.a": "Q12", "Q11.b": "Q13", "Q11.c": "Q14", "Q11.d": "Q15"}


def code_affiche(code: str) -> str:
    """Code montré à l'usager et dans les documents (celui du questionnaire V1.0)."""
    return code


def numero(code: str) -> str:
    """Numéro de question affiché (« 4 », « 1-bis », « 17b »)."""
    return code.removeprefix("Q")


def _protections(r: dict) -> bool:
    return bool(set(r.get("Q11") or []) - {"Aucune", JE_NE_SAIS_PAS})


def visible(code: str, r: dict) -> bool:
    """Conditions d'affichage de la V1.0 (colonne « Condition d'affichage »). Q1-bis dépend de la liste des
    bâtiments : voir ``visible_batiments``."""
    if code == "Q9":
        return bool(r.get("Q8")) and r.get("Q8") != "Jamais"
    if code in ("Q12", "Q13", "Q14", "Q15"):
        return _protections(r)
    if code == "Q17":
        moments = r.get("Q16") or []
        return "Jamais" in moments or len(moments) <= 1
    return True


def visible_batiments(batiments: list[str] | None) -> bool:
    """Q1-bis n'est affichée que si l'école compte plusieurs bâtiments."""
    return len([b for b in batiments or [] if b and b.strip()]) >= 2


def options_q1bis(batiments: list[str] | None) -> list[str]:
    return [b.strip() for b in batiments or [] if b and b.strip()] + [JE_NE_SAIS_PAS]


def normaliser(r: dict) -> dict:
    """Réponse ramenée au format V1.0 : anciens libellés convertis, réponses hors liste retirées, réponse exclusive
    (« Aucune », « Non », « Aucune difficulté ») retirée si d'autres réponses sont cochées."""
    r = dict(r) if isinstance(r, dict) else {}
    for code, q in PAR_CODE.items():
        v = r.get(code)
        # Audit de robustesse du 23/12/2026 : une réponse anonyme de type inattendu ({"Q11": 1}) est retirée
        # au lieu de faire planter la lecture chez l'auditeur.
        if v in (None, "", []) or not isinstance(v, (str, list)):
            r.pop(code, None)
            continue
        if q["type"] == "texte":
            if not isinstance(v, str):
                r.pop(code)
            continue
        if q["type"] == "multi":
            vals = [x for x in re.split(r"\s*;\s*", v) if x] if isinstance(v, str) else [x for x in v if isinstance(x, str)]
            vals = [ANCIENNES.get(code, {}).get(x, x) for x in vals]
            vals = [o for o in q["options"] if o in vals]
            aucun = AUCUN.get(code)
            if aucun in vals and set(vals) - {aucun, JE_NE_SAIS_PAS}:
                vals.remove(aucun)
            if vals:
                r[code] = vals
            else:
                r.pop(code)
        else:
            v = ANCIENNES.get(code, {}).get(v, v) if isinstance(v, str) else None
            if v in q["options"]:
                r[code] = v
            else:
                r.pop(code)
    return r


def nettoyer(r: dict) -> dict:
    """Réponse normalisée, sans les questions sans objet d'après les réponses précédentes."""
    r = normaliser(r)
    return {k: v for k, v in r.items() if k not in PAR_CODE or visible(k, r)}


# ------------------------------------------------------------------ format CSV
DEBUTS_FORMULE = ("=", "+", "-", "@", "\t", "\r")


def sans_formule(v):
    """Cellule de CSV neutralisée : un texte qui commence par =, +, -, @ serait exécuté comme une formule par un
    tableur (injection de formules, audit de robustesse du 23/12/2026). Une apostrophe le force en texte."""
    return "'" + v if isinstance(v, str) and v.startswith(DEBUTS_FORMULE) else v


def vers_csv(reponses: list[dict]) -> str:
    """Réponses -> CSV (séparateur « ; », UTF-8). Une ligne par répondant."""
    out = io.StringIO()
    w = csv.writer(out, delimiter=";")
    w.writerow(["horodatage"] + COLONNES)
    for r in reponses:
        ligne = [r.get("horodatage", "")]
        for c in COLONNES:
            v = r.get(c)
            ligne.append(sans_formule(SEP_MULTI.join(v) if isinstance(v, list) else (v or "")))
        w.writerow(ligne)
    return out.getvalue()


def modele_csv() -> str:
    """Modèle vide (en-têtes seulement)."""
    return vers_csv([])


_ENTETE = re.compile(r"^\s*\"?\s*Q\s*(\d+)\s*(?:(?:[-_ ]?\s*(bis)\b)|(?:[.\-_ ]?\s*([a-d])(?![a-zà-ÿ])))?", re.I)


def _code_entete(h: str) -> str | None:
    m = _ENTETE.match(h or "")
    if not m:
        return None
    n, bis, lettre = int(m.group(1)), m.group(2), m.group(3)
    if bis:
        return f"Q{n}-bis"
    if lettre:
        lettre = lettre.lower()
        if n == 17 and lettre == "b":
            return "Q17b"
        return CODES_INTERNES.get(f"Q{n}.{lettre}")
    return f"Q{n}"


def lire_csv(contenu: bytes | str) -> tuple[list[dict], list[str]]:
    """CSV -> (réponses, avertissements).

    Accepte les séparateurs « ; » ou « , », un en-tête par code (« Q4 », « Q1-bis », « Q17b ») ou commençant par le
    code (« Q4 - Dans la salle… »), comme dans l'export d'un formulaire en ligne. Les réponses hors liste sont
    ignorées et signalées.
    """
    illisible = "Fichier illisible : enregistrez-le au format CSV à partir du modèle fourni."
    if isinstance(contenu, bytes):
        if b"\x00" in contenu[:4096] or contenu[:4] in (b"PK\x03\x04", b"%PDF"):
            return [], [illisible]
        try:
            contenu = contenu.decode("utf-8-sig")
        except UnicodeDecodeError:
            contenu = contenu.decode("cp1252", errors="replace")  # CSV enregistré par Excel sous Windows
    contenu = contenu.lstrip("\ufeff")
    if not contenu.strip():
        return [], ["Fichier vide."]
    premiere = contenu.splitlines()[0]
    # Séparateur qui isole le plus d'en-têtes « Qn » (les libellés des questions contiennent des virgules)
    delim = max(";,\t", key=lambda sep: (sum(bool(_ENTETE.match(h)) for h in premiere.split(sep)), sep == ";"))
    try:
        lignes = list(csv.reader(io.StringIO(contenu, newline=""), delimiter=delim))
    except csv.Error:
        return [], [illisible]
    if not lignes:
        return [], ["Fichier vide."]
    entete, avert = lignes[0], []
    index, inconnues = {}, []
    for k, h in enumerate(entete):
        code = _code_entete(h)
        if code and code in PAR_CODE:
            index[code] = k
        elif (h or "").strip().lower() in ("horodatage", "timestamp", "date"):
            index["horodatage"] = k
        elif (h or "").strip():
            inconnues.append(h.strip())
    if not any(c in index for c in COLONNES):
        return [], ["Aucune colonne Q1 à Q24 reconnue : utilisez le modèle de fichier fourni."]
    if inconnues:
        avert.append("Colonne(s) non reconnue(s), ignorée(s) : " + ", ".join(f"« {h[:40]} »" for h in inconnues) + ".")
    reponses = []
    for n, ligne in enumerate(lignes[1:], start=2):
        if not any(c.strip() for c in ligne):
            continue
        r = {}
        for code, k in index.items():
            brut = ligne[k].strip() if k < len(ligne) else ""
            if not brut:
                continue
            if code == "horodatage":
                r[code] = brut
                continue
            q = PAR_CODE[code]
            if q["type"] == "texte":
                r[code] = brut[1:] if brut.startswith("'") and brut[1:].startswith(DEBUTS_FORMULE) else brut
            elif q["type"] == "choix":
                v = _normaliser(ANCIENNES.get(code, {}).get(brut, brut), q["options"])
                if v:
                    r[code] = v
                else:
                    avert.append(f"Ligne {n}, {code} : réponse « {brut} » hors liste, ignorée.")
            else:
                vals, inconnus = [], []
                for morceau in re.split(r"\s*;\s*", brut):
                    v = _normaliser(ANCIENNES.get(code, {}).get(morceau, morceau), q["options"])
                    (vals if v else inconnus).append(v or morceau)
                if vals:
                    r[code] = [o for o in q["options"] if o in vals]
                if inconnus:
                    avert.append(f"Ligne {n}, {code} : « {' ; '.join(inconnus)} » hors liste, ignoré.")
        r = normaliser(r)
        for k in [k for k in r if k in PAR_CODE and not visible(k, r)]:
            del r[k]
            avert.append(f"Ligne {n}, {k} : sans objet d'après les réponses précédentes, ignorée.")
        if any(k != "horodatage" for k in r):
            reponses.append(r)
    return reponses, avert


def _simplifier(s: str) -> str:
    s = s.lower().replace("’", "'").replace("œ", "oe").replace("...", "…")
    s = re.sub(r"[…\.]+$", "", s)
    return re.sub(r"\s+", " ", s).strip()


def _normaliser(valeur: str, options: list[str]) -> str | None:
    v = _simplifier(valeur)
    for o in options:
        if _simplifier(o) == v:
            return o
    return None


# ------------------------------------------------------------------ ressentis par répondant (choix de l'outil)
SOUVENT = ("Souvent", "Très souvent")
INCONFORT_Q4 = ("Chaude", "Très chaude")
INCONFORT_Q5 = ("Inconfortable", "Très inconfortable", "Extrêmement inconfortable")
INCONFORT_Q7 = ("Peu tolérable", "Impossible à tolérer")
GENANT = ("Assez gênant", "Très gênant", "Extrêmement gênant")
PEU_EFFICACES = ("Pas du tout efficaces", "Peu efficaces")
APRES_MIDI = ("En début d'après-midi", "En fin d'après-midi", "Toute la journée")
DERNIER = ("Dernier niveau", "RDC et dernier niveau (plain-pied)")
PANNE = ("Elles sont en panne ou cassées", "La commande est inaccessible ou difficile à manœuvrer")
TROP_TARD = ("À partir du moment où il fait chaud", "En partant le soir", "Jamais")
FERMEES_NUIT = ("Non, pour des raisons de sécurité (intrusion, nuisibles, pluie…)", "Non, les fenêtres ne le permettent pas")
FREINS = ("Bruit extérieur", "Insectes, pollution, pollens")
VENTILATEURS = ("Oui, un ventilateur fixe (plafond, mural)", "Oui, un ventilateur d'appoint mobile")
CLIMATISEURS = ("Oui, un climatiseur mobile", "Oui, un climatiseur fixe")
LOCAUX_EQUIPEMENTS = ("Restauration, cuisine, office", "Bureau, salle des maîtres, salle de réunion")


def _a(r, code, valeurs):
    v = r.get(code)
    return bool(set(v) & set(valeurs)) if isinstance(v, list) else v in valeurs


def inconfort(r: dict) -> bool:
    """Inconfort déclaré sur les échelles Q4, Q5 ou Q7."""
    return _a(r, "Q4", INCONFORT_Q4) or _a(r, "Q5", INCONFORT_Q5) or _a(r, "Q7", INCONFORT_Q7)


def inconfort_global(r: dict) -> bool:
    """Inconfort global marqué (M-22) : Q4 à Q7, Q21, Q23."""
    return inconfort(r) or _a(r, "Q21", SOUVENT) or _a(r, "Q23", GENANT)


# (code, questions répondues qui définissent la population, ressenti du répondant, libellé lisible)
RESSENTIS = {
    "M-01": (("Q8",), lambda r: _a(r, "Q9", GENANT), "soleil direct au moins assez gênant (Q9)"),
    "M-02": (("Q8",), lambda r: _a(r, "Q9", GENANT), "soleil direct au moins assez gênant (Q9 : chaleur, éblouissement, lisibilité)"),
    "M-03": (("Q12",), lambda r: _a(r, "Q12", ("Jamais", "Rarement")) or _a(r, "Q13", ("Je n'y pense pas",)),
             "protections utilisées jamais ou rarement, ou « je n'y pense pas » (Q12, Q13)"),
    "M-04": (("Q13",), lambda r: _a(r, "Q13", PANNE), "protections en panne ou commande difficile (Q13)"),
    "M-05": (("Q14",), lambda r: _a(r, "Q14", TROP_TARD),
             "protections fermées quand il fait déjà chaud, le soir ou jamais (Q14)"),
    "M-06": (("Q15",), lambda r: _a(r, "Q15", PEU_EFFICACES), "protections jugées pas du tout ou peu efficaces (Q15)"),
    "M-07": (("Q10", "Q22"), lambda r: _a(r, "Q10", SOUVENT) or _a(r, "Q22", ("En fin d'après-midi",)),
             "air lourd souvent ou très souvent (Q10), ou chaleur gênante en fin d'après-midi (Q22)"),
    "M-08": (("Q10",), lambda r: _a(r, "Q10", SOUVENT), "air lourd ou confiné souvent ou très souvent (Q10)"),
    "M-09": (("Q22",), lambda r: _a(r, "Q22", ("Dès l'arrivée le matin",)), "chaleur gênante dès l'arrivée le matin (Q22)"),
    "M-10": (("Q18",), lambda r: _a(r, "Q18", FERMEES_NUIT), "fenêtres ne pouvant pas rester ouvertes la nuit (Q18)"),
    "M-11": (("Q17", "Q17b"), lambda r: _a(r, "Q17b", ("Oui",)) or _a(r, "Q17", ("Fenêtres bloquées ou difficiles à manœuvrer",)),
             "fenêtres impossibles à ouvrir (Q17b) ou bloquées (Q17)"),
    "M-12": (("Q16",), lambda r: _a(r, "Q16", ("Pendant les cours",)), "fenêtres ouvertes pendant les cours (Q16)"),
    "M-13": (("Q17",), lambda r: _a(r, "Q17", FREINS), "ouverture freinée par le bruit, les insectes ou la pollution (Q17)"),
    "M-14": (("Q16", "Q18"), lambda r: _a(r, "Q16", ("Le soir en partant",)) or _a(r, "Q18", ("Oui",)),
             "fenêtres ouvertes le soir en partant (Q16) ou pouvant rester ouvertes la nuit (Q18)"),
    "M-15": (("Q19",), lambda r: _a(r, "Q19", PEU_EFFICACES), "ouverture des fenêtres jugée pas du tout ou peu efficace (Q19)"),
    "M-16": (("Q3", "Q22"), lambda r: _a(r, "Q22", APRES_MIDI) or _a(r, "Q3", ("L'après-midi",)),
             "chaleur gênante l'après-midi (Q22) ou soleil l'après-midi (Q3)"),
    "M-18": (("Q2",), lambda r: _a(r, "Q2", DERNIER) and _a(r, "Q22", APRES_MIDI + ("Dès l'arrivée le matin", "En fin de matinée")),
             "salle au dernier niveau avec une chaleur gênante (Q2, Q22)"),
    "M-19": (("Q1",), lambda r: _a(r, "Q1", LOCAUX_EQUIPEMENTS) and inconfort(r),
             "restauration ou bureau, avec un inconfort déclaré (Q1, Q4, Q5, Q7)"),
    "M-20": (("Q20",), lambda r: _a(r, "Q20", VENTILATEURS), "ventilateur utilisé (Q20)"),
    "M-21": (("Q20",), lambda r: _a(r, "Q20", CLIMATISEURS), "climatiseur utilisé (Q20)"),
    "M-22": (("Q4", "Q5", "Q7", "Q21", "Q23"), inconfort_global,
             "inconfort marqué sur au moins une échelle (Q4, Q5, Q7, Q21 ou Q23)"),
}


def effectif(reponses: list[dict], code_m: str) -> dict:
    """{nb, sur} : répondants qui expriment le ressenti de la ligne ``code_m`` / répondants aux questions."""
    questions, test, _ = RESSENTIS[code_m]
    pop = [r for r in reponses if any(r.get(q) for q in questions)]
    return {"nb": sum(1 for r in pop if test(r)), "sur": len(pop)}


def en_clair(e: dict) -> str:
    """« 5 répondants sur 7 » (la note demande des effectifs, pas des pourcentages)."""
    if not e["sur"]:
        return "aucune réponse"
    return f"{e['nb']} répondant{'s' if e['nb'] > 1 else ''} sur {e['sur']}"


# ------------------------------------------------------------------ synthèse
def synthese(reponses: list[dict]) -> dict:
    """Synthèse en effectifs : répartition par question, état de référence (Q4 à Q7), avis par partie de bâtiment.
    Les réponses à des questions sans objet (conditions non remplies) ne sont pas comptées."""
    reponses = [nettoyer(r) for r in reponses]
    n = len(reponses)
    repartition = {}
    for q in QUESTIONS:
        c = Counter()
        nb = 0
        for r in reponses:
            v = r.get(q["code"])
            if not v:
                continue
            nb += 1
            if q["type"] == "texte":
                if q.get("batiments"):
                    c[v] += 1
                continue
            for o in (v if isinstance(v, list) else [v]):
                c[o] += 1
        if q["type"] == "texte" and not q.get("batiments"):
            continue
        options = q.get("options") or sorted(c)
        repartition[q["code"]] = {"repondants": nb, "comptes": {o: c.get(o, 0) for o in options}}

    def moyenne(code):
        q = PAR_CODE[code]
        vals = [q["echelle"][q["options"].index(r[code])] for r in reponses if r.get(code) in q["options"]]
        return {"moyenne": sum(vals) / len(vals) if vals else None, "sur": len(vals)}

    reference = {c: moyenne(c) for c in ("Q4", "Q5", "Q6", "Q7")}
    return {"repondants": n, "repartition": repartition, "reference": reference,
            "parties": parties(reponses), "remarques": [r["Q24"] for r in reponses if r.get("Q24")]}


def partie(r: dict) -> str:
    """Partie de bâtiment déclarée : bâtiment (Q1-bis) et niveau (Q2)."""
    morceaux = [r.get("Q1-bis") if r.get("Q1-bis") not in (None, JE_NE_SAIS_PAS) else None, r.get("Q2")]
    return ", ".join(m for m in morceaux if m) or "Non précisée"


def parties(reponses: list[dict]) -> list[dict]:
    """Avis sur le confort par partie de bâtiment (note, § I.2) : effectif, inconforts déclarés, sensation moyenne."""
    groupes = defaultdict(list)
    for r in reponses:
        groupes[partie(r)].append(r)
    q4 = PAR_CODE["Q4"]
    out = []
    for nom, rs in groupes.items():
        vals = [q4["echelle"][q4["options"].index(r["Q4"])] for r in rs if r.get("Q4") in q4["options"]]
        soleil = Counter(m for r in rs for m in (r.get("Q3") or []) if m not in ("Jamais", JE_NE_SAIS_PAS))
        out.append({"partie": nom, "repondants": len(rs), "inconfort": sum(inconfort(r) for r in rs),
                    "sensation": sum(vals) / len(vals) if vals else None, "soleil": dict(soleil),
                    "niveau": next((r["Q2"] for r in rs if r.get("Q2")), None)})
    return sorted(out, key=lambda p: (p["partie"] == "Non précisée", p["partie"]))


# ------------------------------------------------------------------ préparation de la visite (note, § I.5)
def preparation_visite(reponses: list[dict]) -> list[dict]:
    """Points à regarder sur place, en effectifs. N'utilise pas l'audit : utilisable avant la visite."""
    reponses = [nettoyer(r) for r in reponses]
    points = []

    def ajout(sujet, code_m, detail=""):
        e = effectif(reponses, code_m)
        if e["nb"]:
            points.append({"sujet": sujet, "effectif": e, "texte": en_clair(e), "detail": detail})

    raisons = Counter(o for r in reponses for o in (r.get("Q13") or []) if o in PANNE)
    ajout("Protections solaires déclarées en panne ou difficiles à manœuvrer", "M-04",
          ", ".join(f"{o.lower()} ({n})" for o, n in raisons.items()))
    ajout("Fenêtres impossibles à ouvrir ou bloquées", "M-11")
    motifs = Counter(o for r in reponses for o in [r.get("Q18")] if o in FERMEES_NUIT)
    ajout("Fenêtres qui ne peuvent pas rester ouvertes la nuit ou le week-end", "M-10",
          ", ".join(f"{o.lower()} ({n})" for o, n in motifs.items()))
    eq = Counter(o for r in reponses for o in (r.get("Q20") or []) if o != "Non")
    if eq:
        total = sum(1 for r in reponses if r.get("Q20"))
        nb = sum(1 for r in reponses if set(r.get("Q20") or []) - {"Non"})
        points.append({"sujet": "Équipements de rafraîchissement d'appoint ou fixes déclarés",
                       "effectif": {"nb": nb, "sur": total}, "texte": en_clair({"nb": nb, "sur": total}),
                       "detail": ", ".join(f"{o.removeprefix('Oui, un ')} ({n})" for o, n in eq.items())})
    for p in parties_plus_chaudes(reponses):
        points.append({"sujet": f"Partie de bâtiment signalée plus chaude : {p['partie']}",
                       "effectif": {"nb": p["inconfort"], "sur": p["repondants"]},
                       "texte": f"{p['inconfort']} répondant(s) sur {p['repondants']} déclarent un inconfort",
                       "detail": "sensation moyenne " + _signe(p["sensation"]) + " (Q4, de −3 à +3)"})
    return points


def _signe(v):
    return "—" if v is None else f"{v:+.1f}".replace(".", ",").replace("-", "−")


def parties_plus_chaudes(reponses: list[dict]) -> list[dict]:
    """Parties de bâtiment dont la sensation moyenne (Q4) dépasse celle de l'établissement, quand au moins deux
    parties sont déclarées (choix de l'outil pour « une extension, un dernier niveau ou une aile plus chaude que le
    reste »)."""
    ps = [p for p in parties(reponses) if p["partie"] != "Non précisée" and p["sensation"] is not None]
    if len(ps) < 2:
        return []
    q4 = PAR_CODE["Q4"]
    vals = [q4["echelle"][q4["options"].index(r["Q4"])] for r in reponses if r.get("Q4") in q4["options"]]
    moy = sum(vals) / len(vals)
    return [p for p in ps if p["sensation"] > moy and p["inconfort"]]


# ------------------------------------------------------------------ matrice de correspondance (M-01 à M-22)
# RIEN : ligne sans résultat de cohérence (aucun ressenti exprimé, ou effet d'usage, d'information ou point à
# vérifier seul) ; elle n'entre pas dans l'indicateur.
CONFIRME, ECART, NON_PERCU, NON_EVALUABLE, RIEN = "Confirmé", "Écart à expliquer", "Non perçu", "Non évaluable", "—"
CONFIRMATION, POINT_A_VERIFIER, ALERTE, LEVIER, INFORMATION = ("Confirmation", "Point à vérifier", "Alerte usagers",
                                                               "Levier d'usage, sensibilisation", "Information")
EFFETS = {
    CONFIRMATION: ("Le ressenti des usagers recoupe un constat ou une préconisation de l'audit.",
                   "Mention « confirmé par les usagers » sur la préconisation"),
    POINT_A_VERIFIER: ("Les usagers signalent un fait que l'auditeur doit contrôler (panne, fenêtre bloquée, "
                       "équipement). Le statut éventuel est donné par la grille, sur constat de l'auditeur.",
                       "Préparation de la visite, ou remarque au compte rendu"),
    ALERTE: ("Écart entre le ressenti et les préconisations, ou situation qui demande une attention particulière.",
             "Liste des alertes du compte rendu"),
    LEVIER: ("Action sans travaux sur les pratiques : consigne, référent, sensibilisation.",
             "Préconisations « usages et sobriété »"),
    INFORMATION: ("Pratique déjà en place, état de référence du ressenti (Q4 à Q7).",
                  "Partie « ressenti des usagers » du compte rendu"),
}
RESULTATS = {
    CONFIRME: "Le ressenti recoupe la préconisation.",
    ECART: "Ressenti marqué sans préconisation correspondante, ou préconisation dont une condition de réussite est "
           "contredite par les pratiques. C'est le signal d'alerte du cahier des charges.",
    NON_PERCU: "Préconisation sans ressenti correspondant. Ce n'est pas une incohérence : l'audit anticipe les canicules.",
    NON_EVALUABLE: "Pas de réponse sur la question, ou audit trop incomplet (« Sous réserve » dus à une donnée manquante "
                   "non comptés).",
}

# Solutions de la grille par famille (colonne « Solutions de la grille » de l'onglet « Matrice »)
SOL = {"PV": "Protections verticales", "PH": "Protections horizontales", "FS": "Films solaires",
       "FT": "Sur fenêtres de toiture", "VV": "Sur vérandas et/ou verrières", "VN": "Par ventilation naturelle nocturne",
       "VM": "Par ventilation mécanique nocturne", "BS": "Mise en place de brasseurs d'air plafonniers",
       "TO": "Toiture", "CO": "Occupation", "CQ": "Équipements"}

# (code, groupe, ressenti, questions, préconisations à vérifier, solutions de la grille, effet et signal d'alerte)
MATRICE = [
    ("M-01", "Protections solaires", "Gêne liée à l'ensoleillement direct", "Q3, Q8, Q9",
     "Protections solaires : verticales, horizontales, films ; fenêtres de toit et vérandas", ("PV", "PH", "FS", "FT", "VV"),
     "Confirmation des protections sur l'exposition concernée (Q3) ; alerte si aucune n'est préconisée"),
    ("M-02", "Protections solaires", "Éblouissement, tableau ou écrans illisibles", "Q9",
     "Protections modulables (stores, brise-soleil orientables) plutôt que films", ("PV", "FS"),
     "Alerte si seuls des films sont préconisés"),
    ("M-03", "Protections solaires", "Non-usage des stores existants", "Q12, Q13",
     "Usages et sobriété ; protections « En place »", ("PV", "PH", "FT", "VV"),
     "Levier d'usage, sensibilisation ; alerte si la protection est « En place »"),
    ("M-04", "Protections solaires", "Protections en panne ou difficiles à manœuvrer", "Q13",
     "Protections « En place » ou « À optimiser »", ("PV", "FT", "VV"),
     "Point à vérifier ; si constaté par l'auditeur : « À optimiser » par la grille (ex. PV-14)"),
    ("M-05", "Protections solaires", "Protections fermées trop tard", "Q14", "Usages et sobriété", (),
     "Levier d'usage, sensibilisation : fermer dès l'arrivée du soleil"),
    ("M-06", "Protections solaires", "Protections jugées peu efficaces", "Q11, Q15",
     "Protections extérieures plutôt qu'intérieures", ("PV", "PH"), "Alerte si la protection existante est « En place »"),
    ("M-07", "Ventilation et mouvement d'air", "Air stagnant, chaleur persistante en fin de journée", "Q10, Q22",
     "Ventilation nocturne naturelle ou mécanique, brasseurs d'air", ("VN", "VM", "BS"),
     "Confirmation ; alerte si aucune solution de ventilation ou de mouvement d'air"),
    ("M-08", "Ventilation et mouvement d'air", "Air confiné malgré une ventilation existante", "Q10",
     "Ventilation mécanique « En place »", ("VM",), "Alerte : vérifier les débits, mesure de CO₂"),
    ("M-09", "Ventilation et mouvement d'air", "Chaleur dès l'arrivée le matin", "Q22",
     "Ventilation nocturne (décharge de la chaleur stockée)", ("VN", "VM"),
     "Confirmation ; alerte si la ventilation nocturne n'est pas préconisée"),
    ("M-10", "Ventilation et mouvement d'air", "Fenêtres qui ne peuvent pas rester ouvertes la nuit", "Q18",
     "Ventilation naturelle nocturne", ("VN",),
     "Alerte : condition préalable à lever (grilles, ventelles, alarme, consigne), notamment si VN est « Recommandé »"),
    ("M-11", "Ventilation et mouvement d'air", "Fenêtres bloquées ou impossibles à ouvrir", "Q17, Q17b",
     "Ventilation naturelle nocturne, état des menuiseries", ("VN",),
     "Point à vérifier ; si constaté : statut donné par la grille"),
    ("M-12", "Ventilation et mouvement d'air", "Fenêtres ouvertes aux heures chaudes", "Q16, Q17", "Usages et sobriété", (),
     "Levier d'usage, sensibilisation : aérer tôt le matin et le soir"),
    ("M-13", "Ventilation et mouvement d'air", "Ouverture freinée par le bruit, les insectes ou la pollution", "Q17",
     "Ventilation naturelle ; moustiquaires, ventilation mécanique", ("VN", "VM"),
     "Alerte si la ventilation naturelle est la seule solution préconisée"),
    ("M-14", "Ventilation et mouvement d'air", "Ouverture le soir déjà pratiquée", "Q16, Q18",
     "Procédure d'ouverture nocturne", ("VN",), "Information : pratique à formaliser"),
    ("M-15", "Ventilation et mouvement d'air", "Ouverture des fenêtres jugée peu efficace", "Q19",
     "Ventilation traversante, ventilation mécanique, brasseurs d'air", ("VN", "VM", "BS"),
     "Confirmation des solutions de ventilation ou de mouvement d'air"),
    ("M-16", "Enveloppe, toiture et occupation", "Chaleur l'après-midi", "Q3, Q22",
     "Protections des façades ouest, toiture", ("PV", "PH", "TO"),
     "Confirmation ; alerte si aucune préconisation sur l'ouest ou la toiture"),
    ("M-17", "Enveloppe, toiture et occupation", "Chaleur plus forte dans certaines salles",
     "Q1, Q1-bis, Q2, Q3 croisées avec Q4, Q5, Q7",
     "Inertie, isolation, orientation : toiture, protections de l'exposition", ("TO", "PV", "PH"),
     "Confirmation par partie de bâtiment ; alerte si la partie signalée n'a aucune préconisation"),
    ("M-18", "Enveloppe, toiture et occupation", "Chaleur au dernier niveau", "Q2, Q22",
     "Toiture-terrasse, combles, rampants ; fenêtres de toit, verrières", ("TO", "FT", "VV"),
     "Confirmation ; alerte si aucune préconisation sur la toiture"),
    ("M-19", "Enveloppe, toiture et occupation", "Chaleur dans les locaux à équipements (restauration, bureau)",
     "Q1, Q4, Q5, Q7", "Occupation et équipements dissipant de la chaleur", ("CO", "CQ"),
     "Confirmation ; levier d'usage (éteindre, déplacer)"),
    ("M-20", "Équipements et confort global", "Ventilateurs d'appoint utilisés", "Q20", "Brasseurs d'air", ("BS",),
     "Point à vérifier ; confirmation du besoin de mouvement d'air"),
    ("M-21", "Équipements et confort global", "Climatiseur utilisé", "Q20", "Équipements relevés par l'audit", (),
     "Point à vérifier ; alerte sobriété pour un climatiseur mobile"),
    ("M-22", "Équipements et confort global", "Inconfort global marqué", "Q4 à Q7, Q21, Q23", "Toutes les solutions",
     None, "Information (état de référence avant / après) ; alerte si aucune solution n'est à engager"),
]
LIGNES = {m[0]: m for m in MATRICE}
PRECONISE = (moteur.RECOMMANDE, moteur.A_OPTIMISER, moteur.SOUS_RESERVE)
# Orientations des baies rapprochées des moments de Q3 (note : matin ≈ est, midi ≈ sud, après-midi ≈ ouest)
MOMENT_ORIENTATIONS = {"Le matin": ("E", "SE", "NE"), "Vers midi": ("S", "SE", "SO"), "L'après-midi": ("O", "SO", "NO")}


def faute_de_donnees(x: dict, s: dict) -> bool:
    """« Sous réserve » qui vient d'une donnée manquante (et non d'une condition de la méthode)."""
    return s["statut"] == moteur.SOUS_RESERVE and (
        s.get("cas_inconnu") or any(((x.get("blocs") or {}).get(b) or {}).get("manquante") for b in s.get("blocs") or ()))


class _Audit:
    """Statuts de l'audit par famille de solutions, hors « Sous réserve » faute de données."""

    def __init__(self, res: dict, d: dict | None):
        self.res = res
        saisis = (d or {}).get("locaux") or []
        self.locaux = []
        for i, x in enumerate(res.get("locaux") or []):
            l = saisis[i] if i < len(saisis) else {}
            orient = {m.get("orientation") for m in l.get("murs") or [] if m.get("orientation")}
            self.locaux.append((x, l, orient))

    def statuts(self, familles, filtre=None) -> list[tuple[str, str]]:
        """[(famille, statut)] des locaux (``filtre(local saisi, orientations)``) ; « Non concerné » et
        « Sous réserve » faute de données écartés."""
        noms = {SOL[f]: f for f in familles}
        out = []
        for x, l, orient in self.locaux:
            if filtre and not filtre(l, orient):
                continue
            for s in x["solutions"]:
                if s["solution"] in noms and s["statut"] != moteur.NON_CONCERNE and not faute_de_donnees(x, s):
                    out.append((noms[s["solution"]], s["statut"]))
        return out

    def ecartees(self, familles) -> int:
        noms = {SOL[f] for f in familles}
        return sum(1 for x, _, _ in self.locaux for s in x["solutions"]
                   if s["solution"] in noms and faute_de_donnees(x, s))

    def nb(self, familles, statuts=PRECONISE, filtre=None) -> int:
        return sum(1 for _, s in self.statuts(familles, filtre) if s in statuts)

    def releve(self, code: str) -> bool:
        return any(x["etats"].get(code) in moteur.PRESENT for x, _, _ in self.locaux)


def _resultat_confirmation(e, preco, evaluees):
    """Ligne de confirmation : Confirmé, Écart à expliquer, Non perçu, Non évaluable ou Rien à signaler."""
    if not e["sur"]:
        return NON_EVALUABLE, "Pas de réponse sur la question."
    if not evaluees:
        return NON_EVALUABLE, "Audit trop incomplet : aucune solution concernée évaluable (« Sous réserve » faute de données non comptés)."
    if e["nb"] and preco:
        return CONFIRME, ""
    if e["nb"]:
        return ECART, ""
    if preco:
        return NON_PERCU, ""
    return RIEN, ""


def matrice(reponses: list[dict], res: dict, d: dict | None = None) -> dict:
    """Matrice de correspondance (M-01 à M-22) : ``res`` = ``moteur.calculer(d)``. Aucun statut n'est modifié.

    Chaque ligne : code, groupe, ressenti, questions, préconisations, usagers (en clair), audit (en clair),
    résultat, effets (liste des types d'effets produits), commentaire, solutions confirmées."""
    reponses = [nettoyer(r) for r in reponses]
    A = _Audit(res, d)
    lignes = []

    def ajouter(code, e, audit_txt, resultat, effets, commentaire="", confirmees=()):
        _, groupe, ressenti, questions, precos, fam, effet = LIGNES[code]
        lignes.append({"id": code, "groupe": groupe, "ressenti": ressenti, "questions": questions,
                       "preconisations": precos, "effet_attendu": effet, "usagers": en_clair(e), "effectif": e,
                       "audit": audit_txt, "resultat": resultat, "effets": list(effets), "commentaire": commentaire,
                       "confirmees": [SOL[f] for f in confirmees]})

    def txt(familles, filtre=None, statuts=PRECONISE, quoi="préconisation(s)"):
        st = A.statuts(familles, filtre)
        n = sum(1 for _, s in st if s in statuts)
        out = f"{n} {quoi} sur {len(st)} solution(s) évaluée(s)" if st else "aucune solution évaluée"
        k = A.ecartees(familles)
        return out + (f" ({k} « Sous réserve » faute de données, non comptée(s))" if k else "")

    def confirmation(code, familles, filtre=None, alerte_si_ecart=True, commentaire=""):
        e = effectif(reponses, code)
        preco = A.nb(familles, filtre=filtre)
        r, c = _resultat_confirmation(e, preco, A.statuts(familles, filtre))
        effets = [CONFIRMATION] if r == CONFIRME else [ALERTE] if (r == ECART and alerte_si_ecart) else []
        conf = [f for f in familles if A.nb((f,), filtre=filtre)] if r == CONFIRME else []
        ajouter(code, e, txt(familles, filtre), r, effets, c or commentaire, conf)

    # M-01 : confirmation sur l'exposition concernée (Q3)
    e = effectif(reponses, "M-01")
    genes = [r for r in reponses if RESSENTIS["M-01"][1](r)]
    moments = Counter(m for r in genes for m in (r.get("Q3") or []) if m in MOMENT_ORIENTATIONS)
    fam = ("PV", "PH", "FS", "FT", "VV")
    if moments:
        orients = {o for m in moments for o in MOMENT_ORIENTATIONS[m]}
        filtre = lambda l, o: bool(o & orients) or not o  # local sans mur décrit : non écarté
        expo = ", ".join(f"{m.lower()} ({n})" for m, n in moments.items())
    else:
        filtre, expo = None, ""
    preco = A.nb(fam, filtre=filtre)
    r, c = _resultat_confirmation(e, preco, A.statuts(fam, filtre))
    ajouter("M-01", e, txt(fam, filtre) + (f" ; exposition citée : {expo}" if expo else ""), r,
            [CONFIRMATION] if r == CONFIRME else [ALERTE] if r == ECART else [], c,
            [f for f in fam if A.nb((f,), filtre=filtre)] if r == CONFIRME else [])

    # M-02 : alerte si seuls des films sont préconisés
    e = effectif(reponses, "M-02")
    pv, fs = A.nb(("PV",)), A.nb(("FS",))
    if not e["sur"]:
        ajouter("M-02", e, txt(("PV", "FS")), NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"] and fs and not pv:
        ajouter("M-02", e, txt(("PV", "FS")), ECART, [ALERTE],
                "Seuls des films sont préconisés : préférer des protections modulables (stores, brise-soleil orientables).")
    elif e["nb"] and pv:
        ajouter("M-02", e, txt(("PV", "FS")), CONFIRME, [CONFIRMATION], "", ("PV",))
    else:
        ajouter("M-02", e, txt(("PV", "FS")), RIEN, [])

    # M-03 : levier d'usage ; alerte si la protection est « En place »
    e = effectif(reponses, "M-03")
    fam = ("PV", "PH", "FT", "VV")
    en_place = A.nb(fam, statuts=(moteur.EN_PLACE,))
    a_txt = txt(fam, statuts=(moteur.EN_PLACE,), quoi="« En place »")
    if not e["sur"]:
        ajouter("M-03", e, a_txt, NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"]:
        ajouter("M-03", e, a_txt, ECART if en_place else RIEN, [LEVIER] + ([ALERTE] if en_place else []),
                "Protection relevée « En place » mais peu utilisée : condition de réussite contredite par les pratiques."
                if en_place else "Sensibiliser à l'usage des protections existantes.")
    else:
        ajouter("M-03", e, a_txt, RIEN, [])

    # M-04 : point à vérifier
    e = effectif(reponses, "M-04")
    fam = ("PV", "FT", "VV")
    if not e["sur"]:
        ajouter("M-04", e, txt(fam), NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"]:
        opt = A.nb(fam, statuts=(moteur.A_OPTIMISER,))
        ajouter("M-04", e, txt(fam, statuts=(moteur.EN_PLACE, moteur.A_OPTIMISER), quoi="« En place » ou « À optimiser »"),
                RIEN, [POINT_A_VERIFIER],
                ("Panne déjà constatée par l'auditeur (« À optimiser »)." if opt else
                 "Vérifier sur place ; si la panne est constatée, la grille donne « À optimiser » (ex. PV-14)."))
    else:
        ajouter("M-04", e, txt(fam), RIEN, [])

    # M-05, M-12 : leviers d'usage
    for code, conseil in (("M-05", "Fermer les protections dès l'arrivée du soleil."),
                          ("M-12", "Aérer tôt le matin et le soir plutôt qu'aux heures chaudes.")):
        e = effectif(reponses, code)
        if not e["sur"]:
            ajouter(code, e, "—", NON_EVALUABLE, [], "Pas de réponse sur la question.")
        else:
            ajouter(code, e, "—", RIEN, [LEVIER] if e["nb"] else [], conseil if e["nb"] else "")

    # M-06 : alerte si la protection existante est « En place »
    e = effectif(reponses, "M-06")
    en_place = A.nb(("PV", "PH"), statuts=(moteur.EN_PLACE,))
    a_txt = txt(("PV", "PH"), statuts=(moteur.EN_PLACE,), quoi="« En place »")
    if not e["sur"]:
        ajouter("M-06", e, a_txt, NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"] and en_place:
        ajouter("M-06", e, a_txt, ECART, [ALERTE], "Protection relevée « En place » mais jugée peu efficace par les usagers.")
    elif e["nb"]:
        confirmation("M-06", ("PV", "PH"), alerte_si_ecart=False,
                     commentaire="Protections jugées peu efficaces : des protections extérieures sont à envisager.")
    else:
        ajouter("M-06", e, a_txt, RIEN, [])

    confirmation("M-07", ("VN", "VM", "BS"))

    # M-08 : air confiné malgré une ventilation mécanique « En place »
    e = effectif(reponses, "M-08")
    vm = A.nb(("VM",), statuts=(moteur.EN_PLACE,))
    a_txt = txt(("VM",), statuts=(moteur.EN_PLACE,), quoi="« En place »")
    if not e["sur"]:
        ajouter("M-08", e, a_txt, NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"] and vm:
        ajouter("M-08", e, a_txt, ECART, [ALERTE], "Vérifier les débits ; mesure de CO₂.")
    else:
        ajouter("M-08", e, a_txt, RIEN, [])

    confirmation("M-09", ("VN", "VM"))

    # M-10 : condition préalable à la ventilation naturelle nocturne
    e = effectif(reponses, "M-10")
    vn = A.nb(("VN",))
    if not e["sur"]:
        ajouter("M-10", e, txt(("VN",)), NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"] and vn:
        reco = A.nb(("VN",), statuts=(moteur.RECOMMANDE,))
        ajouter("M-10", e, txt(("VN",)), ECART, [ALERTE],
                "Condition préalable à lever (grilles, ventelles, alarme, consigne)"
                + (f" ; ventilation naturelle « Recommandé » dans {reco} local(aux)." if reco else "."))
    else:
        ajouter("M-10", e, txt(("VN",)), RIEN, [])

    # M-11 : point à vérifier
    e = effectif(reponses, "M-11")
    if not e["sur"]:
        ajouter("M-11", e, txt(("VN",)), NON_EVALUABLE, [], "Pas de réponse sur la question.")
    else:
        ajouter("M-11", e, txt(("VN",)), RIEN, [POINT_A_VERIFIER] if e["nb"] else [],
                "Vérifier l'état des menuiseries ; si constaté, le statut est donné par la grille." if e["nb"] else "")

    # M-13 : alerte si la ventilation naturelle est la seule solution préconisée
    e = effectif(reponses, "M-13")
    vn, vm = A.nb(("VN",)), A.nb(("VM",))
    if not e["sur"]:
        ajouter("M-13", e, txt(("VN", "VM")), NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"] and vn and not vm:
        ajouter("M-13", e, txt(("VN", "VM")), ECART, [ALERTE],
                "La ventilation naturelle est la seule solution de ventilation préconisée : prévoir moustiquaires ou "
                "ventilation mécanique.")
    else:
        ajouter("M-13", e, txt(("VN", "VM")), RIEN, [])

    # M-14 : information, pratique à formaliser (procédure d'ouverture nocturne, B-29)
    e = effectif(reponses, "M-14")
    procedure = (d or {}).get("batiment", {}).get("B-29") == "Oui"
    if not e["sur"]:
        ajouter("M-14", e, "—", NON_EVALUABLE, [], "Pas de réponse sur la question.")
    else:
        ajouter("M-14", e, "procédure d'ouverture nocturne : " + ("oui (B-29)" if procedure else "non relevée (B-29)"),
                RIEN, [INFORMATION] if e["nb"] else [],
                ("Pratique déjà en place." + ("" if procedure else " À formaliser (procédure d'ouverture nocturne, référent).")
                 ) if e["nb"] else "")

    confirmation("M-15", ("VN", "VM", "BS"), alerte_si_ecart=False)

    # M-16 : façades ouest ou toiture
    ouest = lambda l, o: bool(o & set(MOMENT_ORIENTATIONS["L'après-midi"]))
    e = effectif(reponses, "M-16")
    preco = A.nb(("PV", "PH"), filtre=ouest) + A.nb(("TO",))
    evaluees = A.statuts(("PV", "PH"), ouest) + A.statuts(("TO",))
    r, c = _resultat_confirmation(e, preco, evaluees)
    ajouter("M-16", e, f"ouest : {txt(('PV', 'PH'), ouest)} ; toiture : {txt(('TO',))}", r,
            [CONFIRMATION] if r == CONFIRME else [ALERTE] if r == ECART else [], c,
            ([f for f in ("PV", "PH") if A.nb((f,), filtre=ouest)] + (["TO"] if A.nb(("TO",)) else [])) if r == CONFIRME else [])

    # M-17 : par partie de bâtiment
    chaudes = parties_plus_chaudes(reponses)
    pop = sum(1 for r in reponses if r.get("Q2") or r.get("Q1-bis"))
    e = {"nb": sum(p["inconfort"] for p in chaudes), "sur": pop}
    if len([p for p in parties(reponses) if p["partie"] != "Non précisée"]) < 2:
        ajouter("M-17", e, "—", NON_EVALUABLE, [], "Moins de deux parties de bâtiment déclarées (Q1-bis, Q2).")
    elif not chaudes:
        ajouter("M-17", e, "—", RIEN, [], "Aucune partie de bâtiment nettement plus chaude que le reste.")
    else:
        details, effets, conf, resultat = [], set(), set(), CONFIRME
        for p in chaudes:
            niv = p["niveau"]
            f_niv = (lambda l, o, niv=niv: l.get("L-09") == niv) if niv else None
            fam = ("TO", "PV", "PH")
            n = A.nb(fam, filtre=f_niv)
            details.append(f"{p['partie']} : {p['inconfort']} répondant(s) sur {p['repondants']}, "
                           + (f"{n} préconisation(s) dans les locaux de ce niveau" if n else "aucune préconisation"))
            if n:
                effets.add(CONFIRMATION)
                conf |= {f for f in fam if A.nb((f,), filtre=f_niv)}
            else:
                effets.add(ALERTE)
                resultat = ECART
        ajouter("M-17", e, " ; ".join(details), resultat, sorted(effets), "", tuple(f for f in ("TO", "PV", "PH") if f in conf))

    dernier = lambda l, o: l.get("L-09") in DERNIER
    confirmation("M-18", ("TO", "FT", "VV"), filtre=dernier)

    # M-19 : confirmation et levier d'usage
    e = effectif(reponses, "M-19")
    preco = A.nb(("CO", "CQ"))
    r, c = _resultat_confirmation(e, preco, A.statuts(("CO", "CQ")))
    effets = ([CONFIRMATION] if r == CONFIRME else [ALERTE] if r == ECART else []) + ([LEVIER] if e["nb"] else [])
    ajouter("M-19", e, txt(("CO", "CQ")), r, effets, c or ("Éteindre ou déplacer les équipements qui chauffent." if e["nb"] else ""),
            [f for f in ("CO", "CQ") if A.nb((f,))] if r == CONFIRME else [])

    # M-20 : ventilateurs, point à vérifier et confirmation du besoin de mouvement d'air
    e = effectif(reponses, "M-20")
    bs = A.nb(("BS",))
    if not e["sur"]:
        ajouter("M-20", e, txt(("BS",)), NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"]:
        ajouter("M-20", e, txt(("BS",)), CONFIRME if bs else RIEN, [POINT_A_VERIFIER] + ([CONFIRMATION] if bs else []),
                "Besoin de mouvement d'air confirmé." if bs else "Vérifier les équipements sur place.", ("BS",) if bs else ())
    else:
        ajouter("M-20", e, txt(("BS",)), RIEN, [])

    # M-21 : climatiseurs, point à vérifier ; alerte sobriété pour un climatiseur mobile
    e = effectif(reponses, "M-21")
    mobiles = sum(1 for r in reponses if _a(r, "Q20", ("Oui, un climatiseur mobile",)))
    releve = [lib for code, lib in (("BA-02", "climatisation mobile"), ("BA-04", "climatisation fixe")) if A.releve(code)]
    a_txt = "relevé : " + (", ".join(releve) if releve else "aucune climatisation (BA-02, BA-04)")
    if not e["sur"]:
        ajouter("M-21", e, a_txt, NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"]:
        ajouter("M-21", e, a_txt, ECART if mobiles else RIEN, [POINT_A_VERIFIER] + ([ALERTE] if mobiles else []),
                (f"Alerte sobriété : climatiseur mobile déclaré par {mobiles} répondant(s)." if mobiles else
                 "Vérifier l'équipement sur place."))
    else:
        ajouter("M-21", e, a_txt, RIEN, [])

    # M-22 : information (état de référence) ; alerte si aucune solution n'est à engager
    e = effectif(reponses, "M-22")
    toutes = tuple(SOL)
    engager = A.nb(toutes, statuts=(moteur.RECOMMANDE, moteur.A_OPTIMISER))
    if not e["sur"]:
        ajouter("M-22", e, "—", NON_EVALUABLE, [], "Pas de réponse sur la question.")
    elif e["nb"] and not engager:
        ajouter("M-22", e, "aucune solution « Recommandé » ou « À optimiser »", ECART, [INFORMATION, ALERTE],
                "Inconfort marqué alors qu'aucune solution n'est à engager.")
    else:
        ajouter("M-22", e, f"{engager} solution(s) « Recommandé » ou « À optimiser »", CONFIRME if e["nb"] else RIEN,
                [INFORMATION], "État de référence avant / après action (Q4 à Q7).")

    lignes.sort(key=lambda l: int(l["id"][2:]))
    evalues = [l for l in lignes if l["resultat"] in (CONFIRME, ECART, NON_PERCU)]
    return {"lignes": lignes, "confirmes": sum(l["resultat"] == CONFIRME for l in lignes),
            "ecarts": sum(l["resultat"] == ECART for l in lignes), "non_percus": sum(l["resultat"] == NON_PERCU for l in lignes),
            "evalues": len(evalues), "total": len(lignes), "synthese": synthese(reponses)}


def texte_indicateur(m: dict) -> str:
    """Indicateur de cohérence en clair (note, § II.3)."""
    if not m["evalues"]:
        return "Indicateur de cohérence : aucun constat évalué."
    s = lambda n, mot: f"{n} {mot}{'s' if n > 1 else ''}"
    return (f"Indicateur de cohérence : {m['confirmes']} constat{'s' if m['confirmes'] > 1 else ''} "
            f"confirmé{'s' if m['confirmes'] > 1 else ''} sur {m['evalues']}, {s(m['ecarts'], 'écart')} à expliquer, "
            f"{m['non_percus']} non perçu{'s' if m['non_percus'] > 1 else ''}.")


def par_effet(m: dict) -> dict:
    """{type d'effet: [lignes]} pour répartir les effets dans le compte rendu."""
    out = defaultdict(list)
    for l in m["lignes"]:
        for e in l["effets"]:
            out[e].append(l)
    return out


def confirmations_par_solution(m: dict) -> dict:
    """{solution: [« gêne liée à l'ensoleillement direct (5 répondants sur 7) »]} : mention « confirmé par les
    usagers » sur la préconisation."""
    out = defaultdict(list)
    for l in m["lignes"]:
        if CONFIRMATION in l["effets"]:
            for sol in l["confirmees"]:
                out[sol].append(f"{l['ressenti'][0].lower() + l['ressenti'][1:]} ({l['usagers']})")
    return out


# ------------------------------------------------------------------ base statistique (note, § I.3)
def export_statistique(reponses: list[dict], d: dict) -> str:
    """CSV anonyme pour la base statistique du plan : codage normé (Q4 de −3 à +3, Q5 et Q7 de 0 à 4, Q6 de −3 à +3)
    et caractéristiques non identifiantes de l'audit (période de construction, type de toiture), niveau (Q2) et
    exposition (Q3). Ni nom, ni adresse, ni bâtiment, ni remarque libre."""
    b = (d or {}).get("batiment") or {}
    audit = (d or {}).get("audit") or {}
    out = io.StringIO()
    w = csv.writer(out, delimiter=";")
    w.writerow(["periode_construction", "type_toiture", "jours_chauds_ete", "niveau_Q2", "exposition_Q3",
                "Q4", "Q5", "Q6", "Q7", "Q21", "Q23"])
    for r in (nettoyer(x) for x in reponses):
        def code(c):
            q = PAR_CODE[c]
            return q["echelle"][q["options"].index(r[c])] if r.get(c) in q["options"] else ""
        w.writerow([sans_formule(x) for x in (b.get("B-01", ""), b.get("B-18", ""), audit.get("jours_chauds", ""),
                    r.get("Q2", ""), SEP_MULTI.join(r.get("Q3") or []), code("Q4"), code("Q5"), code("Q6"), code("Q7"),
                    code("Q21"), code("Q23"))])
    return out.getvalue()
