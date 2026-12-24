# Résumé des décisions — outil de la méthode SURYA

Document pour SURYA Ingénierie, 24/12/2026. Outil en ligne : version 0.9.0
(https://outilplancanicule.streamlit.app/).

Ce document fait le point sur ce qui a été décidé depuis l'envoi des « Points à trancher » du 08/12/2026 :

1. **vos réponses** (suivi des avis du 20/12/2026) sur les points tranchés, et ce que fait désormais l'outil, qui
   applique les règles V3 (« Entrants et règles », 20/12/2026) et la méthode v02 ;
2. les **décisions de méthode** prises par l'équipe ACTEE le 16/12/2026 (20 points d'accord et la partie acquise
   des accords partiels), avec ce que nous vous demandions et ce qui est fait dans l'outil ;
3. les **changements de l'outil** issus d'un premier diagnostic réalisé sur le terrain ;
4. la **nouvelle organisation de l'outil** : un seul parcours de diagnostic, et les autres choix de l'outil déjà
   actés ;
5. **ce qui reste ouvert**.

Les numéros (A1, B5…) sont ceux du document « Points à trancher ». Le détail des points tranchés (contexte, exemple,
options) est disponible sur demande ; les points encore ouverts, et les choix faits pour appliquer la V3 (partie I),
sont détaillés dans la version à jour de ce document.

## En bref

