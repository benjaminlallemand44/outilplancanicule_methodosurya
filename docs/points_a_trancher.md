# Points à trancher — outil méthode SURYA

**Points restant à trancher, mise à jour du 24/12/2026** (méthode V2.1 de SURYA, version 0.9.0), après les réponses de SURYA (suivi des avis du
20/12/2026) et le passage de l'outil aux règles V3 (version 0.6.0). Les points tranchés, par l'équipe ACTEE puis par
SURYA, sont dans `docs/decisions_surya.md` (document « Résumé des décisions », pour SURYA). La version envoyée à SURYA
le 08/12/2026 (complétée de F13 le 10/12) est `docs/points_a_trancher_surya.md` ; elle reste en l'état. La version du
16/12/2026, avec le détail des points tranchés depuis, est dans l'historique du dépôt (commit `2e4ed70`).

Ce document contient (les questions encore posées à SURYA sont regroupées dans `docs/questions_surya.md` ; les
modifications appliquées, dans `docs/modifications_prises_en_compte.md`) :

- le point **sans réponse** de SURYA : A4 (seuil d'ombre, à relancer) ; A3 et B7 sont tranchés le 24/12/2026 ; H1 et H2 (passage en travaux) sont **mis de côté** ; G1 tranché, G4 sans objet pour le compte rendu ;
- les points **à moitié tranchés** : E1 (E3 réglé par le questionnaire V1.0 ; C1 et G3 tranchés le 21/12/2026) ;
- les points que SURYA renvoyait à l'outil (« question d'outil ») : B10 et C6, tranchés le 21/12/2026 ;
- les points **à réexpliquer en interne** avant d'être soumis : F6, G2 (B7 tranché le 24/12/2026 ; B8, B9, C3, F10 et G5 tranchés le 22/12/2026) (à relire au
  regard des règles V3) ;
- **nouveau, partie I** : les choix d'interprétation faits pour appliquer les règles V3 dans l'outil et les points à
  signaler à SURYA.

Points relevés en portant dans l'outil :

- toutes les formules de l'Excel `2611111_outil_aide_test_methode-1.xlsx` (règles « version du
  27/10/2026 ») ;
- le document de la méthode SURYA « Méthode de l'audit de faisabilité d'actions d'adaptation » (version 01 du
  27/10/2026, © ACTEE et SURYA Ingénierie ; diffusion prévue sous licence Creative Commons BY-SA 4.0, pas encore
  déposée) ;
- le « Questionnaire confort estival » (version 01 du 11/11/2026) ;
- depuis le 21/12/2026 : les règles V3 (`reference/entrants_et_regles_V3_2026-12-20.xlsx`), la méthode v02
  (`reference/methode_audit_SURYA_v02_2026-12-19.pdf`), remplacée par la V2.1 du 24/12/2026
  (`reference/methode_audit_SURYA_v2-1_2026-12-24.pdf`), et le questionnaire usagers V1.0
  (`reference/questionnaire_usagers_V1-0_2026-12-20.xlsx`).

Avis reportés tels quels : Vincent (27/11), Claire (02/12), Amaury (02/12, en complément de Vincent). Chaque point a
été revérifié sur l'outil et par deux campagnes de tests (`docs/rapport_tests.md`, `docs/rapport_tests_2.md`).

## Comment lire ce document

### Les catégories

| Catégorie | Ce qu'on demande | Qui peut trancher |
|---|---|---|
| **A. Erreurs de l'Excel** | Valider des corrections déjà faites dans l'outil | ACTEE, puis SURYA corrige l'Excel |
| **B. Règles de la méthode SURYA** | Choisir entre le libellé d'une règle et sa formule, ou traiter un cas non prévu | ACTEE avec SURYA |
| **C. Points mineurs** | Valider par écrit (libellés, numérotation) | SURYA |
| **D. Écarts entre l'Excel et le document de méthode** | Aligner les deux documents | ACTEE avec SURYA |
| **E. Questionnaire usagers** | Valider la matrice proposée et le contenu | ACTEE |
| **F. Questions issues des tests** | Comme B, cas trouvés par les tests | ACTEE avec SURYA |
| **G. Compte rendu orienté décision** | Valider des choix propres à l'outil | ACTEE |
| **H. Passage en travaux** | Visa et relecture juridique | ACTEE |
| **I. Règles V3** | Valider les choix d'interprétation de l'outil, signaler les écarts | SURYA |

Pour chaque point : **le contexte** (à quoi sert la règle), **le problème**, **un exemple**, **les options**
avec leurs conséquences, **une recommandation**, et ce que fait **l'outil aujourd'hui**.

### Retours reçus avant la réunion

Les retours (Vincent, Claire, et Amaury en complément de Vincent) sont reportés tels quels, point par point, sans les fusionner. Là où
ils divergent, c'est à trancher en réunion :

| Point | Vincent (27/11) | Claire (02/12) | Amaury (02/12, complément) |
|---|---|---|---|
| A3 | — | Suggestion à SURYA : « Recommandé » sans VMC, VMC simple flux ou débit trop bas | — |
| A4 | — | Arrondir 0,8 m² d'ombre par enfant à 1 m² (décision de méthode) | — |
| B9 | À réexpliquer | Décrire les façades en rez-de-jardin et en sous-sol à partir du niveau -1 | — |
| B10 | Option 2 (avertissement + texte explicatif) | **Option 1 (façades obligatoires)** | — |
| C1 | Pièce refuge (bâtiment ou commune) | « Info » + préconisation d'usage au pré-programme (local frais pour X enfants) | Échelle intercommunale aussi (bâtiments proches des écoles) |
| C6 | Garder 4 murs | Ne pas limiter les locaux ; s'interroger sur 4 murs pour les grands locaux | — |
| A | Rien à signaler : transmettre la partie A en l'état à SURYA | A1, A2 d'accord ; A3 et A4 : questions et suggestions (seuil d'ombre à 1 m²) | — |
| E1 | **Supprimer** le minimum de 3 réponses (petits établissements) | Question sur ce minimum ; ajouts M3 et M7 | — |
| E3 | Q2 « 3e étage ou plus » ; garder 4 orientations sans « Je ne sais pas » ; supprimer Q3 ? | Niveaux -1, -2… sous-sol / rez-de-jardin ? | Mur arrondi : plusieurs orientations pour un mur (grille) |
| F6 | Pas d'accord (compris comme des brasseurs) | Question sur l'objectif (réexpliqué) | — |
| G1 | — | **Pas d'accord** : pas de planning ni de phasage (le kit post-diagnostic analysera) ; garder le classement par catégories | Ne pas prendre position sur un ordre de priorité (« usages » n'est pas le plus rapide) |
| G4 | — | Option 1, mais sans phasage dans le compte rendu ni le pré-programme | — |
| T8 (calendrier type, fait le 30/11) | — | À mettre en regard de G1 et G4 : Claire préfère ne pas proposer de planning au maître d'ouvrage | — |
| B7 | — | — | Garder |
| B8 | — | — | Exemple pas clair (réexpliqué) |
| F10 | — | — | Attention aux ratios brasseurs / m² |
| G3 | — | — | Risque de requalification en mission de maîtrise d'œuvre (réexpliqué) |

### Où en sont les points (22/12/2026)

