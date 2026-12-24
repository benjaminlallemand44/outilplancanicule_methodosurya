# Journal des versions

Le numéro de version est dans le fichier `VERSION` ; l'application l'affiche en pied de page avec le commit. Les
dates sont celles de la mise à disposition sur `main`.

## 0.9.0 — 24 décembre 2026

Méthode SURYA **V2.1 du 24/12/2026** (`reference/methode_audit_SURYA_v2-1_2026-12-24.pdf`). Le tableau « Entrants et
règles » V3 n'a pas été réédité : là où il diffère du document de méthode, plus récent, le document prévaut
(`outils/maj_referentiel_v2_1.py`).

- **BP-4, équation 1 corrigée** : le rapport est diamètre ÷ √(surface ÷ nombre de brasseurs), et non
  diamètre ÷ (√surface ÷ nombre). SURYA avait corrigé l'équation dans la méthode V02 mais pas dans le tableau V3, que
  l'outil suivait. Même résultat avec un seul brasseur ; à partir de deux, des brasseurs bien dimensionnés
  ressortaient « À optimiser », et des brasseurs trop petits pouvaient ressortir « En place ». **Le statut de
  locaux déjà audités peut changer.**
- **PV-15 supprimée** : l'état non évalué d'une protection extérieure n'a plus de règle propre. Des volets seuls sont
  « À optimiser » (PV-13), de même qu'un équipement partiel (PV-14) ; sinon la solution reste « Sous réserve »,
  donnée manquante.
