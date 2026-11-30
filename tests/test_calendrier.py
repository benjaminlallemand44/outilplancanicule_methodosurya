"""Calendrier type du passage en travaux (T8 des pistes d'évolution)."""
import datetime as dt
import json

from cas_base import RACINE
from surya import calendrier as CAL
from surya import rapport_preprogramme, travaux

ECOLE = json.loads((RACINE / "surya" / "exemple_ecole_sud.json").read_text(encoding="utf-8"))


def test_vacances_d_ete():
    debut, rentree = CAL.vacances_ete(2027)
    assert debut == dt.date(2027, 7, 10) and debut.weekday() == 5 and rentree.month == 9 and rentree.weekday() == 0


def test_calendrier_de_la_collectivite_testeuse():
    """Stratégie en juin 2026, marché avec publicité : prêt au printemps 2027, travaux à l'été 2027 (comme en vrai)."""
    c = CAL.calendrier(dt.date(2026, 6, 1), "marche")
    assert c["pret_le"].year == 2027 and c["pret_le"].month in (3, 4)
    assert c["travaux"][0] == dt.date(2027, 7, 10)
    ids = [e["id"] for e in c["etapes"]]
    assert ids[0] == "chiffrage" and ids[-1] == "travaux" and "consultation" in ids and "pieces" in ids


def test_sur_devis_on_gagne_un_ete():
    marche, devis = CAL.calendrier(dt.date(2026, 1, 5), "marche"), CAL.calendrier(dt.date(2026, 1, 5), "devis")
    assert devis["travaux"][0].year == 2026 and marche["travaux"][0].year == 2027
    assert marche["a_gagner"] and marche["ete_manque"] == 2026
    assert "pieces" not in [e["id"] for e in devis["etapes"]]


def test_calendrier_enregistre_et_dans_le_pdf():
    d = dict(ECOLE, travaux={"calendrier": {"depart": "2026-06-01", "procedure": "devis"}})
    t, notes = travaux.valider_saisie(d["travaux"])
    assert t["calendrier"] == {"depart": "2026-06-01", "procedure": "devis"} and not notes
    assert CAL.lire(travaux.choix(d)) == (dt.date(2026, 6, 1), "devis")
    pdf = rapport_preprogramme.generer_pdf(d)
    assert pdf[:4] == b"%PDF"
