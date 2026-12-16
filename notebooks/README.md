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

## Sur Windows, depuis zéro (avec Anaconda)

1. **Récupérer le dépôt sans Git** : sur GitHub, page du dépôt, bouton vert « Code », puis « Download ZIP ».
   Décompresser le ZIP **hors de OneDrive**, par exemple dans `C:\Users\<vous>\surya`. OneDrive enverrait
   sinon le fichier `.env`, qui contient la clé, dans le cloud.
2. Ouvrir **Anaconda Prompt** (menu Démarrer), puis créer un environnement dédié :
   `conda create -n surya python=3.12 -y`, puis `conda activate surya`.
3. Aller dans le dossier décompressé : `cd C:\Users\<vous>\surya\outilplancanicule_methodosurya-main`.
   La commande `dir` doit afficher `requirements.txt`.
4. Installer : `pip install -r requirements.txt -r notebooks/requirements.txt` (quelques minutes).
5. Créer le fichier de clé : `copy notebooks\.env.exemple notebooks\.env`, puis `notepad notebooks\.env`.
   - `SUPABASE_URL` : l'adresse du projet (`https://<identifiant>.supabase.co`) ;
   - `SUPABASE_SERVICE_ROLE_KEY` : dans Supabase, Project Settings > API Keys, clé « service_role » (secrète),
     bouton « Reveal ».
6. Lancer : `jupyter lab notebooks/analyse.ipynb`. Dans la page qui s'ouvre : menu Run > Run All Cells.
   Les graphiques s'affichent sous chaque cellule et sont enregistrés dans `notebooks\sorties`.
7. Les fois suivantes : Anaconda Prompt, `conda activate surya`, `cd` vers le dossier, puis l'étape 6.

`nbstripout` n'est utile que si vous commitez le notebook avec Git.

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
