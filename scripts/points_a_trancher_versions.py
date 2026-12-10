"""Bilan des retours sur les points à trancher, et deux versions tirées de docs/points_a_trancher.md.

1. Met en évidence, dans docs/points_a_trancher.md, le bilan des retours de Vincent, Claire et Amaury pour chaque
   point (« accord », « accord partiel » ou « à trancher ») et ajoute un tableau de bilan en tête.
2. Écrit docs/points_a_trancher_surya.md : seulement les points où les relecteurs n'ont pas tranché ou ne sont pas
   tous d'accord (accords partiels compris), pour envoi à SURYA.
3. Écrit docs/decisions_points_d_accord.md : les décisions sur lesquelles les trois relecteurs sont d'accord, et ce
   qui est acquis dans les accords partiels.

Règle de classement :
- accord : tous ceux qui ont donné un avis vont dans le même sens, sans question ni proposition restée ouverte
  (Amaury complète le retour de Vincent : son silence n'est pas un désaccord) ;
- accord partiel : accord sur l'essentiel, mais un complément ou une nuance reste à trancher ;
- à trancher : avis divergents, ou pas d'avis, point non compris, question posée, un seul avis.

Usage (depuis la racine du dépôt) : python scripts/points_a_trancher_versions.py
puis scripts/generer_points_a_trancher_doc.sh pour chacun des trois fichiers (Word et PDF).
"""
from __future__ import annotations

import re
from pathlib import Path

DATE = "08/12/2026"
SOURCE = Path("docs/points_a_trancher.md")
SURYA = Path("docs/points_a_trancher_surya.md")
DECISIONS = Path("docs/decisions_points_d_accord.md")

ACCORD, PARTIEL, OUVERT = "accord", "accord partiel", "à trancher"

