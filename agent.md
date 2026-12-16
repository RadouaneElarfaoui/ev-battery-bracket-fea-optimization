# `agent.md` — Instructions d'organisation, workflow et synchronisation (Équipe M357)

Ce fichier définit les règles officielles du dépôt **`projet-support-batterie-ev`** pour **les 3 membres du groupe** et **tout assistant IA** intervenant sur le projet (développement, organisation Abaqus/CAO, ou synchronisation Git).

---

## 1. Contexte du projet

- **Sujet** : Module M357 · Sujet n° 3 · Équipe n° 3 — *Étude, dimensionnement, CAO et optimisation du support sous-plancher de pack batterie EV (330 kg, Aluminium 6010-T6)*.
- **Dépôt GitHub (`origin`)** : `https://github.com/Arkspace659/Abaqus_Project_Support.git`
- **Guide humain détaillé** : [CONTRIBUTING.md](CONTRIBUTING.md) · **Vue d'ensemble** : [README.md](README.md)

---

## 2. Organisation des branches et des dossiers (« Chacun sa branche, chacun sa zone »)

Les noms officiels des membres et leurs responsabilités sont issus du document de cadrage (`Rapports/04 - Cadrage et Choix Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf`) :

| Membre | Branche personnelle | Dossiers dont il est propriétaire | Rôle |
| :--- | :--- | :--- | :--- |
| **Radouane Elarfaoui** | `Elarfaoui-optimisation-topologique` | `Optimisation_Topologique/` (`cao/`, `modele/`, `scripts/`, `images/`, `resultats/`, `validation_3d/`, `validation_3d_v31/`, `notes/`) | Calculs EF, optimisation topologique (Tosca) & CAO CATIA V3.0/V3.1 |
| **Farid El Abisisi** | `El-Abisisi-simulations-grille` | `V1_Origine_55mm/`, `V2_Grille_130mm/`, `V3_Parois_Renforcees_130mm/`, `Elements_Communs_CAO/`, `Presentation/`, `source projet/`, ses rapports dans `Rapports/` | Chef de projet, CAO & simulations V1/V2/V3 + convergence |
| **Arkhis M'hammed** | `Arkhis-cao-variantes` | Variantes géométriques & CAO paramétrée | CAO paramétrée & variantes géométriques |
| **Équipe (commun)** | **`main`** *(synchronisation globale)* | `README.md`, `CONTRIBUTING.md`, `agent.md`, `notes/`, `Rapports/`, `.gitignore`, `.gitattributes` | Branche globale propre réunissant le travail validé |

---

## 3. Architecture stricte du dépôt

Ne jamais casser cette séparation :

```text
projet-support-batterie-ev/
├── V1_Origine_55mm/                           # Version 1 (55 mm) : CAO/ + Simulation_Abaqus/ (Farid El Abisisi)
├── V2_Grille_130mm/                           # Version 2 (grille 130 mm) : CAO/ + Simulation_Abaqus/ (Farid El Abisisi)
├── V3_Parois_Renforcees_130mm/                # Version 3 (parois renforcées 130 mm & V3.1 H90) : CAO/ + Simulation_Abaqus/ (Farid El Abisisi)
├── Optimisation_Topologique/                  # Optimisation topologique, CAO CATIA & validation 3D (Radouane Elarfaoui)
│   ├── cao/                                   # Modèles CATIA (.CATPart), STEP & captures vues/coupes
│   ├── modele/                                # Support_Batterie_TopoOpt.cae & OptProcess_Support.par
│   ├── scripts/                               # Scripts Python Abaqus (chemins pointant vers modele/)
│   ├── images/                                # Captures Abaqus/CAE & courbes de convergence
│   ├── resultats/                             # JSON & CSV extraits
│   ├── validation_3d/                         # Validation EF 3D C3D10 V3.0
│   ├── validation_3d_v31/                     # Validation EF 3D C3D10 & convergence 6 niveaux V3.1
│   └── notes/                                 # Notes complètes (00 à 08 + INDEX.md)
├── Elements_Communs_CAO/                      # Plans techniques V1–V3 & Boulonnerie_SolidWorks/
├── Presentation/                              # Supports de soutenance (Presentation_Finale/, Version 38 diapositives/, Complements/)
├── Rapports/                                  # 01 à 05 : rapports finaux, conception, guides Abaqus, cadrage, captures
├── notes/                                     # Base mémoire interconnectée (.md avec liens croisés, index : notes/INDEX.md)
├── source projet/                             # 01_Choix_Materiaux_Granta_QFD/, 02_Cadrage_et_Normes/, 03_CAO_Sources_Initiales/
├── README.md
├── CONTRIBUTING.md
├── agent.md
├── .gitignore
└── .gitattributes
```

