# `agent.md` — Instructions d'organisation, workflow et synchronisation (Équipe M357)

Ce fichier définit les règles officielles du dépôt **`projet-support-batterie-ev`** pour **les 3 membres du groupe** et **tout assistant IA** intervenant sur le projet (développement, organisation Abaqus/CAO, ou synchronisation Git).

---

## 1. Contexte du projet

- **Sujet** : Module M357 · Sujet n° 3 · Équipe n° 3 — *Étude, dimensionnement, CAO et optimisation du support sous-plancher de pack batterie EV (330 kg, Aluminium 6010-T6)*.
- **Dépôt GitHub (`origin`)** : `https://github.com/Arkspace659/Abaqus_Project_Support.git`
- **Guide humain détaillé** : [CONTRIBUTING.md](CONTRIBUTING.md) · **Vue d'ensemble** : [README.md](README.md)

---

## 2. Organisation des branches et des dossiers (« Chacun sa branche, chacun sa zone »)

Les noms officiels des membres et leurs responsabilités sont issus du document de cadrage (`docs/M357_Cadrage_Sujet3_Version_finale (2).pdf`) :

| Membre | Branche personnelle | Dossiers dont il est propriétaire | Rôle |
| :--- | :--- | :--- | :--- |
| **Radouane Elarfaoui** | `Elarfaoui-optimisation-topologique` | `abaqus/Optimisation_Topologique/` (`modele/`, `scripts/`, `images/`, `resultats/`, `cao/`, `validation_3d/`, `validation_3d_v31/`, `notes/`) | Calculs EF, optimisation topologique (Tosca) & reconstruction/validation CAO 3D |
| **Farid El Abisisi** | `El-Abisisi-simulations-grille` | `abaqus/V1_Simulation_Initiale/`, `abaqus/V2_Structure_Renforcee_Grille_130mm/`, `source projet/`, ses rapports dans `docs/` | Chef de projet, V1 initiale & V2 grille renforcée |
| **Arkhis M'hammed** | `Arkhis-cao-variantes` | Dossier dédié à la CAO et aux variantes (ex. `cao/` ou `abaqus/V4_CAO_Variantes/`) | CAO paramétrée & variantes géométriques |
| **Équipe (commun)** | **`main`** *(synchronisation globale)* | `README.md`, `CONTRIBUTING.md`, `agent.md`, `docs/`, `notes/`, `.gitignore`, `.gitattributes` | Branche globale propre réunissant le travail validé |

---

## 3. Architecture stricte du dépôt

Ne jamais casser cette séparation :

```text
projet-support-batterie-ev/
├── abaqus/                                    # Toutes les étapes Abaqus (1 dossier par version/étape)
│   ├── V1_Simulation_Initiale/                # V1 : dimensions initiales (Farid El Abisisi)
│   ├── V2_Structure_Renforcee_Grille_130mm/   # V2 : structure renforcée, grille 130 mm (Farid El Abisisi)
│   └── Optimisation_Topologique/              # Optimisation topologique (Radouane Elarfaoui)
│       ├── modele/                            # Support_Batterie_TopoOpt.cae & OptProcess_Support.par
│       ├── scripts/                           # Scripts Python Abaqus (chemins pointant vers modele/)
│       ├── images/                            # Captures Abaqus/CAE & courbes de convergence
│       ├── resultats/                         # JSON & CSV extraits
│       ├── cao/                               # Modèle CATIA V5 (.CATPart), export STEP (.stp) & captures 3D/coupes
│       ├── validation_3d/                     # Validation EF 3D V3.0 (C3D10) du STEP CATIA (modele/, scripts/, resultats/, images/)
│       ├── validation_3d_v31/                 # Validation EF 3D V3.1 validée (H=80mm, M12) (modele/, scripts/, resultats/, images/)
│       └── notes/                             # Notes complètes du pôle (INDEX.md, 00 à 08 : journal, guide, choix profilé, CAO, EF 3D, convergence)
├── docs/                                      # TOUS les PDF, DOCX et guides (jamais dans abaqus/ ni à la racine)
├── notes/                                     # Base mémoire interconnectée (.md avec liens croisés, index : notes/INDEX.md)
├── source projet/                             # Archives sources brutes (STEP, DXF, Excel QFD, normes)
├── README.md
├── CONTRIBUTING.md
├── agent.md
├── .gitignore
└── .gitattributes
```

