# Index des notes — Optimisation Topologique & CAO 3D (`Optimisation_Topologique/notes/`)

Ce dossier regroupe **toutes les notes techniques, guides, résultats et journaux d'avancement** du pôle **Optimisation Topologique & Reconstruction CAO 3D** du projet **M357 — Support de Batterie EV** (responsable : Radouane Elarfaoui, branche `Elarfaoui-optimisation-topologique`).

---

## 1. Sommaire chronologique (ordre de lecture)

| N° | Note | Contenu principal | Statut / Date |
| :---: | :--- | :--- | :---: |
| **00** | [00_journal_avancement.md](00_journal_avancement.md) | **Journal complet du début à aujourd'hui** : chronologie détaillée (`2026-11-30` $\rightarrow$ `2026-12-16`), problèmes résolus, décisions clés et prochaines étapes | À jour (`2026-12-16`) |
| **01** | [01_guide_optimisation_topologique_abaqus.md](01_guide_optimisation_topologique_abaqus.md) | **Guide pas-à-pas Abaqus/Tosca** : construction complète du modèle `S4R` 45 mm, paramètres `OptProcess_Support.par`, captures de chaque étape | À jour (`2026-12-04`) |
| **02** | [02_evolution_campagnes_et_alignement.md](02_evolution_campagnes_et_alignement.md) | **Évolution des 4 campagnes & pièges Abaqus/Tosca** : Initial (`±520`) $\rightarrow$ Option 1 (`±575`) $\rightarrow$ Option 2 libre $\rightarrow$ Méthode C monobloc (`R30 + Set_Cadre + Step_Torsion`) | À jour (`2026-12-13`) |
| **03** | [03_resultats_optimisation_topologique.md](03_resultats_optimisation_topologique.md) | **Résultats complets Cycle 35 (Méthode C)** : vues du treillis, courbes de convergence, 4 cas de charge, 5 modes propres, recette Abaqus/Viewer | À jour (`2026-12-13`) |
| **04** | [04_choix_profil_cao_3d.md](04_choix_profil_cao_3d.md) | **Choix scientifique du profilé CAO 3D** : 7 familles / 59 géométries, Bredt, Ashby, Eurocode 9, écrasement M10, matrice 100 % $\rightarrow$ **`RHS 56 × 55 × 4,0 mm`** | Validé (`2026-12-07`) |
| **05** | [05_cao_3d_catia_support.md](05_cao_3d_catia_support.md) | **Modèle CAO 3D CATIA V5 (`CP1`–`CP6`)** : construction sérielle, export `.CATPart`/`.stp`, vues extérieures et coupes 3D `Z=0` / `X=0` (`24,23 kg`) | Validé (`2026-12-13`) |
| **06** | [06_validation_ef_3d_abaqus.md](06_validation_ef_3d_abaqus.md) | **Validation EF 3D Abaqus (`C3D10`) V4** : STEP CATIA (`24,23 kg`), `149 617 C3D10`, `Step_Modal` ($f_1 = 34{,}04\text{ Hz}$), 5 cas statiques, vis M10 EC3 & plan **V4 renforcée** | Validé (`2026-12-13`) |
| **07** | [07_iteration_v4r_cao_validation_3d.md](07_iteration_v4r_cao_validation_3d.md) | **Itération V4 renforcée (`S9_Sweet_H80`, 4 renforts, `M12`)** : pré-dim. `S1–S10`, CAO CATIA (`31,99 kg`), audit STEP & EF 3D fine ($f_1 = 56{,}91\text{ Hz}$, $n \ge 1{,}99$, `EC3 <= 0,789`) | Validé (`2026-12-16`) |
| **08** | [08_etude_convergence_maillage_v4r.md](08_etude_convergence_maillage_v4r.md) | **Étude de convergence V4 renforcée (`M1`–`M5_Val`)** : `20k` $\rightarrow$ `104k C3D10`, courbes, Richardson / GCI & référence continue hybride (`50,10–51,24 Hz`) | **À jour (`2026-12-16`)** |

---

## 2. Tableau de synthèse globale des jalons

