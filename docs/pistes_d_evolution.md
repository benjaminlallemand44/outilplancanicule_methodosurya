# Pistes d'évolution de l'outil (retours à prendre en compte)

Liste des modifications envisagées à partir des retours reçus. Sauf mention « fait », rien n'est encore appliqué :
chaque piste attend une décision (réunions « points à trancher ») ou une priorisation. Mise à jour du 30/11/2026.

Légende de l'effort : **faible** (libellé, texte, réglage), **moyen** (nouvelle question ou nouvel écran),
**fort** (changement de modèle de saisie ou de la méthode).

## 1. Avis sur les points à trancher, à appliquer après validation en réunion

Premiers retours du 27/11/2026, détaillés dans `docs/points_a_trancher.md`.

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
seuils de procédure, à faire relire par un juriste) et à l'étape 1 « Dès maintenant » du compte rendu, qui
regroupe ce qui peut se faire sans marché.

## 3. Fait le 30/11/2026

| # | Ce qui a été fait |
|---|---|
| T1 | Parcours « Résultats de faisabilité » : nom de l'école, adresse et commune en tête de l'étape Bâtiment (repris dans le PDF des résultats et dans la liste des audits) ; l'écran de départ l'annonce. |
| T2 | Fiche d'un local : « Créer plusieurs locaux à partir de celui-ci » (fait le 01/12/2026). On part d'un local saisi, on indique un nombre et un nom de base ; un tableau permet de corriger pour chaque nouveau local le nom, le type, le niveau, la surface, l'effectif et l'orientation de chaque mur ; tout le reste est copié. Copies indépendantes ; photos et observations non copiées (`surya/locaux.py`). |
| T3 | Mode « Fiches à onglets » : bouton « Onglet suivant : … → » en bas de chaque onglet des locaux et des espaces (vérifié dans un navigateur). |
| T6 | Compte rendu (étape 3), pré-programme et étape Accompagnement : le suivi en interne par les services techniques est présenté comme une option, à côté de la maîtrise d'œuvre ; le choix « Sans maîtrise d'œuvre (suivi en interne ou travaux simples) » est explicite. |
| T8 | Calendrier type au pré-programme (écran et PDF) : date de départ et procédure d'achat (sur devis, ou marché avec publicité) ; étapes datées, des devis aux travaux pendant les vacances d'été, et semaines à gagner pour avancer d'un été. Durées tirées du calendrier réel de la collectivité testeuse et du planificateur de rénovation ACTEE (`surya/calendrier.py`). |
| T9 | Mode d'emploi et modèle de message du questionnaire ; pas de lien sans compte ; lien vérifié dès son ouverture par le répondant (fonction `questionnaire_actif` de la base). |