# code -> (statut, décision retenue ou ce qui est acquis, ce qui reste ouvert, avis en bref)
BILAN = {
    # A. Erreurs de l'Excel
    "A1": (ACCORD, "Valider la lecture des quatre murs ; transmettre à SURYA pour corriger l'Excel.", "",
           "V : rien à signaler, transmettre · C : d'accord"),
    "A2": (ACCORD, "Valider FT-7 (« MEX-17 n'est ni Électrique ni Automatique ») ; transmettre à SURYA.", "",
           "V : rien à signaler, transmettre · C : d'accord"),
    "A3": (PARTIEL, "Ajouter la question BA-18 (débit en m³/h) ; « Sous réserve » quand le débit n'est pas renseigné.",
           "Suggestion de Claire, qui change la méthode : « Recommandé » sans VMC, avec une VMC simple flux ou un débit "
           "trop bas (aujourd'hui « Non recommandé » ou « Sous réserve »).",
           "V : rien à signaler · C : pas de vrai sujet, suggestion à SURYA"),
    "A4": (PARTIEL, "Arrondir les rapports avant comparaison ; traiter une valeur nulle comme une donnée invalide "
                    "(« Sous réserve » avec un message).",
           "Seuil d'ombre de la cour (EX-AL) : 0,8 m² par enfant, ou arrondi à 1 m² (Claire).",
           "V : rien à signaler · C : d'accord, seuil à 1 m²"),
    # B. Règles de la méthode
    "B1": (PARTIEL, "Local dont les ouvrants sont sur une seule orientation : « Sous réserve » (VN-10), comme le "
                    "demande le libellé de VN-7 (option 1).",
           "Avertir à la saisie quand deux murs ont la même orientation (option 3, Claire) ; justification à revoir : "
           "Amaury doute de la ventilation par effet de cheminée entre étages (tirage difficile, portes coupe-feu).",
           "V : option 1 · C : option 3, « Sous réserve » · A : rester fidèle à l'intention physique"),
    "B2": (ACCORD, "Option 2 : « Sous réserve » assumé quand aucun bloc ne s'applique (pentes sans combles, "
                   "« Autre »), avec le message « configuration à examiner au cas par cas ». La recommandation du "
                   "document (rampants pour les pentes sans combles) n'est pas retenue.", "",
           "V : option 2 · C : option 2"),
    "B3": (OUVERT, "", "Vincent choisit l'option 3 (décrire la toiture par local) ; Claire est « d'accord » sans "
                       "préciser l'option.", "V : option 3 · C : d'accord (option ?)"),
    "B4": (PARTIEL, "Poser à SURYA les trois questions : différence de statut voulue ou non, règle par défaut pour TT "
                    "et CA, usage de B-23, B-25 et B-27.",
           "Intégrer la date de pose de l'isolant (plus de 10 ans = insuffisant), demande de Claire déjà faite à SURYA.",
           "V : rien à ajouter · C : d'accord + date de pose"),
    "B5": (ACCORD, "Option 2 : dédoubler MEX-16, MEX-18 et MEX-19 (une série pour les fenêtres de toit, une pour les "
                   "verrières). Amaury suggère de ne dédoubler que si le local a les deux.", "",
           "V : option 2 · C : option 2 · A : option 2"),
    "B6": (ACCORD, "Option 1 : « Aucun » exclusif dans les questions à choix multiples.", "",
           "V : option 1 · C : option 1"),
    "B7": (OUVERT, "", "Vincent n'a pas compris (point réécrit) ; Claire ne comprend pas non plus (« quel est "
                       "l'impact ? ») ; Amaury : « si j'ai bien compris », garder (option 1).",
           "V : pas compris · C : pas compris, impact ? · A : garder"),
    "B8": (OUVERT, "", "Exemple jugé peu clair par Vincent et Amaury (réécrit) ; Claire : option 2, fixation à vérifier.",
           "V : à réexpliquer · C : option 2 · A : exemple pas clair"),
    "B9": (OUVERT, "", "Vincent demandait une nouvelle explication (faite) ; Claire propose de décrire les façades en "
                       "rez-de-jardin et en sous-sol à partir du niveau -1.",
           "V : à réexpliquer · C : façades rez-de-jardin / sous-sol"),
    "B10": (OUVERT, "", "Vincent : option 2 (avertissement et texte explicatif) ; Claire : option 1 (façades obligatoires).",
            "V : option 2 · C : option 1"),
    "B11": (OUVERT, "", "Vincent : option 1 (suffisant) ; Claire : option 2 (rattacher les locaux aux espaces).",
            "V : option 1 · C : option 2"),
    "B12": (OUVERT, "", "Vincent : option 3 (garder) ; Claire : d'accord avec les recommandations (options 1 et 2).",
            "V : garder · C : options 1 et 2"),
    "B13": (ACCORD, "Afficher toutes les alertes dans la restitution, typées (D1) ; n'afficher BR-AL que si les "
                    "brasseurs sont envisagés (Recommandé, À optimiser ou Sous réserve).", "",
            "V : d'accord · C : d'accord"),
    # C. Points mineurs
    "C1": (OUVERT, "", "Trois propositions différentes : pièce refuge (Vincent), « info » et usage au pré-programme "
                       "(Claire), échelle intercommunale (Amaury).", "V, C et A : propositions différentes"),
    "C2": (ACCORD, "Aligner le libellé de MEX-17 sur la liste.", "", "V : d'accord · C : d'accord"),
    "C3": (OUVERT, "", "Vincent demandait une nouvelle explication (faite) ; Claire : « pourquoi pas, est-ce important ? ».",
           "V : à réexpliquer · C : pourquoi pas"),
    "C4": (ACCORD, "Renuméroter en MEX-25-a et MEX-25-b.", "", "V : d'accord · C : d'accord"),
    "C5": (OUVERT, "", "Vincent : pas d'avis, à demander à SURYA ; Claire : d'accord.", "V : à demander à SURYA · C : d'accord"),
    "C6": (OUVERT, "", "Vincent : garder 4 murs ; Claire s'interroge sur les grands locaux aux façades traitées "
                       "différemment.", "V : 4 murs · C : 4 murs à discuter"),
    "C7": (ACCORD, "Ne pas ajouter « Non évalué » à F-02, F-03 et F-04 : ces champs restent à renseigner (proposition "
                   "du document écartée).", "", "V : pas d'accord avec la proposition · C : pas d'accord"),
    # D. Écarts Excel / méthode
    "D1": (OUVERT, "", "Classement des alertes à reconfirmer avec SURYA (Vincent et Claire) ; alerte « patrimoine » : "
                       "Claire d'accord, Vincent sans avis.", "V : écart normal, SURYA · C : SURYA ; patrimoine oui"),
    "D2": (OUVERT, "", "Vincent : liste exhaustive de photos obligatoires (contrôle par LOWIT) ; Claire : sur chaque "
                       "sujet, ou seulement les sujets sensibles ?", "V : liste exhaustive · C : quelle étendue ?"),
    "D3": (ACCORD, "Option 2 : retirer « en continu » du libellé de CO-1.", "", "V : option 2 · C : option 2"),
    "D4": (OUVERT, "", "Vincent : d'accord ; Claire doute de l'intérêt pour un réfrigérateur, qu'on n'éteint pas en "
                       "canicule.", "V : d'accord · C : intérêt ?"),
    "D5": (ACCORD, "Option 2 : une question laissée vide vaut « Non évalué » ; l'écrire dans la méthode et dans la "
                   "fiche. Claire rappelle la demande faite à SURYA d'invalider une fiche au-delà d'un seuil de "
                   "« Non évalué ».", "", "V : option 2 · C : option 2"),
    # E. Questionnaire usagers
    "E1": (OUVERT, "", "Vincent : supprimer le minimum de 3 réponses ; Claire : ajouts M3 et M7, question sur ce minimum.",
           "V : supprimer le minimum · C : ajouts, question"),
    "E2": (ACCORD, "Garder la question ouverte Q24 « Remarques libres (facultatif) ».", "", "V : d'accord · C : d'accord"),
    "E3": (OUVERT, "", "Vincent : Q2 « 3e étage ou plus », 4 orientations sans « Je ne sais pas », Q3 utile ? ; "
                       "Claire : niveaux de sous-sol ; Amaury : plusieurs orientations pour un mur arrondi.",
           "V, C et A : propositions différentes"),
    "E4": (ACCORD, "Questions conditionnelles confirmées, en renommant Q12 à Q15 en Q11.a à Q11.d.", "",
           "V : oui, renommer · C : d'accord"),
    "E5": (ACCORD, "Q20 en choix multiple, en précisant l'équipement (ventilateur, climatiseur, autre).", "",
           "V : choix multiple · C : d'accord, avec une liste"),
    "E6": (PARTIEL, "Questionnaire pour les adultes ; pas de version élèves.",
           "Proposer le même questionnaire aux CM1-CM2 (Claire : « pourquoi pas ») ou adultes uniquement (Vincent, "
           "Amaury).", "V : adultes · C : adultes, CM1-CM2 ? · A : adultes uniquement"),
    "E7": (OUVERT, "", "Vincent : pas d'avis ; Claire : d'accord ; Amaury : anonymat dans les petites écoles, accès des "
                       "élus aux réponses.", "V : pas d'avis · C : d'accord · A : anonymat ?"),
    # F. Questions issues des tests
    "F1": (ACCORD, "Placer VM-9 avant VM-7 (à tester) ; SURYA précise quand la ventilation mécanique est « Recommandé » "
                   "(VM-11).", "", "V : d'accord, à tester, avis SURYA · C : d'accord"),
    "F2": (ACCORD, "Reporter PV-0, PH-0, FS-0 et la condition de VN-1 dans le document de la méthode.", "",
           "V : d'accord · C : d'accord"),
    "F3": (ACCORD, "« Sous réserve » tant que le type de toiture (B-18) n'est pas renseigné (à traiter avec B3).", "",
           "V : d'accord · C : d'accord"),
    "F4": (ACCORD, "Déclencher aussi les alertes de l'ombrage adossé quand le « Sous réserve » vient d'une donnée "
                   "manquante.", "", "V : d'accord · C : d'accord"),
    "F5": (ACCORD, "Signaler EX-AL « à vérifier » quand l'effectif ou la surface d'ombre manque.", "",
           "V : d'accord · C : d'accord"),
    "F6": (OUVERT, "", "Vincent : pas d'accord, propose de ne pas retenir le point (lu comme portant sur des "
                       "brasseurs ; point réécrit) ; Claire demande l'objectif.",
           "V : ne pas retenir (lu comme des brasseurs) · C : objectif ?"),
    "F7": (PARTIEL, "Les trois garde-fous de la proposition renforcée (« Sous réserve » faute de données exclus, "
                    "« Non évaluable » si l'audit est trop incomplet, nombre de croisements évalués toujours affiché).",
           "Le seuil d'« audit trop incomplet » reste à fixer.", "V : proposition renforcée · C : d'accord"),
    "F8": (OUVERT, "", "Vincent demandait une nouvelle explication (faite) ; Claire : point non compris.",
           "V : à réexpliquer · C : non compris"),
    "F9": (OUVERT, "", "Vincent : ne pas déduire la suspicion d'amiante de la seule période de construction ; Claire : "
                       "d'accord avec la recommandation (la déduire).", "V : ne pas déduire · C : d'accord (déduire)"),
    "F10": (OUVERT, "", "Point non compris par Claire et Amaury, malgré la réécriture ; Amaury met en garde contre les "
                        "ratios « brasseurs par m² ».", "V : à réexpliquer · C : non compris · A : non compris"),
    "F11": (ACCORD, "Proposer le repérage amiante avant travaux dès que la période n'est pas « Après 1997 » (fait "
                    "dans l'outil).", "", "V : d'accord · C : d'accord"),
    "F12": (OUVERT, "", "Seul avis reçu, celui de Claire : films en dernier recours seulement.",
            "C : erreur, films en dernier recours"),
    "F13": (OUVERT, "", "Point nouveau (retour de test du 10/12/2026) : pas encore d'avis de Vincent, Claire ni Amaury.",
            "pas encore d'avis"),
    # G. Compte rendu orienté décision
    "G1": (OUVERT, "", "Vincent : pas d'avis ; Claire : pas d'accord (pas de planning) ; Amaury : pas d'ordre de priorité.",
           "V : pas d'avis · C : pas d'accord · A : pas d'ordre"),
    "G2": (OUVERT, "", "Vincent : pas d'avis ; Claire : point non compris.", "V : pas d'avis · C : non compris"),
    "G3": (OUVERT, "", "Vincent : pas d'avis ; Claire : d'accord, avec des ajouts ; Amaury : risque de requalification en "
                       "mission de maîtrise d'œuvre.", "V : pas d'avis · C : d'accord + ajouts · A : risque MOE"),
    "G4": (OUVERT, "", "Vincent : pas d'avis ; Claire : option 1, sans phasage.", "V : pas d'avis · C : option 1"),
    "G5": (OUVERT, "", "Vincent : pas d'avis ; Claire : point non compris.", "V : pas d'avis · C : non compris"),
    # H. Passage en travaux
    "H1": (OUVERT, "", "Ni Vincent ni Claire n'ont d'avis.", "V : pas d'avis · C : pas d'avis"),
    "H2": (OUVERT, "", "Vincent : pas d'avis ; Claire : d'accord.", "V : pas d'avis · C : d'accord"),
}
QUI = {"A": "ACTEE, puis SURYA corrige l'Excel", "B": "ACTEE avec SURYA", "C": "SURYA", "D": "ACTEE avec SURYA",
       "E": "ACTEE", "F": "ACTEE avec SURYA", "G": "ACTEE", "H": "ACTEE"}
