"""Accessibilité (campagne du 02/12/2026, docs/rapport_accessibilite.md) : correctifs à ne pas perdre."""
from streamlit.testing.v1 import AppTest

from cas_base import RACINE


def test_logos_avec_texte_alternatif_et_titres_sans_niveau_saute():
    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=120).run()
    assert not at.exception
    htmls = " ".join(h.proto.body for h in at.get("html"))
    assert "alt='ACTEE" in htmls and "alt='Les certificats" in htmls
    assert not at.get("imgs")  # plus de st.image pour les logos (pas de texte alternatif possible)
    assert [h.value for h in at.header][:3] == ["1. Comment voulez-vous remplir le questionnaire ?",
                                                 "2. Pré-faisabilité de solutions d'adaptation passive", "3. Passer à l'action"]


def test_tableau_des_statuts_et_focus_clavier():
    src = (RACINE / "app.py").read_text(encoding="utf-8")
    assert "tabindex='0' role='region'" in src and "<th scope='col'" in src  # tableau défilant au clavier, en-têtes
    assert ":focus-visible { outline: 3px solid #0a17a6" in src
