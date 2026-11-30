# Contribution aux synchronisations — Règles Git de l'équipe (M357)

> **À lire avant toute synchronisation (`push`, `pull`, `merge`)**, que vous travailliez vous-même en ligne de commande ou que vous demandiez à un assistant IA de synchroniser pour vous.

---

## 1. Organisation des branches et des dossiers (« Chacun sa zone »)

La branche **`main`** est la **branche globale de synchronisation**. Chacun travaille **uniquement sur sa branche personnelle** et dans **ses propres dossiers** afin d'éviter les conflits sur les fichiers binaires Abaqus / CAO (`.cae`, `.step`, `.docx`, `.pdf`).

| Membre | Branche personnelle | Dossiers dont il est responsable |
| :--- | :--- | :--- |
| **Radouane Elarfaoui** | `Elarfaoui-optimisation-topologique` | `abaqus/Optimisation_Topologique/` (`modele/`, `scripts/`, `images/`, `resultats/`, guide) |
| **Farid El Abisisi** | `El-Abisisi-simulations-grille` | `abaqus/V1_Simulation_Initiale/`, `abaqus/V2_Structure_Renforcee_Grille_130mm/`, `source projet/`, ses rapports dans `docs/` |
| **Arkhis M'hammed** | `Arkhis-cao-variantes` | Dossier dédié à la CAO et aux variantes (ex. `cao/` ou `abaqus/V4_CAO_Variantes/`) |
| **Équipe (commun)** | **`main`** *(synchronisation globale)* | `README.md`, `CONTRIBUTING.md`, `agent.md`, `docs/`, `.gitignore`, `.gitattributes` |

### Règles d'or
1. **Ne jamais pousser directement sur `main`** : tout passage vers `main` se fait par une **Pull Request (PR)** sur GitHub.
2. **Ne jamais mélanger les fichiers `.cae` ni les PDF** : chaque version Abaqus reste dans son sous-dossier sous `abaqus/` (`V1_Simulation_Initiale/`, `V2_Structure_Renforcee_Grille_130mm/`, `Optimisation_Topologique/`), et tous les rapports PDF/DOCX vont dans `docs/`. Ne modifiez jamais les fichiers binaires d'un collègue (`.cae`, `.step`, `.docx`, `.pdf`) dans ses dossiers sans son accord préalable.
3. **Ne jamais faire de `git push --force`** sur `main` ou sur une branche partagée.

---

## 2. Comment synchroniser (les 2 sens)

### A. Récupérer le travail de l'équipe (`main` → ma branche)
À faire **avant de commencer une nouvelle session de travail** ou après qu'un collègue a fusionné dans `main` :

```bash
# 1. Vérifier que je suis bien sur MA branche (jamais sur main)
git branch --show-current

# 2. Récupérer les nouveautés de GitHub et fusionner main dans ma branche
git fetch origin
git merge origin/main
```

> **Note importante Git LFS (~4,6 Go) :** `main` contient de gros fichiers `.odb`/`.cae` stockés avec Git LFS (dans les dossiers de simulation). Si vous ne voulez **pas** télécharger ces ~4,6 Go sur votre PC lors de la synchronisation :
> - **PowerShell (Windows)** :
>   ```powershell
>   $env:GIT_LFS_SKIP_SMUDGE="1"
>   git fetch origin
>   git merge origin/main
>   ```
> - **Git Bash / Linux / macOS** :
>   ```bash
>   GIT_LFS_SKIP_SMUDGE=1 git fetch origin
>   GIT_LFS_SKIP_SMUDGE=1 git merge origin/main
>   ```

---

### B. Partager mon travail avec le groupe (ma branche → GitHub → `main`)
À faire quand une étape est **terminée et vérifiée** :

1. **Vérifier les fichiers modifiés** avant d'enregistrer :
   ```bash
   git status
   ```
   Vérifiez qu'il n'y a **aucun fichier temporaire Abaqus** (`*.rpy*`, `*.rec*`, `*.lck`, `*.SMABulk`, `*.com`, `*.sta`, `*.prt`, `abq.app_cache`, `OptProcess_Support/`).
2. **Enregistrer et envoyer sur ma branche** :
   ```bash
   git add <mes_dossiers_ou_fichiers>
   git commit -m "Résumé clair de ce qui a été fait"
   git push
   ```
3. **Fusionner dans `main` via GitHub (Pull Request)** :
   - Ouvrir le dépôt sur GitHub → cliquer sur **Compare & pull request** (de *ma branche* vers **`main`**).
   - Vérifier que GitHub affiche **`Able to merge`** (aucun conflit).
   - Cliquer sur **Create pull request**, puis **Merge pull request** (après accord/relecture rapide du groupe).
   - Prévenir l'équipe sur le groupe de discussion que `main` a été mis à jour.

---

## 3. Règles Abaqus et fichiers lourds

- **Fichiers temporaires interdits dans Git** : `*.rpy*`, `*.rec*`, `*.jnl`, `*.exception`, `*.lck`, `*.SMABulk`, `*.com`, `*.dat`, `*.msg`, `*.sta`, `*.prt`, `*.sim`, `*.ipm`, `*.log`, `abq.app_cache`, `abaqus/Optimisation_Topologique/modele/OptProcess_Support/`.
- **Nouveaux fichiers `.odb` très lourds** : éviter d'ajouter de nouveaux `.odb` de plusieurs centaines de Mo / Go sur GitHub sans l'accord du groupe (le quota gratuit Git LFS sur GitHub est limité). Privilégiez les `.cae`, les scripts `.py`, les captures `.png` et les tableaux/rapports.

---

## 4. Réflexes en cas d'erreur (« Bouton panique »)

- **« J'ai modifié des fichiers alors que j'étais sur `main` ! »**
  Ne faites pas de `commit` sur `main`. Basculez d'abord vers votre branche (ou créez une branche temporaire) avant de commiter :
  ```bash
  git checkout <ma-branche>
  ```
- **« Git signale un conflit sur `README.md` lors d'un `merge` »**
  Ouvrez `README.md`, repérez les balises `<<<<<<<`, `=======`, `>>>>>>>`, **gardez votre section ET celle de votre collègue**, supprimez les balises, puis :
  ```bash
  git add README.md
  git commit -m "Résolution conflit README"
  ```
- **« J'ai commité par erreur un fichier énorme ou un dossier temporaire »**
  **Ne faites pas `git push`** tout de suite : demandez de l'aide pour annuler le dernier commit localement (`git reset --soft HEAD~1`) avant d'envoyer sur GitHub.

---

## 5. Consignes pour un assistant IA (si vous lui demandez de synchroniser)

Si un membre du groupe demande à une IA d'effectuer une synchronisation Git, celle-ci doit impérativement :
1. Identifier à quel membre correspond l'espace de travail et vérifier la branche active (`git branch --show-current`).
2. Ne jamais pousser directement sur `main`, ni exécuter `git push --force`.
3. Vérifier `git status` et `git diff` pour s'assurer qu'aucun fichier temporaire Abaqus ni fichier hors de la zone du membre n'est inclus.
4. Utiliser `GIT_LFS_SKIP_SMUDGE=1` si l'utilisateur ne souhaite pas télécharger les ~4,6 Go d'archives LFS existantes.
5. En cas de conflit sur un fichier binaire (`.cae`, `.step`, `.docx`, `.pdf`), **s'arrêter et demander à l'utilisateur** avant d'écraser quoi que ce soit.