MARQUE = "**Bilan des retours"
# Points que Vincent ou Claire n'ont pas compris (ou ont demandé de réexpliquer) : sortis de la version SURYA,
# à réexpliquer en interne d'abord.
INCOMPRIS = {"B7": "Vincent et Claire", "B8": "Vincent", "B9": "Vincent", "C3": "Vincent", "F6": "Vincent",
             "F8": "Vincent et Claire", "F10": "Vincent et Claire", "G2": "Claire", "G5": "Claire"}


def bilan_surya(c: str, prefixe: bool = False) -> str:
    """Bilan de la version SURYA : statut, ce qui reste ouvert (et acquis)."""
    b = ligne_bilan(c).rstrip()
    if prefixe:
        b = b.replace(MARQUE, f"{MARQUE}, {c}", 1)
    return b


def pour_surya(c: str) -> bool:
    return BILAN[c][0] != ACCORD and c not in INCOMPRIS
TITRES_C = {"C1": "B-07 (local de repli plus frais) n'alimente aucune règle", "C2": "Libellé des réponses de MEX-17",
            "C3": "Libellé de la condition de CO-1", "C4": "Deux questions portent le code MEX-25",
            "C5": "Trous de numérotation", "C6": "Nombre maximal de locaux, d'espaces et de murs par local",
            "C7": "« Non évalué » proposé sur F-05 seulement"}
