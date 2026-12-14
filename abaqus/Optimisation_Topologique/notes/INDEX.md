# Index des notes — Optimisation Topologique & CAO 3D (`abaqus/Optimisation_Topologique/notes/`)

Ce dossier regroupe **toutes les notes techniques, guides, résultats et journaux d'avancement** du pôle **Optimisation Topologique & Reconstruction CAO 3D** du projet **M357 — Support de Batterie EV** (responsable : Radouane Elarfaoui, branche `Elarfaoui-optimisation-topologique`).

---

## 1. Sommaire chronologique (ordre de lecture)

| N° | Note | Contenu principal | Statut / Date |
| :---: | :--- | :--- | :---: |
| **00** | [00_journal_avancement.md](00_journal_avancement.md) | **Journal complet du début à aujourd'hui** : chronologie détaillée (`2026-11-30` $\rightarrow$ `2026-12-14`), problèmes résolus, décisions clés et prochaines étapes | À jour (`2026-12-14`) |
| **01** | [01_guide_optimisation_topologique_abaqus.md](01_guide_optimisation_topologique_abaqus.md) | **Guide pas-à-pas Abaqus/Tosca** : construction complète du modèle `S4R` 45 mm, paramètres `OptProcess_Support.par`, captures de chaque étape | À jour (`2026-12-04`) |
| **02** | [02_evolution_campagnes_et_alignement.md](02_evolution_campagnes_et_alignement.md) | **Évolution des 4 campagnes & pièges Abaqus/Tosca** : Initial (`±520`) $\rightarrow$ Option 1 (`±575`) $\rightarrow$ Option 2 libre $\rightarrow$ Méthode C monobloc (`R30 + Set_Cadre + Step_Torsion`) | À jour (`2026-12-13`) |
| **03** | [03_resultats_optimisation_topologique.md](03_resultats_optimisation_topologique.md) | **Résultats complets Cycle 35 (Méthode C)** : vues du treillis, courbes de convergence, 4 cas de charge, 5 modes propres, recette Abaqus/Viewer | À jour (`2026-12-13`) |
| **04** | [04_choix_profil_cao_3d.md](04_choix_profil_cao_3d.md) | **Choix scientifique du profilé CAO 3D** : 7 familles / 59 géométries, Bredt, Ashby, Eurocode 9, écrasement M10, matrice 100 % $\rightarrow$ **`RHS 56 × 55 × 4,0 mm`** | Validé (`2026-12-07`) |
| **05** | [05_cao_3d_catia_support.md](05_cao_3d_catia_support.md) | **Modèle CAO 3D CATIA V5 (`CP1`–`CP6`)** : construction sérielle, export `.CATPart`/`.stp`, vues extérieures et coupes 3D `Z=0` / `X=0` (`24,23 kg`) | Validé (`2026-12-13`) |
| **06** | [06_validation_ef_3d_abaqus.md](06_validation_ef_3d_abaqus.md) | **Validation EF 3D Abaqus (`C3D10`) V3.0** : STEP CATIA (`24,23 kg`), `149 617 C3D10`, `Step_Modal` ($f_1 = 34{,}04\text{ Hz}$), 5 cas statiques, vis M10 EC3 & plan **V3.1** | Validé (`2026-12-13`) |
| **07** | [07_iteration_v31_cao_validation_3d.md](07_iteration_v31_cao_validation_3d.md) | **Itération V3.1 (`H = 80 mm`, `M12`)** : preuve plafond `55 mm`, 21 pré-calculs `H1–H9`, CAO CATIA (`32,03 kg`) & EF 3D fine ($f_1 = 52{,}04\text{ Hz}$, `EC3 <= 0,828`) | Validé (`2026-12-14`) |
| **08** | [08_etude_convergence_maillage_v31.md](08_etude_convergence_maillage_v31.md) | **Étude de convergence de maillage V3.1 (`M1`–`M5_Val`)** : `22k` $\rightarrow$ `127k C3D10`, courbes, Richardson / GCI & vigilance asymptotique sur $f_1$ | **À jour (`2026-12-14`)** |

---

## 2. Tableau de synthèse globale des jalons

