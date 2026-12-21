# Points à réexpliquer — diagnostic

**Note interne à l'équipe ACTEE, 21/12/2026 (mise à jour après les décisions du jour).** Huit points du document « Points à trancher » n'ont pas été
compris lors de la première relecture. Ils n'ont donc pas été envoyés à SURYA. Cette note les réexplique un par
un, en tenant compte des règles V3 du 20/12/2026, que l'outil applique depuis la version 0.6.0.

Pour chaque point : **en une phrase**, **un exemple**, **ce qui change avec la V3**, **ce que fait l'outil**
et **ce qu'on vous demande**.

| Point | Sujet | Où en est-on avec la V3 | Ce qu'on vous demande |
|---|---|---|---|
| B7 | Une réponse manquante bloque la lecture des règles | Inchangé | Valider : on garde « Sous réserve » |
| B8 | Fenêtre à fleur de façade sous un balcon | **Réduit** : la V3 a changé la règle voisine | Valider : il ne reste qu'un libellé à corriger |
| B9 | Locaux en sous-sol traités comme des étages | Inchangé | Choisir entre deux options |
| C3 | Libellé de la règle CO-1 | Inchangé | Valider : simple correction de texte |
| F6 | Alerte « structure » sur les atriums et puits de lumière | Inchangé | Choisir entre deux options |
| F10 | Brasseurs : rapport pile sur 0,2 ou 0,4 | **Tranché par la V3** | Rien : pour information |
| G2 | Nombre de solutions citées en page 1 | Propre à l'outil | Valider le nombre (7 + 3) |
| G5 | Chiffres de la page 1 qui ne s'additionnent pas | Propre à l'outil | Valider la mention « dans au moins un lieu » |

## B7. Une réponse manquante bloque la lecture des règles

**En une phrase.** Quand une réponse manque, l'outil met « Sous réserve » même si une autre réponse, déjà
saisie, permettrait de conclure.

**Comment l'outil lit les règles.** Pour chaque solution, il lit les règles dans l'ordre fixé par SURYA, comme
une liste de contrôle, et s'arrête à la première qui s'applique. Si la réponse dont une règle a besoin manque,
il ne sait pas si cette règle s'applique. Il s'arrête donc et met « Sous réserve » sans lire la suite.

**Exemple.** Une classe a deux murs au sud.

- Mur 1 : l'auditeur a oublié de noter le débord au-dessus des fenêtres.
- Mur 2 : il a noté un débord « faible ».

Pour les protections horizontales (casquettes, avancées), la première règle est PH-1 : « débord **important**
au sud → En place ». Le mur 1 est inconnu : peut-être important. L'outil s'arrête et affiche « Sous réserve,
compléter le débord du mur 1 ». Plus loin, la règle PH-2 (« débord **faible** au sud → À optimiser »)
s'applique pourtant à coup sûr au mur 2, mais elle n'est pas lue.

**Quel impact ?** Seulement quand la saisie est incomplète. Dès que le débord du mur 1 est saisi, le bon statut
apparaît. Sur une saisie complète, il n'y a jamais d'erreur.

**Avec la V3.** Rien ne change sur le fond. Les règles ont été renumérotées (PH-2 est lue en 11ᵉ position), et
l'outil distingue désormais deux sortes de « Sous réserve » : « à vérifier » et « faute de données ». Ici, le
compte rendu affiche « Sous réserve faute de données » et dit quoi compléter.

**Options.**

1. **Garder** : on ne conclut jamais tant qu'une réponse manque (c'est la règle du doute de la méthode).
2. **Sauter** la règle incertaine et afficher le premier statut certain (« À optimiser »), en signalant la
   réponse manquante. Le statut peut alors changer ensuite (« En place » si le débord du mur 1 est important).

**Ce que fait l'outil :** option 1. **Ce qu'on vous demande :** valider l'option 1 (Amaury y est favorable).

## B8. Fenêtre à fleur de façade sous un balcon

**En une phrase.** Une fenêtre posée au ras du mur, avec un balcon juste au-dessus, n'a pas de règle à elle et
reçoit « Recommandé » par défaut.

**Vocabulaire.**

- Une fenêtre **en tunnel** ou **au nu intérieur** est en retrait : côté rue, il reste un renfoncement
  (le « tableau ») où loger un store.
- Une fenêtre **au nu extérieur** est posée au ras du mur côté rue : pas de renfoncement. C'est fréquent sur
  les bâtiments récents et les façades isolées par l'extérieur.
- Le **débord** est ce qui avance au-dessus de la fenêtre : balcon, coursive, casquette, débord de toiture.

**Exemple.** Une classe d'un bâtiment des années 2000 a des fenêtres au ras du mur, sous la coursive de
l'étage. Le store ne peut pas se loger dans un renfoncement, mais il pourrait se fixer sous la coursive.

