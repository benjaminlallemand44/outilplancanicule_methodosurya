# Polices (charte ACTEE)

Bitter (titres) et Schibsted Grotesk (texte), sous licence SIL Open Font License 1.1 (`OFL-*.txt`).

Deux formats, deux usages : ce ne sont pas des doublons.

| Format | Utilisé par | Fichiers |
|---|---|---|
| **WOFF2** (compressé, pour le web) | l'interface de l'application (`.streamlit/config.toml`), le plan simplifié en SVG (`surya/plan.py`) et le site (`site/`) | Bitter Black et ExtraBold ; Schibsted Grotesk Medium, Bold, ExtraBold et Black |
| **TTF** | les PDF générés par l'outil (reportlab ne lit pas le WOFF2) : compte rendu, résultats, pré-programme, plan d'action (`surya/rapport.py`, `_polices`) | Bitter Black et ExtraBold ; Schibsted Grotesk Medium, Bold et ExtraBold |

Avant de retirer un fichier, chercher son nom dans le code (`grep -rn "<nom du fichier>" .`). Le TTF de Schibsted
Grotesk Black, inutilisé, a été retiré le 02/12/2026 (audit n° 2).