- **Méthode V2.1 du 24/12/2026 : appliquée** (version 0.9.0). PV-15 est supprimée ; l'alerte sur l'absence de ventilation
  mécanique est ajoutée (code VM-AL dans l'outil) ; OC-5 vise aussi le gestionnaire ; les définitions sont affichées
  dans l'outil. L'équation 1 des brasseurs suit maintenant votre document, et non plus le tableau V3. Les points à
  aligner entre vos documents sont dans « Questions à SURYA », partie C.
- **Deux documents accompagnent celui-ci** : « Questions à SURYA » (les 10 décisions qui restent à prendre,
  avec contexte et exemple) et « Modifications prises en compte » (tout ce qui a changé dans l'outil, en 3 pages).

- **Merci pour vos réponses du 20/12/2026.** Les points B1, B3, B4, B11, B12, C5, D1, D2, D4, E6, E7, F7, F9, F12 et
  F13 sont tranchés ; l'outil applique les règles V3 depuis la version 0.6.0 (partie 1).
- **Nous vous demandons de trancher** trois points nés de la V3 (« Points à trancher », partie I) : ventilation
  d'un local mono-orienté (I1), films au nord (I2), ordre de lecture des règles (I7). Les autres choix
  d'application de la V3 sont faits par l'équipe ACTEE et décrits pour information en partie 5 bis.
- **Restent ouverts** : A3 et A4 (partie ouverte), E1 ; H1 et H2 (passage en travaux) sont mis de côté pour
  l'instant. B10, C6 (questions d'outil), G1 et G3 sont
  tranchés par l'équipe ACTEE (partie 5) ; G4 est sans objet pour le compte rendu ; E3 est réglé par le
  questionnaire V1.0.
- **Questionnaire usagers** : nous retenons le principe de votre note du 20/12/2026 : **les réponses ne modifient
  aucun statut** ; pas de nombre minimal de réponses ; résultats en effectifs. La matrice de la note est intégrée dans l'outil (version 0.7.0) ;
  nous vous demandons de valider les choix d'interprétation listés en partie 6.

## 1. Vos réponses du 20/12/2026 : points tranchés

| Point | Votre réponse | Dans l'outil (0.6.0) |
|---|---|---|
| B1 — Ventilation nocturne, murs de même orientation | VN-7 exige des orientations distinctes ; nouvelles règles VN-10 à VN-12 selon la hauteur des ouvrants (MEX-41). | Fait. VN-10 « Non recommandé » appliqué tel quel (voir I1). |
| B3 — Plusieurs toitures | Décrire chaque toiture ; retenir le statut le plus défavorable, sans découpage par local. | Fait : onglets « Toiture 2 », « Toiture 3 »… ; détail par toiture dans les fiches ; statut le plus défavorable (sous réserve, recommandé, à optimiser, en place). |
| B4 — Seuils d'isolant | Seuils conservés (30, 30 et 20 cm) ; épaisseur insuffisante « À optimiser » partout (TT-3, CA-2, CP-9) ; isolant posé il y a plus de 10 ans ou en mauvais état « À optimiser » (B-31, B-33 ; TT-5, CP-8, CA-4) ; règles par défaut TT-1 et CA-5 ; B-25 en combles perdus seulement ; B-27 alimente CA-6 ; B-23 sert à CA-3 et CA-4. | Fait. « Non connue » traitée comme donnée manquante (voir I6). |
| B11 — Ombrage adossé et protections | OA-AL1 porte sur les protections verticales et horizontales, rapprochées par orientation. | Fait. |
| B12 — Règles d'occupation | Règles conservées, statut « À optimiser ». | Fait. |
| C5 — Trous de numérotation | Normaux. | Rien à faire. |
| D1 — Écarts Excel et méthode | « L'Excel n'est pas une fin en soi » ; les alertes typées sont dans la méthode v02. | Fait : les règles V3 et la méthode v02 font référence ; l'Excel de calcul V1-2 reste utilisé pour les tests de non-régression (moteur 0.5.0 archivé). |
| D2 — Photos | À la discrétion de l'auditeur. | Inchangé (photos facultatives). |
| D4 — Réfrigérateurs | Ajoutés aux apports internes (L-10, CQ-1). | Fait. |
| E6 — Public du questionnaire | Adultes seulement. | Inchangé. |
| E7 | RAS. | Rien à faire. |
| F7 — Garde-fous de la matrice usagers | D'accord. | Inchangé (seuil provisoire maintenu en attendant la nouvelle matrice). |
| F9 — Amiante | Alerte générale AM-AL, avec la question B-34 (repérage réalisé). | Fait : AM-AL affichée une fois pour le bâtiment (voir I5). |
| F12 — Films solaires | Bloc FS complété (FS-5) ; seuls PV et PH « Non recommandé » ouvrent les films ; films pertinents au nord. | Fait. Le cas du nord reste à préciser (voir I2 et I3). |
| F13 — Protections par façade | Traité par MEX-38 à MEX-40 et les règles PV-9 à PV-15. | Fait : protections décrites mur par mur (PV-15 supprimée depuis, méthode V2.1). |

**Autres apports de la V3 appliqués** : procédure d'ouverture nocturne (B-29, VN-11) et alerte VN-AL3 ; bloc VVE
« Ventilation des vérandas et verrières » ; hauteur du plus grand ouvrant (MEX-41) ; définition des débords (méthode
v02) ; bac acier et fibrociment séparés ; MEX-27 (ancien MEX-25-b) ; cour oasis (E-33) ; « préau couvert » dans
L-02 ; nouvelle formulation de E-32 et de MEX-34 ; suppression de FT-7, FT-AL, VV-4 et VV-8 ; ordre de lecture des
règles selon la colonne « N° ». Les audits déjà enregistrés sont convertis automatiquement à leur ouverture.

**Réponses partielles** (détail dans « Points à trancher ») : E1, E3, G3. C1 : voir ci-dessous.

## 2. Décisions de l'équipe ACTEE (16/12/2026)

### A. Erreurs de l'Excel

| Point | Décision | Ce que nous vous demandons | Dans l'outil |
|---|---|---|---|
| A1 — Murs 2, 3 et 4 mal lus | Lire les quatre murs extérieurs. | Corriger les références de l'Excel. | Fait. |
| A2 — Commande des fenêtres de toit (MEX-17) cassée | FT-7 s'applique quand MEX-17 n'est ni « Électrique » ni « Automatique ». | Réparer la référence `#REF!` de FT-7. | Sans objet en V3 : FT-7 est supprimée. |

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
| C4 — Deux questions codées MEX-25 | Renuméroter en MEX-25-a et MEX-25-b. | Renuméroter dans la grille et l'Excel. | Fait en V3 : MEX-25 et MEX-27. |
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
| F1 — Ventilation mécanique : VM-9 et VM-11 jamais retenues | Placer VM-9 avant VM-7. | Le valider, et préciser quand la ventilation mécanique est « Recommandé » (VM-11). | Fait en 0.4.0 ; depuis la 0.6.0, l'ordre de la colonne « N° » de la V3 s'applique (VM-7 lue d'abord, voir I7). |
| F2 — Règles « aucune baie » dans l'Excel seulement | Reporter PV-0, PH-0, FS-0 et la condition de VN-1 dans le document de la méthode. | Les reporter. | Déjà appliqué. |
| F3 — Toiture : type non renseigné | « Sous réserve » tant que le type de toiture (B-18) n'est pas renseigné. | L'écrire dans la méthode. | Fait (0.4.0). |
| F4 — Alertes de l'ombrage adossé | Déclencher OA-AL2 et OA-AL3 aussi quand le « Sous réserve » vient d'une donnée manquante. | L'écrire dans la méthode. | Fait (0.4.0). |
| F5 — Ombre de la cour indéterminée (EX-AL) | Signaler EX-AL « à vérifier » quand l'effectif ou la surface d'ombre manque. | L'écrire dans la méthode. | Fait (0.4.0). |
| F11 — Repérage amiante, période inconnue | Proposer le repérage amiante avant travaux dès que la période de construction n'est pas « Après 1997 ». | L'écrire dans la méthode. | Fait. |

### Accords partiels encore ouverts : ce qui est acquis

B1, B4, E6 et F7 sont désormais tranchés (partie 1).

| Point | Acquis | Dans l'outil | Reste ouvert |
|---|---|---|---|
| A3 — Débit de ventilation (BA-18) sans question | Ajouter BA-18 (débit en m³/h) ; « Sous réserve » quand le débit n'est pas renseigné. | Fait. | Suggestion : « Recommandé » sans VMC, avec une VMC simple flux ou un débit trop bas. La V3 garde « Non recommandé » (VM-1, VM-2) et « Sous réserve » (VM-10) ; l'outil suit la V3. Point repris en interne avant de revenir vers vous. |
| A4 — Valeurs pile sur un seuil, valeurs nulles | Arrondir avant comparaison ; une valeur nulle est une donnée invalide (« Sous réserve » avec un message). | Fait. | Seuil d'ombre de la cour : 0,8 m² par enfant ou 1 m². |

## 3. Changements issus d'un premier diagnostic sur le terrain

Un diagnostic complet réalisé avec l'outil a fait remonter des difficultés de saisie et de lecture du compte
rendu. Ces changements ne modifient pas les statuts calculés, sauf mention contraire. **Les nouvelles questions
et les reformulations vous sont soumises** : faut-il les reprendre dans la grille de la méthode ?

| Changement | Détail |
|---|---|
| E-32 reformulée | Reprise dans la V3 ; aide conservée : une cour en enrobé sur terre est « Pleine terre ou sol fondable ». |
| MEX-34 et MEX-35 reformulées | « La porte du local donne-t-elle sur un couloir ou un local voisin qui a une fenêtre ouvrable sur l'extérieur ? » ; « Cette porte peut-elle rester ouverte la nuit (pour laisser passer l'air) ? ». Réponses et calcul inchangés. |
| Nouvelle question B-SURF | Surface totale du bâtiment (m²), pour information (numérotée B-29 avant la V3, qui attribue B-29 à la procédure d'ouverture nocturne). |
| Nouvelle question L-02-P | « Préciser le type de local » quand le type est « Autre », pour information. |
| Aides à la saisie | BA-18 (laisser vide si le débit est inconnu), L-11 (à demander à la direction), PL-05 (soulever une dalle du faux plafond). |
| Contrôles de cohérence | Avertissements, sans effet sur les statuts : locaux au relevé identique (souvent créés en série sans relecture) ; cour à 0 % d'ombre alors qu'un préau ou une autre source d'ombre est déclaré. |
| Compte rendu | EX-AL et PR-AL4 (même constat) regroupées en une ligne ; surfaces arrondies dans le plan simplifié ; justifications jamais tronquées. |

**Remontées non retenues**, sur décision de l'équipe ACTEE : prise en compte du vitrage et des joints (T21),
cas de la porte-fenêtre (T22), portes extérieures comptées comme ouvrants (T26), préau en bac acier considéré
« En place » (T29).

## 4. Un seul parcours de diagnostic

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
| Questionnaire usagers | Questionnaire en ligne ou import d'un fichier au même format ; synthèse pour tout l'établissement (pas de rattachement aux locaux) ; matrice de correspondance proposée par l'outil (E1 : les réponses ne changent aucun statut ; matrice M-01 à M-22 de la note V1.0 du 20/12/2026, intégrée en 0.7.0 ; voir partie 6). |
| Compte rendu | Orienté décision : synthèse en une page, présentation du bâtiment, rapprochement usagers / visite, détail en annexe. |
| Base de données et comptes | Supabase, hébergée à Paris, offre gratuite pour la phase de test ; sans compte, rien n'est enregistré ; inscriptions ouvertes à tous. |
| Conservation | Audits et photos : 3 ans après la dernière modification (ouvrir un audit le conserve 3 ans de plus, rappel un mois avant). Questionnaire ouvert 90 jours ; réponses brutes conservées 12 mois. Comptes supprimés après 3 ans sans connexion. Purge hebdomadaire. |
| Lecture par IA d'un diagnostic externe | Annoncée pour février 2027 ; saisie manuelle en attendant. |
| Nom et licence | « Méthode SURYA » partout ; diffusion prévue sous licence Creative Commons BY-SA 4.0 (pas encore déposée). |


## 5. Ce qui reste ouvert

- Le détail des points ouverts est dans le document « Points à trancher » à jour (24/12/2026).
- **Sans réponse de votre part** : A3 (nous le reprenons en interne avant de revenir vers vous), A4 (seuil d'ombre
  de la cour : 0,8 m² par enfant ou 1 m², relance). H1 et H2 (passage en travaux) sont mis de côté pour l'instant.
- **Réponse partielle** : E1. E3 est réglé par le questionnaire V1.0 ; G3 est tranché (ci-dessous).
- **C1 — Pièce refuge** : suivant votre proposition, l'outil la signale dans la synthèse du compte rendu et en tête du
  pré-programme quand B-07 vaut « Oui » (version 0.7.1) ; rien si « Non » ; aucun effet sur les statuts.
- **Nouveau : trois points nés de la V3** à trancher (I1, I2, I7) ; les autres choix d'application sont décrits pour
  information en partie 5 bis.
- **Questions d'outil** (renvoyées par vous) : B10 et C6 sont tranchés (version 0.8.0) : façades non
  obligatoires, avec un avertissement qui chiffre les réserves dues à une façade non décrite ; 8 murs au plus par
  local. Le plan simplifié (G3) est gardé comme aide de lecture sans valeur de plan, calculé à partir des données
  saisies, donc possible pour tous les bâtiments. **G1** : le compte rendu ne donne plus d'ordre de priorité ; il
  regroupe les solutions par type d'action (version 0.8.1). Restent les remarques des testeurs sur l'ergonomie (saisie en
  série de locaux identiques, navigation dans les onglets de la cour, ajout de plusieurs photos à la fois, import
  de plan, vue aérienne, périmètre des monuments historiques) : nous y répondrons dans l'outil.
- **Questionnaire usagers V1.0 et matrice de correspondance** : principe retenu (aucun effet sur les statuts) ; la
  proposition par local du 10/12/2026 n'est pas retenue sous cette forme. Intégré en 0.7.0, avec
  Q1-bis et l'affichage en effectifs (choix d'interprétation en partie 6). E1 est tranché sur le principe ; F8 devient sans objet.
- **Points à réexpliquer en interne** avant de vous être soumis : B7, F6, G2 (B9, C3 et F10 : voir partie 5 bis ;
  B8 : V3 conservée ; G5 : « dans au moins un lieu », déjà appliqué).

## 5 bis. Pour information : choix de l'outil pour appliquer la V3

Là où le tableau V3 laisse un cas ouvert, l'équipe ACTEE a fait les choix suivants. Ils ne demandent pas de réponse,
sauf si l'un d'eux ne vous convient pas.

| Point | Cas laissé ouvert | Choix de l'outil |
|---|---|---|
| I3 — Films en dernier recours | La V3 ne retient que PV et PH « Non recommandé » comme protection extérieure impossible. | Appliqué tel quel ; notre proposition F12 (inclure les « Sous réserve ») est abandonnée. |
| I4 — Toitures multiples | L'ordre « le plus défavorable » ne cite pas « Non recommandé » ni « Non concerné ». | Sans effet : les blocs de toiture ne produisent pas ces statuts. |
| I5 — Amiante | AM-AL recoupe PR-AL3, TT-4 et CP-6. | AM-AL est affichée une fois, comme alerte du bâtiment ; les trois autres règles restent pour leurs cas précis. |
| I6 — Ancienneté de l'isolant « Non connue » (B-31, B-33) | Le tableau ne dit pas quoi faire de « Non connue ». | Traitée comme une donnée manquante : la toiture passe « Sous réserve faute de données » et le compte rendu dit quoi compléter. Nous ne supposons pas un isolant de plus de 10 ans (règle du doute). |
| I8 — Changements de la V3 | Changements non annoncés dans le suivi des avis. | Tous appliqués. |
| B9 — Locaux en sous-sol | Les règles d'accès en hauteur traitent le sous-sol comme un étage. | Règles inchangées ; aide ajoutée : un rez-de-jardin se saisit « RDC », comme vous l'avez précisé. |
| F10 — Brasseurs, limites de l'équation 1 | — | Tranché par la V3 (limites exclues) ; appliqué. |
| Questionnaire — moment et orientation (M-01, M-16) | La note ne dit pas quelles orientations correspondent au matin, à midi et à l'après-midi. | Matin → E, SE, NE ; midi → S, SE, SO ; après-midi → O, SO, NO (course du soleil en été). |
| Questionnaire — salle « plus chaude » (M-17) | La note ne définit pas « plus chaude que les autres ». | Sensation moyenne (Q4) des répondants d'une partie de l'école au-dessus de la moyenne de l'école. |
| C3 — Libellé de CO-1 | La condition cite quatre types de bureau ; la liste L-02 n'en propose qu'un (« Bureau, salle des maîtres, salle de réunion »), les trois autres sont des restes d'anciennes versions. | L'outil ne teste que l'intitulé de la liste (aucun effet sur les résultats). Merci de nettoyer la condition de CO-1 dans le tableau. |

## 6. Questionnaire usagers : comment l'outil applique votre note du 20/12/2026

Votre note fixe le principe (aucun statut modifié, résultats en effectifs, pas de minimum de réponses), les
22 lignes de la matrice (M-01 à M-22) avec leurs questions, leurs préconisations et leur effet attendu, les cinq
types d'effets et les quatre résultats. Elle ne dit pas toujours **quelle réponse fait compter un répondant**, ni
**quelles préconisations de l'audit regarder**. Cette partie décrit ce que l'outil fait, pour que vous puissiez
valider ou corriger chaque point. Les questions qui appellent une réponse de votre part sont regroupées en 6.5.

### 6.1 Le calcul d'une ligne, en trois temps

1. **Côté usagers : « n répondants sur N ».** N = les répondants qui ont répondu aux questions de la ligne
   (exemple, M-04 : ceux qui ont répondu à Q13). n = ceux dont la réponse exprime le ressenti de la ligne
   (exemple, M-04 : ceux qui ont coché « en panne ou cassées » ou « commande inaccessible ou difficile à
   manœuvrer »). Les réponses retenues pour chaque ligne sont données en 6.2.
2. **Côté audit : les solutions concernées.** L'outil regarde, dans **tous les locaux audités de l'école**, les
   solutions que la note associe à la ligne (exemple, M-07 : ventilation naturelle nocturne, ventilation mécanique
   nocturne, brasseurs d'air). Une solution compte comme **préconisée** si son statut est « Recommandé », « À
   optimiser » ou « Sous réserve ». Un « Sous réserve » dû à une **donnée manquante** n'est pas compté : il ne dit
   rien de la préconisation. Les locaux « Non concerné » sont ignorés. Le questionnaire étant anonyme et sans
   numéro de salle, une réponse n'est pas rattachée à un local ; les seuls filtres sont l'orientation (M-01, M-16)
   et le niveau (M-17, M-18).
3. **Le résultat**, pour les lignes de confirmation :

| Usagers | Audit | Résultat |
|---|---|---|
| au moins **un** répondant exprime le ressenti | au moins une solution concernée préconisée | **Confirmé** |
| au moins un répondant exprime le ressenti | aucune solution concernée préconisée | **Écart à expliquer** (avec une alerte quand la note en prévoit une) |
| personne n'exprime le ressenti | au moins une solution concernée préconisée | **Non perçu** |
| personne n'a répondu aux questions de la ligne, ou aucune solution concernée n'est évaluable | | **Non évaluable** |

**Un seul répondant suffit** pour qu'une ligne compte : la note ne fixe pas de seuil et demande que l'auditeur
juge à partir des effectifs affichés (« 1 répondant sur 14 » reste visible). Les lignes qui ne produisent qu'un
levier d'usage, un point à vérifier ou une information n'ont pas de résultat de cohérence : elles affichent « — »
et n'entrent pas dans l'indicateur (« 3 constats confirmés sur 6, 2 écarts à expliquer, 1 non perçu » : le « sur 6 »
compte les lignes confirmées, en écart ou non perçues).

### 6.2 Ligne par ligne : qui compte comme répondant concerné, et ce que l'outil en tire

**Protections solaires**

| Ligne | Répondant compté si… | Rapprochement avec l'audit et effet |
|---|---|---|
| M-01 Gêne liée au soleil direct | Q9 (gêne quand le soleil entre) « Assez gênant », « Très gênant » ou « Extrêmement gênant ». N = ceux qui ont répondu à Q8. | Protections verticales, horizontales, films, fenêtres de toit, vérandas. Seuls les locaux qui ont un mur orienté selon le moment cité en Q3 par les répondants gênés : matin → E, SE, NE ; vers midi → S, SE, SO ; après-midi → O, SO, NO (un local sans mur décrit est gardé). Confirmation, ou alerte en cas d'écart. |
| M-02 Éblouissement, tableau ou écrans illisibles | Même réponse que M-01 : Q9 regroupe chaleur, éblouissement et lisibilité, et ne permet pas de les séparer. | Alerte si des films sont préconisés et aucune protection verticale (stores, brise-soleil). Confirmé si une protection verticale est préconisée. |
| M-03 Stores existants non utilisés | Q12 « Jamais » ou « Rarement », ou Q13 « Je n'y pense pas ». | Toujours un levier d'usage (sensibilisation). En plus, alerte et « Écart à expliquer » si une protection est « En place » dans l'audit. |
| M-04 Protections en panne | Q13 « En panne ou cassées » ou « Commande inaccessible ou difficile à manœuvrer ». | Point à vérifier sur place (pas de résultat de cohérence). Le commentaire signale si l'auditeur a déjà mis « À optimiser ». |
| M-05 Protections fermées trop tard | Q14 « À partir du moment où il fait chaud », « En partant le soir » ou « Jamais ». | Levier d'usage seul : fermer dès l'arrivée du soleil. |
| M-06 Protections jugées peu efficaces | Q15 « Pas du tout efficaces » ou « Peu efficaces ». | Alerte et « Écart à expliquer » si une protection verticale ou horizontale est « En place ». Sinon, ligne de confirmation sur les protections verticales et horizontales, sans alerte. |

**Ventilation et mouvement d'air**

| Ligne | Répondant compté si… | Rapprochement avec l'audit et effet |
|---|---|---|
| M-07 Air stagnant, chaleur en fin de journée | Q10 (air lourd) « Souvent » ou « Très souvent », **ou** Q22 « En fin d'après-midi ». | Ventilation naturelle ou mécanique nocturne, brasseurs d'air. Confirmation, ou alerte en cas d'écart. |
| M-08 Air confiné malgré une ventilation | Q10 « Souvent » ou « Très souvent ». | Alerte (vérifier les débits, mesure de CO₂) si une ventilation mécanique est « En place ». |
| M-09 Chaleur dès l'arrivée le matin | Q22 « Dès l'arrivée le matin ». | Ventilation nocturne naturelle ou mécanique. Confirmation, ou alerte en cas d'écart. |
| M-10 Fenêtres fermées la nuit | Q18 « Non, pour des raisons de sécurité » ou « Non, les fenêtres ne le permettent pas ». | Alerte (condition préalable à lever : grilles, ventelles, alarme, consigne) si la ventilation naturelle nocturne est préconisée ; le commentaire précise si elle est « Recommandé ». |
| M-11 Fenêtres bloquées | Q17b « Oui », ou Q17 « Fenêtres bloquées ou difficiles à manœuvrer ». | Point à vérifier sur place (état des menuiseries). |
| M-12 Fenêtres ouvertes aux heures chaudes | Q16 « Pendant les cours ». | Levier d'usage seul : aérer tôt le matin et le soir. |
| M-13 Ouverture freinée (bruit, insectes, pollution) | Q17 « Bruit extérieur » ou « Insectes, pollution, pollens ». | Alerte si la ventilation naturelle est préconisée et pas la ventilation mécanique. |
| M-14 Ouverture le soir déjà pratiquée | Q16 « Le soir en partant », **ou** Q18 « Oui ». | Information : pratique à formaliser. Le commentaire indique si la procédure d'ouverture nocturne existe (B-29). |
| M-15 Ouverture des fenêtres peu efficace | Q19 « Pas du tout efficaces » ou « Peu efficaces ». | Ventilation nocturne, brasseurs d'air. Confirmation ; pas d'alerte en cas d'écart (la note n'en prévoit pas). |

**Enveloppe, toiture et occupation**

| Ligne | Répondant compté si… | Rapprochement avec l'audit et effet |
|---|---|---|
| M-16 Chaleur l'après-midi | Q22 « En début d'après-midi », « En fin d'après-midi » ou « Toute la journée », **ou** Q3 « L'après-midi ». | Protections verticales et horizontales des locaux qui ont un mur O, SO ou NO, et toiture. Confirmation, ou alerte en cas d'écart. |
| M-17 Une partie de l'école plus chaude | Une « partie » = un bâtiment (Q1-bis) et un niveau (Q2). Une partie est **plus chaude** si la sensation moyenne de ses répondants (Q4) dépasse celle de toute l'école et qu'au moins un de ses répondants déclare un inconfort (voir M-19). Il faut au moins deux parties déclarées, sinon « Non évaluable ». | Toiture et protections des locaux du même niveau (L-09). Confirmation si la partie a des préconisations ; alerte et « Écart à expliquer » sinon. |
| M-18 Chaleur au dernier niveau | Q2 « Dernier niveau » ou « RDC et dernier niveau (plain-pied) », **et** une chaleur gênante en Q22 (à n'importe quel moment). | Toiture, fenêtres de toit, verrières, des locaux du dernier niveau. Confirmation, ou alerte en cas d'écart. |
| M-19 Chaleur dans les locaux à équipements | Q1 « Restauration, cuisine, office » ou « Bureau, salle des maîtres, salle de réunion », **et** un inconfort déclaré : Q4 « Chaude » ou « Très chaude », Q5 « Inconfortable » ou plus, ou Q7 « Peu tolérable » ou plus. | Occupation et équipements. Confirmation ou alerte, plus un levier d'usage (éteindre, déplacer). |

**Équipements et confort global**

| Ligne | Répondant compté si… | Rapprochement avec l'audit et effet |
|---|---|---|
| M-20 Ventilateurs utilisés | Q20 « Ventilateur fixe » ou « Ventilateur d'appoint mobile ». | Point à vérifier ; « Confirmé » si des brasseurs d'air sont préconisés. |
| M-21 Climatiseur utilisé | Q20 « Climatiseur mobile » ou « Climatiseur fixe ». | Point à vérifier, rapproché des climatisations relevées (BA-02, BA-04). Alerte sobriété et « Écart à expliquer » seulement pour un climatiseur **mobile**. |
| M-22 Inconfort global marqué | Inconfort sur au moins une échelle : Q4 « Chaude » ou plus, Q5 « Inconfortable » ou plus, Q7 « Peu tolérable » ou plus, Q21 « Souvent » ou plus, ou Q23 « Assez gênant » ou plus. | Information (état de référence avant / après). Alerte et « Écart à expliquer » si aucune solution n'est « Recommandé » ou « À optimiser » (ici, « Sous réserve » ne compte pas comme une solution à engager). |

### 6.3 Ce qui s'affiche

- **Préparation de la visite** : les points à vérifier et les alertes, sous forme de « points à regarder sur
  place », dès que les réponses sont reçues.
- **État de référence** : moyennes de Q4 à Q7 sur l'échelle ISO 10551, avec le nombre de jours chauds de l'été de
  l'enquête, saisi par l'auditeur.
- **Avis par partie** de l'école (bâtiment et niveau), en effectifs.
- **Compte rendu** : la matrice avec ses résultats, l'indicateur, les alertes du questionnaire dans le tableau des
  alertes (code M-xx, « tout l'établissement »), « Confirmé par les usagers » sur les préconisations confirmées, les
  leviers d'usage avec les préconisations « usages et sobriété ».
- **Base statistique** : export anonyme (période de construction, type de toiture, jours chauds, niveau,
  exposition, Q4 à Q7, Q21, Q23), sans nom d'école ni texte libre.

### 6.4 Autres choix de mise en œuvre

- **Q1-bis** n'est posée que si l'auditeur a indiqué au moins deux bâtiments ; la liste est transmise par le lien
  du questionnaire, pour que les répondants choisissent un nom plutôt que de le taper.
- **Anciennes réponses** (format antérieur à la V1.0) : les anciens en-têtes Q11.a à Q11.d sont lus comme Q12 à
  Q15. Les réponses Q1 (ancienne liste de salles), Q2 (étages numérotés) et Q3 (orientations) ne correspondent pas
  aux nouvelles listes et sont retirées ; l'option « Autre équipement » de Q20 aussi.

### 6.5 Questions à SURYA

Ces questions sont détaillées, avec un exemple chacune, dans le document « Questions à SURYA » (E1-1 à E1-6).


1. **Un seul répondant suffit-il** pour qu'une ligne soit « Confirmé » ou « Écart à expliquer », l'auditeur jugeant
   à partir des effectifs ? Ou souhaitez-vous un seuil (par exemple, un quart des répondants) ?
2. **Seuil de gêne** (M-01, M-02, M-22) : à partir de « Assez gênant » ; faut-il inclure « Légèrement gênant » ?
3. **Fréquence** (M-07, M-08, M-22) : à partir de « Souvent » ; faut-il inclure « Parfois » ?
4. **M-02** : Q9 mélange chaleur, éblouissement et lisibilité. Faut-il une question distincte sur l'éblouissement,
   ou M-02 reste-t-elle calculée sur Q9 ?
5. **« Préconisé »** : « Sous réserve » compte comme préconisé (sauf s'il vient d'une donnée manquante), sauf pour
   M-22. Est-ce correct ?
6. **M-06 et M-03** : l'alerte vise une protection « En place ». Faut-il l'étendre à « À optimiser » ?
