# Campagne d'accessibilité — 02/12/2026

Réponse au point 9 de l'audit n° 2 (« passe d'accessibilité sur les trois parcours »). Version 0.3.0.

## 1. Méthode

- **Contrôle automatique** avec axe-core 4.10 (règles WCAG 2.0 et 2.1, niveaux A et AA, et bonnes pratiques), dans
  Chromium, sur **13 écrans** des trois parcours : écran de départ, identification, bâtiment, liste des locaux, fiche
  d'un local, façades, questionnaires, vérification, documents, pré-programme, accompagnement, consultations, et le
  questionnaire vu par un répondant (sans compte).
- **Clavier** : 25 tabulations sur chaque écran, en relevant l'élément atteint, son nom et son indicateur de focus.
- **Vérifications à l'œil** : focus clavier dans le questionnaire, texte alternatif du plan simplifié.

Script : `tests/accessibilite_axe.js` (à lancer contre l'application démarrée en local, voir l'en-tête du fichier).

## 2. Résultats et correctifs

| Constat (axe-core) | Gravité | Écrans | Correctif |
|---|---|---|---|
| Logos ACTEE et CEE sans texte alternatif (`image-alt`) | critique | tous | Logos affichés avec un texte alternatif (« ACTEE, Action des collectivités territoriales pour l'efficacité énergétique… », « Les certificats d'économies d'énergie (CEE) ») ; disparition au passage des boutons « plein écran » inutiles que le clavier traversait. |
| Niveaux de titre sautés (`heading-order`) | modérée | départ, questionnaire | Les trois sections de l'écran de départ et les thèmes du questionnaire passent au niveau 2, sous le titre de niveau 1. |
| Tableau des statuts : en-tête de colonne vide (`empty-table-header`) | mineure | documents, résultats | Première colonne nommée « Solution » ; en-têtes de colonnes déclarés comme tels. |
| Tableau défilant inaccessible au clavier (`scrollable-region-focusable`) | grave | documents, résultats | Zone du tableau atteignable au clavier (et nommée pour les lecteurs d'écran : « Statuts par local et par solution »). |
| Focus clavier peu visible (fond gris clair sur les choix du questionnaire) | — | questionnaire et formulaires | Contour bleu de 3 px (bleu ACTEE) sur tout élément qui reçoit le focus clavier. |
| Contrastes insuffisants (`color-contrast`, 48 éléments sur la fiche d'un local) | — | fiche d'un local | **Fausse alerte** : mesure prise pendant le rafraîchissement de l'écran, quand Streamlit grise temporairement le contenu ; non reproduite à l'arrêt. Les couleurs de la charte (texte noir sur fond blanc, pastilles de statut) passent le contrôle. |

**Après correctifs : aucun défaut de niveau A ou AA dans le code de l'outil** sur les 13 écrans. Tests de non-régression :
`tests/test_accessibilite.py`.

## 3. Ce qui reste, hors de portée du code de l'outil

| Constat | Origine | Suite |
|---|---|---|
| Contenu hors des zones de la page (`region`, modéré) | Calque flottant interne de Streamlit (`stFloatingOverlayPortal`) | Signalé par la plateforme ; sans effet sur la lecture. |
| Rôle « présentation » sur la zone de dépôt de fichiers (`presentation-role-conflict`, mineur) | Composant d'envoi de fichiers de Streamlit | Idem. |
| Zoom bloqué sur téléphone (`user-scalable=no`) | Page d'accueil de Streamlit Community Cloud | Réglé par la migration d'hébergement (audit n° 2, point 8). |
| Boutons de la barre Streamlit (« Deploy », menu) parcourus au clavier | Interface de la plateforme | Disparaissent en production (`client.toolbarMode = "minimal"` ou hébergement propre). |

## 4. Non testé

- **Lecteur d'écran réel** (NVDA, VoiceOver) : les noms accessibles sont présents, mais un passage complet avec un
  lecteur d'écran reste à faire, idéalement par une personne qui l'utilise au quotidien.
- **PDF générés** : leur accessibilité (balisage, ordre de lecture) n'a pas été contrôlée ; les PDF produits par
  reportlab ne sont pas balisés. À traiter si les comptes rendus doivent être conformes au RGAA.
- **Téléphones réels** : seulement des écrans simulés dans les campagnes précédentes.