### Règles structurelles impératives
1. **Un dossier par modèle `.cae` / version Abaqus** : ne jamais mélanger deux `.cae` de versions ou de membres différents dans le même dossier.
2. **Tous les rapports PDF / DOCX dans `Rapports/`** : ne pas laisser de PDF ou Word éparpillés dans `Simulation_Abaqus/` ou à la racine.
3. **Ne pas modifier la zone d'un collègue** : aucun membre (ni son agent IA) ne doit modifier ou supprimer les fichiers binaires (`.cae`, `.step`, `.docx`, `.pdf`) d'un autre membre sans son accord explicite.

---

## 4. Workflow de synchronisation Git (entre les 3 membres et `main`)

### Principe général
- **`main`** est la **branche globale de synchronisation** : elle doit toujours rester propre et compilable/cohérente.
- Chaque membre travaille **uniquement sur sa branche personnelle**.
- **Sens 1 (`main` → ma branche)** : avant de commencer une tâche ou après une mise à jour de l'équipe, chacun récupère `main` dans sa branche personnelle.
- **Sens 2 (ma branche → `main`)** : une fois l'étape terminée et vérifiée, le membre pousse sur sa branche personnelle puis fusionne vers `main` via une **Pull Request (PR)** sur GitHub (ou après validation de l'équipe).

### Commandes standard — Récupérer `main` dans sa branche (`main` → ma branche)

> **Important (Git LFS ~4,6 Go) :** `V1_Origine_55mm/Simulation_Abaqus/`, `V2_Grille_130mm/Simulation_Abaqus/` et `V3_Parois_Renforcees_130mm/Simulation_Abaqus/` contiennent les fichiers `.cae`/`.odb`/`.inp` via Git LFS. Sauf besoin explicite d'ouvrir ces `.odb` lourds, toujours ignorer le téléchargement LFS lors de la synchronisation :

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

*(Si Farid ou un collègue souhaite télécharger les gros `.cae`/`.odb` V1/V2/V3 et reconstituer `M357_Grille_Validee.odb`, suivre [Rapports/03 - Guides et Methodologie Abaqus/RESTAURER_RESULTAT_ABAQUS.md](Rapports/03%20-%20Guides%20et%20Methodologie%20Abaqus/RESTAURER_RESULTAT_ABAQUS.md).)*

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
3. **Protéger Git LFS (~4,6 Go)** : toujours exporter `GIT_LFS_SKIP_SMUDGE=1` avant `fetch`, `merge` ou `checkout` sur un poste qui n'a pas besoin des `.odb` V1/V2/V3, et préserver `.gitattributes` intact.
4. **Filtrer strictement les fichiers temporaires Abaqus** : ne jamais commiter `*.rpy*`, `*.rec*`, `*.jnl`, `*.exception`, `*.lck`, `*.SMABulk`, `*.com`, `*.dat`, `*.msg`, `*.sta`, `*.prt`, `*.sim`, `*.ipm`, `*.log`, `abq.app_cache`, ni `Optimisation_Topologique/modele/OptProcess_Support/`, ni de nouveaux `.odb` lourds sans accord du groupe.
5. **Respecter les chemins de travail** :
   - Pour l'optimisation topologique, le *Work Directory* Abaqus/CAE est `Optimisation_Topologique/modele/` et tous les scripts Python se trouvent dans `Optimisation_Topologique/scripts/`.
   - Si un dossier est déplacé, mettre à jour les scripts, `.gitignore`, `.gitattributes`, `README.md`, `CONTRIBUTING.md` et `agent.md` dans le même commit.
6. **Gérer les conflits binaires avec prudence** : Git ne fusionne pas les fichiers `.cae`, `.step`, `.docx`, `.pdf`. En cas de conflit sur un fichier binaire, **s'arrêter immédiatement et demander à l'utilisateur** quelle version conserver.
7. **Ne jamais supprimer de calculs locaux sans accord** : les résultats locaux non suivis par Git (ex. `Job_Baseline.odb`, `OptProcess_Support/SAVE.odb/Job_Baseline_033.odb`) restent sur le disque de l'auteur sauf demande explicite de nettoyage.
8. **Persister les rapports / artefacts en Markdown dans le dépôt** : tout rapport visuel, synthèse technique ou bilan CAO/EF produit pour l'utilisateur (ex. `Optimisation_Topologique/notes/05_cao_3d_catia_support.md`, études de choix de profilé, synthèses de résultats) doit toujours être enregistré en format Markdown (`.md`) avec liens relatifs directement dans le dossier projet concerné (jamais uniquement dans le dossier temporaire d'artefacts de l'assistant).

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
