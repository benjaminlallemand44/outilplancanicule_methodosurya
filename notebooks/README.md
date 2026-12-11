# Notebook d'analyse de la base (usage interne, ne pas publier)

`analyse.ipynb` lit les audits de tous les comptes dans Supabase, recalcule les statuts avec le moteur de l'outil
et trace des graphiques d'ensemble :
- activité par mois ;
- statuts par solution ;
- solutions à engager par type de local ;
- causes des « Sous réserve » ;
- alertes ;
- réponses au questionnaire en ligne.

Sans clé, il tourne en **mode exemple** sur les audits fictifs du dépôt.

## Installation (une fois, sur votre poste)

```bash
pip install -r requirements.txt -r notebooks/requirements.txt
```

```bash
nbstripout --install
```

```bash
cp notebooks/.env.exemple notebooks/.env
```

Puis remplir `notebooks/.env` avec l'adresse du projet et la clé de service (Supabase : Project Settings > API).

## Lancer

```bash
jupyter lab notebooks/analyse.ipynb
```

## Confidentialité

- **Sur votre poste seulement.** Les données vont de Supabase à votre ordinateur, nulle part ailleurs.
- **La clé de service reste dans `notebooks/.env`.** Elle lit tout : jamais dans une cellule, le dépôt ou un message. `notebooks/.env` est ignoré par git.
- **Aucune sortie dans le dépôt.** `nbstripout --install` retire les sorties du notebook à chaque commit. Sans lui, les tableaux et graphiques enregistrés dans le fichier contiendraient des données. Un test (`tests/test_notebook.py`) refuse un notebook commité avec des sorties.
- **Graphiques et CSV dans `notebooks/sorties/`**, ignoré par git. Les CSV contiennent les noms des établissements et des communes : ne pas les envoyer tels quels.
- **Pas de diffusion en ligne.** Pas de Google Colab, de lien de partage, de tableau de bord publié ni d'artifact avec ces données.
- **Pour partager un résultat**, envoyer à la main un graphique agrégé, sans nom d'établissement ni de commune.
