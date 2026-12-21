"""Reprise des saisies faites avant la version 0.6.0 (règles SURYA V3 du 20/12/2026).

Les audits enregistrés (Supabase, fichiers JSON ou ZIP) gardent leurs anciens codes et leurs anciennes réponses.
``migrer`` les met à la forme attendue par la V3, sans rien inventer :

* ``B-29`` (surface totale, question propre à l'outil depuis la 0.4.2) devient ``B-SURF`` : la V3 donne le code
  B-29 à la procédure d'ouverture nocturne ;
* ``MEX-25b`` (fonction de la baie) devient ``MEX-27``, son code dans la V3 ;
* ``MEX-29`` (protections extérieures du local) est remplacée par ``MEX-38``, décrite pour chaque mur : les
  protections parallèles au vitrage sont reportées sur chaque mur (correspondances de la V3), sans état ni
  « toutes les baies équipées » (MEX-39 et MEX-40 restent à renseigner) ; casquette, débord et balcon sont déjà
  décrits par MEX-07 ;
* les réponses renommées par la V3 (L-02, E-32) prennent leur nouveau libellé.

La fonction est idempotente : une saisie déjà au format V3 n'est pas modifiée.
"""
from __future__ import annotations

# MEX-29 (avant la V3) -> MEX-38 (V3), d'après la remarque de MEX-38 dans l'Excel V3
MEX29_VERS_MEX38 = {
    "Volets roulants": "Volet roulant",
    "Stores": "Store extérieur (toile, store vénitien, store banne)",
    "Stores bannes": "Store extérieur (toile, store vénitien, store banne)",
    "Persiennes": "Volet plein (battant, persienne pleine)",
    "Volets battants": "Volet plein (battant, persienne pleine)",
    "Aucune": "Aucune",
    "Autre": "Autre",
}
REPONSES_RENOMMEES = {
    "L-02": {"Salle de motricité, de sport ou d'activité physique":
             "Salle de motricité, de sport ou d'activité physique, préau couvert"},
    "E-32": {"Pleine terre ou sol fondable": "Sol sur terrain naturel (terre, gazon, enrobé ou pavés)"},
}


def _renommer(x: dict):
    for code, table in REPONSES_RENOMMEES.items():
        if x.get(code) in table:
            x[code] = table[x[code]]


def _local(l: dict):
    if "MEX-25b" in l and "MEX-27" not in l:
        l["MEX-27"] = l.pop("MEX-25b")
    if "MEX-29" in l:
        ancien = l.pop("MEX-29") or []
        ancien = ancien if isinstance(ancien, list) else [ancien]
        nouveau = []
        for o in ancien:
            n = MEX29_VERS_MEX38.get(o)
            if n and n not in nouveau:
                nouveau.append(n)
        if len(nouveau) > 1 and "Aucune" in nouveau:
            nouveau.remove("Aucune")
        if not nouveau and ancien:  # seulement casquette, débord ou balcon : pas de protection parallèle au vitrage
            nouveau = ["Aucune"]
        if nouveau:
            for m in l.get("murs") or []:
                if isinstance(m, dict) and m.get("orientation") and "MEX-38" not in m:
                    m["MEX-38"] = list(nouveau)
    _renommer(l)


def migrer(donnees: dict) -> dict:
    """Met une saisie d'avant la 0.6.0 au format V3 (en place) et la renvoie."""
    if not isinstance(donnees, dict):
        return donnees
    b = donnees.get("batiment")
    if isinstance(b, dict):
        surface = b.get("B-29")
        if isinstance(surface, (int, float)) and not isinstance(surface, bool):
            b.setdefault("B-SURF", surface)
            b.pop("B-29")
        elif isinstance(surface, str) and surface.strip().replace(",", ".").replace(".", "", 1).isdigit():
            b.setdefault("B-SURF", surface)
            b.pop("B-29")
    for l in donnees.get("locaux") or []:
        if isinstance(l, dict):
            _local(l)
    for e in donnees.get("espaces") or []:
        if isinstance(e, dict):
            _renommer(e)
    return donnees
