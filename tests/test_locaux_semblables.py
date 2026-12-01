"""Créer plusieurs locaux semblables à partir d'un local saisi (T2 des pistes d'évolution)."""
import json

from streamlit.testing.v1 import AppTest

from cas_base import RACINE, moteur
from surya import locaux as LOC
from surya.validation import valider

ECOLE = json.loads((RACINE / "surya" / "exemple_ecole_sud.json").read_text(encoding="utf-8"))


def test_copies_independantes_et_corrigees():
    modele = dict(ECOLE["locaux"][0], _id="m1", observations="propre au modèle")
    lignes = LOC.lignes_par_defaut(modele, 3, "Classe")
    assert [l["Nom"] for l in lignes] == ["Classe 1", "Classe 2", "Classe 3"]
    assert LOC.colonnes_murs(modele) == [f"Mur {k}" for k in range(1, len(modele["murs"]) + 1)]
    lignes[1].update({"Niveau": "Dernier niveau", "Effectif": 28, "Surface (m²)": 61, "Mur 1": "N"})
    nouveaux = LOC.creer_semblables(modele, lignes)
    assert len({x["_id"] for x in nouveaux} | {"m1"}) == 4  # identifiants nouveaux
    assert all("observations" not in x for x in nouveaux)
    b = nouveaux[1]
    assert (b["L-01"], b["L-09"], b["L-04"], b["L-03"], b["murs"][0]["orientation"]) == (
        "Classe 2", "Dernier niveau", 28, 61.0, "N")
    assert b["murs"][0]["baies"] == modele["murs"][0]["baies"]  # le reste est copié
    b["murs"][0]["baies"]["ajout"] = 1  # copies indépendantes du modèle
    assert "ajout" not in modele["murs"][0]["baies"]
    d, notes = valider(dict(ECOLE, locaux=[modele] + nouveaux))
    assert len(d["locaux"]) == 4 and len(moteur.calculer(d)["locaux"]) == 4


def test_creer_plusieurs_dans_l_application():
    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=120).run()
    next(b for b in at.button if b.key == "depart:ecole_sud").click().run()
    next(b for b in at.button if b.label == "Commencer — diagnostic complet").click().run()
    next(b for b in at.button if (b.key or "").startswith("nav:") and "Locaux" in b.label).click().run()
    avant = len(at.session_state["donnees"]["locaux"])
    next(b for b in at.button if (b.key or "").startswith("mod:locaux:")).click().run()
    bouton = next(b for b in at.button if b.label.startswith("Créer les "))
    bouton.click().run()
    assert not at.exception, [e.value for e in at.exception]
    d = at.session_state["donnees"]["locaux"]
    assert len(d) == avant + 3 and at.session_state["edition"]["locaux"] is None
    assert any("créé(s) à partir de" in s.value for s in at.success)
