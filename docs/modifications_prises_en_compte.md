# Modifications prises en compte — outil de la méthode SURYA

Document pour l'équipe ACTEE et SURYA Ingénierie, 24/12/2026. Outil en ligne : version 0.9.0.

Ce document liste ce qui a changé dans l'outil, par rapport à sa version initiale (règles de l'Excel du
27/10/2026), à la suite des points à trancher, **qu'ils aient été tranchés par
SURYA (réponses du 20/12/2026) ou par l'équipe ACTEE** (décisions des 16, 21 et 22/12/2026). Tout est en ligne.
Les points encore ouverts sont dans le document « Questions à SURYA ». Le détail de chaque point est dans « Points
à trancher » et dans le « Résumé des décisions ».

**Origine** : *SURYA* = réponse de SURYA ou règles V3 ; *ACTEE* = décision de l'équipe ACTEE.

## 1. Référentiel appliqué

- Règles « Entrants et règles » **V3** (version du 20/12/2026), mises à jour selon la **méthode V2.1** du 24/12/2026 (154 règles et alertes), lues dans l'ordre de la colonne « N° ». Les audits déjà enregistrés sont convertis à leur ouverture. *(SURYA)*
- Questionnaire usagers **V1.0** et matrice de correspondance **M-01 à M-22** de la note du 20/12/2026. *(SURYA)*
- L'Excel de calcul V1-2 ne sert plus qu'aux tests de non-régression. *(SURYA (D1))*

## 2. Règles et statuts

