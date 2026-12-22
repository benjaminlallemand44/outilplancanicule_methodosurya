"""Plan simplifié de l'établissement : une aide de lecture, sans valeur de plan (G3, décision ACTEE du
21/12/2026). Ni à l'échelle ni à l'emplacement réel ; il ne relève ni ne conçoit rien.

Chaque local est une boîte rangée sur la ligne de son niveau (L-09), de largeur proportionnelle à sa
surface (L-03). La couleur de la boîte dit le nombre de solutions à engager. Un trait sur un côté signale
des baies dans cette orientation (N en haut, S en bas, E à droite, O à gauche) : vert si elles ont une
protection extérieure (MEX-38), orange sinon ; en pointillé si elles sont toutes fixes (non ouvrantes).
La mention « VMC » signale un local desservi par la ventilation mécanique (BA-15) ; un disque orange, une
alerte maîtrise d'œuvre. Les espaces extérieurs forment la dernière ligne (ajouts proposés par Claire).

``dessin(donnees, res, largeur)`` renvoie un ``reportlab.graphics.shapes.Drawing`` : inséré tel quel
dans le PDF, converti en SVG pour l'interface (``svg(donnees, res)``).
"""
from __future__ import annotations

from reportlab.graphics.shapes import Circle, Drawing, Line, Rect, String
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth

from . import moteur

BLEU, ORANGE, NOIR = colors.HexColor("#0a17a6"), colors.HexColor("#ff5400"), colors.black
VERT = colors.HexColor("#05700f")  # baies avec protection extérieure
LEGENDE_PLAN = ("Aide de lecture, sans valeur de plan : ni à l'échelle ni à l'emplacement réel, une ligne par niveau, "
                "largeur selon la surface ; côté avec baies : N en haut, S en bas, E à droite, O à gauche.")
# Nombre de solutions à engager -> (fond, texte). Échelle séquentielle de la charte ACTEE.
ECHELLE = [(0, "#e0e6de", NOIR, "aucune"), (1, "#d1bffc", NOIR, "1 à 2"), (3, "#0dcccc", NOIR, "3 à 4"),
           (5, "#0a17a6", colors.white, "5 ou plus")]
NIVEAUX = [("Dernier niveau", "Dernier niveau"), ("Étage intermédiaire", "Étage intermédiaire"),
           ("RDC", "RDC"), ("RDC et dernier niveau (plain-pied)", "RDC"), ("Sous-sol", "Sous-sol")]
ORDRE_LIGNES = ["Dernier niveau", "Étage intermédiaire", "RDC", "Sous-sol", "Niveau non renseigné"]
COTES = {"N": ("haut",), "NE": ("haut", "droite"), "E": ("droite",), "SE": ("bas", "droite"), "S": ("bas",),
         "SO": ("bas", "gauche"), "O": ("gauche",), "NO": ("haut", "gauche")}

POLICE, POLICE_GRAS = "Helvetica", "Helvetica-Bold"


def _polices():
    global POLICE, POLICE_GRAS
    try:
        from .rapport import _polices as p
        f = p()
        POLICE, POLICE_GRAS = f["texte"], f["gras"]
    except Exception:  # pragma: no cover - substituts
        pass


def _al() -> set:
    """Codes des alertes maîtrise d'œuvre (typage proposé dans rapport.TYPES_ALERTE)."""
    from .rapport import TYPES_ALERTE
    return {a for a, t in TYPES_ALERTE.items() if t == "AL"}


def a_engager(x: dict) -> int:
    """Nombre de solutions à engager : Recommandé ou À optimiser, sans alerte maîtrise d'œuvre."""
    return sum(1 for s in x["solutions"] if s["statut"] in (moteur.RECOMMANDE, moteur.A_OPTIMISER)
               and not (set(s["alertes"]) & _al()))


def alerte_moe(x: dict) -> bool:
    al = _al()
    return any(set(s["alertes"]) & al for s in x["solutions"])


def _couleur(n: int):
    fond, texte = ECHELLE[0][1], ECHELLE[0][2]
    for seuil, f, t, _ in ECHELLE:
        if n >= seuil:
            fond, texte = f, t
    return colors.HexColor(fond), texte


