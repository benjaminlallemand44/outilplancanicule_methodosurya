# Questions à SURYA — outil de la méthode SURYA

Document pour SURYA Ingénierie, 22/12/2026. Outil en ligne : version 0.8.3.

L'outil applique les règles V3 (version 0.3 du 19/12/2026, modifiée le 20/12/2026) et votre note sur le
questionnaire usagers V1.0 du 20/12/2026. Il reste **10 décisions de méthode** que seule SURYA peut prendre. Pour
chacune : le contexte, le cas ouvert, ce que fait l'outil en attendant, et la décision attendue. **Une réponse
courte suffit** (« d'accord », « option B », un seuil).

Les choix que l'équipe ACTEE a faits seule, sans effet sur la méthode, sont listés pour information dans le
« Résumé des décisions » (partie 5 bis) et dans le document « Modifications prises en compte ».

## Récapitulatif

| N° | Sujet | Ce que fait l'outil en attendant | Décision attendue |
|---|---|---|---|
| A4 | Seuil d'ombre de la cour (EX-AL) | 0,8 m² par enfant | Garder 0,8 m² ou passer à 1 m² |
| I1 | Ventilation nocturne d'un local mono-orienté (VN-10) | « Non recommandé » (V3) | Confirmer, et préciser la hauteur MEX-41 |
| I2 | Films solaires au nord (FS) | Store extérieur recommandé, jamais de films | A, B ou C |
| I7 | Ordre de lecture : TT-4 et VM-9 jamais atteintes | Ordre de la colonne « N° » | Garder l'ordre ou remonter la règle |
| E1-1 | Un seul répondant suffit-il ? | Oui | Garder, ou fixer un seuil |
| E1-2 | Seuil de gêne | À partir de « Assez gênant » | Inclure ou non « Légèrement gênant » |
| E1-3 | Seuil de fréquence | À partir de « Souvent » | Inclure ou non « Parfois » |
| E1-4 | Éblouissement (M-02) | Calculé sur Q9 | Garder, ou ajouter une question |
| E1-5 | « Sous réserve » compte-t-il comme préconisé ? | Oui, sauf donnée manquante | Confirmer |
| E1-6 | Alertes M-03 et M-06 | Protection « En place » seulement | Étendre ou non à « À optimiser » |

## A. Règles de faisabilité

### A4. Seuil d'ombre de la cour (relance du 08/12/2026)

**Contexte.** L'alerte EX-AL signale un préau insuffisant au regard des effectifs. Pour une cour d'**élémentaire**,
elle compare la **surface d'ombrage hors végétaux** (préau, voiles, pergolas, auvents : E-14) à l'**effectif
maximal présent simultanément** dans la cour (E-06) : alerte sous **0,8 m² par enfant**. Pour une maternelle, le
seuil est global (100 m² jusqu'à 5 classes, 150 m² au-delà) et n'est pas concerné ici. L'alerte ne change aucun
statut.

**Le cas ouvert.** L'équipe ACTEE estime qu'à ce stade (pré-faisabilité), une précision de 0,8 m² n'apporte rien,
et propose d'arrondir à 1 m² par enfant. C'est un seuil de la méthode : nous ne le changeons pas sans vous.

**Exemple.** Cour d'élémentaire avec 150 enfants présents en même temps et un préau de 135 m² : 0,9 m² par
enfant. Pas d'alerte avec 0,8 m² ; alerte avec 1 m².

**L'outil aujourd'hui** : 0,8 m² (réglable dans les Réglages de l'outil).

**Décision attendue** : **A** garder 0,8 m² ; **B** passer à 1 m².

### I1. Ventilation nocturne d'un local mono-orienté (VN-10)

**Contexte.** La ventilation nocturne naturelle fonctionne mieux avec des ouvrants sur deux façades différentes
(ventilation traversante).

**Le cas ouvert.** La V3 classe « Non recommandé » un local dont tous les ouvrants sont sur une seule orientation
et à moins de 1,5 m de hauteur (VN-10 ; au-delà, VN-12). Notre accord d'équipe B1 prévoyait « Sous réserve »
(possible avec une étude). Par ailleurs, la remarque ouverte du tableau sur MEX-41 n'est pas tranchée : la hauteur
de 1,5 m est-elle la **hauteur de l'ouvrant** ou la **hauteur de son point haut au-dessus du sol** ?

**Exemple.** Classe avec trois fenêtres de 1,35 m de haut, toutes au sud, allège à 0,9 m : la hauteur de l'ouvrant
est 1,35 m (VN-10, « Non recommandé ») ; son point haut est à 2,25 m du sol (VN-12).

**L'outil aujourd'hui** : suit la V3 (« Non recommandé ») et lit MEX-41 comme la hauteur du plus grand ouvrant,
saisie par l'auditeur.

**Décision attendue** : (1) confirmer « Non recommandé » ou revenir à « Sous réserve » ; (2) dire ce que mesure
MEX-41.

### I2. Films solaires au nord

**Contexte.** Dans votre réponse à F12, vous indiquez que les films sont pertinents au nord (soleil bas du matin
et du soir en été). Mais la méthode ne recommande les films qu'**en dernier recours** : FS-3 (« Recommandé »)
exige que les protections verticales (PV) **et** horizontales (PH) soient toutes deux « Non recommandé » ; sinon,
FS-5 donne « Non recommandé ».

**Le cas ouvert.** Pour un local dont les baies sont toutes au nord :

- PH est « Non recommandé » (PH-3 : aucune baie au sud) ;
- PV est « Recommandé » : aucune règle PV ne traite le nord, et le local tombe sur la règle par défaut PV-8.

Les deux conditions de FS-3 ne sont donc jamais réunies : **au nord, la méthode recommande un store extérieur et
jamais de films.** Cela contredit votre remarque, sauf si elle visait seulement le cas où un store extérieur est
impossible au nord.

**Exemple.** Classe au nord, deux fenêtres au nu intérieur, aucune protection : PV-8 « Recommandé », PH-3 « Non
recommandé », films FS-5 « Non recommandé ».

**Correctif technique déjà fait.** Pour ce même local, PV-10 (« toutes les baies exposées E, SE, S, SO, O ont un
store extérieur ») était vraie faute de baie exposée et donnait « En place ». L'outil exige au moins une baie
exposée.

**Décision attendue** : **A** au nord, store extérieur d'abord, films seulement s'il est impossible (pas de
changement) ; **B** au nord, proposer les films à égalité avec le store (règle FS à ajouter, par exemple
« Recommandé » quand toutes les baies sont au nord, NE ou NO) ; **C** au nord, ni store ni films (PV « Non
concerné » au nord).

### I7. Ordre de lecture des règles : deux règles jamais atteintes

**Contexte.** Pour chaque solution, l'outil lit les règles dans l'ordre de la colonne « N° » et **s'arrête à la
première vraie**. Une règle placée trop bas peut donc être masquée par une règle placée plus haut.

**Cas 1 — Toiture et amiante (TT-2 avant TT-4).** TT-2 (« En place » : 30 cm d'isolant récent en bon état) est
lue avant TT-4 (« Sous réserve » : couverture en fibrociment d'avant 1997 ou amiante suspecté).

*Exemple.* Toiture en fibrociment de 1985, isolée de 30 cm il y a 5 ans : TT-2 est vraie, la lecture s'arrête,
la toiture est « En place ». TT-4 n'est jamais lue et le risque amiante n'est pas signalé sur la toiture (seule
l'alerte générale AM-AL du bâtiment le rappelle).

**Cas 2 — Ventilation mécanique au débit inconnu (VM-7 avant VM-9).** VM-7 (« En place ») est lue en premier et
exige un débit d'au moins 2 vol/h. Quand le débit est inconnu, l'outil ne peut pas dire si VM-7 est vraie et
s'arrête : « Sous réserve, donnée manquante : compléter BA-18 ». VM-9 (« Sous réserve : débit maximal de
l'installation inconnu »), prévue pour ce cas, n'est jamais atteinte. Le statut est le même ; le message à
l'auditeur diffère.

**L'outil aujourd'hui** : suit l'ordre de la colonne « N° ».

**Décision attendue** : pour chaque cas, **A** l'ordre est voulu ; **B** remonter la règle masquée (TT-4 avant
TT-2 ; VM-9 avant VM-7).

## B. Questionnaire usagers (E1)

**Rappel du principe retenu.** Les réponses **ne modifient aucun statut**. Pour chaque ligne de la matrice (M-01 à
M-22), l'outil compte les répondants concernés et compare au résultat de la visite : « Confirmé », « Écart à
expliquer », « Non perçu » ou « Non évaluable ». Les effets (confirmation, point à vérifier, alerte usagers,
levier d'usage, information) s'affichent dans le compte rendu ; l'auditeur juge de leur pertinence. Six choix
d'interprétation restent à valider.

### E1-1. Un seul répondant suffit-il ?

**Le cas ouvert.** La note ne fixe pas de nombre minimal de répondants pour qu'une ligne compte.

**L'outil aujourd'hui** : un seul répondant suffit ; les effectifs sont affichés (« 3 répondants sur 14 ») et
l'auditeur juge. Exemple réel de l'outil : M-13 « Ouverture freinée par le bruit » ressort « Écart à expliquer »,
avec une alerte usagers, pour **1 répondant sur 4**.

**Décision attendue** : **A** garder (un répondant, l'auditeur juge) ; **B** fixer un seuil, par exemple un quart
des répondants (une ligne sous le seuil serait « Non évaluable »).

### E1-2. Seuil de gêne (M-01, M-02, M-22)

**Le cas ouvert.** Les questions de gêne ont une échelle (« Pas du tout gênant », « Légèrement gênant », « Assez
gênant », « Très gênant », « Extrêmement gênant »). La note ne dit pas à partir de quel niveau un répondant est « gêné ».

**L'outil aujourd'hui** : à partir de « Assez gênant ».

**Décision attendue** : **A** garder ; **B** inclure « Légèrement gênant » (plus de lignes confirmées, mais une
gêne légère compte autant qu'une forte).

### E1-3. Seuil de fréquence (M-07, M-08, M-22)

**Le cas ouvert.** Même question pour les fréquences (« Jamais », « Rarement », « Parfois », « Souvent »,
« Très souvent »).

**L'outil aujourd'hui** : à partir de « Souvent ».

**Décision attendue** : **A** garder ; **B** inclure « Parfois ».

### E1-4. Éblouissement (M-02)

**Le cas ouvert.** M-02 « Éblouissement, tableau ou écrans illisibles » repose sur Q9, qui mélange la chaleur,
l'éblouissement et la lisibilité. Un répondant gêné par la chaleur du soleil compte donc aussi pour
l'éblouissement.

**L'outil aujourd'hui** : M-02 est calculée sur Q9.

**Décision attendue** : **A** garder Q9 ; **B** ajouter au questionnaire une question distincte sur
l'éblouissement (modification du questionnaire V1.0).

### E1-5. « Sous réserve » compte-t-il comme préconisé ?

**Le cas ouvert.** La matrice compare le ressenti aux solutions « préconisées ». La note ne dit pas si une
solution « Sous réserve » (possible après étude) en fait partie.

**L'outil aujourd'hui** : « Sous réserve » compte comme préconisé, **sauf** quand la réserve vient d'une donnée
manquante (rien n'est établi) ; pour M-22 (inconfort global), seules comptent les solutions « Recommandé » ou « À
optimiser ».

**Exemple.** Des protections verticales « Sous réserve » (accès en façade à vérifier) et 7 répondants gênés par le
soleil : M-01 est « Confirmé ».

**Décision attendue** : confirmer, ou ne compter que « Recommandé » et « À optimiser ».

### E1-6. Alertes M-03 et M-06 : seulement « En place » ?

**Le cas ouvert.** M-03 (stores existants non utilisés) et M-06 (protections jugées peu efficaces) déclenchent
une alerte quand la protection est « En place ». Une protection « À optimiser » (déjà présente mais défaillante)
n'est pas visée.

**L'outil aujourd'hui** : « En place » seulement. Pour « À optimiser », la grille signale déjà le défaut.

**Décision attendue** : **A** garder ; **B** étendre l'alerte à « À optimiser ».
