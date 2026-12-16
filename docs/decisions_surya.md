# Résumé des décisions — outil de la méthode SURYA

Document pour SURYA Ingénierie, 16/12/2026. Outil en ligne : version 0.5.0
(https://outilplancanicule.streamlit.app/).

Ce document fait le point sur ce qui a été décidé depuis l'envoi des « Points à trancher » du 08/12/2026 :

1. les **décisions de méthode** prises par l'équipe ACTEE (20 points d'accord et la partie acquise de 6 accords
   partiels), avec, pour chacune, **ce que nous vous demandons** et ce qui est déjà fait dans l'outil ;
2. les **changements de l'outil** issus d'un premier diagnostic réalisé sur le terrain ;
3. la **nouvelle organisation de l'outil** : un seul parcours de diagnostic, et les autres choix de l'outil déjà
   actés ;
4. **ce qui reste ouvert**.

Les numéros (A1, B5…) sont ceux du document « Points à trancher ». Le détail des points tranchés (contexte, exemple,
options) est disponible sur demande ; les points encore ouverts sont détaillés dans la version à jour de ce document.

## En bref : ce que nous vous demandons

- **Corriger l'Excel** : lecture des murs 2 à 4 (A1), règle FT-7 (A2), ligne de saisie du débit BA-18 (A3),
  libellés de MEX-17 (C2), de MEX-25 (C4) et de CO-1 (D3), série de questions propre aux verrières (B5),
  « Aucun » exclusif (B6).
- **Mettre à jour le document de la méthode** : cas de toiture sans règle applicable (B2), règle du doute (D5),
  règles « aucune baie » (F2), ordre des règles de ventilation mécanique et condition de VM-11 (F1), toiture
  au type non renseigné (F3), alertes de l'ombrage adossé (F4) et de la cour (F5), affichage de BR-AL (B13),
  orientations distinctes pour la ventilation traversante (B1), repérage amiante (F11).
- **Nous répondre** sur les points ouverts (document du 08/12/2026) et sur les trois questions de B4.
- **Nous dire** si les nouvelles questions et reformulations nées du terrain (partie 2) doivent entrer dans
  la grille de la méthode.

## 1. Décisions de méthode

### A. Erreurs de l'Excel

| Point | Décision | Ce que nous vous demandons | Dans l'outil |
|---|---|---|---|
| A1 — Murs 2, 3 et 4 mal lus | Lire les quatre murs extérieurs. | Corriger les références de l'Excel. | Fait. |
| A2 — Commande des fenêtres de toit (MEX-17) cassée | FT-7 s'applique quand MEX-17 n'est ni « Électrique » ni « Automatique ». | Réparer la référence `#REF!` de FT-7. | Fait. |

### B. Règles de la méthode

| Point | Décision | Ce que nous vous demandons | Dans l'outil |
|---|---|---|---|
| B2 — Toiture : aucune règle ne s'applique | « Sous réserve » assumé (pentes sans combles, type « Autre »), avec le message « configuration à examiner au cas par cas ». Les rampants ne sont pas proposés par défaut. | L'écrire dans la méthode. | Fait. |
| B5 — Fenêtres de toit et verrières partagent les mêmes réponses | Dédoubler MEX-16, MEX-18 et MEX-19 : une série pour les fenêtres de toit, une pour les verrières, posée seulement quand le local a les deux. | Ajouter la série « verrières » dans la grille et l'Excel. | Fait (0.4.0) : MEX-16-V, MEX-18-V, MEX-19-V. |
| B6 — « Aucun » coché avec une autre réponse | « Aucun » est exclusif dans les questions à choix multiples. | L'appliquer dans l'Excel (liste ou contrôle de saisie). | Fait (0.4.0). |
| B13 — Quelles alertes afficher | Toutes les alertes sont restituées, typées ; BR-AL seulement si les brasseurs sont envisagés (Recommandé, À optimiser ou Sous réserve). | L'écrire dans la méthode. | Fait (0.4.0). |

### C. Points mineurs

| Point | Décision | Ce que nous vous demandons | Dans l'outil |
|---|---|---|---|
| C2 — Libellé de MEX-17 | Aligner le libellé sur la liste (« Électrique », « Manuelle », « Automatique (sans action humaine) »). | Corriger le libellé. | Fait. |
| C4 — Deux questions codées MEX-25 | Renuméroter en MEX-25-a et MEX-25-b. | Renuméroter dans la grille et l'Excel. | Fait (0.4.0). |
| C7 — « Non évalué » sur F-05 seulement | Ne pas l'ajouter à F-02, F-03 et F-04 : ces champs factuels restent à renseigner. | Rien. | Inchangé. |

### D. Écarts entre l'Excel et le document de la méthode