def _orientations(l: dict) -> dict[str, dict]:
    """{orientation: {"n": baies, "protege": bool, "ouvrant": bool}} : « protégé » si tous les murs de cette
    orientation ont une protection extérieure (MEX-38 ≠ Aucune) ; « ouvrant » si au moins une baie s'ouvre."""
    tot: dict[str, dict] = {}
    if l.get("aucune_baie"):
        return tot
    for m in (l.get("murs") or [])[:moteur.NB_MURS_MAX]:
        o = m.get("orientation")
        if not o:
            continue
        baies = m.get("baies") or {}
        n = sum(v for v in baies.values() if isinstance(v, (int, float)) and not isinstance(v, bool))
        prot = [p for p in (m.get("MEX-38") or []) if p != "Aucune"]
        ouvrant = (not baies) or any(t not in moteur.BAIES_FIXES for t in baies)  # types inconnus : supposés ouvrants
        e = tot.setdefault(o, {"n": 0, "protege": True, "ouvrant": False})
        e["n"] += max(int(n), 1)
        e["protege"] = e["protege"] and bool(prot)
        e["ouvrant"] = e["ouvrant"] or ouvrant
    return tot


def _lignes_texte(texte: str, largeur: float, police: str, taille: float, max_lignes: int = 2) -> list[str]:
    mots, lignes, cour = texte.split(), [], ""
    for m in mots:
        essai = (cour + " " + m).strip()
        if stringWidth(essai, police, taille) <= largeur:
            cour = essai
        else:
            if cour:
                lignes.append(cour)
            cour = m
    if cour:
        lignes.append(cour)
    if len(lignes) > max_lignes:
        lignes = lignes[:max_lignes]
        while lignes[-1] and stringWidth(lignes[-1] + "…", police, taille) > largeur:
            lignes[-1] = lignes[-1][:-1]
        lignes[-1] += "…"
    return [l if stringWidth(l, police, taille) <= largeur else l[: max(1, int(len(l) * largeur / stringWidth(l, police, taille)) - 1)] + "…"
            for l in lignes]


def _boites(donnees: dict, res: dict) -> list[tuple[str, list[dict]]]:
    """[(libellé de la ligne, [boîte])] dans l'ordre du haut vers le bas."""
    niv = dict(NIVEAUX)
    lignes: dict[str, list[dict]] = {k: [] for k in ORDRE_LIGNES}
    locaux = donnees.get("locaux") or []
    for i, x in enumerate(res["locaux"]):
        l = locaux[i] if i < len(locaux) else {}
        surf = l.get("L-03") if isinstance(l.get("L-03"), (int, float)) and not isinstance(l.get("L-03"), bool) else None
        lignes[niv.get(l.get("L-09"), "Niveau non renseigné")].append(
            {"nom": x["nom"] or f"Local {i + 1}", "surface": surf, "n": a_engager(x), "al": alerte_moe(x),
             "orient": _orientations(l), "plain_pied": l.get("L-09") == "RDC et dernier niveau (plain-pied)",
             "vmc": l.get("BA-15") == "Oui"})
    out = [(k, v) for k, v in ((k, lignes[k]) for k in ORDRE_LIGNES) if v]
    espaces = donnees.get("espaces") or []
    ext = []
    for i, x in enumerate(res["espaces"]):
        e = espaces[i] if i < len(espaces) else {}
        ext.append({"nom": x["nom"] or f"Espace {i + 1}", "surface": None, "n": a_engager(x), "al": alerte_moe(x),
                    "orient": {}, "exterieur": True, "effectif": e.get("E-06")})
    if ext:
        out.append(("Extérieur", ext))
    return out


MARGE_G, H_BOITE, ECART, MIN_L, PAS = 31 * mm, 17 * mm, 2.2 * mm, 24 * mm, 17 * mm + 4.5 * mm
H_LEGENDE = 20 * mm