### Règles structurelles impératives
1. **Un dossier par modèle `.cae` / version Abaqus** : ne jamais mélanger deux `.cae` de versions ou de membres différents dans le même dossier.
2. **Tous les rapports PDF / DOCX dans `docs/`** : ne pas laisser de PDF ou Word éparpillés dans `abaqus/` ou à la racine.
3. **Ne pas modifier la zone d'un collègue** : aucun membre (ni son agent IA) ne doit modifier ou supprimer les fichiers binaires (`.cae`, `.step`, `.docx`, `.pdf`) d'un autre membre sans son accord explicite.

---

## 4. Workflow de synchronisation Git (entre les 3 membres et `main`)

### Principe général
- **`main`** est la **branche globale de synchronisation** : elle doit toujours rester propre et compilable/cohérente.
- Chaque membre travaille **uniquement sur sa branche personnelle**.
- **Sens 1 (`main` → ma branche)** : avant de commencer une tâche ou après une mise à jour de l'équipe, chacun récupère `main` dans sa branche personnelle.
- **Sens 2 (ma branche → `main`)** : une fois l'étape terminée et vérifiée, le membre pousse sur sa branche personnelle puis fusionne vers `main` via une **Pull Request (PR)** sur GitHub (ou après validation de l'équipe).

### Commandes standard — Récupérer `main` dans sa branche (`main` → ma branche)

> **Important (Git LFS ~4,6 Go) :** `abaqus/V1_Simulation_Initiale/` et `abaqus/V2_Structure_Renforcee_Grille_130mm/` contiennent ~4,6 Go de fichiers `.cae`/`.odb` via Git LFS. Sauf besoin explicite d'ouvrir ces `.odb` lourds, toujours ignorer le téléchargement LFS lors de la synchronisation :

- **PowerShell (Windows)** :
  ```powershell
  $env:GIT_LFS_SKIP_SMUDGE="1"
  git checkout <ma-branche>
  git fetch --prune origin
  git merge origin/main
  ```
- **Git Bash / Linux / macOS** :
  ```bash
  GIT_LFS_SKIP_SMUDGE=1 git checkout <ma-branche>
  GIT_LFS_SKIP_SMUDGE=1 git fetch --prune origin
  GIT_LFS_SKIP_SMUDGE=1 git merge origin/main
  ```

*(Si Farid ou un collègue souhaite télécharger les gros `.cae`/`.odb` V1/V2 et reconstituer `M357_Grille_Validee.odb`, suivre [docs/RESTAURER_RESULTAT_ABAQUS.md](docs/RESTAURER_RESULTAT_ABAQUS.md).)*

### Commandes standard — Envoyer mon travail (`ma branche` → GitHub → `main`)

```powershell
# 1. Vérifier la branche active et l'état des fichiers
git branch --show-current
git status

# 2. Ajouter uniquement ses propres fichiers (jamais de fichiers temporaires Abaqus)
git add <mes_dossiers_ou_fichiers>
git commit -m "Description claire et concise de la modification"

# 3. Pousser sur SA branche personnelle
git push -u origin <ma-branche>
```

Ensuite sur GitHub :
1. Ouvrir **Compare & pull request** (`<ma-branche>` → `main`).
2. Vérifier **`Able to merge`** (zéro conflit).
3. Fusionner (**Merge pull request**) après accord rapide du groupe, puis prévenir les autres membres de synchroniser `origin/main` dans leur branche.

---

## 5. Règles strictes pour les assistants IA

Si un membre du groupe demande à un agent IA de travailler ou de synchroniser ce dépôt, l'agent **DOIT** respecter ces 8 règles :