| Catégorie | Sans réponse de SURYA | Réponse partielle de SURYA | Renvoyés à l'outil | À réexpliquer en interne |
|---|---|---|---|---|
| A | A4 (seuil d'ombre) (A3 tranché) | — | — | — |
| B | — | — | — (B10 tranché) | — (B7, B8, B9 tranchés) |
| C | — | — (C1 tranché) | — (C6 tranché) | — (C3 : pour information à SURYA) |
| E | — | E1 (E3 réglé par le questionnaire V1.0) | — | — |
| F | — | — | — | F6 (F10 tranché, F8 sans objet) |
| G | — (G1, G3 tranchés ; G4 sans objet pour le compte rendu) | — | — | G2 (G5 tranché) |
| H | H1, H2 (mis de côté : passage en travaux) | — | — | — |
| I | I1, I2, I7 (à demander à SURYA) ; I3 à I6 et I8 tranchés, pour information | — | — | — |

Tranchés par l'équipe ACTEE (16/12/2026) : A1, A2, B2, B5, B6, B13, C2, C4, C7, D3, D5, E2, E4, E5, F1, F2, F3, F4,
F5, F11. Tranchés par SURYA (20/12/2026) : B1, B3, B4, B11, B12, C5, D1, D2, D4, E6, E7, F7, F9, F12 (en partie, voir
I2 et I3), F13 (traité dans la V3). Tranchés par l'équipe ACTEE (21-22/12/2026) : B8 (V3 conservée), B9, B10,
C1, C3 (pour information à SURYA), C6, F10, G1, G3, G5, I3, I4, I5, I6, I8 ; G4 sans objet pour le compte rendu.
Détail : `docs/decisions_surya.md`.

### Rappels sur le fonctionnement des règles

- **Règles V3** (depuis la version 0.6.0 de l'outil) : lues dans l'ordre de la colonne « N° » du tableau
  SURYA, ce qui peut différer de l'ordre de numérotation des codes.
- **Six statuts** par solution et par lieu : *Recommandé* (absente, sans obstacle), *À optimiser* (présente
  mais défaillante ou mal réglée), *En place* (présente et satisfaisante), *Sous réserve* (possible sous
  réserve de vérification), *Non recommandé ou non adapté*, *Non concerné*.
- **Les règles d'une solution sont lues dans l'ordre : la première qui s'applique donne le statut.** La
  dernière règle d'un bloc (« Aucun cas précédent ») sert de valeur par défaut.
- **Donnée manquante** : si la règle retenue dépend d'une réponse non renseignée, le statut est « Sous
  réserve » et le compte rendu dit quelle question compléter.
- **Codes** : B-xx bâtiment, F-xx façades, L-xx local, MEX-xx murs et baies, PL-xx plafond, BA-xx
  équipements, CO / CQ occupation et équipements, E-xx espaces extérieurs. Une règle porte le code de sa
  solution : VN (ventilation naturelle), VM (ventilation mécanique), BS (brasseurs), PV / PH (protections
  verticales / horizontales), FS (films solaires), FT (fenêtres de toit), VV (vérandas, verrières), TT / CP /
  CA (toiture-terrasse, combles perdus, combles aménagés), OA (ombrage adossé), EX (ombrage de la cour), PR
  (préau).
- **Alertes** : messages ajoutés au statut (exemple : « faire valider l'électricité par un électricien »).
  Leur type (AL, étude de maîtrise d'œuvre ; VA, validation ponctuelle) figure désormais dans la méthode v02.

---

## A. Erreurs de l'Excel (corrigées dans l'outil)

Ces quatre points sont des erreurs de construction de l'Excel, pas des choix de méthode : des cellules qui
pointent au mauvais endroit, ou qui sont cassées (`#REF!`). L'outil les a corrigées. **Valider A, c'est
accepter que l'outil s'écarte de l'Excel actuel sur ces points, et demander à SURYA de réparer l'Excel**
pour que les deux donnent les mêmes résultats.

### A3. Le débit de la ventilation mécanique n'a pas de question (BA-18)

**Décision de l'équipe ACTEE (24/12/2026) :** on suit SURYA. La méthode V2.1 garde « Non recommandé » sans ventilation
mécanique et ajoute une alerte qui propose d'étudier son installation (VM-AL, appliquée en 0.9.0). La suggestion
« Recommandé » n'est pas reprise. Point clos.

**Bilan des retours : accord partiel.** Acquis : Ajouter la question BA-18 (débit en m³/h) ; « Sous réserve » quand le débit n'est pas renseigné. Reste à trancher : Suggestion de Claire, qui change la méthode : « Recommandé » sans VMC, avec une VMC simple flux ou un débit trop bas (aujourd'hui « Non recommandé » ou « Sous réserve »).

**Réponse de SURYA (suivi des avis, 20/12/2026) :** pas de réponse sur la suggestion. La V3 garde BA-18 (VM-9 « Sous réserve » si le débit est « Non connu ») et lit désormais VM-7 (« En place ») en premier ; VM-11 (« À optimiser ») devient la règle par défaut. **Reste ouvert :** la suggestion « Recommandé » sans VMC, avec une VMC simple flux ou un débit trop bas. SURYA n'y répond pas, mais la V3 garde les statuts contraires : VM-1 (pas de ventilation mécanique) et VM-2 (simple flux sans augmentation de débit) « Non recommandé », VM-10 (débit inférieur à 2 vol/h) « Sous réserve ». **Décision de l'équipe ACTEE (21/12/2026) :** pas de changement pour l'instant (l'outil suit la V3) ; à retrancher en interne avec Claire, Vincent et Amaury.

**Contexte.** La ventilation mécanique nocturne n'est efficace que si elle renouvelle l'air au moins
**2 fois par heure** (2 vol/h). Les règles VM-7 (« En place » si le débit est suffisant), VM-9 (« Sous
réserve » si le débit maximal est inconnu) et VM-10 (« Sous réserve » si le débit est trop faible) ont besoin
du débit maximal de l'installation : la question BA-18.

**Le problème.** BA-18 n'a aucune ligne de saisie dans l'Excel (`#REF!`, `Calc_Locaux` ligne 65). Les trois
règles sont en erreur et ignorées : un local ventilé mécaniquement peut ressortir « Recommandé » sans que le
débit soit jamais vérifié.

**Exemple.** Une salle de 45 m² sous 2,70 m (121,5 m³) avec une ventilation de 150 m³/h : 1,2 vol/h, trop peu
pour une surventilation nocturne. L'Excel ne peut pas le voir ; l'outil le détecte (VM-10, « Sous réserve »).

**Décision demandée.** Valider l'ajout de la question BA-18 en m³/h (unité déjà confirmée) et le statut
« Sous réserve » quand le débit n'est pas renseigné.

**Dans l'outil :** question ajoutée. Débit non renseigné : « Sous réserve » (la règle citée est VM-7, voir F1).

**Vincent (retour du 27/11/2026) :** rien à signaler ; à transmettre en l'état à SURYA.

**Claire (retour du 02/12/2026) :** pas tant de sujet, « à part si je n'ai pas bien compris le problème remonté » : « Sous réserve » veut dire « à étudier par une maîtrise d'œuvre », « Recommandé » qu'il est intéressant de concevoir une ventilation nocturne. Suggestion à SURYA : mettre « Recommandé » quand il n'y a pas de VMC, ou une VMC simple flux, ou un débit trop bas, pour étudier son remplacement ou son installation.

*Précision en réponse.* Le point A3 ne porte pas sur le sens des statuts mais sur une case manquante de l'Excel : sans question sur le débit (BA-18), les règles qui vérifient le débit étaient ignorées. La suggestion est, elle, un vrai changement de méthode : aujourd'hui, pas de ventilation mécanique donne « Non recommandé » (VM-1), une VMC simple flux sans possibilité d'augmenter le débit aussi (VM-2), un débit trop bas « Sous réserve » (VM-10).

### A4. Valeurs pile sur un seuil, et valeurs nulles

**Bilan des retours : accord partiel.** Acquis : Arrondir les rapports avant comparaison ; traiter une valeur nulle comme une donnée invalide (« Sous réserve » avec un message). Reste à trancher : Seuil d'ombre de la cour (EX-AL) : 0,8 m² par enfant, ou arrondi à 1 m² (Claire).

**Réponse de SURYA (suivi des avis, 20/12/2026) :** pas de réponse. **Reste ouvert :** seuil d'ombre de la cour (0,8 m² par enfant ou 1 m²).

**Contexte.** Plusieurs règles comparent un rapport à un seuil : 2 vol/h (ventilation mécanique), ratio
0,15 (surface des baies), rapport 0,4 (brasseurs), 0,8 m² d'ombre par enfant (cour).

**Le problème, en deux parties.**

1. **Arithmétique des ordinateurs.** Un calcul comme 243 / 121,5 donne en interne 1,99999… et non 2 : la
   valeur pile sur le seuil passait du mauvais côté. Un tableur arrondit l'affichage ; le programme ne le
   faisait pas.
2. **Division par zéro.** Une surface, une hauteur, un diamètre ou un nombre de brasseurs égal à 0 rendait
   la règle « fausse » (dans l'Excel aussi), et la solution tombait sur la règle par défaut, souvent
   « Recommandé ».

**Exemples.** (1) Salle de 45 m² × 2,70 m avec 243 m³/h : exactement 2 vol/h, doit être « En place » ; l'outil
donnait « Sous réserve » avant correction. (2) Surface saisie « 0 » par erreur : la ventilation mécanique
ressortait « Recommandé ».

**Décision demandée.** Valider (1) l'arrondi des rapports avant comparaison, comme un tableur ; (2) qu'une
valeur nulle soit traitée comme une donnée invalide, donc « Sous réserve » avec un message à l'auditeur.

**Dans l'outil :** les deux corrections sont faites.

**Vincent (retour du 27/11/2026) :** rien à signaler ; à transmettre en l'état à SURYA.

**Claire (retour du 02/12/2026) :** « On parle de quoi ? » D'accord, et d'accord avec le reste. Le seuil de 0,8 m² d'ombre par enfant n'a pas d'intérêt à ce niveau de précision : l'arrondir à 1 m². Attention : « Sous réserve » veut dire que des études complémentaires sont à mener (sans doute par une maîtrise d'œuvre), pas qu'il y a une erreur de calcul.

*Précision en réponse.* A4 porte sur deux défauts techniques : (1) une valeur pile sur un seuil (exactement 2 vol/h, exactement 0,8 m² par enfant) tombait du mauvais côté à cause des arrondis de l'ordinateur ; (2) une surface ou un effectif saisi à 0 faisait conclure « Recommandé ». Le seuil de 0,8 m² est celui de la méthode SURYA (alerte EX-AL) : le passer à 1 m² est une décision de méthode, à demander à SURYA (il se règle aussi dans les Réglages de l'outil).

## B. Règles de la méthode SURYA à trancher

Dans ces cas, le libellé d'une règle (ce que la méthode veut dire) et sa formule dans l'Excel (ce qui est
calculé) ne disent pas la même chose, ou un cas n'est pas prévu. **Ce sont les décisions qui changent des
statuts.**

### B7. Une donnée manquante peut cacher une conclusion déjà certaine

**Décision de l'équipe ACTEE (24/12/2026) :** option 1, dans le sens de l'avis d'Amaury : on garde « Sous réserve » tant
qu'une réponse manque. Déjà appliqué dans l'outil. Point clos.

**Bilan des retours : à trancher.** Vincent n'a pas compris (point réécrit) ; Claire ne comprend pas non plus (« quel est l'impact ? ») ; Amaury : « si j'ai bien compris », garder (option 1). Non envoyé à SURYA : point non compris par Vincent et Claire, à réexpliquer en interne d'abord.

**Contexte.** Pour chaque solution, l'outil parcourt les règles **dans l'ordre**, comme une liste de
contrôle, et s'arrête à la première qui s'applique. Quand une question nécessaire à une règle n'a pas de
réponse, l'outil ne sait pas si cette règle s'applique : il s'arrête là et met « Sous réserve », sans regarder
les règles suivantes, même si l'une d'elles permettrait déjà de conclure.

**Exemple, pas à pas.** Protections horizontales (casquettes, avancées) d'une classe qui a deux murs au sud.
Sur le premier mur, l'auditeur n'a pas renseigné le débord ; sur le second, il a noté un débord « faible ».

1. Règle PH-1 : « débord **important** au-dessus des baies sud → En place ». Le débord du premier mur est
   inconnu : impossible de dire si PH-1 s'applique. L'outil s'arrête : **« Sous réserve »**, compléter le
   débord du premier mur.
2. La règle suivante, PH-2 : « débord **faible** au-dessus des baies sud → À optimiser », s'applique
   pourtant à coup sûr au second mur. Elle n'est pas lue.

**La question.** Faut-il afficher « Sous réserve » (on ne conclut pas tant qu'il manque une réponse), ou
« À optimiser » avec la mention « débord du premier mur à compléter » ?

**Options.**

1. **Garder** : on ne conclut jamais sur une hypothèse ; le compte rendu dit quoi compléter. C'est la règle
   du doute de la méthode (§ I.f).
2. **Sauter les règles incertaines** et retenir la première règle certaine, en signalant la donnée
   manquante : plus informatif, mais le statut peut changer quand la réponse arrive (ici, si le débord du
   premier mur est important, le statut devient « En place »).

**Recommandation :** option 1. Le cas ne se produit que si la saisie est incomplète, et l'étape Vérification
signale déjà les réponses manquantes.

**Dans l'outil :** option 1.

**Vincent (retour du 27/11/2026) :** point à réexpliquer : réécrit ci-dessus.

**Claire (retour du 02/12/2026) :** ne comprend pas : quel est l'impact ?

*Précision en réponse.* L'impact ne joue que lorsque la saisie est incomplète : l'outil affiche « Sous réserve » là où il pourrait déjà afficher un statut plus précis (« À optimiser » dans l'exemple). Dès que la réponse manquante est saisie, le statut juste apparaît. Il n'y a jamais d'erreur sur une saisie complète.

**Amaury (complément au retour de Vincent, 02/12/2026) :** si j'ai bien compris, plutôt garder (option 1), pour éviter les cas particuliers.

### B8. Protections verticales : fenêtres à fleur de façade sous un balcon

**Décision de l'équipe ACTEE (22/12/2026) :** on laisse la V3 telle quelle, sans changement dans l'outil (la baie au nu extérieur sous un débord reste sur PV-8). Point clos.

**Bilan des retours : à trancher.** Exemple jugé peu clair par Vincent et Amaury (réécrit) ; Claire : option 2, fixation à vérifier. Non envoyé à SURYA : point non compris par Vincent, à réexpliquer en interne d'abord.

**Vocabulaire.** La position d'une fenêtre dans l'épaisseur du mur (question MEX-04) :

- **en tunnel** ou **au nu intérieur** : la fenêtre est en retrait de la façade ; côté extérieur, il reste
  une embrasure (un « tableau ») dont la profondeur est relevée en MEX-05 ;
- **au nu extérieur** : la fenêtre est **à fleur de la façade**, sans embrasure côté extérieur. C'est
  fréquent sur les bâtiments récents, les façades isolées par l'extérieur et les murs-rideaux.

Le **débord** (MEX-07) est ce qui avance au-dessus de la fenêtre : balcon, coursive, casquette, débord de
toiture.

**Contexte.** Une protection verticale (store extérieur, brise-soleil orientable) se loge le plus souvent dans
l'embrasure, devant le vitrage : il faut au moins 16 cm de profondeur (PV-2). Une fenêtre à fleur de façade
n'a pas d'embrasure : sans débord au-dessus, rien ne permet de fixer ni d'abriter le store, d'où PV-1, « Non
recommandé ».

**Le problème.** Une fenêtre à fleur de façade **avec** un débord au-dessus n'est visée par aucune règle et
tombe sur la règle par défaut PV-8, « Recommandé », dont le libellé parle pourtant de « tunnel ou nu
intérieur, distance ≥ 16 cm », une autre situation.

**Exemple.** Une classe d'un bâtiment des années 2000 : fenêtres à fleur de façade, sous la coursive de
l'étage. Le store peut se fixer sous la coursive : la pose est plausible, mais elle n'est pas celle que décrit
la règle retenue.

**Options.** (1) Considérer que le débord permet de fixer le store : garder « Recommandé » et corriger le
libellé de PV-8 ; (2) écrire une règle dédiée, par exemple « Sous réserve : fixation sous le débord à
vérifier ».

**Recommandation :** option 2 (prudente), à confirmer par SURYA, qui connaît la mise en œuvre.

**Dans l'outil :** comme l'Excel (PV-8, « Recommandé »).

**Vincent (retour du 27/11/2026) :** situation difficile à visualiser : réécrite ci-dessus, avec le vocabulaire.

**Claire (retour du 02/12/2026) :** option 2 ; il faut tout de même vérifier, selon le modèle choisi et le débord, qu'on peut le fixer.

**Amaury (complément au retour de Vincent, 02/12/2026) :** l'exemple n'est pas clair.

*Précision en réponse, autrement dit.* Une fenêtre « au nu extérieur » est posée au ras du mur côté rue : il n'y a pas de renfoncement pour y loger un store. Si, en plus, rien ne dépasse au-dessus (ni balcon, ni casquette), on ne sait pas où fixer un store extérieur : « Non recommandé ». Le cas en question est le même type de fenêtre **mais avec un balcon ou une casquette juste au-dessus** : on pourrait peut-être fixer le store dessous. Aucune règle ne prévoit ce cas, et l'outil répond « Recommandé » par défaut. La question est : faut-il plutôt « Sous réserve » (fixation à vérifier) ?

### B9. Locaux en sous-sol

**Décision de l'équipe ACTEE (22/12/2026) :** règles inchangées (comme la V3). Aide ajoutée à la question L-09 : un rez-de-jardin ou un local de plain-pied côté jardin se saisit « RDC » (précision de SURYA du 20/12/2026) ; « Sous-sol » est réservé aux locaux enterrés ou semi-enterrés. **Fait.** Point clos, non renvoyé à l'équipe.

**Bilan des retours : à trancher.** Vincent demandait une nouvelle explication (faite) ; Claire propose de décrire les façades en rez-de-jardin et en sous-sol à partir du niveau -1. Non envoyé à SURYA : point non compris par Vincent, à réexpliquer en interne d'abord.

**Contexte.** Poser une protection extérieure sur une fenêtre en étage demande d'y accéder depuis
l'extérieur, avec une nacelle ou un échafaudage. Les règles PV-5 et PH-8 (« local hors RDC, façade sans accès
pour un moyen d'élévation ») et PH-6 (« local hors RDC, façade à l'alignement de la rue ») mettent donc
« Sous réserve » les locaux **hors rez-de-chaussée**.

**Le problème.** Le niveau du local (L-09) propose : Sous-sol, RDC, Étage intermédiaire, Dernier niveau, RDC
et dernier niveau. Pour ces trois règles, tout ce qui n'est pas « RDC » est traité comme un étage, **y compris
le sous-sol**. Or les fenêtres d'un local en sous-sol sont au niveau du sol, ou en dessous : on y accède sans
nacelle.

**Exemple.** École construite sur un terrain en pente : la salle de motricité, côté jardin, est au niveau
inférieur et saisie « Sous-sol ». Ses fenêtres donnent de plain-pied sur le jardin. Pourtant, si la façade
jardin est notée « sans accès pour une nacelle », ses protections solaires ressortent « Sous réserve » pour
un problème d'accès en hauteur qui n'existe pas.

**Options.** (1) Traiter le sous-sol comme le rez-de-chaussée pour ces trois règles ; (2) garder (l'auditeur
peut saisir « RDC » pour un rez-de-jardin).

**Recommandation :** option 1.

**Dans l'outil :** comme l'Excel.

**Vincent (retour du 27/11/2026) :** point à réexpliquer : réécrit ci-dessus.

**Claire (retour du 02/12/2026) :** cas particulier mais probablement fréquent. Proposition : pour un niveau -1 et en dessous, décrire combien de façades sont en rez-de-jardin et combien en sous-sol, et en tirer les préconisations.

### B10. Façades non décrites

**Bilan des retours : à trancher.** Vincent : option 2 (avertissement et texte explicatif) ; Claire : option 1 (façades obligatoires).

**Réponse de SURYA (suivi des avis, 20/12/2026) :** « question d'outil » : SURYA laisse le choix à l'équipe ACTEE. **Décision de l'équipe ACTEE (21/12/2026) :** option 2 (avertir sans bloquer), avec le texte demandé par Vincent : l'avertissement dit combien de solutions restent « Sous réserve » faute de données à cause de la façade. **Fait en 0.8.0.**

**Contexte.** Plusieurs règles (PV-5 à PV-7, PH-4, PH-6, PH-8 à PH-10, OA-4) lisent la description de la
façade du bâtiment qui a la même orientation que le mur du local (accès d'une nacelle, alignement sur la
rue, obstacles).

**Le problème.** Si cette façade n'est pas décrite, ces règles restent indéterminées (« Sous réserve »).

**Options.** (1) Rendre la description des façades citées **obligatoire** avant les documents ; (2) garder un
avertissement non bloquant.

**Recommandation :** option 2 : l'outil évite déjà l'oubli (voir ci-dessous) et le principe « avertir sans
bloquer » est décidé.

**Dans l'outil :** l'étape Façades vient après les locaux et les espaces ; les façades qu'ils citent sont
cochées d'office ; l'étape Vérification signale celles qui restent incomplètes.

**Vincent (retour du 27/11/2026) :** option 2, en ajoutant dans l'outil un texte qui explique pourquoi il faut compléter les façades (sinon les règles qui en dépendent restent « Sous réserve »).

**Claire (retour du 02/12/2026) :** option 1 (description des façades obligatoire).

## C. Points mineurs

À valider par écrit, sans débat en réunion. Proposition : envoyer ce tableau à SURYA après la réunion.

| N° | Constat | Proposition | Vincent (27/11/2026) | Claire (02/12/2026) |
|---|---|---|---|---|
| C1 | **B-07** (le bâtiment a-t-il un local de repli plus frais ?) n'alimente aucune règle et n'est pas marquée « info ». | La marquer « info », ou l'utiliser dans une règle. | L'utiliser pour poser la question d'une **pièce refuge** : recommandation éventuelle d'une solution active pour le bâtiment, ou information sur l'enjeu d'un lieu refuge à l'échelle de la commune plutôt que du bâtiment. | La marquer « info » et l'ajouter aux préconisations du pré-programme, dans une partie « usages » : local frais pouvant accueillir X enfants. |
| C3 | Libellé de la condition de CO-1 (voir ci-dessous). | Citer l'intitulé exact. | Point à réexpliquer : détaillé ci-dessous. | Pourquoi pas ; est-ce vraiment important ? |
| C6 | L'Excel limite à 10 locaux, 5 espaces et 4 murs par local ; l'outil n'a pas de limite de locaux ni d'espaces mais garde 4 murs. | Confirmer 4 murs au maximum. | Garder 4 murs, pour ne pas compliquer l'outil. | Ne pas limiter le nombre de locaux. 4 murs au maximum ? Quid des locaux particuliers avec de grandes façades traitées différemment (réfectoire d'un bâtiment biscornu) ? |

**Amaury (complément au retour de Vincent, 02/12/2026), sur C1 :** à une échelle encore plus grande, les intercommunalités ont parfois des bâtiments proches des écoles : pousser la commune à creuser le sujet. Amaury travaille avec une communauté de communes qui essaie d'innover sur ce point.

**Bilan des retours, C1 : à trancher.** Trois propositions différentes : pièce refuge (Vincent), « info » et usage au pré-programme (Claire), échelle intercommunale (Amaury).

**Réponse de SURYA (suivi des avis, 20/12/2026) :** « faire remarquer dans un rapport final la présence d'une pièce refuge ». **Décision de l'équipe ACTEE (21/12/2026) :** la pièce refuge est signalée seulement quand B-07 vaut « Oui », dans la synthèse du compte rendu (page 1) et en tête du pré-programme ; rien quand la réponse est « Non ». B-07 reste sans règle (aucun effet sur les statuts), comme dans la V3. **Fait en 0.7.1.** Pas de dimensionnement d'un rafraîchissement du local refuge (renvoyé par SURYA à la maîtrise d'œuvre).

**Bilan des retours, C3 : à trancher.** Vincent demandait une nouvelle explication (faite) ; Claire : « pourquoi pas, est-ce important ? ». Non envoyé à SURYA : point non compris par Vincent, à réexpliquer en interne d'abord.

**Bilan des retours, C6 : à trancher.** Vincent : garder 4 murs ; Claire s'interroge sur les grands locaux aux façades traitées différemment.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** « question d'outil ». **À trancher en interne.**

**Décision de l'équipe ACTEE (21/12/2026), C6 :** suivre Claire : 8 murs au plus par local, plusieurs murs pouvant avoir la même orientation ; nombre de locaux illimité. **Fait en 0.8.0.**

**C3 en détail.** La règle CO-1 vise les bureaux trop occupés. Dans l'Excel, sa condition est écrite :
« L-02 = Bureaux, Bureau, « Bureau, salle des maîtres, salle de réunion » ou « Bureau, salle des professeurs,
salle de réunion » ». Or la liste des types de local (L-02) ne propose qu'un seul de ces quatre intitulés :
« Bureau, salle des maîtres, salle de réunion ». Les trois autres sont des restes d'anciennes versions de la
liste. **Effet : aucun sur les résultats** (l'outil, comme l'Excel, reconnaît l'intitulé qui existe), mais la
condition est trompeuse pour qui relit la méthode. **Proposition :** ne citer que l'intitulé de la liste.

**Décision de l'équipe ACTEE (22/12/2026) :** point pour SURYA seulement (nettoyage du tableau) ; l'outil ne teste
déjà que l'intitulé de la liste. Signalé pour information dans le résumé des décisions (partie 5 bis).

---

## E. Questionnaire usagers

### E1. Matrice de correspondance et indicateur de cohérence (proposition)

**État au 22/12/2026 :** principe tranché par SURYA (aucun effet sur les statuts, matrice M-01 à M-22, intégrée en
0.7.0). Six choix d'interprétation sont demandés à SURYA (document « Questions à SURYA », E1-1 à E1-6) ; la
correspondance moment / orientation (M-01, M-16) et la définition d'une salle « plus chaude » (M-17) sont des choix de
l'équipe ACTEE, présentés pour information.

**Proposition complémentaire reçue le 10/12/2026 (Adam, ACTEE) :** une matrice **par local**, qui peut changer le
statut d'une solution dans des cas précis (effet borné : En place → À optimiser, Recommandé → Sous réserve ou À
optimiser), avec rattachement de chaque réponse à un local, agrégation par local et, pour l'anonymat, affichage des
seuls effets. Elle revient sur le choix d'une synthèse pour tout l'établissement (décisions de l'outil, dans
`docs/decisions_surya.md`) et touche E3 et E7. À trancher avec E1.

**Bilan des retours : à trancher.** Vincent : supprimer le minimum de 3 réponses ; Claire : ajouts M3 et M7, question sur ce minimum.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** colonne ajoutée au tableau des croisements : M1, M2, M4 « Oui » ; M3 « Oui, et/ou pas de
protection solaire à l'Est » ; M6 « surtout “à optimiser” » (au lieu de « En place ») ; M7 « “Sous réserve” » (au lieu
de « Recommandé ») ; pas d'avis sur M5 et M8. Le questionnaire V1.0 du 20/12/2026
(`reference/questionnaire_usagers_V1-0_2026-12-20.xlsx`) propose en outre **une nouvelle matrice** (M-01 à M-22),
décrite dans une note de proposition du 20/12/2026 (« Questionnaire confort estival : exploitation des réponses et lien
avec les préconisations de l'audit », version 1.0) : **le questionnaire ne modifie aucun statut** ; les réponses
produisent des confirmations, des points à vérifier, des alertes, des leviers d'usage et des informations ; pas de
nombre minimal de réponses (l'auditeur juge) ; résultats en effectifs (« 5 répondants sur 7 ») ; indicateur
« confirmé / écart à expliquer / non perçu » ; nouvelle question Q1-bis (bâtiment).

**Décision de l'équipe ACTEE (21/12/2026) :** les réponses au questionnaire ne changent pas les statuts. La
proposition par local du 10/12/2026, qui pouvait modifier des statuts, n'est pas retenue sous cette forme. **Fait en
0.7.0 :** matrice M-01 à M-22 de la note V1.0 intégrée (questions de contexte, effets, indicateur en clair), avec
Q1-bis et l'affichage en effectifs. Les choix d'interprétation (seuils par répondant que la note ne précise pas)
sont listés dans `docs/decisions_surya.md`, partie 6, pour validation par SURYA. Anonymat (E7) : Q1-bis n'est posée
que si l'école compte au moins deux bâtiments.

**Contexte.** Le questionnaire (§ I.a, 4e objectif) doit permettre de « vérifier l'adéquation entre
préconisations et ressenti grâce à une matrice de correspondance item / préconisation et à un indicateur de
cohérence », sans les définir. L'outil propose les définitions suivantes.

**Principe.** La synthèse est faite pour tout l'établissement (décision prise). Un ressenti est **signalé**
quand au moins **30 %** des répondants le déclarent. En dessous de **3 réponses**, rien n'est évalué. Chaque
ressenti signalé est rapproché des statuts de l'audit sur l'ensemble des locaux.

| Croisement | Ressenti des usagers (signalé si ≥ 30 %) | Solutions de l'audit rapprochées |
|---|---|---|
| M1 | Soleil direct souvent ou très souvent, et au moins assez gênant (Q8, Q9) | Protections solaires (verticales, horizontales, films, fenêtres de toit, vérandas) |
| M2 | Air lourd ou stagnant souvent ou très souvent (Q10) | Ventilation nocturne naturelle et mécanique, brasseurs d'air |
| M3 | Chaleur dès l'arrivée le matin ou toute la journée (Q22) | Ventilation nocturne (décharge de la chaleur stockée) |
| M4 | Chaleur l'après-midi ou toute la journée (Q22) | Protections solaires et toiture |
| M5 | Ambiance inconfortable à extrêmement inconfortable (Q5) | Toutes les solutions |
| M6 | Protections utilisées jamais ou rarement (Q12), ou jugées peu efficaces (Q15) | Protections relevées « En place » |
| M7 | Fenêtres ne pouvant pas rester ouvertes la nuit (Q18) | Ventilation naturelle nocturne « Recommandé » |
| M8 | Équipements de rafraîchissement déclarés (Q20) | Équipements relevés (BA-01, BA-02, BA-04, BA-05) |

**Résultat de chaque croisement :**

- **Cohérent** : ressenti signalé et au moins une solution correspondante préconisée, ou ni l'un ni l'autre ;
- **À vérifier** : ressenti signalé sans solution correspondante ; protection « En place » mais peu utilisée
  ou jugée peu efficace (M6) ; ventilation naturelle recommandée alors que les fenêtres ne peuvent pas rester
  ouvertes la nuit (M7) ; équipement déclaré par les usagers mais relevé nulle part (M8) ;
- **Non corroboré** : solution préconisée sans ressenti signalé. Ce n'est pas une incohérence : la solution
  reste valable, mais le ressenti ne la confirme pas ;
- **Non évaluable** : moins de 3 réponses, ou aucun local concerné.

**Indicateur de cohérence** = part des croisements évalués qui ne sont pas « À vérifier ».

**Exemple.** École type du Sud, 14 réponses fictives : 7 croisements évalués, 1 « À vérifier » (M7 : 71 % des
usagers disent que les fenêtres ne peuvent pas rester ouvertes la nuit, alors que la ventilation naturelle
nocturne est recommandée dans 2 locaux). Indicateur : 6 / 7 = 86 %. Le compte rendu en tire une piste : avant
de compter sur la ventilation nocturne, régler ce qui empêche d'ouvrir (sûreté, alarme, bruit).

**Décisions demandées.** Valider les 8 croisements, le seuil de 30 %, le minimum de 3 réponses, la définition
de l'indicateur et le sens de « Non corroboré ». Voir aussi F7 et F8.

**Vincent (retour du 27/11/2026) :** supprimer la règle « moins de 3 réponses » : dans un petit établissement, 2 répondants peuvent donner des réponses très pertinentes. Sinon, d'accord avec la matrice de correspondance.

**Claire (retour du 02/12/2026) :** d'accord, avec deux ajouts : M3 (chaleur dès le matin) à rapprocher aussi des protections solaires ; M7 (fenêtres fermées la nuit) avec la ventilation naturelle nocturne « Sous réserve » aussi. Question : pourquoi « Non évaluable » sous 3 réponses, puisque les réponses ne sont pas vraiment liées entre elles ?

*Précision en réponse.* Le seuil de 3 réponses protège deux choses : (1) la règle des 30 % n'a pas de sens sur une ou deux réponses (une seule réponse donne 0 % ou 100 %) ; (2) l'anonymat : avec une ou deux réponses, on reconnaît facilement qui a répondu. On peut le baisser si l'on accepte une synthèse indicative sur très peu de réponses.

### E3. Étage et orientation moins détaillés que la grille

**Bilan des retours : à trancher.** Vincent : Q2 « 3e étage ou plus », 4 orientations sans « Je ne sais pas », Q3 utile ? ; Claire : niveaux de sous-sol ; Amaury : plusieurs orientations pour un mur arrondi.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** Q2 : harmoniser les étages avec l'outil (sous-sol ou étage semi-enterré / RDC ou RDJ hors
plain-pied / étage intermédiaire / dernier étage ou plain-pied) ; Q3 : les 8 orientations sont nécessaires pour
l'outil, la question peut être supprimée du questionnaire. Questionnaire pour les adultes seulement (E6, tranché). Le
questionnaire V1.0 aligne Q2 sur L-09 et remplace Q3 par le moment d'ensoleillement. Questionnaire V1.0 repris dans
l'outil en 0.7.0 (avec E1).

Q2 propose « RDC / 1er étage / 2ème étage / etc. » ; l'outil propose RDC, 1er, 2e, 3e étage ou plus. Q3 ne
propose que 4 orientations (contre 8 dans la grille d'audit) et pas de « Je ne sais pas ». **Sans incidence
tant que la synthèse est faite pour tout l'établissement** ; à revoir si l'on rattache un jour les réponses
aux locaux. **Recommandation :** garder, ajouter « Je ne sais pas » à Q3.

**Vincent (retour du 27/11/2026) :** d'accord pour modifier Q2 (remplacer « etc. » par « 3e étage ou plus ») ; pas d'accord pour passer Q3 de 4 à 8 orientations, ni pour ajouter « Je ne sais pas ». Question : faut-il même garder Q3, et ne retenir que les éléments factuels de la visite ?

**Claire (retour du 02/12/2026) :** d'accord ; ajouter les niveaux -1, -2, -3… en précisant « sous-sol » ou « rez-de-jardin » par façade ? Ou trop complexe ? (Rejoint son avis sur B9.)

**Amaury (complément au retour de Vincent, 02/12/2026) :** comment peut-on ne pas connaître l'orientation d'une façade ? Pour une façade orientée de plusieurs côtés (mur arrondi), on pourrait indiquer plusieurs orientations pour un seul mur.

*Précision en réponse.* E3 porte sur le **questionnaire des usagers** (Q3 : « orientation de votre local »), rempli par un enseignant qui ne connaît pas toujours les points cardinaux, d'où l'idée d'un « Je ne sais pas ». L'idée du mur arrondi concerne, elle, la **grille de visite** (MEX-01 : un mur = une orientation aujourd'hui) : à noter comme évolution de la grille.

---

## F. Questions sur la méthode SURYA issues des campagnes de tests

L'outil se comporte comme l'Excel sur ces points (sauf F11) ; ils demandent une décision sur la méthode.

### F6. Vérandas et puits de lumière : vérifier la structure avant d'ajouter une protection (VV-AL)

**Bilan des retours : à trancher.** Vincent : pas d'accord, propose de ne pas retenir le point (lu comme portant sur des brasseurs ; point réécrit) ; Claire demande l'objectif. Non envoyé à SURYA : point non compris par Vincent, à réexpliquer en interne d'abord.

**Contexte.** Le bloc VV traite la protection solaire des **toitures vitrées** : vérandas, verrières, atriums,
puits de lumière. On y ajoute le plus souvent une protection extérieure (store, toile, film). L'alerte VV-AL
(« la tenue structurelle de la véranda ou de la verrière doit être étudiée ») rappelle qu'une structure vitrée
légère n'est pas forcément faite pour porter un store ou une toile, ni pour résister au vent qui s'y exerce.
**Il ne s'agit pas de brasseurs d'air.**

**Le problème.** VV-AL ne vise que les vérandas et verrières. Un atrium ou un puits de lumière, traités par le
même bloc VV, peuvent recevoir la même protection extérieure sans que l'alerte apparaisse.

**Exemple.** Atrium vitré au centre d'une école, très exposé l'été : la solution « store extérieur sur la
verrière de l'atrium » est proposée sans rappeler de vérifier que la structure peut le porter.

**Options.** (1) Étendre VV-AL aux atriums et puits de lumière ; (2) garder (les puits de lumière sont petits,
la charge ajoutée est faible).

**Recommandation :** option 1 pour les atriums ; option 2 acceptable pour les petits puits de lumière.

**Vincent (retour du 27/11/2026) :** pas d'accord : « je ne vois pas un brasseur d'air être installé sur un puits de lumière », propose de ne pas retenir ce point.

*Précision en réponse à Vincent.* Le point ne porte pas sur des brasseurs d'air : il a été réécrit ci-dessus (il s'agit de la structure qui porte une protection solaire) ; à réexaminer.

**Claire (retour du 02/12/2026) :** question : quel est l'objectif de vérifier la structure là où il y a un puits de lumière ?

*Précision en réponse.* Ce n'est pas le puits de lumière lui-même qui pose question, mais la **protection qu'on y ajoute** (store extérieur, toile tendue) : elle pèse et elle prend le vent, et une structure vitrée légère n'est pas toujours faite pour cela. Pour un petit puits de lumière, l'enjeu est faible ; pour un grand atrium vitré, il est réel.

### F8. Matrice usagers : équipements déclarés par les usagers (M8)

**Sans objet depuis la note de SURYA du 20/12/2026** (voir E1) : plus de seuil de 30 %, résultats en effectifs,
l'auditeur juge ; un ventilateur ou un climatiseur déclaré devient un « point à vérifier ». Point conservé pour
mémoire, à ne pas envoyer.

**Bilan des retours : à trancher.** Vincent demandait une nouvelle explication (faite) ; Claire : point non compris. Non envoyé à SURYA : point non compris par Vincent et Claire, à réexpliquer en interne d'abord.

**Contexte.** Le croisement M8 compare les équipements de rafraîchissement que les usagers disent avoir (Q20 :
ventilateur, climatiseur mobile…) avec ceux que l'auditeur a relevés dans les locaux (BA-01 à BA-05). Un
écart peut signaler un équipement oublié à la visite, ou un équipement personnel apporté par un enseignant.

**Le problème.** Les autres croisements ne retiennent un ressenti que s'il est déclaré par au moins **30 %** des
répondants. M8, lui, conclut « À vérifier » dès **un seul** usager.

**Exemple.** 20 réponses ; un enseignant indique avoir apporté son ventilateur de bureau ; aucun ventilateur
n'est relevé : M8 est « À vérifier », et l'indicateur de cohérence baisse pour un cas isolé.

**Recommandation :** appliquer aussi le seuil de 30 % à M8 ; citer les cas isolés dans le compte rendu à titre
d'information, sans les compter comme une incohérence.

**Vincent (retour du 27/11/2026) :** point à réexpliquer : réécrit ci-dessus.

**Claire (retour du 02/12/2026) :** point non compris.

*Précision en réponse, en une phrase.* Si **un seul** enseignant sur 20 dit qu'il a apporté son ventilateur, l'outil signale aujourd'hui une incohérence avec la visite ; la proposition est de ne la signaler que si au moins 30 % des répondants le disent, comme pour les autres questions.

### F10. Brasseurs existants : taille adaptée à la pièce, bornes incluses ou non ?

**Décision de l'équipe ACTEE (22/12/2026) :** clos, tranché par la V3 : BP-4 écrit « 0,2 < … < 0,4 » (limites exclues, pile sur la limite = « À optimiser ») et ajoute deux vérifications de distance (mur, entraxe). L'outil applique la V3.

**Correction du 24/12/2026 (version 0.9.0) :** la formule ci-dessous est celle du tableau. La méthode de SURYA (V02 et
V2.1) écrit diamètre ÷ **√(surface ÷ nombre)** ; l'outil applique maintenant cette formule. Dans l'exemple, le rapport
devient 1,20 ÷ √18 = 0,28 : conforme.

**Bilan des retours : à trancher.** Point non compris par Claire et Amaury, malgré la réécriture ; Amaury met en garde contre les ratios « brasseurs par m² ». Non envoyé à SURYA : point non compris par Vincent et Claire, à réexpliquer en interne d'abord.

**Contexte.** Quand des brasseurs d'air sont déjà installés, la règle BP-4 vérifie qu'ils sont bien
dimensionnés pour la pièce (« équation 1 » de la méthode, § III.a.i-4) : le diamètre des pales doit être
proportionné à la surface que chaque brasseur doit couvrir. Le calcul : diamètre ÷ (√surface ÷ nombre de
brasseurs), qui doit être **entre 0,2 et 0,4**. Hors de cet intervalle, les brasseurs sont « À optimiser »
(trop petits ou trop nombreux pour la pièce).

**Le problème.** Que faire quand le résultat tombe **pile** sur 0,2 ou 0,4 ? L'Excel exclut les bornes (pile sur
la borne = non conforme) ; l'image de l'équation dans le document de méthode ne permet pas de savoir si elles
sont incluses.

**Exemple.** 2 brasseurs de 1,20 m dans une classe de 36 m² : √36 = 6 ; 6 ÷ 2 = 3 ; 1,20 ÷ 3 = **0,4**
exactement. Avec l'Excel, « À optimiser » ; avec des bornes incluses, conforme.

**Enjeu :** faible (cas rare, pile sur la borne). **Proposition :** inclure les bornes (un dimensionnement pile
à la limite n'est pas un défaut), à confirmer par SURYA.

**Vincent (retour du 27/11/2026) :** point à réexpliquer : réécrit ci-dessus.

**Claire (retour du 02/12/2026) :** point non compris.

*Précision en réponse, en une phrase.* Pour des brasseurs déjà installés, l'outil vérifie que leur taille est adaptée à la pièce par un rapport qui doit être compris entre 0,2 et 0,4 ; la seule question est : un rapport **exactement** égal à 0,2 ou à 0,4 est-il acceptable ? (Enjeu très faible.)

**Amaury (complément au retour de Vincent, 02/12/2026) :** pas trop compris non plus ; attention aux ratios « nombre de brasseurs par m² », c'est une mauvaise approche.

---

## G. Compte rendu orienté décision (propositions de l'outil)

Le compte rendu complet commence par cinq parties courtes pensées pour la décision : synthèse en une page,
bâtiment et plan simplifié, ressenti des usagers, pistes d'action dans l'ordre de mise en œuvre, ce qu'il
reste à lever avant de consulter. Le détail (statuts, plan d'action par local, fiches, seuils) passe en
annexes. Les choix ci-dessous sont des propositions de l'outil, absentes de la méthode.

### G1. Ordre de mise en œuvre en trois étapes

**Bilan des retours : à trancher.** Vincent : pas d'avis ; Claire : pas d'accord (pas de planning) ; Amaury : pas d'ordre de priorité.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** pas de réponse.

**Décision de l'équipe ACTEE (21/12/2026) :** pas d'ordre de priorité. Le compte rendu garde des catégories (par type d'action, dans l'ordre de la démarche), sans étapes ni « dès maintenant ». **Fait en 0.8.1.** Le texte ci-dessous décrit l'ancienne proposition.

**Contexte.** La méthode classe des solutions par lieu ; elle ne dit pas par quoi commencer. Les élus
demandent un ordre.

| Étape | Contenu | Solutions |
|---|---|---|
| 1. Dès maintenant | Usages, réglages et remise en état : par l'exploitant ou en régie, coût nul ou faible, effet dès l'été qui vient | Occupation, équipements (extinction, déplacement) ; ventilation naturelle nocturne sans grilles à poser (consignes d'ouverture) ; ventilation mécanique nocturne (programmation) ; tout équipement « À optimiser » déjà présent : brasseurs, protections solaires, protections des fenêtres de toit et vérandas (réparer, régler, remettre en service) |
| 2. Petits travaux | Équipements légers sans intervention sur la structure : consultation simple, pendant les vacances d'été | Brasseurs d'air (pose), films solaires, éclairage LED, protections des fenêtres de toit, ventilation naturelle avec grilles ou ventelles à poser, ombrage autoportant ou végétal de la cour |
| 3. Travaux sur le bâtiment | Enveloppe, toiture, structures : à programmer, souvent avec une maîtrise d'œuvre | Protections verticales et horizontales (pose), vérandas et verrières, toiture, ombrage adossé, adaptation du préau |

Une solution « à valider » garde l'étape qu'elle aurait une fois validée. Dans chaque étape, les solutions sont
classées par nombre de personnes concernées. Voir aussi G4 : l'étape est bornée par le niveau d'accompagnement.

**Exemple.** École type du Sud : étape 1, occupation et équipements (réorganiser, éteindre) ; étape 2, films
solaires dans 6 locaux, brasseurs d'air, ventilation nocturne avec grilles à poser, éclairage LED, ombrage de
la cour ; étape 3, protections extérieures, toiture-terrasse, ombrage adossé et préau.

**Décisions demandées.** (1) Le classement de chaque solution, notamment les plantations (étape 2, mais effet
sur plusieurs années : à lancer tôt ?) et les stores extérieurs (étape 3, ou étape 2 s'ils se posent sans
maîtrise d'œuvre ?) ; (2) le critère de classement dans une étape : effectif seul, ou aussi la sensibilité du
public (maternelle, dortoir), l'exposition (dernier niveau, plein sud) et le ressenti des usagers ; (3) l'ajout
d'ordres de grandeur de coût et d'efficacité, qui permettraient une vraie priorisation.

**Vincent (retour du 27/11/2026) :** pas d'avis.

**Claire (retour du 02/12/2026) :** **pas d'accord.** Un pré-programme est proposé dans le kit post-diagnostic, qui prendra la suite pour l'analyser. Des petits travaux pourraient être intégrés à un projet plus global, si le sujet est mis en avant, et réduire les coûts d'études, de fournisseurs et de main-d'œuvre. Faire un planning risque de mal orienter le maître d'ouvrage. Classer par catégories reste intéressant.

**Amaury (complément au retour de Vincent, 02/12/2026) :** on arrive aux limites de l'étude : le plan d'action dépend un peu de la technique, mais de beaucoup d'autres déterminants qui ne sont pas relevés pendant la visite. Position actuelle : ne pas prendre position sur un ordre de priorité (elle peut évoluer). Exemple : « dès maintenant : usages, réglages… coût nul ou faible » ; or changer des usages est bien plus long et difficile que d'installer un brasseur d'air.

### G2. Solutions principales de la synthèse

**Bilan des retours : à trancher.** Vincent : pas d'avis ; Claire : point non compris. Non envoyé à SURYA : point non compris par Claire, à réexpliquer en interne d'abord.

La page 1 retient les 7 couples « solution × étape » qui concernent le plus de personnes, rangés par étape,
puis 3 solutions à valider, en citant pour chacune les 3 lieux les plus fréquentés. **À valider** (on peut
aussi choisir 5 ou 10).

**Vincent (retour du 27/11/2026) :** pas d'avis.

**Claire (retour du 02/12/2026) :** point non compris.

*Précision en réponse, en une phrase.* La première page du compte rendu ne cite pas toutes les solutions : elle en retient 7 (celles qui concernent le plus d'élèves et d'adultes) et 3 « à valider », avec pour chacune les 3 locaux les plus fréquentés ; la question est de savoir si ce choix (7 et 3) convient.

### G3. Plan simplifié

**Bilan des retours : à trancher.** Vincent : pas d'avis ; Claire : d'accord, avec des ajouts ; Amaury : risque de requalification en mission de maîtrise d'œuvre.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** « c'est une proposition très intéressante mais comment est-elle mise en place ? J'ai des doutes sur le fait qu'on arrive à le faire pour tous les bâtiments. » **Reste ouvert :** répondre sur la mise en place (schéma de principe calculé à partir des surfaces, sans plan réel) et décider s'il est gardé.

**Décision de l'équipe ACTEE (21/12/2026) :** gardé et enrichi avec les idées de Claire (protections extérieures, baies fixes, VMC). Il sert à visualiser et ne correspond en aucun cas à une mission de maîtrise d'œuvre : il est présenté comme une « aide de lecture, sans valeur de plan ». **Fait en 0.8.0.** À répondre à SURYA : il est calculé à partir des données saisies (niveau, surface, orientation des murs), donc possible pour tous les bâtiments.

Schéma de principe, sans géométrie réelle : une ligne par niveau, une boîte par local de largeur
proportionnelle à la surface, couleur selon le nombre de solutions à engager, trait orange sur les côtés qui
ont des baies (N en haut, S en bas, E à droite, O à gauche), disque orange en cas d'alerte maîtrise d'œuvre ;
les espaces extérieurs forment la dernière ligne. Un plan réel demanderait la position des locaux ou l'import
d'un plan de l'établissement. **À valider** ; visible page 3 du compte rendu de l'école type du Sud.

**Vincent (retour du 27/11/2026) :** pas d'avis.

**Claire (retour du 02/12/2026) :** d'accord, intéressant ; on pourrait même y faire figurer les baies ouvrantes ou non, la présence d'une bouche d'extraction de VMC dans le local, les protections solaires présentes et sur quelles baies, etc.

**Amaury (complément au retour de Vincent, 02/12/2026) :** ne comprend pas bien : s'agit-il d'ajouter au compte rendu un schéma de principe, ou de modifier ce que propose la méthode ? Attention : un schéma de principe pourrait être qualifié après coup de mission de maîtrise d'œuvre.

*Précision en réponse.* G3 décrit le « plan simplifié » que l'outil ajoute **déjà** au compte rendu (page 3) : des boîtes par niveau, sans plan réel ni dimensions, qui servent seulement à situer les locaux et leurs solutions. Il n'est pas dans la méthode SURYA. La remarque sur le risque de requalification en mission de maîtrise d'œuvre est un argument pour le retirer ou le présenter explicitement comme une simple aide de lecture.

### G4. Même étape dans le compte rendu et dans le pré-programme (campagne n° 2)

**Bilan des retours : à trancher.** Vincent : pas d'avis ; Claire : option 1, sans phasage.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** pas de réponse.

**Décision de l'équipe ACTEE (21/12/2026) :** sans objet pour le compte rendu depuis G1 (plus d'étapes, 0.8.1). Reste, côté passage en travaux (mis de côté), la cohérence des horizons du pré-programme.

**Le problème.** Une même action était placée à l'étape 1 « Dès maintenant » dans le compte rendu et à
l'horizon 2 ou 3 dans le pré-programme du passage en travaux (60 saisies aléatoires sur 150). Les deux
documents vont aux mêmes élus.

**Exemple.** Brasseurs présents mais hors service sous un faux plafond : « remise en état », étape 1, dans le
compte rendu ; mais le faux plafond oblige à vérifier l'ancrage (niveau B, consultation d'un professionnel)
dans le pré-programme.

**Options.** (1) Borner l'étape du compte rendu par le niveau d'accompagnement : consultation (B) → étape 2 au
moins, maîtrise d'œuvre (C) → étape 3 ; (2) garder l'étape 1 dans le compte rendu et expliquer le décalage
dans le pré-programme.

**Recommandation :** option 1 (une seule étape pour une même action).

**Dans l'outil (depuis le 27/11/2026, proposition) :** option 1.

**Vincent (retour du 27/11/2026) :** pas d'avis.

**Claire (retour du 02/12/2026) :** option 1 ; mais le compte rendu donne les informations sans aucun phasage, et le pré-programme non plus si possible.

### G5. Chiffres de la synthèse (campagne n° 2)

**Décision de l'équipe ACTEE (22/12/2026) :** option 1 (« dans au moins un lieu »), déjà appliquée par l'outil.

**Bilan des retours : à trancher.** Vincent : pas d'avis ; Claire : point non compris. Non envoyé à SURYA : point non compris par Claire, à réexpliquer en interne d'abord.

**Le problème.** Sur l'école type du Sud, la synthèse annonçait « 7 solutions à engager » et « 8 solutions à
valider », mais trois solutions sont dans les deux (à engager dans un local, à valider dans un autre). Un
lecteur peut additionner 15, alors que 12 solutions existent.

**Options.** (1) Préciser « dans au moins un lieu » ; (2) compter des couples « solution × lieu » (plus
grands nombres, mais additionnables).

**Dans l'outil (depuis le 27/11/2026, proposition) :** option 1.

**Vincent (retour du 27/11/2026) :** pas d'avis.

**Claire (retour du 02/12/2026) :** point non compris.

*Précision en réponse, en une phrase.* La synthèse affichait « 7 solutions à engager » et « 8 à valider », ce qui laisse croire à 15 solutions alors qu'il n'y en a que 12 (certaines sont à engager dans un local et à valider dans un autre) ; la proposition est d'écrire « dans au moins un lieu » pour éviter l'addition.

---

## H. Passage en travaux (campagne n° 2)

**Mis de côté le 21/12/2026** : l'équipe se concentre d'abord sur le diagnostic ; H1, H2 et le volet
pré-programme de G4 seront repris avec le passage en travaux.

### H1. Visa du pré-programme

**Bilan des retours : à trancher.** Ni Vincent ni Claire n'ont d'avis.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** pas de réponse (point ACTEE).

**Le problème.** Le pré-programme passe au statut « validé » dès que quatre champs texte sont remplis
(auditeur, date de revue, visa, date du visa). Rien n'empêche l'auditeur de viser son propre travail, ni de
saisir une date mal formée.

**Décision demandée.** Qui vise (un chargé de mission ACTEE, un référent de la collectivité ?) ; avec les
comptes de l'outil, le visa pourrait être rattaché au compte de la personne qui vise.

**Dans l'outil :** inchangé pour la maquette.

**Vincent (retour du 27/11/2026) :** pas d'avis.

**Claire (retour du 02/12/2026) :** d'accord, pas d'avis.

### H2. Rappel réglementaire des seuils de procédure

**Bilan des retours : à trancher.** Vincent : pas d'avis ; Claire : d'accord.

**Réponse de SURYA (suivi des avis, 20/12/2026) :** pas de réponse (point ACTEE).

Le pré-programme et le plan d'action rappellent que les travaux de moins de 100 000 € HT et les études ou la
maîtrise d'œuvre de moins de 60 000 € HT sont dispensés de procédure de publicité et de mise en concurrence
(décret n° 2025-1386). Ce rappel n'a pas été vérifié par les tests. **À faire :** relecture par un juriste
avant toute diffusion.

**Vincent (retour du 27/11/2026) :** pas d'avis.

**Claire (retour du 02/12/2026) :** d'accord.

---

## I. Règles V3 : choix de l'outil et points à signaler à SURYA

L'outil applique depuis la version 0.6.0 le tableau « Entrants et règles » V3 (version 0.3 du 19/12/2026, modifiée
le 20/12/2026 ; 154 règles) et la méthode v02. Là où le tableau laisse un cas ouvert, l'outil a fait un choix,
signalé ci-dessous. **À envoyer à SURYA** pour validation. Depuis la version 0.9.0, la méthode V2.1 du 24/12/2026
prévaut sur le tableau (BP-4, PV-15 supprimée, alerte VM-AL, OC-5) ; elle ne répond pas aux questions I1, I2 et I7.

### I1. Ventilation naturelle d'un local mono-orienté (VN-10)

La V3 classe « Non recommandé » un local dont les ouvrants sont sur une seule orientation, à moins de 1,5 m de
hauteur (VN-10, nouvelle règle VN-12 au-delà de 1,5 m). L'accord d'équipe B1 disait « Sous réserve ». **L'outil suit
la V3.** À confirmer, et à préciser : la hauteur MEX-41 est-elle celle de l'ouvrant ou de son point haut au-dessus du
sol (remarque ouverte dans le tableau) ?

### I2. Films solaires au nord (PV-10, FS)

SURYA indique que les films sont pertinents au nord (soleil du matin et du soir en été). Or, pour un local qui n'a
que des baies au nord, la condition de PV-10 (« toutes les baies exposées E, SE, S, SO, O ont un store extérieur… »)
serait vraie par vacuité : PV « En place », donc films « Non recommandé » (FS-5). **Choix de l'outil :** PV-10 et
PV-13 exigent au moins une baie exposée ; le local au nord seul tombe sur la règle par défaut. La question des films au
nord reste entière : FS-3 n'est « Recommandé » que si PV et PH sont « Non recommandé ».

### I3. Films « en dernier recours » : les « Sous réserve » ne sont pas repris (F12)

La V3 ne retient comme « protection extérieure impossible » que PV et PH « Non recommandé ». Les cas « Sous réserve »
(patrimoine, accès, isolation par l'extérieur), proposés dans F12, ne sont pas repris. L'outil suit la V3.

**Décision de l'équipe ACTEE (22/12/2026) :** on applique la V3 ; F12 est considéré comme tranché par SURYA. Rien à
lui demander.

### I4. Toitures multiples : ordre « le plus défavorable » (B3)

L'ordre donné (sous réserve, recommandé, à optimiser, en place) ne cite ni « Non recommandé » ni « Non concerné ».
Les blocs de toiture ne produisent pas ces statuts : sans effet aujourd'hui. Dans l'outil, la toiture 1 reste décrite
dans le bâtiment, les suivantes dans des onglets « Toiture 2 », « Toiture 3 »… ; le détail par toiture est dans les
fiches (blocs « TT·2 », « CP·2 »…).

### I5. Amiante : quatre règles qui se recoupent (AM-AL, PR-AL3, TT-4, CP-6)

L'alerte générale AM-AL (bâtiment d'avant 1997 sans confirmation, B-34) recoupe PR-AL3 (préau en fibrociment),
TT-4 (toiture en fibrociment ou suspicion B-32) et CP-6 (matériaux suspects en combles). **Choix de l'outil :** AM-AL
est affichée une fois, comme alerte du bâtiment (étape Vérification, documents, tableau des alertes « tout le
bâtiment »), et non recopiée sur chaque solution. TT-4 utilise l'âge du bâtiment, pas celui de la couverture
(remarque ouverte dans le tableau). Faut-il garder les quatre ?

**Décision de l'équipe ACTEE (22/12/2026) :** on garde tel quel (AM-AL affichée une fois pour le bâtiment, les trois
autres règles pour les cas précis). Rien à demander à SURYA.

### I6. Ancienneté de l'isolant « Non connue » (B-31, B-33)

« Non connue » est traitée comme une donnée manquante : la toiture passe « Sous réserve » faute de donnée. Le
tableau ne le précise pas.

**Décision de l'équipe ACTEE (22/12/2026) :** on garde (règle du doute : on ne suppose pas un isolant de plus de
10 ans) ; SURYA en est informée dans le résumé des décisions.

