---
type: index
tags: [memoire, index, moc, m357]
derniere_maj: 2026-12-16
liens:
  - cahier-des-charges.md
  - pack-batterie.md
  - materiaux.md
  - optimisation-topologique.md
  - simulations-v1-v2.md
  - equipe-git.md
  - decisions-et-soutenance.md
---

# Index de la mémoire du projet (`notes/`)

Ce dossier constitue la **base mémoire persistante et interconnectée** du projet **M357 — Support de Batterie EV**.

---

## 1. Règles de mise à jour (à appliquer à chaque nouvelle information)

1. **Classer par type** : identifier la note existante qui correspond au `type` de la nouvelle information (ou créer un nouveau fichier `.md` si aucun type existant ne convient).
2. **Enregistrer proprement** : mettre à jour la section concernée **et** ajouter une entrée datée (`YYYY-MM-DD`) dans `## Journal des ajouts` de la note, ainsi que la date `derniere_maj` dans l'en-tête YAML.
3. **Maintenir les liaisons bidirectionnelles** : si la nouvelle information concerne ou impacte une autre note, ajouter le lien dans `## Liens associés` **dans les deux fichiers** (A → B et B → A).
4. **Actualiser `INDEX.md`** : si une nouvelle note ou une nouvelle liaison majeure est créée, mettre à jour le tableau et le diagramme ci-dessous.

---

## 2. Catalogue des notes

| Fichier | Type | Contenu principal | Liens principaux |
| :--- | :--- | :--- | :--- |
| [cahier-des-charges.md](cahier-des-charges.md) | `exigences` | Norme ONU R100 (M1 ±28g/±15g, vibrations), critères $n \ge 1{,}5$, $u \le 3\text{ mm}$, $f_1 > 50\text{ Hz}$, gain $\ge 15\,\%$ | `pack-batterie`, `materiaux`, `optimisation-topologique`, `simulations-v1-v2`, `decisions-et-soutenance` |
| [pack-batterie.md](pack-batterie.md) | `composant` | Maquette $1\,450 \times 1\,259 \times 169\text{ mm}$ ($330\text{ kg}$), attaches A1–A6 / B1–B6 (Option 2 radiale $X_B = \pm 732{,}74\text{ mm}$), appui central `Set_Centre` ($R=30\text{ mm}$) et cadre `Set_Cadre` ($56\text{ mm}$) | `cahier-des-charges`, `optimisation-topologique`, `simulations-v1-v2`, `decisions-et-soutenance` |
| [materiaux.md](materiaux.md) | `materiaux` | Sélection Granta + QFD (Al 6010-T6 #1 : $91{,}67/100$), propriétés Abaqus, châssis DP600 | `cahier-des-charges`, `optimisation-topologique`, `simulations-v1-v2` |
| [optimisation-topologique.md](optimisation-topologique.md) | `calcul-ef` | Modèle coque `S4R` 45 mm, Option 2 Méthode C monobloc (30/30/20/20, Vol $\le 32\,\%$, `Set_Cadre` + `Step_Torsion`), Cycle 35 : $f_1 = 59{,}27\text{ Hz}$, $30{,}25\text{ MPa}$ ([notes pôle topo](../Optimisation_Topologique/notes/INDEX.md)) | `cahier-des-charges`, `pack-batterie`, `materiaux`, `decisions-et-soutenance`, `equipe-git` |
| [simulations-v1-v2.md](simulations-v1-v2.md) | `calcul-ef` | V1 initiale (117 801 `C3D10`), V2 grille 130 mm (203 474 `C3D10`) & V3 parois renforcées (`12 mm`), `.cae` LFS (~185 Mo) | `cahier-des-charges`, `pack-batterie`, `materiaux`, `equipe-git` |
| [equipe-git.md](equipe-git.md) | `organisation` | Rôles M357, branches Git, arborescence par version (`V1_Origine_55mm/`, `V2_Grille_130mm/`, `V3_Parois_Renforcees_130mm/`, `Optimisation_Topologique/`) + `Rapports/` + `notes/`, règles Git LFS & persistance `.md` | `optimisation-topologique`, `simulations-v1-v2` |
| [decisions-et-soutenance.md](decisions-et-soutenance.md) | `journal-decisions` | Comparatif des 4 campagnes, continuité monobloc Méthode C, choix du profilé ([04](../Optimisation_Topologique/notes/04_choix_profil_cao_3d.md)), CAO CATIA ([05](../Optimisation_Topologique/notes/05_cao_3d_catia_support.md)), validation EF 3D V4 / V4 ([06](../Optimisation_Topologique/notes/06_validation_ef_3d_abaqus.md)), **V4 renforcée `S9_Sweet_H80` / V4 renforcée (`31,99 kg`, `56,91 Hz`)** ([07](../Optimisation_Topologique/notes/07_iteration_v4r_cao_validation_3d.md)) & **convergence 6 niveaux + hybride** ([08](../Optimisation_Topologique/notes/08_etude_convergence_maillage_v4r.md)) | `cahier-des-charges`, `pack-batterie`, `optimisation-topologique` |

---

## 3. Carte des liaisons entre notes

```mermaid
graph LR
    CDC["cahier-des-charges.md"] --- PACK["pack-batterie.md"]
    CDC --- MAT["materiaux.md"]
    CDC --- OPT["optimisation-topologique.md"]
    CDC --- V12["simulations-v1-v2.md"]
    CDC --- DEC["decisions-et-soutenance.md"]
    PACK --- OPT
    PACK --- V12
    PACK --- DEC
    MAT --- OPT
    MAT --- V12
    OPT --- DEC
    OPT --- GIT["equipe-git.md"]
    V12 --- GIT
```

---

## 4. Gabarit d'une nouvelle note

```markdown
---
type: <categorie>
tags: [mot-cle-1, mot-cle-2]
derniere_maj: YYYY-MM-DD
liens:
  - INDEX.md
  - <note-liee>.md
---

# Titre de la note

## Synthèse
...

## Journal des ajouts
- **YYYY-MM-DD** : ...

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Note liée](note-liee.md)
```
