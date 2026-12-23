"""Corrections de l'audit de robustesse du 23/12/2026 : pagination, images, lecture de fichiers malformés, CSV."""
from __future__ import annotations

import io
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from faux_supabase import CLE, FauxSupabase  # noqa: E402
from surya import photos as PH  # noqa: E402
from surya import questionnaire as QU  # noqa: E402
from surya import supabase as SB  # noqa: E402
from surya.validation import valider  # noqa: E402


def test_lecture_paginee_au_dela_de_1000_lignes():
    """PostgREST plafonne une réponse à 1 000 lignes : 2 500 réponses doivent toutes être lues, sans doublon."""
    faux = FauxSupabase()
    sb = SB.Supabase("https://x.supabase.co", CLE, session=faux)
    lignes = [{"id": f"r{i:04d}", "reponses": {"Q4": "Chaud"}, "recue_le": "2026-12-23T10:00:00"} for i in range(2500)]
    faux._request = lambda *a, **k: __import__("faux_supabase").Reponse(200, lignes)  # toutes les lignes, tronquées par le plafond
    lues = sb._lister("/rest/v1/reponses_usagers", {})
    assert len(lues) == 2500 and len({l["id"] for l in lues}) == 2500


def _image(w, h, fmt):
    b = io.BytesIO()
    from PIL import Image
    Image.new("L" if fmt == "PNG" else "RGB", (w, h)).save(b, fmt)
    return b.getvalue()


def test_image_trop_grande_refusee_avant_decodage():
    """Un PNG de quelques dizaines de ko peut représenter 90 Mpx : refusé d'après l'en-tête, sans être décodé."""
    with pytest.raises(ValueError, match="trop grande"):
        PH.preparer(_image(9500, 9500, "PNG"))


@pytest.mark.parametrize("fmt", ["BMP", "TIFF", "GIF"])
def test_formats_hors_liste_refuses(fmt):
    with pytest.raises(ValueError, match="pas une image lisible"):
        PH.preparer(_image(400, 300, fmt))


@pytest.mark.parametrize("fmt", ["JPEG", "PNG", "WEBP"])
def test_formats_acceptes(fmt):
    jpeg, infos = PH.preparer(_image(400, 300, fmt))
    assert jpeg[:2] == b"\xff\xd8" and infos["largeur"] == 400


@pytest.mark.parametrize("donnees", [
    "x", [], {"facades": [1]}, {"facades": {"S": 1}}, {"locaux": [{"murs": [1]}]},
    {"locaux": [{"murs": [{"baies": [1]}]}]}, {"questionnaires": [1]}, {"questionnaires": "x"},
    {"parametres": [1]}, {"batiment": "x"}, {"questionnaires": [{"Q11": 1, "Q4": [3], "Q24": 5}]},
])
def test_fichiers_malformes_sans_plantage(donnees):
    d, _ = valider(donnees)
    assert isinstance(d["locaux"], list)


def test_nan_et_infini_refuses():
    d, notes = valider({"locaux": [{"L-03": float("nan"), "L-04": float("inf")}]})
    assert "L-03" not in d["locaux"][0] and "L-04" not in d["locaux"][0]


def test_reponse_anonyme_de_type_inattendu():
    """{"Q11": 1} déposé par un anonyme ne doit pas faire planter la lecture chez l'auditeur."""
    assert QU.normaliser({"Q11": 1, "Q12": ["x"], "Q24": 3}) == {}


def test_csv_sans_injection_de_formules_et_aller_retour():
    csv_ = QU.vers_csv([{"Q24": "=1+1"}, {"Q24": "@SUM(1,1)"}, {"Q24": "-2 degrés"}, {"Q24": "Bonjour"}])
    assert "'=1+1" in csv_ and "'@SUM(1,1)" in csv_
    relues, _ = QU.lire_csv(csv_.encode("utf-8"))
    assert [r.get("Q24") for r in relues] == ["=1+1", "@SUM(1,1)", "-2 degrés", "Bonjour"]