**Avec la V3.** SURYA a changé la règle voisine. Une fenêtre au ras du mur **sans** débord passe de « Non
recommandé » à « **Sous réserve** » (PV-1). Une fenêtre au ras du mur **avec** débord reste sans règle propre
et tombe sur la règle par défaut PV-8, « Recommandé ». La logique se tient : avec un débord, on peut fixer le
store dessous, donc c'est plus favorable que sans débord. **Il ne reste qu'un problème de libellé** : PV-8 dit
« tunnel ou nu intérieur, distance ≥ 16 cm », ce qui ne décrit pas ce cas.

**Options.**

1. Garder « Recommandé » et demander à SURYA d'élargir le libellé de PV-8 (« Aucun cas précédent »).
2. Créer une règle « Sous réserve : fixation sous le débord à vérifier », comme le proposait Claire.

**Ce que fait l'outil :** « Recommandé » (PV-8), comme la V3. **Ce qu'on vous demande :** choisir. Avec la V3,
nous proposons l'option 1 : il n'y aurait plus rien à trancher sur le fond.

## B9. Locaux en sous-sol traités comme des étages

**En une phrase.** Pour l'accès à la façade, l'outil traite un local en sous-sol comme un local en étage, alors
que ses fenêtres sont à hauteur du sol.

**Pourquoi c'est important.** Poser un store extérieur en étage demande une nacelle ou un échafaudage. Trois
règles mettent donc « Sous réserve » les locaux **hors rez-de-chaussée** quand la façade n'est pas accessible
à une nacelle (PV-5, PH-8) ou donne directement sur la rue (PH-6). Pour ces règles, tout ce qui n'est pas
« RDC » compte comme un étage, **y compris le sous-sol**.

**Exemple.** Une école sur un terrain en pente. La salle de motricité, côté jardin, est au niveau inférieur :
l'auditeur la saisit « Sous-sol ». Ses fenêtres donnent de plain-pied sur le jardin. Si la façade jardin est
notée « sans accès pour une nacelle », ses protections solaires ressortent « Sous réserve » pour un problème
d'accès en hauteur qui n'existe pas.

**Avec la V3.** Les règles sont inchangées (et la nouvelle règle PV-12 suit la même logique). Dans le suivi des
avis, SURYA a décrit les niveaux ainsi : « sous-sol ou étage semi-enterré / RDC ou rez-de-jardin hors
plain-pied / … ». Un **rez-de-jardin** se saisit donc « RDC », ce qui règle l'exemple ci-dessus. Il reste le
**vrai sous-sol** ou l'**étage semi-enterré**, dont les fenêtres sont aussi à hauteur du sol.

**Options.**

1. Traiter le sous-sol comme le rez-de-chaussée pour ces règles d'accès.
2. Garder, et préciser dans l'aide de la question : « un rez-de-jardin se saisit RDC ».

Claire proposait d'aller plus loin : pour un local en sous-sol, décrire combien de façades sont en
rez-de-jardin et combien sont enterrées.

**Ce que fait l'outil :** comme la V3 (le sous-sol compte comme un étage). **Ce qu'on vous demande :**
choisir. Nous proposons l'option 2 tout de suite, puis l'option 1 si SURYA est d'accord.

## C3. Libellé de la règle CO-1

**En une phrase.** La règle sur les bureaux trop occupés cite quatre types de local, dont trois n'existent plus
dans la liste : c'est un reste d'anciennes versions, sans effet sur les résultats.

**Le détail.** CO-1 met « À optimiser » un bureau occupé en continu qui offre moins de 6 m² par personne. Sa
condition dit : type de local = « Bureaux », « Bureau », « Bureau, salle des maîtres, salle de réunion » ou
« Bureau, salle des professeurs, salle de réunion ». La liste des types de local (L-02) ne propose que
« Bureau, salle des maîtres, salle de réunion ».

**Quel impact ?** Aucun sur les résultats : l'outil reconnaît l'intitulé qui existe. Le texte est seulement
trompeur pour qui relit la méthode.

**Avec la V3.** Inchangé : la condition cite toujours les quatre intitulés.

**Ce qu'on vous demande :** valider qu'on demande à SURYA de ne citer que l'intitulé de la liste. C'est une
correction de texte.

## F6. Alerte « structure » sur les atriums et puits de lumière

**En une phrase.** L'outil rappelle de vérifier la solidité d'une véranda ou d'une verrière avant d'y ajouter
un store, mais pas pour un atrium ou un puits de lumière.

**Il ne s'agit pas de brasseurs d'air.** Le point porte sur les **toitures vitrées** et les protections
solaires qu'on pose dessus : store extérieur, toile tendue, film.

