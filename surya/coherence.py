"""Contrôles de cohérence de la saisie (retours d'un test de diagnostic sur le terrain, T27 et T28).

Ce ne sont que des avertissements : ils ne changent aucun statut, ils signalent une réponse à relire.
"""
from __future__ import annotations

from .moteur import a

# Réponses propres à chaque local, normalement différentes même entre locaux semblables
_PROPRES = {"_id", "L-01", "observations", "photos"}
# T28 : sources d'ombre construites ou végétales incompatibles avec « 0 % » d'ombre à midi
_SOURCES_OMBRE = ("Arbres", "Préau, auvent", "Voiles d'ombrage", "Pergola ou treille végétalisée")


def _releve(x: dict) -> dict:
    return {k: v for k, v in x.items() if k not in _PROPRES and v not in (None, "", [])}


def locaux_identiques(locaux: list[dict]) -> list[tuple[int, int]]:
    """T27 : paires (i, j), i < j, de locaux dont tout le relevé est identique (hors nom et observations).
    Souvent des locaux créés en série dont les réponses copiées n'ont pas été revues."""
    vus, paires = {}, []
    for j, x in enumerate(locaux):
        r = _releve(x)
        if len(r) < 3:  # local à peine commencé : rien à signaler
            continue
        cle = repr(sorted(r.items(), key=lambda kv: kv[0]))
        if cle in vus:
            paires.append((vus[cle], j))
        else:
            vus[cle] = j
    return paires


def avertissements_espace(e: dict) -> list[str]:
    """T28 : incohérences dans la description de l'ombre d'un espace extérieur."""
    out = []
    if e.get("E-09") == "0 %":
        sources = [s for s in _SOURCES_OMBRE if a(e.get("E-10"), s)]
        surface = e.get("E-14")
        if sources or (isinstance(surface, (int, float)) and not isinstance(surface, bool) and surface > 0):
            detail = ", ".join(sources) if sources else f"{surface:g} m² d'ombrage (E-14)"
            out.append(f"Ombre en milieu de journée à « 0 % » (E-09) alors que des sources d'ombre sont déclarées "
                       f"({detail}) : vérifier l'une ou l'autre réponse.")
    return out


def avertissements(d: dict, nom=lambda cle, x, i: x.get("L-01") or x.get("E-01") or f"n° {i + 1}") -> list[tuple]:
    """Liste de (clé de liste, index, message) pour tout l'audit."""
    out = []
    locaux = d.get("locaux") or []
    for i, j in locaux_identiques(locaux):
        out.append(("locaux", j, f"Relevé identique à celui de « {nom('locaux', locaux[i], i)} » : réponses copiées "
                                 "à relire, notamment le type de local (L-02) et les équipements (L-10)."))
    for i, e in enumerate(d.get("espaces") or []):
        out += [("espaces", i, m) for m in avertissements_espace(e)]
    return out