QUI_POINT = {"A3": "SURYA (décision de méthode)", "A4": "SURYA (décision de méthode)"}


def ligne_bilan(code: str) -> str:
    statut, acquis, ouvert, _ = BILAN[code]
    if statut == ACCORD:
        return f"{MARQUE} : accord.** {acquis}"
    if statut == PARTIEL:
        return f"{MARQUE} : accord partiel.** Acquis : {acquis} Reste à trancher : {ouvert}"
    reexp = (f" Non envoyé à SURYA : point non compris par {INCOMPRIS[code]}, à réexpliquer en interne d'abord."
             if code in INCOMPRIS else "")
    return f"{MARQUE} : à trancher.** {ouvert}{reexp}"


def codes(statut: str, prefixe: str = "") -> list[str]:
    return [c for c, b in BILAN.items() if b[0] == statut and c.startswith(prefixe)]


def titre_points(texte: str) -> dict[str, str]:
    t = {m.group(1): m.group(2).strip() for m in re.finditer(r"^### ([A-H]\d+)\. (.*)$", texte, re.M)}
    t.update(TITRES_C)
    return t


def tableau_bilan(titres: dict[str, str]) -> str:
    lignes = ["| Catégorie | Accord | Accord partiel | À trancher |", "|---|---|---|---|"]
    for cat in "ABCDEFGH":
        cell = [", ".join(codes(s, cat)) or "—" for s in (ACCORD, PARTIEL, OUVERT)]
        lignes.append(f"| {cat} | " + " | ".join(cell) + " |")
    n = [len(codes(s)) for s in (ACCORD, PARTIEL, OUVERT)]
    lignes.append(f"| **Total** | **{n[0]}** | **{n[1]}** | **{n[2]}** |")
    return "\n".join(lignes)