| Point | Décision | Ce que nous vous demandons | Dans l'outil |
|---|---|---|---|
| D3 — CO-1 : « occupé en continu » n'est pas relevé | Retirer « en continu » du libellé de CO-1. | Corriger le libellé. | Fait (0.4.0). |
| D5 — Règle du doute et « Non évalué » | Une question laissée vide vaut « Non évalué » ; l'écrire dans la méthode et dans la fiche. | L'écrire. Rappel : nous vous avons demandé d'invalider une fiche au-delà d'un seuil de « Non évalué ». | Déjà le fonctionnement de l'outil. |

### E. Questionnaire usagers

| Point | Décision | Ce que nous vous demandons | Dans l'outil |
|---|---|---|---|
| E2 — Question ouverte annoncée mais absente | Garder la question ouverte Q24 « Remarques libres (facultatif) ». | Rien. | Fait. |
| E4 — Questions conditionnelles | Confirmées ; Q12 à Q15 deviennent Q11.a à Q11.d. | Rien. | Fait (0.4.0). |
| E5 — Q20 : une seule réponse possible | Q20 en choix multiple : aucun, ventilateur fixe, ventilateur d'appoint mobile, climatiseur mobile, climatiseur fixe, autre équipement. | Rien. | Fait (0.4.0). |

### F. Questions issues des campagnes de tests

| Point | Décision | Ce que nous vous demandons | Dans l'outil |
|---|---|---|---|
| F1 — Ventilation mécanique : VM-9 et VM-11 jamais retenues | Placer VM-9 avant VM-7. | Le valider, et préciser quand la ventilation mécanique est « Recommandé » (VM-11). | Fait (0.4.0) pour VM-9. |
| F2 — Règles « aucune baie » dans l'Excel seulement | Reporter PV-0, PH-0, FS-0 et la condition de VN-1 dans le document de la méthode. | Les reporter. | Déjà appliqué. |
| F3 — Toiture : type non renseigné | « Sous réserve » tant que le type de toiture (B-18) n'est pas renseigné. | L'écrire dans la méthode. | Fait (0.4.0). |
| F4 — Alertes de l'ombrage adossé | Déclencher OA-AL2 et OA-AL3 aussi quand le « Sous réserve » vient d'une donnée manquante. | L'écrire dans la méthode. | Fait (0.4.0). |
| F5 — Ombre de la cour indéterminée (EX-AL) | Signaler EX-AL « à vérifier » quand l'effectif ou la surface d'ombre manque. | L'écrire dans la méthode. | Fait (0.4.0). |
| F11 — Repérage amiante, période inconnue | Proposer le repérage amiante avant travaux dès que la période de construction n'est pas « Après 1997 ». | L'écrire dans la méthode. | Fait. |

### Accords partiels : ce qui est acquis

| Point | Acquis | Dans l'outil | Reste ouvert |
|---|---|---|---|
| A3 — Débit de ventilation (BA-18) sans question | Ajouter BA-18 (débit en m³/h) ; « Sous réserve » quand le débit n'est pas renseigné. | Fait. | Suggestion : « Recommandé » sans VMC, avec une VMC simple flux ou un débit trop bas. |
| A4 — Valeurs pile sur un seuil, valeurs nulles | Arrondir avant comparaison ; une valeur nulle est une donnée invalide (« Sous réserve » avec un message). | Fait. | Seuil d'ombre de la cour : 0,8 m² par enfant ou 1 m². |
| B1 — Ventilation nocturne : murs de même orientation (VN-7) | Un local dont tous les ouvrants donnent sur une même orientation est « Sous réserve » (VN-10). | Fait (0.4.0). | Avertissement à la saisie ; justification de l'effet de cheminée entre étages. |
| B4 — Seuils d'isolant selon le type de toiture | Vous poser trois questions : différence de statut voulue ou non, règle par défaut pour TT et CA, usage de B-23, B-25 et B-27. | Inchangé. | Prise en compte de la date de pose de l'isolant (plus de 10 ans). |
| E6 — Public du questionnaire | Questionnaire pour les adultes ; pas de version élèves. | Inchangé. | Le proposer aussi aux CM1-CM2. |
| F7 — Matrice usagers : un audit presque vide paraît « cohérent » | Les trois garde-fous : « Sous réserve » faute de données exclus, « Non évaluable » si l'audit est trop incomplet, nombre de croisements évalués toujours affiché. | Fait (0.4.0), avec un seuil provisoire : plus d'un tiers des solutions « Sous réserve » faute de données. | Seuil définitif. |

## 2. Changements issus d'un premier diagnostic sur le terrain

Un diagnostic complet réalisé avec l'outil a fait remonter des difficultés de saisie et de lecture du compte
rendu. Ces changements ne modifient pas les statuts calculés, sauf mention contraire. **Les nouvelles questions
et les reformulations vous sont soumises** : faut-il les reprendre dans la grille de la méthode ?