### I7. Ordre de lecture : colonne « N° » et numéros des codes

Les règles sont lues dans l'ordre de la colonne « N° », qui diffère souvent des numéros (VM-7 lue en premier,
TT-4 après TT-2, CP-4 avant CP-2, FT-5 avant FT-2, OC-4 avant OC-2…). Conséquence notable : une toiture « En place »
(TT-2) n'est jamais signalée pour l'amiante par TT-4 ; une ventilation mécanique au débit inconnu est « Sous réserve »
par VM-7 avant VM-9. Par ailleurs, la colonne « Questions » de VM-7 ne cite pas B-09, B-15, B-11 ni BA-15, dont dépend
l'affichage de ses questions. Le PDF de la méthode v02 garde des restes de numérotation (« 12.13. ») dans le bloc PV.

**Décision de l'équipe ACTEE (22/12/2026) :** l'outil complète lui-même la liste des questions de VM-7 (« Questions à
compléter » cite B-09, BA-15, B-15, B-11) ; la coquille du PDF n'est pas signalée. **Demandés à SURYA** (document
« Questions à SURYA ») : TT-4 après TT-2 et VM-9 après VM-7, ordre voulu ou à corriger.

### I8. Changements de la V3 non annoncés dans le suivi des avis

Pour mémoire, la V3 contient aussi : les protections extérieures par mur (MEX-38 à MEX-40, règles PV-9 à PV-15, qui
traitent F13) ; la procédure d'ouverture nocturne (VN-11, B-29) et l'alerte VN-AL3 ; le bloc VVE « Ventilation des
vérandas et verrières » (qui remplace VV-4 et VV-8) ; la suppression de FT-7 et FT-AL ; des statuts modifiés (TT-1
« Recommandé », PV-1 « Sous réserve », PR-7 « Recommandé », OA-9 et OC-4 « Non recommandé », VM-11 « À optimiser ») ;
des règles « Non concerné » (PV-9, PH-12, FS-4, OA-12, OC-7) ; la définition des débords (méthode v02) ; bac acier et
fibrociment séparés ; MEX-27 (ex-MEX-25b) ; deux motifs de « Sous réserve » (vérification ou donnée manquante) ;
alertes typées dans la méthode (réponse à D1). BA-18 figure dans la V3 (A3) ; BA-15 n'y figure pas. Tout est appliqué
dans l'outil.