def _rangees(donnees: dict, res: dict, largeur: float):
    """Rangées de boîtes (libellé, boîtes) et échelle commune ; None s'il n'y a ni local ni espace."""
    lignes = _boites(donnees, res)
    if not lignes:
        return None
    utile, ecart, min_l = largeur - MARGE_G, ECART, MIN_L
    # découpage des lignes trop chargées en sous-lignes
    rangees = []
    toutes = [b["surface"] for _, bs in lignes for b in bs if b["surface"]]
    ref = (sum(toutes) / len(toutes)) if toutes else 50  # surface prêtée à un local sans surface relevée
    for lib, boites in lignes:
        for b in boites:
            b["poids"] = max(b["surface"] or ref, ref * 0.45)
        cour, poids = [], 0.0
        for b in boites:
            if cour and (len(cour) + 1) * min_l + len(cour) * ecart > utile:
                rangees.append((lib, cour))
                lib, cour = "", []
            cour.append(b)
        rangees.append((lib, cour))
    # une même échelle pour tous les niveaux : un niveau peu occupé reste court
    interieures = [bs for lib, bs in rangees if not any(b.get("exterieur") for b in bs)]
    echelle = min(((utile - ecart * (len(bs) - 1)) / sum(b["poids"] for b in bs) for bs in interieures), default=1.0)
    return rangees, echelle


def dessin(donnees: dict, res: dict, largeur: float = 180 * mm, legende: bool = True) -> Drawing | None:
    """Schéma de principe en un seul dessin (écran) ; None s'il n'y a ni local ni espace."""
    _polices()
    r = _rangees(donnees, res, largeur)
    return None if r is None else _dessiner(r[0], r[1], largeur, legende)