BLOC_BILAN = """### Bilan des retours ({date})

Chaque point porte en tête un encadré « Bilan des retours » : **accord** (tous ceux qui ont donné un avis vont dans le
même sens, sans question restée ouverte ; Amaury complétant le retour de Vincent, son silence ne vaut pas désaccord),
**accord partiel** (accord sur l'essentiel, un complément reste à trancher) ou **à trancher** (avis divergents, pas
d'avis, point non compris, ou un seul avis). Deux versions en sont tirées : `docs/points_a_trancher_surya.md`
(points à trancher et accords partiels, pour SURYA) et `docs/decisions_points_d_accord.md` (décisions d'accord).

{tableau}
"""


def mettre_en_evidence(texte: str) -> str:
    texte = re.sub(r"^\*\*Bilan des retours.*\n\n", "", texte, flags=re.M)
    texte = re.sub(r"### Bilan des retours \(.*?\n(?=### )", "", texte, flags=re.S)

    def ajoute(m):
        code = m.group(1)
        return m.group(0) + ("\n\n" + ligne_bilan(code) if code in BILAN else "")
    texte = re.sub(r"^### ([A-H]\d+)\. .*$", ajoute, texte, flags=re.M)
    mineurs = "\n\n".join(ligne_bilan(c).replace(MARQUE, f"{MARQUE}, {c}") for c in BILAN if c.startswith("C"))
    texte = texte.replace("**C3 en détail.**", mineurs + "\n\n**C3 en détail.**", 1)
    bloc = BLOC_BILAN.format(date=DATE, tableau=tableau_bilan(titre_points(texte)))
    return texte.replace("### Rappels sur le fonctionnement des règles", bloc + "\n### Rappels sur le fonctionnement des règles", 1)


