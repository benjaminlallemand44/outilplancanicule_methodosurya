"""B6 (appliqué le 15/12/2026) : dans une question à choix multiple, « Aucun » exclut les autres réponses."""
from __future__ import annotations

from test_interface_apptest import D, app, charger, clic, demarrer, gen


def test_cocher_aucun_decoche_le_reste_et_inversement():
    at = app()
    charger(at, {"locaux": [{"L-01": "A"}]})
    demarrer(at, "resultats", "libre")
    clic(at, key="nav:1")
    clic(at, contient="Modifier")
    g, i = gen(at), D(at)["locaux"][0]["_id"]
    base = f"{g}:locaux:{i}:L-10:"
    cases = lambda: {c.key: c for c in at.checkbox if c.key and c.key.startswith(base)}  # noqa: E731
    aucun = next(k for k, c in cases().items() if c.label == "Aucun")
    autre = next(k for k in cases() if k != aucun)
    cases()[autre].check().run()
    cases()[aucun].check().run()
    assert cases()[aucun].value and not cases()[autre].value
    assert D(at)["locaux"][0]["L-10"] == ["Aucun"]
    cases()[autre].check().run()
    assert cases()[autre].value and not cases()[aucun].value
    assert "Aucun" not in D(at)["locaux"][0]["L-10"]


def test_questionnaire_usager_aucune_exclusif():
    from test_interface_apptest import AppTest, RACINE
    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=60)
    at.query_params["questionnaire"] = "abc"
    at.run()
    cb = lambda lab: next(c for c in at.checkbox if c.label == lab and c.key.endswith(":Q11:" + str(  # noqa: E731
        ["Stores intérieurs", "Stores ou volets extérieurs", "Brise-soleil fixes", "Films sur vitrages", "Rideaux",
         "Aucune", "Je ne sais pas"].index(lab))))
    cb("Rideaux").check().run()
    cb("Aucune").check().run()
    assert cb("Aucune").value and not cb("Rideaux").value
    cb("Je ne sais pas").check().run()
    assert cb("Aucune").value and cb("Je ne sais pas").value
    assert not at.exception