| Jalon | Architecture / Modèle | Masse support | Gain vs V1 (`40,41 kg`) | 1ʳᵉ fréquence $f_1$ | Contrainte max ($28g$ X) | Statut |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **V1 Référence** | Grille solide d'origine (`117 801 C3D10`) | `40,41 kg` | — | — | `130,70 MPa` ($2,87\text{ mm}$) | Référence projet |
| **Baseline Topo** | Plaque pleine coque `S4R` ($e = 45\text{ mm}$) | `306,18 kg` | — | `76,28 Hz` | `19,93 MPa` ($0,134\text{ mm}$) | Référence normalisation |
| **Topo Cycle 35** | **Option 2 Méthode C** (`31,85 %` vol, coque `45 mm`) | `97,52 kg` *(eq. 2,5D)* | *(domaine 2,5D)* | **`59,27 Hz`** | **`30,25 MPa`** ($0,342\text{ mm}$) | **100 % monobloc continu** |
| **CAO 3D CATIA V5** | **`RHS 56 × 55 × 4,0 mm`** + 12 douilles + noyau `R45` | **`24,23 kg`** | **`-40,04 %`** *(cible $\le 34,35\text{ kg}$)* | `48,2–55,9 Hz` *(analytique)* | `64,7 MPa` *(analytique)* | **`.CATPart` & `.stp` vérifiés** |
| **Validation EF 3D (`V4`)** | STEP CATIA maillé `149 617 C3D10` (`Job_Validation_3D`) | `24,23 kg` | `-40,04 %` | `34,04 Hz` *(< 50 Hz)* | `146,74 MPa` (`p99.9`) / `298,56` pic (`B2`), $1{,}681\text{ mm}$ | Base diagnostique pour V4 renforcée |
| **Validation EF 3D (`V4 renforcée S9`)** | **`S9_Sweet_H80`** (`tw 3/tf 4,3`, col. `76`, `4×44 mm`, `R50`, `A R20/B R26`, `M12`) | **`31,99 kg`** | **`-20,84 %`** *(-2,26 kg vs V2)* | **`56,91 Hz`** *(hyb. `50,1–51,2`)* | **`175,91 MPa`** (`n=2,06`), $0{,}749\text{ mm}$ | **100 % CONFORME (Masse, Modal, 5 cas, EC3)** |

---

## 3. Organisation du répertoire `Optimisation_Topologique/`

- [notes/](.) : toutes les notes et synthèses Markdown (`INDEX.md`, `00` à `08`).
- [../modele/](../modele/) : modèle Abaqus/CAE (`Support_Batterie_TopoOpt.cae`) et fichier Tosca (`OptProcess_Support.par`).
- [../scripts/](../scripts/) : scripts Python reproductibles (`build_model.py`, `setup_optimization.py`, extraction et figures).
- [../resultats/](../resultats/) : données chiffrées extraites (`baseline_results.json`, `opt_summary.json`, `opt_history.csv`).
- [../images/](../images/) : captures Abaqus/CAE, schémas d'alignement, plan coté et courbes de convergence.
- [../cao/](../cao/) : modèles natifs CATIA V5 V4 & V4 renforcée (`.CATPart`), exports STEP (`.stp`) et 12 captures 3D/coupes.
- [../validation_3d_v4/](../validation_3d_v4/) : validation EF 3D solide `C3D10` de la V4 (`modele/`, `scripts/`, `resultats/validation_3d_results.json`, 6 PNG dans `images/`).
- [../validation_3d_v4r/](../validation_3d_v4r/) : validation EF 3D solide `C3D10` de la **V4 renforcée validée** (`modele/`, `scripts/`, `resultats/validation_3d_v4r_results.json`, 6 PNG dans `images/`).

---

## 4. Prochaines étapes (suite du pôle)

1. **Choc transitoire ONU R100 (Annexe 9C)** : simulation dynamique temporelle $a_X(t)$, $a_Y(t)$ ($100\text{--}120\text{ ms}$) sur le modèle 3D validé (`S9_Sweet_H80`).
2. **Synchronisation Git & soutenance** : finaliser sur `Elarfaoui-optimisation-topologique`, ouvrir la Pull Request vers `main` et préparer les planches comparatives **V1 vs V2 vs Topo 2,5D vs V4 vs V4 renforcée** + courbes de convergence.

---

## 5. Liens vers la mémoire globale du dépôt (`notes/`)

- [Index global du projet](../../notes/INDEX.md)
- [Cahier des charges & ONU R100](../../notes/cahier-des-charges.md)
- [Pack batterie & fixations](../../notes/pack-batterie.md)
- [Matériaux (Al 6010-T6 & DP600)](../../notes/materiaux.md)
- [Synthèse optimisation topologique](../../notes/optimisation-topologique.md)
- [Décisions techniques & soutenance](../../notes/decisions-et-soutenance.md)
- [Équipe & règles Git](../../notes/equipe-git.md)