def sections(texte: str) -> list[tuple[str, str, list[tuple[str, str]]]]:
    """[(titre de catégorie, introduction, [(code, texte du point)])]."""
    res = []
    for bloc in re.split(r"\n(?=## )", texte):
        m = re.match(r"## ([A-H])\. (.*)", bloc)
        if not m:
            continue
        corps = bloc.split("\n", 1)[1].rsplit("\n---", 1)[0]
        morceaux = re.split(r"\n(?=### )", corps)
        points = []
        for x in morceaux[1:]:
            c = re.match(r"### ([A-H]\d+)\.", x)
            points.append((c.group(1) if c else "", x.strip()))
        res.append((f"{m.group(1)}. {m.group(2)}", morceaux[0].strip(), points))
    return res


def version_surya(texte: str) -> str:
    titres = titre_points(texte)
    ouverts = [c for c in BILAN if pour_surya(c)]
    n_ouv = len([c for c in ouverts if BILAN[c][0] == OUVERT])
    rappels = re.search(r"### Rappels sur le fonctionnement des règles\n.*?(?=\n---)", texte, re.S).group(0)
    out = [f"""# Points à trancher — outil méthode SURYA : points ouverts

Version pour SURYA du {DATE}. Ce document reprend, du document complet « Points à trancher » (relu par Vincent,
Claire et Amaury, d'ACTEE), **seulement les points sur lesquels les relecteurs n'ont pas tranché ou ne sont pas
tous d'accord** : {n_ouv} points à trancher et {len(codes(PARTIEL))} accords partiels. Les
{len(codes(ACCORD))} points sur lesquels ils sont d'accord font l'objet d'un document séparé (« Décisions : points
d'accord ») ; les {len(INCOMPRIS)} points que les relecteurs n'ont pas compris seront réexpliqués en interne avant
de vous être soumis.

Pour chaque point : le contexte, le problème, un exemple, les options et la recommandation de l'outil, puis les avis
de chacun, reportés tels quels. L'encadré « Bilan des retours », à la fin de chaque point, dit ce qui reste ouvert ; pour
un accord partiel, il dit aussi ce qui est acquis."""]
    out.append("\n## Rappels\n\n" + rappels.replace("### Rappels", "### Rappels", 1))
    out.append("\n---\n")
    for titre, intro, points in sections(texte):
        cat = titre[0]
        garde = [(c, t) for c, t in points if c in BILAN and pour_surya(c)]
        if cat == "C":
            tab = [l for l in intro.splitlines() if l.startswith("|")]
            lignes = tab[:2] + [l for l in tab[2:] if l.split("|")[1].strip() in BILAN and pour_surya(l.split("|")[1].strip())]
            detail = intro.split("**C3 en détail.**", 1)[1] if "**C3 en détail.**" in intro else ""
            amaury = re.search(r"^\*\*Amaury.*$", intro, re.M)
            bilans = "\n\n".join(bilan_surya(c, True) for c in codes(OUVERT, "C") + codes(PARTIEL, "C") if pour_surya(c))
            out.append(f"## {titre}\n\nPoints mineurs restés ouverts, à valider par écrit.\n\n" + "\n".join(lignes)
                       + ("\n\n" + amaury.group(0) if amaury else "") + "\n\n" + bilans
                       + ("\n\n**C3 en détail.**" + detail.rstrip() if "C3" in BILAN and pour_surya("C3") and detail else "") + "\n\n---\n")
            continue
        if not garde:
            continue
        intro_courte = intro.split("\n\n")[0] if intro else ""
        out.append(f"## {titre}\n\n{intro_courte}\n")
        for c, t in garde:  # bilan déplacé à la fin du point, après les avis
            t = re.sub(r"\n\n\*\*Bilan des retours.*?(?=\n\n|$)", "", t, count=1, flags=re.S)
            out.append(t.rstrip() + "\n\n" + bilan_surya(c) + "\n")
        out.append("---\n")
    return "\n".join(out).rstrip() + "\n"


