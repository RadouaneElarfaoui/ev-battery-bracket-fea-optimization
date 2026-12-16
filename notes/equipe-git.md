---
type: organisation
tags: [git, branches, workflow, equipe, lfs]
derniere_maj: 2026-12-16
liens:
  - INDEX.md
  - optimisation-topologique.md
  - simulations-v1-v2.md
---

# Équipe M357, arborescence et workflow Git

- **Dépôt GitHub (`origin`)** : `https://github.com/Arkspace659/Abaqus_Project_Support.git`
- **Guides normatifs du dépôt** : [../CONTRIBUTING.md](../CONTRIBUTING.md) · [../agent.md](../agent.md) · [../README.md](../README.md)

## 1. Membres, branches et périmètres

| Membre | Branche Git | Périmètre principal |
| :--- | :--- | :--- |
| **Radouane Elarfaoui** | `Elarfaoui-optimisation-topologique` | `Optimisation_Topologique/` (`modele/`, `scripts/`, `images/`, `resultats/`, `cao/`, `notes/`) |
| **Farid El Abisisi** | `El-Abisisi-simulations-grille` | `V1_Origine_55mm/`, `V2_Grille_130mm/`, `V3_Parois_Renforcees_130mm/`, `Elements_Communs_CAO/`, `source projet/`, ses rapports dans `Rapports/` |
| **Arkhis M'hammed** | `Arkhis-cao-variantes` | CAO paramétrée & variantes géométriques |
| **Commun** | **`main`** | Branche globale de synchronisation (Pull Requests uniquement), `Rapports/`, `notes/`, `README.md`, `CONTRIBUTING.md`, `agent.md` |

## 2. Règles clés de synchronisation
1. **Ne jamais pousser directement sur `main`** et **jamais de `git push --force`**.
2. **Ne jamais mélanger deux `.cae`** dans un même dossier ni mettre des PDF dans `abaqus/` (tous les PDF/DOCX vont dans `Rapports/`).
3. **Éviter les 4,6 Go Git LFS lors des synchronisations** sur les postes qui n'ouvrent pas les `.odb` V1/V2 : toujours utiliser `$env:GIT_LFS_SKIP_SMUDGE="1"` avant `fetch` / `merge` / `checkout`.
4. **Exclure les fichiers temporaires Abaqus** (`*.rpy*`, `*.rec*`, `*.jnl`, `*.exception`, `*.lck`, `*.SMABulk`, `*.com`, `*.dat`, `*.msg`, `*.sta`, `*.prt`, `*.sim`, `*.ipm`, `*.log`, `OptProcess_Support/`).
5. **Persister les rapports et artefacts visuels en Markdown (`.md`) dans le répertoire projet concerné** (ex. [Optimisation_Topologique/notes/05_cao_3d_catia_support.md](../Optimisation_Topologique/notes/05_cao_3d_catia_support.md)) avec des liens relatifs portables, jamais uniquement dans le stockage temporaire d'artefacts de l'assistant.

## Journal des ajouts
- **2026-12-03** : Enregistrement de l'organisation finale des branches et dossiers (`abaqus/`, `Rapports/`, `notes/`, `source projet/`).
- **2026-12-13** : Ajout du dossier `cao/` dans `Optimisation_Topologique/` et de la règle d'enregistrement systématique des rapports/artefacts CAO et EF en format `.md` dans le dépôt (`agent.md` règle 8).
- **2026-12-16** : Mise à jour du périmètre de Farid vers les dossiers par version (`V1_Origine_55mm/`, `V2_Grille_130mm/`, `V3_Parois_Renforcees_130mm/`, `Elements_Communs_CAO/`).

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Optimisation topologique](optimisation-topologique.md)
- [Simulations V1 et V2](simulations-v1-v2.md)
