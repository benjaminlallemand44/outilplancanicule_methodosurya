"""Calendrier type du passage en travaux (pré-programme), de la décision aux travaux pendant les vacances.

Durées par défaut, en semaines, tirées :

* du calendrier réel d'une collectivité testeuse (7 groupes scolaires et une crèche, 2026-2027 : stratégie en juin,
  devis de juillet à octobre, élus en septembre, PPI en octobre, subventions et pièces de marché en novembre, budget
  en décembre, relecture juridique, publication en février, attribution en mars, travaux d'avril à l'été) ;
* du planificateur de rénovation de bâtiments publics ACTEE (dépôt « planificateur-renovation-gantt-v2 ») :
  consultation, analyse et attribution 10 semaines (publication de 35 jours au moins en appel d'offres ouvert,
  délai d'attente de 11 jours en procédure formalisée), préparation et approvisionnement 6 semaines (menuiseries
  et brise-soleil : 8 à 12 semaines de fabrication), travaux calés sur les vacances scolaires.

Ce sont des ordres de grandeur pour des travaux légers d'adaptation (sans maîtrise d'œuvre de conception) : à
ajuster par la collectivité. Les travaux lourds avec maîtrise d'œuvre relèvent d'un planning complet (loi MOP).
"""
from __future__ import annotations

import datetime as dt

PROCEDURES = {
    "devis": "Sous les seuils : commande sur devis",
    "marche": "Au-dessus des seuils : marché avec publicité",
}

# (identifiant, libellé, semaines avec marché, semaines sur devis, commentaire)
ETAPES = [
    ("chiffrage", "Chiffrage : devis ou estimation des travaux", 8, 6,
     "Demander au moins trois devis par type de travaux, ou faire estimer le coût."),
    ("elus", "Validation du projet par les élus", 4, 4, "Délibération ou décision de l'exécutif."),
    ("budget", "Inscription au budget (ou au plan pluriannuel d'investissement)", 6, 6,
     "Selon le calendrier budgétaire de la collectivité : peut décaler l'ensemble de plusieurs mois."),
    ("subventions", "Dossiers de subvention", 6, 6,
     "À déposer avant de signer les marchés ou les commandes : la signature vaut commencement d'exécution."),
    ("pieces", "Pièces de marché et relecture juridique", 8, 0,
     "Cahiers des charges (CCTP du kit), règlement de consultation ; relecture par le service juridique."),
    ("consultation", "Consultation, analyse des offres, attribution", 10, 2,
     "Marché : publication de 30 à 35 jours, analyse, attribution, délai d'attente. Sur devis : commande."),
    ("preparation", "Préparation et approvisionnement", 6, 4,
     "Commandes et fabrication : 8 à 12 semaines pour des menuiseries ou des brise-soleil sur mesure."),
]


def vacances_ete(annee: int) -> tuple[dt.date, dt.date]:
    """Vacances d'été en métropole (mêmes dates pour les zones A, B et C) : du premier samedi à partir du 4 juillet
    au lundi de la rentrée, autour du 1er septembre. Ordre de grandeur : les dates officielles varient d'un ou deux
    jours selon les années."""
    debut = dt.date(annee, 7, 4)
    debut += dt.timedelta(days=(5 - debut.weekday()) % 7)
    rentree = dt.date(annee, 9, 1)
    rentree += dt.timedelta(days=(0 - rentree.weekday()) % 7)
    return debut, rentree


def calendrier(depart: dt.date, procedure: str = "marche") -> dict:
    """Étapes datées et premières vacances d'été possibles pour les travaux.

    Renvoie {"etapes": [{"id", "libelle", "debut", "fin", "semaines", "commentaire"}], "pret_le", "travaux":
    (début, fin), "a_gagner": semaines à gagner pour des travaux dès l'été précédent (s'il n'est pas encore passé à la
    date de départ), sinon None, "ete_manque", "procedure"}."""
    procedure = procedure if procedure in PROCEDURES else "marche"
    etapes, jour = [], depart
    for ident, libelle, s_marche, s_devis, commentaire in ETAPES:
        semaines = s_marche if procedure == "marche" else s_devis
        if not semaines:
            continue
        if ident == "subventions":  # en parallèle des pièces de marché : ne décale pas la suite
            etapes.append({"id": ident, "libelle": libelle, "debut": jour, "fin": jour + dt.timedelta(weeks=semaines),
                           "semaines": semaines, "commentaire": commentaire})
            continue
        fin = jour + dt.timedelta(weeks=semaines)
        etapes.append({"id": ident, "libelle": libelle, "debut": jour, "fin": fin, "semaines": semaines,
                       "commentaire": commentaire})
        jour = fin
    pret_le = jour
    annee = pret_le.year
    debut, fin = vacances_ete(annee)
    if pret_le > debut:  # trop tard pour cet été : été suivant
        annee += 1
        debut, fin = vacances_ete(annee)
    ete_avant = vacances_ete(annee - 1)[0]  # l'été précédent est-il encore à venir à la date de départ ?
    a_gagner = -(-(pret_le - ete_avant).days // 7) if ete_avant > depart else None
    etapes.append({"id": "travaux", "libelle": "Travaux pendant les vacances d'été", "debut": debut, "fin": fin,
                   "semaines": round((fin - debut).days / 7), "commentaire": "Les petits travaux (films, brasseurs) "
                   "peuvent aussi se faire pendant les petites vacances, si tout est prêt plus tôt."})
    return {"etapes": etapes, "pret_le": pret_le, "travaux": (debut, fin), "procedure": procedure,
            "a_gagner": a_gagner, "ete_manque": annee - 1 if a_gagner else None}


def lire(t: dict | None) -> tuple[dt.date, str]:
    """Date de départ et procédure enregistrées dans ``donnees["travaux"]["calendrier"]``, ou valeurs par défaut."""
    c = (t or {}).get("calendrier") or {}
    try:
        depart = dt.date.fromisoformat(str(c.get("depart")))
    except ValueError:
        depart = dt.date.today()
    return depart, c.get("procedure") if c.get("procedure") in PROCEDURES else "marche"


def mois(d: dt.date) -> str:
    noms = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
            "novembre", "décembre"]
    return f"{noms[d.month - 1]} {d.year}"