| Changement | Détail |
|---|---|
| E-32 reformulée | « Support du sol de la cour (peut-on fonder ou planter ?) », avec une aide : une cour en enrobé sur terre est « Pleine terre ou sol fondable ». |
| MEX-34 et MEX-35 reformulées | « La porte du local donne-t-elle sur un couloir ou un local voisin qui a une fenêtre ouvrable sur l'extérieur ? » ; « Cette porte peut-elle rester ouverte la nuit (pour laisser passer l'air) ? ». Réponses et calcul inchangés. |
| Nouvelle question B-29 | Surface totale du bâtiment (m²), pour information. |
| Nouvelle question L-02-P | « Préciser le type de local » quand le type est « Autre », pour information. |
| Aides à la saisie | BA-18 (laisser vide si le débit est inconnu), L-11 (à demander à la direction), PL-05 (soulever une dalle du faux plafond). |
| Contrôles de cohérence | Avertissements, sans effet sur les statuts : locaux au relevé identique (souvent créés en série sans relecture) ; cour à 0 % d'ombre alors qu'un préau ou une autre source d'ombre est déclaré. |
| Compte rendu | EX-AL et PR-AL4 (même constat) regroupées en une ligne ; surfaces arrondies dans le plan simplifié ; justifications jamais tronquées. |

**Remontées non retenues**, sur décision de l'équipe ACTEE : prise en compte du vitrage et des joints (T21),
cas de la porte-fenêtre (T22), portes extérieures comptées comme ouvrants (T26), préau en bac acier considéré
« En place » (T29).

## 3. Un seul parcours de diagnostic

Depuis la version 0.5.0, l'outil propose un seul parcours, **« Pré-faisabilité de solutions d'adaptation
passive »**. Il remplace les deux parcours précédents (« Résultats de faisabilité », équivalent de l'Excel,
et « Diagnostic complet »).

- **Obligatoire** : le nom de l'école, le bâtiment, les locaux, les espaces extérieurs et les façades. C'est
  la grille de la méthode SURYA, avec les mêmes règles que l'Excel.
- **Facultatif** : le reste de l'identification (adresse, commune, auditeur, date), les questionnaires
  usagers, les photos, les observations par local et par espace, le commentaire général.
- **Un seul compte rendu** (PDF), qui ne contient que les parties remplies, et le tableau des statuts (CSV)
  pour comparer avec l'Excel.
- Le **passage en travaux** (pré-programme, accompagnement, cahiers des charges) reste accessible à la suite
  du diagnostic, ou à partir d'un diagnostic existant.

### Autres choix de l'outil déjà actés

| Sujet | Décision |
|---|---|
| Saisie | Parcours guidé, mode pas à pas ou fiches à onglets, modifiable à tout moment. Avertir sans bloquer ; étape Vérification avant les documents. Ordre : Bâtiment, Locaux, Espaces extérieurs, puis Façades. |
| Réglages | Seuils, import et export dans un menu « Réglages » discret. |
| Questionnaire usagers | Questionnaire en ligne ou import d'un fichier au même format ; synthèse pour tout l'établissement (pas de rattachement aux locaux) ; matrice de correspondance proposée par l'outil (E1, encore ouverte). |
| Compte rendu | Orienté décision : synthèse en une page, présentation du bâtiment, rapprochement usagers / visite, détail en annexe. |
| Base de données et comptes | Supabase, hébergée à Paris, offre gratuite pour la phase de test ; sans compte, rien n'est enregistré ; inscriptions ouvertes à tous. |
| Conservation | Audits et photos : 3 ans après la dernière modification (ouvrir un audit le conserve 3 ans de plus, rappel un mois avant). Questionnaire ouvert 90 jours ; réponses brutes conservées 12 mois. Comptes supprimés après 3 ans sans connexion. Purge hebdomadaire. |
| Lecture par IA d'un diagnostic externe | Annoncée pour février 2027 ; saisie manuelle en attendant. |
| Nom et licence | « Méthode SURYA » partout ; diffusion prévue sous licence Creative Commons BY-SA 4.0 (pas encore déposée). |


## 4. Ce qui reste ouvert

- Le détail des points ouverts est dans le document « Points à trancher » à jour.
- **Points envoyés le 08/12/2026** (« Points à trancher : points ouverts »), en attente de votre avis :
  B3, B10, B11, B12, C1, C5, C6, D1, D2, D4, E1, E3, E7, F9, F12, F13, G1, G3, G4, H1, H2, et la partie
  ouverte des accords partiels ci-dessus.
- **Proposition d'une matrice usagers par local** (ACTEE, 10/12/2026), qui pourrait changer des statuts : à
  examiner avec E1, E3 et E7.
- **Points à réexpliquer en interne** avant de vous être soumis : B7, B8, B9, C3, F6, F8, F10, G2, G5.
