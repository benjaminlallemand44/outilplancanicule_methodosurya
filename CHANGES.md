# Journal des versions

Le numéro de version est dans le fichier `VERSION` ; l'application l'affiche en pied de page avec le commit. Les
dates sont celles de la mise à disposition sur `main`.

## 0.4.0 — 15 décembre 2026

**Décisions de l'équipe appliquées (points où Vincent, Claire et Amaury sont d'accord).**

La version précédente est archivée : **0.3.0 = commit `588ac88`** (étiquette `v0.3.0`). Pour la consulter ou la
redéployer : `git checkout v0.3.0` (ou `git checkout 588ac88`), ou, sur Streamlit Community Cloud, une seconde
application pointant sur cette étiquette. Le moteur sait aussi recalculer à l'identique de la 0.3.0 :
`moteur.calculer(donnees, decisions=frozenset())` (c'est ce que fait le banc d'essai Excel).

- **Moteur** (liste `moteur.DECISIONS`) :
  - B1 : ouvrants comptés par orientation distincte (deux murs au même azimut ne font pas une ventilation traversante) ;
  - B5 : fenêtres de toit et verrières évaluées chacune avec leurs propres réponses quand le local a les deux ;
  - B13 : alerte BR-AL seulement si les brasseurs d'air sont envisagés ;
  - F1 : VM-9 avant VM-7 (débit de ventilation inconnu) ;
  - F3 : toiture « Sous réserve » tant que le type de toiture n'est pas renseigné ;
  - F4 : alertes de l'ombrage adossé aussi quand le « Sous réserve » vient d'une donnée manquante.
- **Libellés** : CO-1 sans « en continu » (D3) ; codes MEX-25-a et MEX-25-b (C4) ; libellés de MEX-16, MEX-18 et
  MEX-19 précisés quand le local a des fenêtres de toit et des verrières (B5).
- **Saisie** : « Aucun » exclusif dans les questions à choix multiples, à l'écran et à l'import (B6).
- **Restitution** : alerte EX-AL « à vérifier » (donnée manquante) affichée dans l'application et les fiches (F5).
- **Questionnaire usagers** : Q12 à Q15 deviennent Q11.a à Q11.d (E4) ; Q20 en choix multiple (E5). Les réponses
  déjà collectées restent lisibles (mêmes clés, anciennes réponses à Q20 converties).
- **Matrice usagers** (F7) : les « Sous réserve » faute de données ne comptent plus comme préconisations ;
  « Non évaluable : audit incomplet » au-delà d'un tiers de solutions « Sous réserve » faute de données (**seuil
  provisoire**, à fixer avec SURYA) ; indicateur toujours accompagné du nombre de croisements évalués.
- **Données** : notebook d'analyse privé (`notebooks/`), sans données ni clés dans le dépôt.

## 0.3.0 — 2 décembre 2026

**Passage en travaux, données et retours du terrain.**

- **Passage en travaux complété** : calendrier type au pré-programme (de la décision aux travaux pendant les vacances
  d'été, sur devis ou avec marché) ; suivi des travaux en interne présenté comme une option à côté de la maîtrise
  d'œuvre ; étape de compte rendu alignée sur le niveau d'accompagnement du pré-programme.
- **Questionnaire en ligne** : mode d'emploi et modèle de message ; pas de lien affiché sans compte ; lien vérifié dès
  son ouverture par le répondant.
- **Saisie** : plusieurs audits par compte (« Nouvel audit », recherche) ; nom et adresse de l'école dans le parcours
  « Résultats » ; bouton « Onglet suivant » en mode fiches ; création de plusieurs locaux semblables à partir d'un
  local saisi.
- **Données** : conservation décidée et purge hebdomadaire protégée ; vues d'analyse et export de tous les comptes
  avec les statuts recalculés ; modèle de données documenté (`docs/base_de_donnees.md`).
- **Campagne de tests n° 2** : 12 anomalies corrigées (photos perdues, visages non floutés, repérage amiante,
  étapes contradictoires, plantages sur fichiers hors norme…) ; correction d'un défaut qui pouvait écraser un audit
  à son ouverture (aucune perte constatée).
- **Lecture des rapports par IA** : toujours désactivée (annoncée pour février 2027) ; note de cadrage RGPD et accord
  explicite avant tout envoi.
- **Méthode SURYA** : libellés harmonisés, logo et licence Creative Commons BY-SA 4.0 prévue ; logo CEE.
- **Accessibilité** : campagne sur 13 écrans (axe-core et clavier) ; logos avec texte alternatif, titres sans niveau
  sauté, tableau des statuts lisible au clavier, focus clavier bien visible (`docs/rapport_accessibilite.md`).
- **Maintenance** : robot de mises à jour des dépendances ; police TTF inutilisée retirée.
- **Documents** : points à trancher détaillés avec les avis de l'équipe, slides de réunion, présentation de l'outil
  aux couleurs ACTEE.

## 0.2.0 — 25 novembre 2026

**Troisième parcours : passage en travaux.**

- Pré-programme pour les élus, verdict de maîtrise d'œuvre modifiable avec motif, accompagnement (recherche
  d'ingénierie du territoire), mise en œuvre et consultations avec un kit de 13 cahiers des charges (CCTP) en Word.
- Diagnostic réalisé hors méthode SURYA : saisie simplifiée des préconisations, mêmes règles et mêmes documents.

## 0.1.0 — 24 novembre 2026 (étiquette `v0.1-poc`)

**Maquette complète.**

- Moteur reprenant les règles de l'Excel de la méthode (134 règles et alertes), vérifié contre l'Excel recalculé
  (0 écart sur 3 000 cas), erreurs de l'Excel corrigées et documentées.
- Deux parcours guidés (résultats de faisabilité, diagnostic complet), saisie pas à pas ou par onglets, vérification
  sans blocage.
- Questionnaire usagers et matrice de cohérence ; compte rendu orienté décision (synthèse, plan simplifié, ordre de
  mise en œuvre) ; photos avec floutage des visages.
- Charte graphique ACTEE ; comptes et enregistrement des audits (Supabase) ; campagne de tests n° 1 (37 anomalies
  corrigées).