**Pourquoi c'est important.** Un store ou une toile pèse, et surtout prend le vent. Une structure vitrée légère
n'est pas toujours faite pour cela. L'alerte VV-AL (« la tenue structurelle de la véranda ou de la verrière doit
être étudiée ») sert à le rappeler.

**Le problème.** Le même bloc de règles traite quatre types de toiture vitrée : véranda, verrière, atrium, puits
de lumière. L'alerte ne s'affiche que pour les deux premiers.

**Exemple.** Un grand atrium vitré au centre d'une école, très exposé l'été. L'outil propose un store extérieur
sur l'atrium sans rappeler de vérifier que la structure peut le porter.

**Avec la V3.** Inchangé. La V3 nomme désormais clairement « Puits de lumière, atrium » parmi les toitures
vitrées traitées par le bloc, mais l'alerte reste « si véranda ou verrière ».

**Options.**

1. Étendre l'alerte aux atriums et puits de lumière.
2. Garder : les puits de lumière sont souvent petits, et la charge ajoutée est faible.

**Ce que fait l'outil :** comme la V3. **Ce qu'on vous demande :** choisir. Nous proposons l'option 1, au moins
pour les atriums, où l'enjeu est réel.

## F10. Brasseurs : rapport pile sur 0,2 ou 0,4 — tranché par la V3

**En une phrase.** Pour des brasseurs déjà installés, l'outil vérifie que leur taille convient à la pièce ; la
question était de savoir si un résultat pile sur la limite était acceptable.

**Le calcul.** On divise le diamètre des pales par (racine carrée de la surface de la pièce ÷ nombre de
brasseurs), qui donne la taille de la zone couverte par chaque brasseur. Ce rapport
doit être entre 0,2 et 0,4. En dessous, les brasseurs sont trop petits ; au-dessus, trop grands pour la zone.
Ce n'est pas un ratio « nombre de brasseurs par m² » (Amaury mettait en garde contre ces ratios) : on vérifie la
taille de chaque brasseur pour la zone qu'il couvre.

**Exemple.** 2 brasseurs de 1,20 m dans une classe de 36 m² : 1,20 ÷ (6 ÷ 2) = 0,4, pile sur la limite.

**Avec la V3, c'est tranché.** La V3 écrit l'équation avec des inégalités strictes (« 0,2 < … < 0,4 ») : un
résultat pile sur la limite n'est **pas** conforme, et les brasseurs sont « À optimiser ». La V3 ajoute aussi
deux vérifications : distance au mur supérieure au diamètre, et distance entre deux brasseurs supérieure à
2,5 fois le diamètre.

**Ce que fait l'outil :** applique la V3 (limites exclues, deux vérifications de distance). **Ce qu'on vous
demande :** rien. Le point est à clore.

## G2. Nombre de solutions citées en page 1

**En une phrase.** La page 1 du compte rendu ne cite pas toutes les solutions : elle en retient 7 et 3
« à valider » ; ce nombre convient-il ?

**Comment l'outil choisit.**

- **Les 7 solutions principales** : celles qui concernent le plus de personnes (élèves et adultes). Depuis
  la décision G1 du 21/12/2026, elles sont regroupées par type d'action, **sans ordre de priorité**. Pour
  chacune, l'outil cite les 3 locaux les plus fréquentés.
- **Les 3 solutions « à valider »** : celles qui demandent une vérification avant de consulter des
  entreprises, avec la raison.

Les autres solutions figurent dans la suite du compte rendu (plan d'action par solution).

**Pourquoi un choix.** Une page 1 qui cite 20 solutions ne se lit pas. Il faut une limite ; 7 + 3 tient sur une
page avec la description du bâtiment et les points de vigilance.

**Ce qu'on vous demande :** valider 7 + 3, ou proposer un autre nombre (5 + 3, 10 + 5…). Autre possibilité,
plus cohérente avec G1 : citer **toutes** les solutions à engager, regroupées par type d'action, avec seulement le
nombre de lieux ; le choix « celles qui concernent le plus de personnes » disparaît alors.

## G5. Chiffres de la page 1 qui ne s'additionnent pas

**En une phrase.** Une même solution peut être « à engager » dans un local et « à valider » dans un autre ; les
deux chiffres de la page 1 ne doivent donc pas s'additionner.

**Exemple.** Sur l'école type du Sud, la page 1 annonçait « 7 solutions à engager » et « 8 solutions à
valider ». Un lecteur additionne et pense à 15 solutions. Il n'y en a que 12 : trois solutions sont à engager
dans un local et à valider dans un autre.

**Options.**

1. Écrire « 7 solutions à engager, dans au moins un lieu » et « 8 à valider, dans au moins un lieu ».
2. Compter des couples « solution × local » (par exemple « 20 interventions à engager ») : additionnables, mais des
   nombres plus grands et moins parlants.

**Ce que fait l'outil :** option 1. **Ce qu'on vous demande :** valider.