def morceaux(donnees: dict, res: dict, largeur: float = 180 * mm, h_max: float = 120 * mm) -> list[Drawing]:
    """Schéma découpé pour le PDF : un dessin par niveau (coupé en « (suite) » au-delà de ``h_max``), puis la
    légende. Un plan de nombreux locaux s'enchaîne ainsi d'une page à l'autre au lieu de dépasser la page."""
    _polices()
    r = _rangees(donnees, res, largeur)
    if r is None:
        return []
    rangees, echelle = r
    groupes, cour = [], []
    for lib, bs in rangees:
        if lib and cour:
            groupes.append(cour)
            cour = []
        cour.append((lib, bs))
    groupes.append(cour)
    par_morceau = max(1, int(h_max // PAS))
    out = []
    for g in groupes:
        for i in range(0, len(g), par_morceau):
            part = list(g[i:i + par_morceau])
            if i:
                part[0] = (f"{g[0][0]} (suite)", part[0][1])
            out.append(_dessiner(part, echelle, largeur, False))
    leg = Drawing(largeur, H_LEGENDE)
    _legende(leg, 0, 4 * mm, largeur)
    return out + [leg]


def _dessiner(rangees, echelle: float, largeur: float, legende: bool) -> Drawing:
    marge_g, h_boite, ecart, min_l = MARGE_G, H_BOITE, ECART, MIN_L
    utile = largeur - marge_g
    h_legende = H_LEGENDE if legende else 0
    hauteur = len(rangees) * PAS + h_legende + 2 * mm
    d = Drawing(largeur, hauteur)
    y = hauteur - h_boite - 1 * mm
    for lib, boites in rangees:
        if lib:
            suite = lib.endswith(" (suite)")
            d.add(String(0, y + h_boite / 2 + 1, lib[:-8] if suite else lib,
                         fontName=POLICE_GRAS, fontSize=7.5, fillColor=NOIR))
            if suite:
                d.add(String(0, y + h_boite / 2 - 9, "(suite)", fontName=POLICE, fontSize=6.5, fillColor=NOIR))
            d.add(Line(0, y + h_boite / 2 - 2.5, marge_g - 3 * mm, y + h_boite / 2 - 2.5, strokeColor=NOIR, strokeWidth=1.6))
        dispo = utile - ecart * (len(boites) - 1)
        if any(b.get("exterieur") for b in boites):  # sans surface : largeur fixe
            larg = [max(min_l, min(dispo / len(boites), utile * 0.55))] * len(boites)
        else:
            larg = [max(min_l, b["poids"] * echelle) for b in boites]
        k = dispo / sum(larg)
        larg = [l * k for l in larg] if k < 1 else larg
        x = marge_g
        for b, w in zip(boites, larg):
            fond, texte = _couleur(b["n"])
            if b.get("exterieur"):
                d.add(Rect(x, y, w, h_boite, fillColor=fond, strokeColor=colors.HexColor("#05700f"), strokeWidth=1.2,
                           strokeDashArray=[3, 2]))
            else:
                d.add(Rect(x, y, w, h_boite, fillColor=fond, strokeColor=NOIR, strokeWidth=0.6))
            for o, info in b["orient"].items():  # côtés avec baies : vert protégé, orange sinon, pointillé si fixes
                coul = VERT if info["protege"] else ORANGE
                for cote in COTES.get(o, ()):
                    ep = 2.6
                    if cote == "haut":
                        _trait(d, x, y + h_boite - ep, w, ep, coul, info["ouvrant"], horizontal=True)
                    elif cote == "bas":
                        _trait(d, x, y, w, ep, coul, info["ouvrant"], horizontal=True)
                    elif cote == "gauche":
                        _trait(d, x, y, ep, h_boite, coul, info["ouvrant"], horizontal=False)
                    else:
                        _trait(d, x + w - ep, y, ep, h_boite, coul, info["ouvrant"], horizontal=False)
            tx = x + 4
            from .rapport import _imprimable  # les polices du PDF n'affichent pas les emojis
            noms = _lignes_texte(_imprimable(b["nom"]).strip() or "—", w - 9, POLICE_GRAS, 6.8)
            ty = y + h_boite - 9
            for ligne in noms:
                d.add(String(tx, ty, ligne, fontName=POLICE_GRAS, fontSize=6.8, fillColor=texte))
                ty -= 7.6
            info = []
            if b["surface"]:
                info.append(f"{round(b['surface']):g} m²")  # T31 : arrondi, pour tenir dans la boîte
            if b.get("exterieur") and isinstance(b.get("effectif"), (int, float)):
                info.append(f"{b['effectif']:g} pers.")
            info.append(f"{b['n']} à engager")
            pied = " · ".join(info)
            if stringWidth(pied, POLICE, 6.2) > w - 8:
                pied = f"{b['n']} à engager"
            d.add(String(tx, y + 5, pied, fontName=POLICE, fontSize=6.2, fillColor=texte))
            if b.get("vmc"):
                d.add(String(x + w - 5, y + 5, "VMC", fontName=POLICE_GRAS, fontSize=5.6, fillColor=texte,
                             textAnchor="end"))
            if b["al"]:
                d.add(Circle(x + w - 6.5, y + h_boite - 6.5, 4.2, fillColor=ORANGE, strokeColor=None))
                d.add(String(x + w - 6.5, y + h_boite - 8.8, "!", fontName=POLICE_GRAS, fontSize=6.5,
                             fillColor=NOIR, textAnchor="middle"))
            x += w + ecart
        y -= h_boite + 4.5 * mm
    if legende:
        _legende(d, 0, 4 * mm, largeur)
    return d


def _trait(d: Drawing, x, y, w, h, coul, plein: bool, horizontal: bool):
    """Trait d'un côté avec baies : plein si au moins une baie s'ouvre, en pointillé si toutes sont fixes."""
    if plein:
        d.add(Rect(x, y, w, h, fillColor=coul, strokeColor=None))
        return
    if horizontal:  # un seul trait en tirets (et non des segments séparés, lus comme une grille de tableau)
        d.add(Line(x, y + h / 2, x + w, y + h / 2, strokeColor=coul, strokeWidth=h, strokeDashArray=[2.6, 2.4]))
    else:
        d.add(Line(x + w / 2, y, x + w / 2, y + h, strokeColor=coul, strokeWidth=w, strokeDashArray=[2.6, 2.4]))


def _legende(d: Drawing, x0: float, y0: float, largeur: float):
    f, fs = POLICE, 6.5
    y1, y2 = y0 + 26, y0 + 13  # deux lignes de légende, puis la mention « aide de lecture »
    x = x0
    d.add(String(x, y1, "Solutions à engager par local :", fontName=POLICE_GRAS, fontSize=fs, fillColor=NOIR))
    x = x0 + stringWidth("Solutions à engager par local :", POLICE_GRAS, fs) + 6
    for _, fond, _, lib in ECHELLE:
        d.add(Rect(x, y1 - 1.5, 9, 7, fillColor=colors.HexColor(fond), strokeColor=NOIR, strokeWidth=0.4))
        d.add(String(x + 12, y1, lib, fontName=f, fontSize=fs, fillColor=NOIR))
        x += 16 + stringWidth(lib, f, fs) + 6
    x += 4
    d.add(Circle(x + 3.5, y1 + 1.7, 3.6, fillColor=ORANGE, strokeColor=None))
    d.add(String(x + 10, y1, "alerte maîtrise d'œuvre", fontName=f, fontSize=fs, fillColor=NOIR))
    x = x0
    d.add(String(x, y2, "Côté avec baies :", fontName=POLICE_GRAS, fontSize=fs, fillColor=NOIR))
    x += stringWidth("Côté avec baies :", POLICE_GRAS, fs) + 6
    for coul, plein, lib in ((VERT, True, "protection extérieure"), (ORANGE, True, "sans protection extérieure"),
                             (NOIR, False, "baies toutes fixes (pointillé)")):
        _trait(d, x, y2 - 0.5, 12, 2.6, coul, plein, horizontal=True)
        d.add(String(x + 15, y2, lib, fontName=f, fontSize=fs, fillColor=NOIR))
        x += 15 + stringWidth(lib, f, fs) + 10
    d.add(String(x, y2, "VMC", fontName=POLICE_GRAS, fontSize=5.6, fillColor=NOIR))
    d.add(String(x + stringWidth("VMC", POLICE_GRAS, 5.6) + 3, y2, "local desservi par la ventilation mécanique",
                 fontName=f, fontSize=fs, fillColor=NOIR))
    d.add(String(x0, y0, LEGENDE_PLAN, fontName=POLICE, fontSize=6.2, fillColor=NOIR))


def svg(donnees: dict, res: dict, largeur: float = 180 * mm) -> str | None:
    """Le schéma en SVG (interface)."""
    from reportlab.graphics import renderSVG

    d = dessin(donnees, res, largeur)
    if d is None:
        return None
    s = renderSVG.drawToString(d)
    s = s[s.index("<svg"):]
    # largeur fluide : la balise garde son viewBox, la largeur suit le conteneur (max. 900 px)
    debut = s.index(">")
    entete = s[:debut]
    import re
    entete = re.sub(r'width="[^"]+" height="[^"]+"', 'width="100%" style="max-width:900px;height:auto"', entete, count=1)
    s = entete + s[debut:]
    s = s.replace("<title>...</title>", "<title>Plan simplifié</title>").replace("<desc>...</desc>", "")
    # polices : Schibsted Grotesk intégrée au SVG (une image SVG n'accède pas aux polices de la page)
    import base64
    from pathlib import Path
    polices = Path(__file__).resolve().parent.parent / "static" / "fonts"
    faces = []
    for fichier, graisse in (("SchibstedGrotesk-Medium.woff2", 500), ("SchibstedGrotesk-Bold.woff2", 700)):
        if (polices / fichier).exists():
            b64 = base64.b64encode((polices / fichier).read_bytes()).decode()
            faces.append(f"@font-face{{font-family:'Schibsted Grotesk';font-weight:{graisse};"
                         f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    for nom, graisse in (("Schibsted-Medium", 500), ("Schibsted-Bold", 700), ("Helvetica-Bold", 700), ("Helvetica", 500)):
        s = s.replace(f"font-family: {nom};", f"font-family: 'Schibsted Grotesk', Arial, sans-serif; font-weight: {graisse};")
    if faces:
        fin = s.index(">") + 1
        s = s[:fin] + "<style>" + "".join(faces) + "</style>" + s[fin:]
    return s