| Jalon | Architecture / Modèle | Masse support | Gain vs V1 (`40,41 kg`) | 1ʳᵉ fréquence $f_1$ | Contrainte max ($28g$ X) | Statut |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **V1 Référence** | Grille solide d'origine (`117 801 C3D10`) | `40,41 kg` | — | — | `130,70 MPa` ($2,87\text{ mm}$) | Référence projet |
| **Baseline Topo** | Plaque pleine coque `S4R` ($e = 45\text{ mm}$) | `306,18 kg` | — | `76,28 Hz` | `19,93 MPa` ($0,134\text{ mm}$) | Référence normalisation |
| **Topo Cycle 35** | **Option 2 Méthode C** (`31,85 %` vol, coque `45 mm`) | `97,52 kg` *(eq. 2,5D)* | *(domaine 2,5D)* | **`59,27 Hz`** | **`30,25 MPa`** ($0,342\text{ mm}$) | **100 % monobloc continu** |
| **CAO 3D CATIA V5** | **`RHS 56 × 55 × 4,0 mm`** + 12 douilles + noyau `R45` | **`24,23 kg`** | **`-40,04 %`** *(cible $\le 34,35\text{ kg}$)* | `48,2–55,9 Hz` *(analytique)* | `64,7 MPa` *(analytique)* | **`.CATPart` & `.stp` vérifiés** |
| **Validation EF 3D (`V3.0`)** | STEP CATIA maillé `149 617 C3D10` (`Job_Validation_3D`) | `24,23 kg` | `-40,04 %` | `34,04 Hz` *(< 50 Hz)* | `146,74 MPa` (`p99.9`) / `298,56` pic (`B2`), $1{,}681\text{ mm}$ | Base diagnostique pour V3.1 |
| **Validation EF 3D (`V3.1 H8`)** | **`RHS 56×80`** (`tw 3/tf 4`, col. `72`, `R50`, `12×R26`, `M12`) | **`32,03 kg`** | **`-20,75 %`** *(-2,22 kg vs V2)* | **`52,04 Hz`** *(+2,04 Hz)* | **`210,59 MPa`** (`n = 1,72`), $1{,}248\text{ mm}$ | **Masse, modal, R100 & M12 EC3 VALIDÉS** |

---

## 3. Organisation du répertoire `abaqus/Optimisation_Topologique/`

- [notes/](.) : toutes les notes et synthèses Markdown (`INDEX.md`, `00` à `08`).
- [../modele/](../modele/) : modèle Abaqus/CAE (`Support_Batterie_TopoOpt.cae`) et fichier Tosca (`OptProcess_Support.par`).
- [../scripts/](../scripts/) : scripts Python reproductibles (`build_model.py`, `setup_optimization.py`, extraction et figures).
- [../resultats/](../resultats/) : données chiffrées extraites (`baseline_results.json`, `opt_summary.json`, `opt_history.csv`).
- [../images/](../images/) : captures Abaqus/CAE, schémas d'alignement, plan coté et courbes de convergence.
- [../cao/](../cao/) : modèles natifs CATIA V5 V3.0 & V3.1 (`.CATPart`), exports STEP (`.stp`) et 12 captures 3D/coupes.
- [../validation_3d/](../validation_3d/) : validation EF 3D solide `C3D10` de la V3.0 (`modele/`, `scripts/`, `resultats/validation_3d_results.json`, 6 PNG dans `images/`).
- [../validation_3d_v31/](../validation_3d_v31/) : validation EF 3D solide `C3D10` de la **V3.1 validée** (`modele/`, `scripts/`, `resultats/validation_3d_v31_results.json`, 6 PNG dans `images/`).

---

## 4. Prochaines étapes (suite du pôle)

1. **Vérification asymptotique coque `S4R` (ou recalibrage `V3.2` `H = 85–88 mm`)** : suite à l'étude de convergence [08_etude_convergence_maillage_v31.md](08_etude_convergence_maillage_v31.md) (asymptote Richardson de $f_1$ à `47,7–49,5 Hz` sur `C3D10` mono-couche), vérifier $f_{1,\infty}$ sans verrouillage d'épaisseur et rehausser légèrement si nécessaire pour garantir $f_{1,\infty} > 50\text{ Hz}$.
2. **Choc transitoire ONU R100 (Annexe 9C)** : simulation dynamique temporelle $a_X(t)$, $a_Y(t)$ ($100\text{--}120\text{ ms}$) sur le modèle 3D validé.
3. **Synchronisation Git & soutenance** : finaliser sur `Elarfaoui-optimisation-topologique`, ouvrir la Pull Request vers `main` et préparer les planches comparatives **V1 vs V2 vs Topo 2,5D vs V3.0 vs V3.1** + courbes de convergence.

---

## 5. Liens vers la mémoire globale du dépôt (`notes/`)

- [Index global du projet](../../../notes/INDEX.md)
- [Cahier des charges & ONU R100](../../../notes/cahier-des-charges.md)
- [Pack batterie & fixations](../../../notes/pack-batterie.md)
- [Matériaux (Al 6010-T6 & DP600)](../../../notes/materiaux.md)
- [Synthèse optimisation topologique](../../../notes/optimisation-topologique.md)
- [Décisions techniques & soutenance](../../../notes/decisions-et-soutenance.md)
- [Équipe & règles Git](../../../notes/equipe-git.md)
