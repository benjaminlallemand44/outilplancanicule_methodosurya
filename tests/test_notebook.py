"""Le notebook d'analyse est commité sans sorties : aucune donnée de la base ne doit entrer dans le dépôt."""
import json
from pathlib import Path

NOTEBOOK = Path(__file__).resolve().parents[1] / "notebooks" / "analyse.ipynb"


def test_notebook_sans_sorties():
    nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    for cellule in nb["cells"]:
        if cellule["cell_type"] == "code":
            assert not cellule.get("outputs"), "Notebook commité avec des sorties : lancer « nbstripout --install »."
            assert cellule.get("execution_count") is None


def test_notebook_sans_cle():
    texte = NOTEBOOK.read_text(encoding="utf-8")
    assert "sb_secret_" not in texte and "eyJ" not in texte, "Une clé semble écrite dans le notebook."
