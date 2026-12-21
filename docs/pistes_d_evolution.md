# Pistes d'évolution de l'outil (retours à prendre en compte)

Liste des modifications envisagées à partir des retours reçus. Sauf mention « fait », rien n'est encore appliqué :
chaque piste attend une décision (réunions « points à trancher ») ou une priorisation. Mise à jour du 11/12/2026.

Légende de l'effort : **faible** (libellé, texte, réglage), **moyen** (nouvelle question ou nouvel écran),
**fort** (changement de modèle de saisie ou de la méthode).

## 1. Avis sur les points à trancher, à appliquer après validation en réunion

Premiers retours du 27/11/2026, détaillés dans `docs/points_a_trancher.md`.

**Appliqué en version 0.4.0 (15/12/2026)** : B1, B5, B6, B13, C4, D3, F1, F3, F4, F5, E4, E5 et F7 (seuil
provisoire). Voir `CHANGES.md`. Restent ouverts : B3, B10, C1, C2, C3, D4, F8, F12.

| Point | Modification envisagée | Effort |
|---|---|---|
| B1 | VN-7 : compter les orientations distinctes ; un local mono-orienté passe en « Sous réserve » (VN-10) | faible |
| B3 | Décrire la toiture par local (et non plus pour tout le bâtiment) | fort |
| B5 | Dédoubler MEX-16, MEX-18, MEX-19 (fenêtres de toit / verrières) | moyen |
| B6 | Rendre « Aucun » exclusif dans les choix multiples | faible |
| B10 | Texte explicatif à l'étape Façades : sans elles, les règles qui en dépendent restent « Sous réserve » | faible |
| B13 | N'afficher BR-AL que si les brasseurs sont envisagés | faible |
| C1 | Utiliser B-07 (local de repli) pour poser la question d'une pièce refuge (bâtiment ou commune) | moyen |
| C2, C3, C4 | Libellés MEX-17 et CO-1 ; renommer MEX-25-a et MEX-25-b | faible |
| D3 | Retirer « en continu » du libellé de CO-1 | faible |
| D4 | Ajouter « Réfrigérateurs » à L-10 | faible |
| F1 | Placer VM-9 avant VM-7 (à tester, avis SURYA) | faible |
| F4, F5 | Déclencher les alertes OA-AL et EX-AL même quand le statut vient d'une donnée manquante | faible |
| F7 | Garde-fous de la matrice usagers pour un audit incomplet | moyen |
| F8 | Seuil de 30 % pour le croisement M8 | faible |
| F12 | Films solaires en dernier recours : FS-3 « Recommandé » seulement si aucune protection extérieure n'est possible (retour de Claire du 02/12/2026, à écrire avec SURYA) | faible |

## 2. Retours d'un test sur le terrain (collectivité, 30/11/2026)