1. **Identifier le propriétaire et la branche active** : exécuter `git branch --show-current` et `git status` avant toute action. Ne jamais travailler ni commiter directement sur `main` sans consigne explicite de fusion/organisation.
2. **Ne jamais exécuter `git push --force`** sur `main` ni sur la branche d'un autre membre.
3. **Protéger Git LFS (~4,6 Go)** : toujours exporter `GIT_LFS_SKIP_SMUDGE=1` avant `fetch`, `merge` ou `checkout` sur un poste qui n'a pas besoin des `.odb` V1/V2, et préserver `.gitattributes` intact.
4. **Filtrer strictement les fichiers temporaires Abaqus** : ne jamais commiter `*.rpy*`, `*.rec*`, `*.jnl`, `*.exception`, `*.lck`, `*.SMABulk`, `*.com`, `*.dat`, `*.msg`, `*.sta`, `*.prt`, `*.sim`, `*.ipm`, `*.log`, `abq.app_cache`, ni `abaqus/Optimisation_Topologique/modele/OptProcess_Support/`, ni de nouveaux `.odb` lourds sans accord du groupe.
5. **Respecter les chemins de travail** :
   - Pour l'optimisation topologique, le *Work Directory* Abaqus/CAE est `abaqus/Optimisation_Topologique/modele/` et tous les scripts Python se trouvent dans `abaqus/Optimisation_Topologique/scripts/`.
   - Si un dossier est déplacé, mettre à jour les scripts, `.gitignore`, `.gitattributes`, `README.md`, `CONTRIBUTING.md` et `agent.md` dans le même commit.
6. **Gérer les conflits binaires avec prudence** : Git ne fusionne pas les fichiers `.cae`, `.step`, `.docx`, `.pdf`. En cas de conflit sur un fichier binaire, **s'arrêter immédiatement et demander à l'utilisateur** quelle version conserver.
7. **Ne jamais supprimer de calculs locaux sans accord** : les résultats locaux non suivis par Git (ex. `Job_Baseline.odb`, `OptProcess_Support/SAVE.odb/Job_Baseline_033.odb`) restent sur le disque de l'auteur sauf demande explicite de nettoyage.
8. **Persister les rapports / artefacts en Markdown dans le dépôt** : tout rapport visuel, synthèse technique ou bilan CAO/EF produit pour l'utilisateur (ex. `abaqus/Optimisation_Topologique/notes/05_cao_3d_catia_support.md`, études de choix de profilé, synthèses de résultats) doit toujours être enregistré en format Markdown (`.md`) avec liens relatifs directement dans le dossier projet concerné (jamais uniquement dans le dossier temporaire d'artefacts de l'assistant).

---

## 6. Réflexes de secours en cas d'erreur

- **Modifications faites par erreur sur `main`** (non commitées) : basculer vers sa branche avant de commiter (`git checkout <ma-branche>`).
- **Conflit sur `README.md` / `CONTRIBUTING.md` / `agent.md`** : garder la contribution de chaque membre, retirer les marqueurs `<<<<<<<` / `=======` / `>>>>>>>`, puis commiter.
- **Gros fichier ou temporaire commité localement par erreur (pas encore poussé)** : annuler le dernier commit en gardant les fichiers (`git reset --soft HEAD~1`), retirer le fichier (`git restore --staged <fichier>`), puis recommiter proprement.

---

## 7. Système mémoire (`notes/`)

Le dossier [`notes/`](notes/INDEX.md) constitue la **mémoire persistante et interconnectée** du projet. À chaque fois que l'utilisateur fournit une **nouvelle information, décision, donnée technique ou consigne**, l'agent **DOIT** :

1. **Consulter `notes/INDEX.md`** pour identifier la note existante du même `type` (`exigences`, `composant`, `materiaux`, `calcul-ef`, `organisation`, `journal-decisions`, etc.). Si aucun fichier ne correspond à ce type, créer un nouveau fichier `.md` dans `notes/` selon le gabarit de `notes/INDEX.md`.
2. **Enregistrer l'information** dans la section pertinente de la note, mettre à jour `derniere_maj` dans l'en-tête YAML et ajouter une entrée datée (`YYYY-MM-DD`) dans `## Journal des ajouts`.
3. **Maintenir des liens bidirectionnels** : ajouter le lien Markdown relatif dans `## Liens associés` **dans les deux fichiers reliés** (A → B et B → A), ainsi que vers `INDEX.md`.
4. **Mettre à jour `notes/INDEX.md`** (tableau catalogue + diagramme Mermaid) dès qu'une nouvelle note ou liaison majeure est ajoutée.