- **A1** — Les murs 2, 3 et 4 sont lus correctement (références erronées dans l'Excel). *(ACTEE)*
- **A3** — Question BA-18 (débit de ventilation, m³/h) ajoutée ; « Sous réserve » si le débit est inconnu. *(ACTEE)*
- **A4** — Rapports arrondis avant comparaison à un seuil (2 vol/h pile = conforme) ; une valeur nulle est une donnée invalide (« Sous réserve » avec un message). *(ACTEE)*
- **B1** — Ventilation nocturne : orientations distinctes exigées ; VN-10 à VN-12 selon la hauteur des ouvrants (MEX-41). *(SURYA)*
- **B2, F3** — Toiture sans règle applicable ou type non renseigné : « Sous réserve », configuration à examiner. *(ACTEE)*
- **B3** — Plusieurs toitures décrites ; statut le plus défavorable retenu. *(SURYA)*
- **B4** — Seuils d'isolant conservés ; isolant trop mince, de plus de 10 ans ou en mauvais état : « À optimiser ». Ancienneté « Non connue » : donnée manquante (I6). *(SURYA, ACTEE)*
- **B5** — Fenêtres de toit et verrières décrites par deux séries de questions distinctes. *(ACTEE)*
- **B11** — Ombrage adossé : alerte rapprochée des protections par orientation. *(SURYA)*
- **B12** — Règles d'occupation conservées, statut « À optimiser ». *(SURYA)*
- **D4** — Réfrigérateurs ajoutés aux apports internes. *(SURYA)*
- **F1** — Ventilation mécanique : ordre de lecture de la V3 (voir I7, en attente). *(SURYA)*
- **F2** — Règles « aucune baie » appliquées. *(ACTEE)*
- **F9, F11, I5** — Alerte générale amiante (AM-AL) dès que le bâtiment n'est pas d'après 1997 sans repérage confirmé (B-34) ; affichée une fois pour le bâtiment. *(SURYA, ACTEE)*
- **F12, I3** — Films solaires : seuls PV et PH « Non recommandé » ouvrent les films (FS-5). *(SURYA)*
- **F13** — Protections solaires décrites mur par mur (MEX-38 à MEX-40, PV-9 à PV-14). *(SURYA)*
- **V2.1, PV-15** — Règle supprimée : une protection dont l'état n'est pas évalué suit PV-13 et PV-14 (volets seuls : « À optimiser » ; sinon « Sous réserve », donnée manquante). *(SURYA)*
- **V2.1, BP-4** — Équation des brasseurs existants corrigée : diamètre ÷ √(surface ÷ nombre). Le tableau V3 donnait un résultat faux à partir de deux brasseurs. *(SURYA)*
- **F10** — Brasseurs existants : limites de l'équation exclues, distances au mur et entre brasseurs vérifiées. *(SURYA)*
- **I2** — Local aux seules baies nord : PV-10 n'est plus « En place » par défaut. *(ACTEE)*
- **Autres V3** — Procédure d'ouverture nocturne (B-29, VN-11, VN-AL3) ; bloc VVE ; définition des débords ; bac acier et fibrociment séparés ; suppression de FT-7, FT-AL, VV-4, VV-8. *(SURYA)*

## 3. Alertes

- **V2.1** — Alerte VM-AL : sans ventilation mécanique, étudier l'installation d'un système. OC-5 vise aussi le gestionnaire. *(SURYA)*
- **B13** — Toutes les alertes sont restituées et typées (AL maîtrise d'œuvre, VA validation ponctuelle) ; BR-AL seulement si les brasseurs sont envisagés. *(ACTEE)*
- **F4** — OA-AL2 et OA-AL3 aussi quand la réserve vient d'une donnée manquante. *(ACTEE)*
- **F5** — EX-AL « à vérifier » quand l'effectif ou la surface d'ombre manque. *(ACTEE)*

## 4. Saisie

- **B6** — « Aucun » exclusif dans les questions à choix multiples. *(ACTEE)*
- **B9** — Aide sur le niveau du local : un rez-de-jardin se saisit « RDC ». Règles inchangées. *(ACTEE)*
- **B10** — Façades non obligatoires ; avertissement chiffré (« Façade S non décrite : 6 solutions restent Sous réserve… »). *(ACTEE)*
- **C2, C4, D3** — Libellés corrigés (MEX-17, MEX-25 / MEX-27, CO-1 sans « en continu »). *(ACTEE, SURYA)*
- **C6** — Jusqu'à 8 murs par local (grands locaux, murs de même orientation traités différemment). *(ACTEE)*
- **D5** — Une question laissée vide vaut « Non évalué » (règle du doute). *(ACTEE)*
- **Terrain** — E-32, MEX-34 et MEX-35 reformulées ; B-SURF (surface du bâtiment) et L-02-P (préciser « Autre ») ajoutées ; contrôles de cohérence (locaux identiques, cour sans ombre avec un préau). *(ACTEE)*
- **Parcours** — Un seul parcours « Pré-faisabilité » : obligatoire = école, bâtiment, locaux, espaces extérieurs, façades ; le reste est facultatif. *(ACTEE)*

## 5. Compte rendu

- **C1** — Pièce refuge signalée dans la synthèse et le pré-programme quand B-07 = « Oui ». *(ACTEE, SURYA)*
- **G1** — **Pas d'ordre de priorité** : solutions regroupées par type d'action, sans étapes ni « dès maintenant » ; le choix et le calendrier reviennent au maître d'ouvrage. *(ACTEE)*
- **G3** — Plan simplifié enrichi (protections extérieures, baies fixes, VMC), présenté comme « aide de lecture, sans valeur de plan » ; découpé par niveau pour les grands établissements. *(ACTEE)*
- **G5** — Chiffres de la page 1 « dans au moins un lieu ». *(ACTEE)*
- **V2.1** — Définition de chaque solution affichée à l'étape Vérification. *(SURYA)*
- **Lecture** — « Alertes usagers » distinguées des alertes maîtrise d'œuvre ; écarts usagers cités dans les points de vigilance ; EX-AL et PR-AL4 regroupées ; justifications jamais tronquées. *(ACTEE)*

## 6. Questionnaire usagers

- **E1** — Les réponses **ne modifient aucun statut** ; pas de nombre minimal de réponses ; résultats en effectifs ; matrice M-01 à M-22 (Confirmé, Écart à expliquer, Non perçu, Non évaluable) et ses effets. Six choix d'interprétation en attente. *(SURYA)*
- **E2, E4, E5** — Question libre Q24 ; questions conditionnelles ; Q20 en choix multiple. *(ACTEE)*
- **E3** — Niveaux et orientations repris du questionnaire V1.0 ; Q1-bis (bâtiment) si plusieurs bâtiments. *(SURYA)*
- **E6** — Questionnaire réservé aux adultes. *(SURYA)*
- **Questionnaire en ligne** — Au plus 600 réponses par école (au lieu de 2 000) et 60 par 10 minutes, limites exactes même si des personnes répondent en même temps. *(ACTEE)*
- **Affichage** — État de référence ISO 10551 (Q4 à Q7), avis par partie de l'école, « Confirmé par les usagers » sur les solutions, base statistique anonyme. *(SURYA, ACTEE)*

## 7. Décidé sans changement dans l'outil

- **A3** : « Non recommandé » sans VMC gardé, comme dans la V2.1, qui ajoute l'alerte VM-AL.
- **B7** : une réponse manquante donne « Sous réserve », sans lire les règles suivantes.
- **B8** : baie au nu extérieur sous un débord : la V3 est gardée.
- **C3** : l'outil teste déjà le seul intitulé de bureau de la liste ; SURYA nettoiera la condition de CO-1.
- **C7** : « Non évalué » réservé à F-05.
- **T21, T22, T26, T29** (retours du terrain) : non retenus.
- **H1, H2** (passage en travaux) : mis de côté.
