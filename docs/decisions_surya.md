# Résumé des décisions — outil de la méthode SURYA

Document pour SURYA Ingénierie, 21/12/2026. Outil en ligne : version 0.6.0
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

- **Merci pour vos réponses du 20/12/2026.** Les points B1, B3, B4, B11, B12, C5, D1, D2, D4, E6, E7, F7, F9, F12 et
  F13 sont tranchés ; l'outil applique les règles V3 depuis la version 0.6.0 (partie 1).
- **Nous vous demandons de valider** les choix faits pour appliquer la V3 là où le tableau laisse un cas ouvert
  (« Points à trancher », partie I) : films au nord, ventilation d'un local mono-orienté, ancienneté de l'isolant
  inconnue, ordre de lecture des règles, recoupements des alertes amiante.
- **Restent ouverts** : A3 et A4 (partie ouverte), C1, E1, E3, G1, G3, G4, H1, H2 ; B10 et C6 sont traités comme
  des questions d'outil (partie 5).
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
| F13 — Protections par façade | Traité par MEX-38 à MEX-40 et les règles PV-9 à PV-15. | Fait : protections décrites mur par mur. |

**Autres apports de la V3 appliqués** : procédure d'ouverture nocturne (B-29, VN-11) et alerte VN-AL3 ; bloc VVE
« Ventilation des vérandas et verrières » ; hauteur du plus grand ouvrant (MEX-41) ; définition des débords (méthode
v02) ; bac acier et fibrociment séparés ; MEX-27 (ancien MEX-25-b) ; cour oasis (E-33) ; « préau couvert » dans
L-02 ; nouvelle formulation de E-32 et de MEX-34 ; suppression de FT-7, FT-AL, VV-4 et VV-8 ; ordre de lecture des
règles selon la colonne « N° ». Les audits déjà enregistrés sont convertis automatiquement à leur ouverture.

**Réponses partielles** (détail dans « Points à trancher ») : C1, E1, E3, G3.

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
| A3 — Débit de ventilation (BA-18) sans question | Ajouter BA-18 (débit en m³/h) ; « Sous réserve » quand le débit n'est pas renseigné. | Fait. | Suggestion : « Recommandé » sans VMC, avec une VMC simple flux ou un débit trop bas. |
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

- Le détail des points ouverts est dans le document « Points à trancher » à jour (21/12/2026).
- **Sans réponse de votre part** : A3 et A4 (partie ouverte), G1, G4, H1, H2.
- **Réponses partielles** : C1, E1, E3, G3.
- **Nouveau : choix d'application de la V3** à valider (partie I du document « Points à trancher »).
- **Questions d'outil** (renvoyées par vous) : B10 (façades obligatoires ou non) et C6 (nombre de murs par
  local), avec les remarques des testeurs sur l'ergonomie (saisie en série de locaux identiques, navigation dans
  les onglets de la cour, ajout de plusieurs photos à la fois, import de plan, vue aérienne, périmètre des
  monuments historiques). Nous y répondrons dans l'outil.
- **Questionnaire usagers V1.0 et matrice de correspondance** : principe retenu (aucun effet sur les statuts) ; la
  proposition par local du 10/12/2026 n'est pas retenue sous cette forme. Intégré en 0.7.0, avec
  Q1-bis et l'affichage en effectifs (choix d'interprétation en partie 6). E1 est tranché sur le principe ; F8 devient sans objet.
- **Points à réexpliquer en interne** avant de vous être soumis : B7, B8, B9, C3, F6, F10, G2, G5.

## 6. Questionnaire usagers : choix d'interprétation de la note du 20/12/2026

La note donne, pour chaque ligne, les questions, les préconisations et l'effet attendu, mais pas toujours le seuil
qui fait compter un répondant. Voici ce que l'outil applique ; **merci de nous dire si un choix ne vous convient
pas**.

| Sujet | Choix de l'outil |
|---|---|
| Répondant « gêné » (M-01, M-02) | Q9 « Assez gênant » ou plus. |
| M-03 (stores peu utilisés) | Q12 « Jamais » ou « Rarement », ou « Je n'y pense pas ». |
| M-07 (surchauffe en fin de journée) | Q10 « Souvent » ou plus, ou Q22 « fin d'après-midi ». |
| M-16 (après-midi) | Q22 ou Q3 « après-midi ». |
| M-18 (dernier niveau) | Répondant au dernier niveau (L-09) qui déclare une gêne. |
| M-19 (restauration, bureau) | Salle de restauration ou bureau (Q1) avec un inconfort déclaré. |
| M-22 (inconfort global) | Q4 « Chaude » ou plus, Q5 « Inconfortable » ou plus, Q7 « Peu tolérable » ou plus, Q21 « Souvent » ou plus, ou Q23 « Assez gênant » ou plus. |
| M-01 (exposition) | Le moment de Q3 est rapproché des murs de l'audit : matin → E, SE, NE ; midi → S, SE, SO ; après-midi → O, SO, NO. |
| M-14 | Rapproché de la procédure d'ouverture nocturne (B-29). |
| M-17 (partie plus chaude) | Partie dont la sensation moyenne (Q4) dépasse celle de l'établissement, s'il y a au moins deux parties ; rapprochement par niveau (L-09). |
| Solution « préconisée » | Recommandé, À optimiser ou Sous réserve, sauf « Sous réserve » faute de données (alors « Non évaluable »). |
| Lignes sans résultat de cohérence | Une ligne qui n'a qu'un levier, un point à vérifier ou une information affiche « — » et n'entre pas dans l'indicateur. |
| Anciennes réponses | Les réponses Q1, Q2 (étages) et Q3 (orientations) de l'ancien format sont retirées à la lecture ; l'option « Autre équipement » de Q20 aussi. |