def version_decisions(texte: str) -> str:
    titres = titre_points(texte)
    noms = {cat: t for t, _, _ in sections(texte) for cat in [t[0]]}
    out = [f"""# Décisions à prendre — points d'accord

Points à trancher de l'outil méthode SURYA, version du {DATE}. Ce document reprend les **{len(codes(ACCORD))} points
sur lesquels Vincent, Claire et Amaury sont d'accord**, avec la décision qui en découle, puis **ce qui est acquis**
dans les {len(codes(PARTIEL))} accords partiels. Il reste à valider ces décisions en réunion (ou par écrit), puis à
les appliquer. Les points encore ouverts sont dans le document « Points à trancher : points ouverts », envoyé à SURYA.

Légende des avis : V = Vincent (27/11/2026), C = Claire (02/12/2026), A = Amaury (complément au retour de Vincent,
02/12/2026). Le détail de chaque point est dans le document complet `docs/points_a_trancher.md`.

## 1. Décisions d'accord
"""]
    for cat in "ABCDEFGH":
        liste = codes(ACCORD, cat)
        if not liste:
            continue
        out.append(f"### {noms.get(cat, cat)}\n\nQui tranche : {QUI[cat]}.\n\n| Point | Sujet | Décision | Avis |\n|---|------|--------------|-------|")
        for c in liste:
            _, acquis, _, avis = BILAN[c]
            out.append(f"| {c} | {titres.get(c, '')} | {acquis} | {avis} |")
        out.append("")
    out.append("## 2. Accords partiels : ce qui est acquis\n\nLa partie encore ouverte de ces points est envoyée à "
               "SURYA avec les points à trancher.\n\n| Point | Sujet | Acquis | Reste à trancher | Avis |\n|---|-----|---------|---------|-----|")
    for c in codes(PARTIEL):
        _, acquis, ouvert, avis = BILAN[c]
        out.append(f"| {c} | {titres.get(c, '')} | {acquis} | {ouvert} | {avis} |")
    envoyes = [c for c in codes(OUVERT) if c not in INCOMPRIS]
    out.append("\n## 3. Ce qui reste ouvert\n\n- **Envoyés à SURYA** (« Points à trancher : points ouverts ») : "
               + ", ".join(envoyes) + ", et la partie ouverte des accords partiels.\n- **À réexpliquer en interne "
               "d'abord** (point non compris) : " + ", ".join(f"{c} ({v})" for c, v in INCOMPRIS.items()) + ".\n")
    return "\n".join(out)


def main():
    texte = mettre_en_evidence(SOURCE.read_text(encoding="utf-8"))
    SOURCE.write_text(texte, encoding="utf-8")
    SURYA.write_text(version_surya(texte), encoding="utf-8")
    DECISIONS.write_text(version_decisions(texte), encoding="utf-8")
    print({s: len(codes(s)) for s in (ACCORD, PARTIEL, OUVERT)})


if __name__ == "__main__":
    main()
