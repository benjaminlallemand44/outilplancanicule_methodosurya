# Note de cadrage RGPD — lecture des rapports de diagnostic par IA

Note du 02/12/2026, à soumettre au délégué à la protection des données (DPO) d'ACTEE / FNCCR **avant l'ouverture de
la fonction** (annoncée pour février 2027). Elle décrit le traitement et propose des mesures ; la décision juridique
(base légale, information, transfert) appartient au DPO. Les éléments marqués « à vérifier » dépendent des
conditions du fournisseur au moment de l'ouverture.

## 1. Le traitement

| Élément | Description |
|---|---|
| Finalité | Pré-remplir la saisie de l'outil à partir d'un rapport de diagnostic réalisé hors méthode SURYA (par un bureau d'études) : école, bâtiment, actions préconisées, avec l'extrait et la page du rapport. L'auditeur vérifie et corrige tout avant de continuer. |
| Responsable de traitement | À désigner : ACTEE / FNCCR (éditeur de l'outil) ou la collectivité qui dépose le rapport, selon le cadre retenu. |
| Sous-traitant | Anthropic (API Claude), qui reçoit le PDF et renvoie une proposition structurée. |
| Personnes concernées | Personnes citées dans le rapport : auteurs du bureau d'études, interlocuteurs de la collectivité, parfois agents ou directeurs d'école (noms, fonctions, coordonnées professionnelles). Pas d'élèves en principe. |
| Données envoyées | Le PDF entier (30 Mo au plus), et la liste des actions et des questions de l'outil. Aucune donnée du compte de l'auditeur. |
| Données gardées par l'outil | Le résultat (école, bâtiment, actions, extraits), dans la saisie de l'audit, avec les durées de conservation déjà décidées (3 ans après la dernière modification). Le PDF n'est **pas** stocké par l'outil : il est conservé au plus 24 h en mémoire cache du serveur pour éviter un second envoi. |

## 2. Points à décider

1. **Base légale.** Proposition : l'intérêt légitime (ou la mission d'intérêt public pour une collectivité), les
   données personnelles étant accessoires au contenu technique du rapport. À valider par le DPO.
2. **Transfert hors Union européenne.** L'API d'Anthropic traite les données aux États-Unis. Le transfert doit
   reposer sur les garanties prévues par le fournisseur (accord de traitement des données, clauses contractuelles
   types de la Commission européenne, adhésion éventuelle au cadre de protection des données UE–États-Unis) : **à
   vérifier** dans les conditions commerciales en vigueur à l'ouverture.
3. **Conservation chez le fournisseur.** Selon les conditions commerciales publiées par Anthropic à la date de cette
   note, les données de l'API ne servent pas à entraîner les modèles et sont conservées pour une durée limitée
   (de l'ordre de 30 jours, notamment pour la détection des abus) ; un régime de non-conservation peut être négocié.
   **À vérifier** et, si possible, demander la non-conservation.
4. **Minimisation.** Demander à l'auditeur de déposer un rapport sans données personnelles inutiles (voir § 3), ou
   ne transmettre que les pages techniques. Une anonymisation automatique en amont (retrait des noms et coordonnées
   avant l'envoi) est possible mais imparfaite : à envisager si le DPO l'exige.
5. **Information des personnes.** Mention dans la notice d'utilisation de l'outil (fait pour l'annonce) et, à
   l'ouverture, information au moment du dépôt (fait, voir § 3). Les auteurs du rapport (bureau d'études) peuvent être
   informés par la collectivité qui transmet le rapport.
6. **Registre et analyse d'impact.** Inscrire le traitement au registre d'ACTEE / FNCCR. Une analyse d'impact (AIPD)
   ne paraît pas obligatoire (pas de données sensibles ni de traitement à grande échelle de personnes), à confirmer.

## 3. Ce que fait déjà l'outil (02/12/2026)

- La fonction reste **désactivée** jusqu'à la décision (message « Bientôt disponible, février 2027 »).
- À l'ouverture, avant tout envoi, l'auditeur voit :
  - un avertissement : le PDF est envoyé au service d'IA d'Anthropic, hors Union européenne ;
  - une consigne : retirer du PDF les noms, adresses électroniques et numéros de téléphone qui ne sont pas
    nécessaires, ou ne déposer que les pages techniques ;
  - une case à cocher obligatoire, sans laquelle le bouton d'envoi reste inactif.
- Clé d'accès à l'API rangée dans les secrets du serveur, jamais dans le dépôt ni dans le navigateur.
- PDF limité à 30 Mo, délai de 180 s, réponse contrôlée (tout ce qui sort du format attendu est écarté).
- Résultat marqué « proposé par l'IA », avec l'extrait du rapport et la page, et **validation humaine obligatoire**.

## 4. Avant l'ouverture : liste de contrôle

- [ ] Base légale validée par le DPO.
- [ ] Conditions d'Anthropic vérifiées (transfert, conservation, non-entraînement) ; non-conservation demandée si
      possible.
- [ ] Traitement inscrit au registre ; décision sur l'AIPD.
- [ ] Texte de l'avertissement relu par le DPO (dans `app.py`, `bloc_lecture_ia`).
- [ ] Notice d'utilisation mise à jour (rubrique « vos données »).
- [ ] `LECTURE_IA_DISPONIBLE = True` dans `app.py`, et clé d'accès ajoutée aux secrets de l'application.