Test fait par une collectivité qui gère 8 groupes scolaires et une crèche, sur l'une de ses écoles. Retour
général très positif (« bonne vision d'ensemble »).

### 2.1 Saisie

| # | Retour | Ce que fait l'outil aujourd'hui | Piste | Effort |
|---|---|---|---|---|
| T1 | Pas trouvé où noter le nom et l'adresse du groupe scolaire | L'identification (établissement, adresse, commune…) n'existe que dans le parcours « Diagnostic complet » (étape 1). Le parcours « Résultats de faisabilité » n'en a pas. Un compte n'est pas nécessaire. | Demander le nom et l'adresse dans les deux parcours (au début de l'étape Bâtiment), et le dire sur l'écran de départ. | faible |
| T2 | Toutes les classes sont sur la même façade : pouvoir saisir 10 classes d'un coup | On saisit un local, puis on le duplique (bouton « Dupliquer »), local par local. | « Créer plusieurs locaux semblables » : nombre de locaux, noms (Classe 1 à 10), réponses communes (façade, baies, plafond) ; ensuite on ne corrige que ce qui diffère (effectif, étage). | moyen |
| T3 | Pour la cour, pas de bouton « Suivant » pour aller d'onglet en onglet ; les onglets à cliquer n'étaient pas évidents | Le bouton « Thème suivant → » n'existe qu'en mode « Pas à pas ». En mode « Fiches à onglets », il faut cliquer sur les onglets. | Ajouter « Suivant → » en bas de chaque onglet, ou proposer le pas à pas par défaut pour les espaces extérieurs ; rendre les onglets plus visibles. | faible |
| T4 | Pas de moyen d'indiquer qu'une cour est une **cour oasis** | Aucune question : on décrit les sources d'ombre (arbres, voiles…) et la part d'ombre, pas la désimperméabilisation ni la végétalisation des sols. | Ajouter une question « Cour déjà aménagée (cour oasis, cour nature, désimperméabilisée) » et des sols (revêtement, part de pleine terre) ; à faire valider par SURYA, car cela peut changer les préconisations de la cour. | moyen (méthode) |
| T5 | Toiture : pas de moyen de renseigner le **type d'isolant** (la fibre de bois a un meilleur déphasage) | On relève l'emplacement de l'isolation (B-22) et son épaisseur (B-24), pas le matériau. Les règles comparent l'épaisseur à 20 ou 30 cm. | Ajouter le matériau de l'isolant (laine minérale, fibre de bois, ouate de cellulose, polystyrène…) et, pour une isolation à faire, recommander un isolant à fort déphasage dans la fiche toiture ; à faire valider par SURYA (le déphasage n'est pas dans la méthode aujourd'hui). | moyen (méthode) |

### 2.2 Passage en travaux et documents

| # | Retour | Ce que fait l'outil aujourd'hui | Piste | Effort |
|---|---|---|---|---|
| T6 | La synthèse et le calendrier indiquent qu'il faut une maîtrise d'œuvre pour le suivi des travaux ; la collectivité a choisi un **suivi en interne** | L'étape « Accompagnement » du passage en travaux permet déjà de choisir « sans maîtrise d'œuvre » (fiches travaux à la place du CCTP de maîtrise d'œuvre). Le compte rendu, lui, présente la maîtrise d'œuvre comme la norme pour l'étape 3. | Dans le compte rendu et le pré-programme : « maîtrise d'œuvre recommandée, ou suivi en interne si les services techniques en ont la capacité » ; reprendre ce choix partout une fois fait. | faible |
| T7 | Besoin de **pièces de marché** pour les brasseurs d'air, les pergolas, les brise-soleil à l'étage, les fenêtres oscillo-battantes | Le passage en travaux fournit 13 CCTP pré-remplis, dont brasseurs et éclairage (CCTP 1), protections solaires extérieures mobiles (CCTP 2), voiles d'ombrage de la cour (CCTP 9). Rien pour les pergolas, les brise-soleil fixes, ni le remplacement ou la transformation des fenêtres. | Ajouter des CCTP : pergola ou structure d'ombrage adossée, brise-soleil fixes, menuiseries (fenêtres oscillo-battantes, ouvrants de ventilation nocturne) ; à faire relire par un juriste (voir H2 des points à trancher). Faire mieux connaître les CCTP existants (lien depuis le compte rendu). | moyen |
| T8 | Le calendrier réel est plus long que celui que suggère l'outil : la passation des marchés (au-dessus des seuils de gré à gré) décale les travaux | L'ordre de mise en œuvre (étapes 1 à 3) ne donne pas de délais. | Ajouter au pré-programme un **calendrier type** avec les jalons ci-dessous et la règle « travaux pendant les vacances » ; prévenir que, au-dessus des seuils, il faut compter environ 9 mois entre la stratégie et les premiers travaux. | faible |

### 2.3 Questionnaire en ligne : lien qui ne fonctionne pas (même collectivité, 30/11/2026)

| # | Retour | Cause | Piste | Effort |
|---|---|---|---|---|
| T9 | Le lien du questionnaire transmis à la directrice « ne fonctionne pas » | Le lien n'accepte des réponses que si l'audit est **enregistré dans la base**, donc si l'auditeur est **connecté à un compte**. Vérifié dans la base le 30/11/2026 : aucun audit ne porte ce code, l'audit n'a donc pas été enregistré. Or l'outil affiche le lien même sans compte, et l'usager ne découvre le problème qu'en envoyant ses réponses. | (1) Sans compte, ne pas afficher de lien : expliquer qu'il faut se connecter, ou proposer le questionnaire papier et l'import CSV ; (2) côté usager, vérifier le lien **dès l'ouverture** et afficher « ce lien n'est pas encore actif, prévenez la personne qui réalise l'audit » ; (3) avec un compte, enregistrer l'audit avant d'afficher le lien (déjà fait). | faible |

**T9, fait le 30/11/2026 :** mode d'emploi en 4 étapes et modèle de message à l'étape « Questionnaires usagers » ; sans compte, plus de lien affiché (message « Connectez-vous pour obtenir le lien » et bouton vers l'écran de connexion) ; avec un compte, le lien n'apparaît qu'une fois l'audit enregistré. Reste à faire : la vérification du lien dès son ouverture côté répondant (piste 2).

### 2.3 Calendrier réel de la collectivité (référence pour T8)

7 groupes scolaires et 1 crèche :

| Étape | Date |
|---|---|
| Élaboration de la stratégie | juin 2026 |
| Réalisation des devis | juillet à octobre 2026 |
| Validation du projet par les élus | septembre 2026 |
| Inscription au plan pluriannuel d'investissement 2027 (en décalant une opération de rénovation) | octobre 2026 |
| Dossiers de subventions | novembre 2026 |
| Rédaction des pièces de marché | novembre 2026 |
| Validation du budget (conférences budgétaires) | décembre 2026 |
| Relecture juridique des pièces de marché | décembre 2026 à janvier 2027 |
| Publication des marchés | février 2027 |
| Attribution | mars 2027 |
| Premiers travaux | vacances d'avril 2027 |
| Fin des travaux | vacances d'été 2027 |

**Enseignement :** tout ne sera pas en place pour les canicules du début de l'été 2027. L'étape « marché »,
obligatoire au-dessus des seuils de gré à gré, est celle qui a le plus allongé le calendrier ; la collectivité
regrette de ne pas pouvoir y déroger de manière exceptionnelle. À relier à H2 des points à trancher (rappel des
seuils de procédure, à faire relire par un juriste) et aux horizons du pré-programme (le compte rendu n'a plus
d'étapes depuis la décision G1 du 21/12/2026).

## 2 bis. Retours d'un second test sur le terrain (commune, reçu le 10/12/2026)

Test fait par un agent d'une commune sur une école élémentaire qu'il connaît bien (1 500 m², 5 classes, surchauffes
importantes) : environ une heure de saisie complète. Retour général : outil « complet et assez efficient »,
nombre raisonnable de données d'entrée, rendu exhaustif ; approche par local « exhaustive mais fastidieuse ».
Rien n'est encore appliqué.

### Compréhension (réponses possibles tout de suite, libellés à préciser)

| # | Question | Réponse avec l'outil actuel | Piste | Effort |
|---|---|---|---|---|
| T10 | Quel type de local pour un préau couvert ? | Un préau n'est pas un local : il se décrit dans les **espaces extérieurs**, type « Préau » (E-02), avec sa couverture (E-26 à E-30). | Le dire dans l'aide de L-02 (type de local) et de l'étape Locaux. | faible |
| T11 | « Porte extérieure » : porte extérieure vitrée ? | Option « Porte extérieure » du type de baie (MEX-08). | Préciser le libellé, par exemple « Porte extérieure vitrée ou ouvrante » ; à confirmer par SURYA (une porte pleine compte-t-elle pour la ventilation ?). | faible |
| T12 | Nature du sol de la cour : que mettre pour de l'enrobé ? | E-32 ne porte pas sur le revêtement mais sur le **support** (peut-on fonder ou planter ?) : de l'enrobé posé sur terre = « Pleine terre ou sol fondable ». | Renommer en « Support du sol de la cour (fondations, plantations possibles ?) » ; le revêtement (enrobé, sol perméable) rejoint T4 (cour oasis). | faible |

### Idées d'amélioration

| # | Retour | Ce que fait l'outil aujourd'hui | Piste | Effort |
|---|---|---|---|---|
| T13 | Approche par local fastidieuse : proposer une approche simplifiée sur tout le bâtiment | Saisie local par local (méthode SURYA) ; depuis le 01/12, « Créer plusieurs locaux à partir de celui-ci » (T2). | Mieux faire connaître la création en série ; à plus long terme, un mode « bâtiment » (locaux types représentatifs) : changement de méthode, à voir avec SURYA. | faible / fort (méthode) |
| T14 | Photos : il faut rouvrir « photos à rattacher » après chaque rattachement | Chaque rattachement recharge l'écran et referme le bloc. | Garder le bloc ouvert tant qu'il reste des photos, et rattacher plusieurs photos d'un coup (choix pour chacune, puis « Valider »). | faible |
| T15 | Périmètre de protection des monuments historiques évalué automatiquement d'après l'adresse | B-05 et B-06 saisies à la main. | Géocoder l'adresse (Base adresse nationale), interroger les servitudes d'utilité publique du Géoportail de l'urbanisme (abords de monuments historiques, sites patrimoniaux remarquables) et **proposer** la réponse à B-06, que l'auditeur confirme. Accès réseau à prévoir. | moyen |
| T16 | Intégrer visuellement les plans de niveau quand ils existent | Plan simplifié généré par l'outil (G3), sans import de plan. | Importer le plan (image ou PDF) en fond et y placer les locaux ; prudence sur la requalification en mission de maîtrise d'œuvre (remarque d'Amaury sur G3). | fort |
| T17 | Vue aérienne du site avec l'orientation (plans masse souvent disponibles) | Orientation des murs saisie à la main. | Afficher la vue aérienne (orthophotos IGN) à partir de l'adresse, avec le nord, pour aider à saisir les orientations ; ou importer le plan masse. | moyen |
| T18 | Pré-dimensionner un système de rafraîchissement pour un local refuge | B-07 (local de repli plus frais) relevé mais sans effet (PàT C1). | À rattacher à C1 (pièce refuge) : ordre de grandeur de puissance selon surface et occupants ; hors de la méthode actuelle, à voir avec SURYA. | fort (méthode) |

## 2 ter. Retour complémentaire sur la saisie et le rapport (même commune, reçu le 10/12/2026)

Remarques question par question, faites pendant le même test. Rien n'est encore appliqué.

| # | Question | Retour | Ce que fait l'outil aujourd'hui | Piste | Effort |
|---|---|---|---|---|---|
| T19 | Bâtiment, identification | Ajouter la surface totale du bâtiment. | Aucune question sur la surface totale ; seules les surfaces des locaux sont saisies. | Ajouter un champ « Surface totale du bâtiment (m²) », pour information (non utilisé par les règles). | faible |
| T20 | L-02 Type de local | Quand le type est « Autre », pouvoir le préciser à la main. | Option « Autre » sans champ « préciser » ; le nom libre du local (L-01) existe déjà. | Afficher un champ « Préciser le type » quand « Autre » est choisi. | faible |
| T21 | MEX-06 État des menuiseries | Ajouter le type de vitrage et l'état des joints. | MEX-06 = état général seulement. | Deux questions d'information (vitrage simple, double, triple ; joints bons, dégradés, absents). Si elles doivent déclencher des actions (remplacement, joints), c'est une évolution de méthode, à voir avec SURYA. | faible / moyen (méthode) |
| T22 | MEX-08 Type de baie | Ajouter des types, notamment porte-fenêtre et porte vitrée. | « Porte extérieure » existe, pas de porte-fenêtre. | Ajouter « Porte-fenêtre » ; rejoint T11 (libellé « Porte extérieure vitrée ou ouvrante »). À confirmer par SURYA : effet sur la ventilation (VN) identique à une fenêtre ? | faible |
| T23 | MEX-34 | Question pas comprise : la baie extérieure ouvrante est-elle considérée comme ouverte la nuit pour le déchargement nocturne ? | MEX-34 sert à la règle VN-9 : un local qui a au moins une fenêtre ouvrante peut-il être ventilé en traversant, **par sa porte, vers un couloir ou un local voisin** qui a une fenêtre ouvrable ? Ce n'est pas une question d'ouverture la nuit (c'est MEX-35, pour la porte). | Reformuler, par exemple « Ce local donne-t-il sur un local voisin qui a une fenêtre ouvrable sur l'extérieur (ventilation traversante possible par ce local) ? », avec une aide. | faible |
| T24 | BA-18 Débit | Le débit est obligatoire alors qu'il n'est pas toujours connu ; 0 vaut-il « inconnu » ? | Le champ n'est pas obligatoire : on peut le laisser vide, ce qui donne « Sous réserve ». Un 0 est traité comme une valeur invalide (point A4) : même résultat « Sous réserve », avec un message. | Ajouter l'aide « Laisser vide si le débit n'est pas connu » ; éventuellement une case « Débit inconnu ». | faible |
| T25 | Rapport : protections verticales | Salle 2 R+1 : stores extérieurs notés, mais la protection verticale est quand même recommandée. Dans l'Excel, les stores (MEX-29, MEX-30) ne servent qu'à la décharge nocturne en ventilation naturelle. | Constat exact : les blocs PV et PH ne lisent jamais MEX-29, comme l'Excel de SURYA. | Point à trancher **F13** (règles « En place » / « À optimiser » en tête des blocs PV et PH, à écrire par SURYA). | moyen (méthode) |

## 2 quater. Compte rendu d'un diagnostic complet (même commune, édité le 04/12/2026, lu le 11/12/2026)

Diagnostic complet d'une école élémentaire : 16 locaux (899 m², 364 personnes au plus) et une cour. Le moteur n'a pas
changé entre l'édition du rapport et la version 0.3.0. B6, B13 et D3 sont appliqués en 0.4.0 ; T12, T24, T27, T28, T30, T31 et T32 en 0.4.1 ; T19, T20 et T23 en 0.4.2. T21, T22, T26 et T29 ne sont pas traités (décision du 15/12/2026).

### Ce que le rapport confirme (points déjà ouverts)

| Point | Constat dans le rapport |
|---|---|
| F13 | Salle avec stores extérieurs (MEX-29) : protection verticale quand même « Recommandé » (PV-8). |
| F12 | Films solaires « à engager » dans 12 locaux sur 16, en tête des solutions principales de la synthèse. |
| B6 (appliqué en 0.4.0) | Réfectoire et office : BA-19 = « Gaines de ventilation, Aucun ». « Aucun » coché avec une autre réponse. |
| B13 (appliqué en 0.4.0 ; BR-AL reste affichée quand les brasseurs sont « Sous réserve », considérés comme envisagés) | Alerte BR-AL (brasseurs) listée pour les 16 locaux, y compris ceux où les brasseurs sont « Sous réserve ». |
| D3 (appliqué en 0.4.0) | Salle des professeurs et bureau du directeur (15 m², 5 personnes) : CO-1 « bureau occupé en continu ». |
| T12 | Cour : E-32 = « Dalle sur ouvrage ou parking souterrain » (sans doute de l'enrobé, à confirmer avec l'auteur). D'où OC-4 : « aucune structure ne peut être fondée ni plantation possible », et l'ombrage de la cour passe « À valider ». Le libellé actuel induit en erreur, avec un effet direct sur le résultat. |
| T11, T22 | Voir T26 : les portes extérieures comptent comme des ouvrants pour la ventilation nocturne. |

### Constats nouveaux

| # | Constat | Cause dans l'outil | Piste | Effort |
|---|---|---|---|---|
| T26 | Salle 1 RDC, réfectoire, salle des professeurs, bureau du directeur : ventilation naturelle nocturne « Recommandé » alors que leurs seuls ouvrants sont des **portes extérieures** (le reste est en vitrage fixe), dont certaines sont des issues de secours (MEX-25). | Toute baie autre que « Vitrage fixe » ou « mur-rideau » compte comme ouvrant de façade (moteur, règles VN). | À trancher avec SURYA : une porte extérieure ou une issue de secours compte-t-elle comme ouvrant pour ventiler la nuit (sécurité, intrusion) ? Si non, l'exclure du calcul des ouvrants. À joindre à T11 et T22. | faible (une fois tranché) |
| T27 | Salle 2 RDC (classe) : « copieurs, baies informatiques, serveurs » (L-10), comme la salle informatique ; la salle informatique est typée « BCD ». Les deux locaux ont aussi des relevés identiques. | Sans doute des locaux créés en série (T2) : les réponses copiées ne sont pas revues. Pas de type « Salle informatique » (voir T20). | Après une création en série, signaler les réponses copiées à relire (L-02, L-10) ; à confirmer avec l'auteur. | faible |
| T28 | Cour : 0 % d'ombre en milieu de journée (E-09) alors qu'un préau de 120 m² est déclaré (E-10, E-14). | Aucun contrôle de cohérence entre ces questions. | Ajouter un avertissement à la saisie (validation). | faible |
| T29 | Préau en bac acier non isolé, 3,5 m de haut, teinte claire : « En place » (PR-6). | Conforme à l'Excel : PR-5 ne joue que sous 3 m (P_PREAU_H). | Question à SURYA : un bac acier non isolé peut-il être « En place » parce qu'il est clair ? | faible (méthode) |
| T30 | Rapport : deux alertes presque identiques sur la cour (EX-AL et PR-AL4, préau insuffisant au regard des effectifs). | Deux règles de l'Excel. | Regrouper ces deux alertes en une seule ligne dans le rapport. | faible |
| T31 | Rapport : le plan simplifié n'affiche pas la surface de la salle 1 RDC (52,55 m², libellé trop long) ; dans la partie 3, la contrainte de la cour est coupée (« faible… »). | Libellé raccourci quand il dépasse la boîte ; texte tronqué. | Arrondir la surface dans le plan (53 m²) ; ne pas tronquer les justifications. | faible |
| T32 | 27 statuts « Sous réserve » faute d'information, dont 12 dus à L-11 (postes éteints hors occupation) et 9 à PL-05 (structure porteuse). | Données souvent inconnues le jour de la visite. | Poser L-11 dans le questionnaire de l'établissement ; pour PL-05, aide « soulever une dalle du faux plafond ». | faible |

## 3. Fait le 30/11/2026

| # | Ce qui a été fait |
|---|---|
| T1 | Parcours « Résultats de faisabilité » : nom de l'école, adresse et commune en tête de l'étape Bâtiment (repris dans le PDF des résultats et dans la liste des audits) ; l'écran de départ l'annonce. |
| T2 | Fiche d'un local : « Créer plusieurs locaux à partir de celui-ci » (fait le 01/12/2026). On part d'un local saisi, on indique un nombre et un nom de base ; un tableau permet de corriger pour chaque nouveau local le nom, le type, le niveau, la surface, l'effectif et l'orientation de chaque mur ; tout le reste est copié. Copies indépendantes ; photos et observations non copiées (`surya/locaux.py`). |
| T3 | Mode « Fiches à onglets » : bouton « Onglet suivant : … → » en bas de chaque onglet des locaux et des espaces (vérifié dans un navigateur). |
| T6 | Compte rendu (étape 3), pré-programme et étape Accompagnement : le suivi en interne par les services techniques est présenté comme une option, à côté de la maîtrise d'œuvre ; le choix « Sans maîtrise d'œuvre (suivi en interne ou travaux simples) » est explicite. |
| T8 | Calendrier type au pré-programme (écran et PDF) : date de départ et procédure d'achat (sur devis, ou marché avec publicité) ; étapes datées, des devis aux travaux pendant les vacances d'été, et semaines à gagner pour avancer d'un été. Durées tirées du calendrier réel de la collectivité testeuse et du planificateur de rénovation ACTEE (`surya/calendrier.py`). |
| T9 | Mode d'emploi et modèle de message du questionnaire ; pas de lien sans compte ; lien vérifié dès son ouverture par le répondant (fonction `questionnaire_actif` de la base). |