- **Nouvelle alerte VM-AL** (point d'attention) : sans ventilation mécanique, étudier l'installation d'un système
  pour la qualité de l'air et la décharge nocturne. Le statut ne change pas.
- **OC-5** : la règle cite le domaine « sécurité incendie / gestionnaire ».
- **Définitions** : à l'étape Vérification, le détail de chaque solution commence par la définition de la méthode
  (`surya/definitions.py`).

## 0.8.4 — 23 décembre 2026

Corrections issues d'un audit de robustesse de l'application.

- **Pertes de saisie** : connecté, l'audit en cours est enregistré avant d'être remplacé (exemple, import d'un
  fichier, ouverture d'un autre audit, « Nouvel audit »). Si cet enregistrement échoue, la saisie reste à l'écran
  avec un message, au lieu d'être effacée. Ouvrir un audit ne le réécrit plus : seule sa date de dernière
  modification est mise à jour (conservation prolongée), les données en base restent telles quelles.
- **Plus de 1 000 audits ou réponses** : les listes sont lues par pages ; au-delà de 1 000 lignes, les plus
  anciennes manquaient. La récupération des réponses en ligne s'arrête avant que l'audit dépasse la taille maximale
  (2 Mo) et indique combien de réponses restent dans la base.
- **Photos** : seuls les vrais JPEG, PNG et WebP sont acceptés (format lu dans le fichier, pas dans l'extension) ;
  une image de plus de 60 mégapixels est refusée avant d'être décodée (un PNG de quelques ko pouvait mobiliser
  2 Go de mémoire). À l'import d'un ZIP, les photos non importées (absentes ou de plus de 20 Mo) sont signalées.
  Pillow passe en version 13.0.0.
- **Fichiers malformés** : un fichier de saisie dont la structure est abîmée (façades, murs, baies, questionnaires)
  est lu en ignorant les parties illisibles, avec un message, au lieu de faire planter l'application ; les valeurs
  NaN et Infinity sont refusées ; une réponse anonyme de type inattendu est ignorée.
- **Exports CSV** : une cellule qui commence par =, +, -, @ est précédée d'une apostrophe, pour qu'un tableur ne
  l'exécute pas comme une formule ; l'import du questionnaire retire cette apostrophe.
- Le code du questionnaire en ligne passe de 10 à 32 caractères (les liens déjà diffusés restent valides). Les
  documents générés ne restent plus que 10 minutes en mémoire.
- **Notebook d'analyse retiré du dépôt** (`notebooks/`) : l'export `scripts/export_analyse.py` et les vues
  `analytique.*` couvrent l'analyse des données.
- **Base de données (déployé le 23/12/2026)** : le plafond de réponses par questionnaire passe de 2 000 à 600
  (décision de l'équipe ACTEE) ; ce plafond et la limite de 60 réponses par 10 minutes sont exacts même en cas de
  dépôts simultanés (`supabase/migrations/20261223000000_quotas_atomiques.sql`). La purge de conservation lit les
  audits et les photos par pages et supprime toutes les photos d'un audit avant l'audit
  (`supabase/functions/purge-conservation`).

## 0.8.3 — 22 décembre 2026

- Compte rendu : les alertes du questionnaire deviennent « Alertes usagers », pour les distinguer des alertes
  maîtrise d'œuvre ; la liste des écarts usagers des points de vigilance se termine par « et N autre(s) écart(s)
  (partie 3) » au lieu de « … ».
- Questionnaire : les correspondances moment / orientation (M-01, M-16) et la définition d'une salle « plus chaude »
  (M-17) sont des choix de l'équipe ACTEE, présentés pour information à SURYA ; six questions restent posées (E1).
- **Grands établissements** : le plan simplifié est découpé par niveau dans le PDF (« RDC (suite) » quand un
  niveau continue sur la page suivante). Au-delà d'une cinquantaine de locaux, le plan dépassait la page et le
  compte rendu ne se générait pas ; il n'y a plus non plus de page à moitié vide avant le plan. Dans le tableau
  des alertes, la liste des lieux concernés est abrégée au-delà de 40 (« et N autre(s) »). Vérifié jusqu'à
  200 locaux.
- **VM-7** : la liste « Questions à compléter » cite aussi les questions dont dépend l'affichage de B-16 et B-12
  (B-09, BA-15, B-15, B-11), oubliées dans la colonne « Questions » du tableau V3.
- Nouveaux documents : « Questions à SURYA » (`docs/questions_surya.md`, 10 décisions de méthode) et
  « Modifications prises en compte » (`docs/modifications_prises_en_compte.md`, trace des changements).

## 0.8.2 — 22 décembre 2026

- **B9 — Locaux en sous-sol** : aide ajoutée à la question « Niveau du local » (L-09) : un rez-de-jardin ou un
  local de plain-pied côté jardin se saisit « RDC » ; « Sous-sol » est réservé aux locaux enterrés ou semi-enterrés.
  Règles inchangées.
- Documents de décision : B8 (V3 conservée), B9, C3, F10, G5, I3, I5 et I6 tranchés par l'équipe ACTEE ; choix
  d'application de la V3 présentés pour information à SURYA (résumé des décisions, partie 5 bis) ; seuls I1, I2
  et I7 lui sont demandés. Note interne « Points à réexpliquer » réduite à B7, F6 et G2.

## 0.8.1 — 21 décembre 2026

- **G1 — Pas d'ordre de priorité dans le compte rendu** (décision ACTEE du 21/12/2026, suivant Claire et Amaury) :
  les trois étapes (« Dès maintenant », « Petits travaux », « Travaux sur le bâtiment ») sont retirées de la page 1
  et des pistes d'action. Les solutions sont regroupées **par type d'action**, dans l'ordre de la démarche
  (arrêter le soleil, limiter la chaleur de la toiture, évacuer la chaleur la nuit, rendre la chaleur supportable,
  réduire la chaleur produite à l'intérieur, créer de l'ombre dans la cour), et dans l'ordre de la méthode à
  l'intérieur de chaque type : « le choix et le calendrier reviennent au maître d'ouvrage ». La distinction « à
  engager / à valider » est gardée (résultat de faisabilité). La sélection de la page 1 (7 + 3) reste celle de G2.
- **G4** : sans objet pour le compte rendu (plus d'étapes). Les horizons du pré-programme (passage en travaux)
  sont inchangés.

## 0.8.0 — 21 décembre 2026

Décisions de l'équipe ACTEE du 21/12/2026 sur les questions d'outil.

- **B10 — Façades non décrites** : on avertit sans bloquer (option 2), en disant ce que coûte l'oubli. L'étape
  Façades et l'étape Vérification affichent, par façade citée mais non décrite ou incomplète, le nombre de
  solutions qui restent « Sous réserve » faute de données (« Façade S non décrite : 6 solution(s) restent « Sous
  réserve » faute de données (…). La décrire lève ces réserves. »). Le compte rendu le rappelle dans les points de
  vigilance de la page 1.
- **C6 — Murs par local** : 8 murs au plus (au lieu de 4), pour les grands locaux aux façades traitées
  différemment ; plusieurs murs peuvent avoir la même orientation.
- **G3 — Plan simplifié** : présenté comme une **aide de lecture, sans valeur de plan** (titre, légende, interface).
  Enrichi selon les idées de Claire : côté avec baies en vert si elles ont une protection extérieure, en orange
  sinon, en pointillé si toutes les baies sont fixes ; mention « VMC » pour un local desservi par la ventilation
  mécanique.

## 0.7.1 — 21 décembre 2026

- **Pièce refuge (C1)** : quand B-07 (« Existe-t-il un local ou un espace de repli déjà plus frais ? ») vaut « Oui »,
  la synthèse du compte rendu complet et le pré-programme le signalent (« Pièce refuge »), comme le demande SURYA
  (« faire remarquer dans un rapport final la présence d'une pièce refuge »). Rien n'est affiché si la réponse est
  « Non ». B-07 ne modifie toujours aucun statut.

## 0.7.0 — 21 décembre 2026

**Questionnaire usagers V1.0 et matrice M-01 à M-22 de la note de SURYA du 20/12/2026** (« Questionnaire confort
estival : exploitation des réponses et lien avec les préconisations de l'audit », version 1.0). L'ancienne matrice
(M1 à M8, minimum de 3 réponses, seuil de 30 %, indicateur « cohérent / à vérifier / non corroboré ») est retirée.

- **Principe** : les réponses **ne modifient aucun statut** ; pas de nombre minimal de réponses ; résultats en
  effectifs (« 5 répondants sur 7 »), sans pourcentage.
- **Questionnaire V1.0** (26 questions) : Q1 type de salle (liste L-02), **Q1-bis** bâtiment (affichée si l'école en
  compte au moins deux ; liste transmise par le lien, `&batiments=A|B`), Q2 niveau (liste L-09), Q3 moment
  d'ensoleillement, Q12 à Q15 (ex-Q11.a à Q11.d), Q17b, « Aucune difficulté » en Q13, nouvelles options de Q20.
  Les anciens fichiers CSV restent lisibles (anciens en-têtes et libellés convertis ; réponses Q1, Q2 et Q3 de
  l'ancien format retirées).
- **Matrice** : les 22 lignes de la note, avec leurs cinq effets (confirmation, point à vérifier, alerte, levier
  d'usage, information) et leurs quatre résultats (confirmé, écart à expliquer, non perçu, non évaluable).
  Indicateur en clair (« 3 constats confirmés sur 6, 2 écarts à expliquer, 1 non perçu »).
- **Interface** : liste des bâtiments et nombre de jours chauds de l'été dans l'étape Questionnaires ; synthèse
  avec les points à regarder sur place, l'état de référence (Q4 à Q7), l'avis par partie, la matrice et l'export
  anonyme pour la base statistique.
- **Compte rendu** : partie « Ressenti des usagers » réécrite ; « Confirmé par les usagers » sur les préconisations
  concernées ; alertes M-xx dans le tableau des alertes ; leviers d'usage avec les préconisations « usages et
  sobriété ».
- Choix d'interprétation là où la note ne précise pas le seuil par répondant : `docs/decisions_surya.md`.

## 0.6.0 — 21 décembre 2026

**Règles de faisabilité V3 de SURYA (version 0.3 du 19/12/2026, modifiée le 20/12/2026) et points tranchés par
SURYA dans le suivi des avis.**

La version précédente est archivée : **0.5.0 = commit `2e4ed70`**. Pour la consulter ou la redéployer :
`git checkout 2e4ed70`. Son moteur et son référentiel sont aussi conservés dans `archives/moteur_0_5_0/`, pour les
tests qui comparent l'outil à l'Excel de calcul de la méthode (construit sur les règles V1-2).

- **Moteur** : 154 règles régénérées depuis le tableau V3 (`reference/entrants_et_regles_V3_2026-12-20.xlsx`), lues
  dans l'ordre de la colonne « N° ». Nouvelles règles et statuts V3, notamment :
  - ventilation naturelle : procédure d'ouverture nocturne (VN-11, B-29), ouvrants de plus de 1,5 m (VN-12,
    MEX-41, seuil P_OUVRANT_H), local mono-orienté « Non recommandé » (VN-10), alerte VN-AL3 (procédure à créer) ;
  - nouvelle solution « Ventilation des vérandas et verrières » (bloc VVE) ;
  - protections verticales décrites **par mur** (MEX-38 à MEX-40, qui remplacent MEX-29) : règles PV-9 à PV-15 ;
  - films solaires seulement si la protection extérieure est impossible (FS-1, FS-3, FS-5) ;
  - toiture : état et ancienneté de l'isolant (B-30, B-31, B-33), suspicion d'amiante (B-32), bac acier et
    fibrociment séparés (B-18) ; **plusieurs toitures** par bâtiment, statut le plus défavorable reporté sur les
    locaux du dernier niveau ;
  - alerte générale amiante **AM-AL** (bâtiment antérieur à 1997 sans confirmation, B-34), affichée une fois pour
    le bâtiment ;
  - suppression de FT-7, FT-AL, VV-4, VV-8 et des règles PV-0, PH-0, FS-0 (remplacées par PV-9, PH-12, FS-4) ;
    statuts modifiés (TT-1, PV-1, PR-7, OA-9, OC-4, VM-11, CO-1, CO-2, CA-2…).
- **Saisie** : éditeur de toitures (onglets « Toiture 1 », « Toiture 2 »…), questions de mur MEX-38 à MEX-41,
  nouvelles questions B-29 (procédure), B-30 à B-34, L-08, E-33, options mises à jour (L-02, L-10, E-32, MEX-20),
  aides révisées (définition du débord MEX-07 selon la méthode V02, E-32, MEX-41…). La surface totale du bâtiment
  prend le code **B-SURF** (B-29 est désormais une question SURYA).
- **Saisies existantes** : converties à l'ouverture (`surya/migration.py`) : MEX-29 → MEX-38 sur chaque mur,
  MEX-25b → MEX-27, surface B-29 → B-SURF, anciennes réponses de L-02 et E-32. Aucun changement de structure en
  base ; un audit enregistré en 0.5.0 est converti quand il est rouvert, puis enregistré au nouveau format.
- **Documents** : tableau des murs du compte rendu avec les protections extérieures et la hauteur d'ouvrant,
  description des toitures multiples, alerte AM-AL « tout le bâtiment » ; travaux, pré-programme et CCTP intègrent
  VVE et VN-AL3 (bloc FT-AL retiré du CCTP).
- **Non repris à ce stade**, à discuter : questionnaire usagers V1.0 et nouvelle matrice de correspondance
  (`reference/questionnaire_usagers_V1-0_2026-12-20.xlsx`).
- Choix d'interprétation et écarts à signaler à SURYA : `docs/points_a_trancher.md`.

## 0.5.0 — 16 décembre 2026

**Un seul parcours de diagnostic : « Pré-faisabilité de solutions d'adaptation passive ».**

Il remplace « Résultats de faisabilité » et « Diagnostic complet ». La version précédente est archivée :
**0.4.2 = commit `7253b71`**. Pour la consulter ou la redéployer : `git checkout 7253b71`, ou, sur Streamlit
Community Cloud, une seconde application pointant sur ce commit.

- **Parcours** : Identification, Bâtiment, Locaux, Espaces extérieurs, Façades, Questionnaires usagers,
  Vérification, Documents. Ce qui distinguait les deux anciens parcours devient **facultatif** : identification
  au-delà du nom de l'école (seul champ demandé), questionnaires usagers, photos, observations par local et espace,
  commentaire général. Sans ces parties, on retrouve l'équivalent de l'Excel.
- **Documents** : un seul compte rendu (PDF), qui ne contient que ce qui a été rempli (page de garde limitée aux
  champs renseignés ; partie et annexe usagers, observations et photos absentes si vides), et le tableau CSV. Les
  annexes sont numérotées à la suite selon ce qui est présent. Le PDF « Résultats » séparé n'est plus proposé.
- **Passage en travaux** : inchangé, à partir de l'audit en cours ou d'un diagnostic existant.
- **Base de données** : aucun changement de structure, aucune migration. Le parcours n'a jamais été enregistré avec
  l'audit (ni en base, ni dans le JSON exporté) : les audits enregistrés et les exports existants, quel que soit
  le parcours d'origine, s'ouvrent normalement. Une session restée sur l'ancien parcours bascule sur le nouveau
  sans perte de saisie. Vues d'analyse, export et notebook non concernés.
- Présentation `docs/presentation/Outil_methode_SURYA_presentation.pptx` mise à jour (textes et captures de la 0.5.0).
  la 0.4.x).

## 0.4.2 — 15 décembre 2026

**Saisie : compléments demandés lors des tests sur le terrain.**

- Surface totale du bâtiment (B-29), pour information, sans effet sur les statuts (T19).
- Champ « Préciser le type de local » quand le type est « Autre » (L-02-P, pour information) (T20).
- MEX-34 reformulée (« La porte du local donne-t-elle sur un couloir ou un local voisin qui a une fenêtre
  ouvrable sur l'extérieur ? ») avec une aide qui explique la ventilation traversante par la porte ; MEX-35
  précisée (« pour laisser passer l'air »). Réponses et calcul inchangés (T23).
- Non traités, sur décision de l'équipe : T21 (vitrage, joints) et T22 (porte-fenêtre).

## 0.4.1 — 15 décembre 2026

**Corrections tirées du compte rendu d'un diagnostic complet** (`docs/pistes_d_evolution.md`, section 2 quater).

- **Saisie** : E-32 renommée « Support du sol de la cour (peut-on fonder ou planter ?) », avec une aide (une cour en
  enrobé sur terre est « Pleine terre ou sol fondable ») (T12) ; aides pour BA-18 (laisser vide si le débit est
  inconnu) (T24), L-11 (à demander à la direction) et PL-05 (soulever une dalle du faux plafond) (T32).
- **Contrôles de cohérence** (avertissements, sans effet sur les statuts), à l'étape Vérification et dans la fiche :
  locaux au relevé identique, souvent créés en série sans relecture (T27) ; cour à 0 % d'ombre alors qu'un préau ou
  une autre source d'ombre est déclaré (T28).
- **Rapport** : EX-AL et PR-AL4 (même constat) regroupées en une seule ligne dans le tableau des alertes (T30) ;
  surfaces arrondies dans le plan simplifié et justifications de la partie 3 jamais tronquées (T31).
- Non traités, sur décision de l'équipe : T26 (portes extérieures comptées comme ouvrants) et T29 (préau en bac
  acier « En place »).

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
