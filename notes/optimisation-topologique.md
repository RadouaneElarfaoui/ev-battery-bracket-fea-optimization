---
type: calcul-ef
tags: [abaqus, tosca, optimisation-topologique, simp, radouane-elarfaoui, s4r]
derniere_maj: 2026-12-13
liens:
  - INDEX.md
  - cahier-des-charges.md
  - pack-batterie.md
  - materiaux.md
  - decisions-et-soutenance.md
  - equipe-git.md
---

# Optimisation topologique 2,5D (Abaqus + Tosca)

**Responsable** : Radouane Elarfaoui · **Dossier** : [../abaqus/Optimisation_Topologique/](../abaqus/Optimisation_Topologique/) · **Notes détaillées** : [INDEX pôle optimisation](../abaqus/Optimisation_Topologique/notes/INDEX.md) · **Guide** : [01_guide_optimisation_topologique_abaqus.md](../abaqus/Optimisation_Topologique/notes/01_guide_optimisation_topologique_abaqus.md)

## 1. Modèle de base (`Support_Batterie_TopoOpt.cae`, Option 2 Méthode C)
- **Géométrie** : plaque coque 3D (`Shell` `S4R`/`S3`, **15 542 éléments coques**, 15 389 nœuds, 16 faces), $1\,600 \times 1\,575\text{ mm}$, épaisseur équivalente **$45\text{ mm}$** (donne $f_1 = 76{,}28\text{ Hz} > 50\text{ Hz}$ à l'état plein avec le cadre périphérique).
- **Zones partitionnées figées (`Set_Frozen_AB`)** : 6 disques A ($R=22\text{ mm}$, $X = \pm 575, 0$, $Y = \pm 565$), 6 disques B ($R=22\text{ mm}$, alignés radialement sur A et Centre à $X = \pm 732{,}74, 0$, $Y = \pm 720$), appui central rééquilibré `Set_Centre` (**$R=30\text{ mm}$**), et **cadre périphérique continu `Set_Cadre`** (largeur $56\text{ mm}$, $[-760, 760] \times [-748, 748]$ ext.).
- **Batterie** : masse $0{,}330\text{ t}$ + inerties sur `RP-1` en $(0 ; 0 ; 84{,}502)\text{ mm}$, reliée aux 6 disques A + `Set_Centre` ($R=30\text{ mm}$, ~23,7 % vs 76,3 % sur A) par un couplage **`Distributing`**.
- **Steps & charges** : `Step_Modal` (Lanczos, 10 modes), `Step_Poids` ($1g$ $-Z$), `Step_ChocX` ($28g$ $X$), `Step_ChocY` ($15g$ $Y$) et **`Step_Torsion`** ($\pm 3{,}288325\text{ MPa}$ soit $\pm 5\,000\text{ N}$/plot en diagonale sur `A1/A6` vs `A3/A4`).
- **Validation baseline (`Job_Baseline`)** : $\sum RF$ exact à $0{,}00\,\%$ (dont couple nul en torsion), $\sigma_{VM,\max} = 19{,}93\text{ MPa}$ ($28g$ $X$), $f_1 = 76{,}28\text{ Hz}$.

## 2. Paramétrage Tosca (`OptProcess_Support.par`)
- **Algorithme** : `GENERAL_OPTIMIZATION` (*Sensitivity-based*, méthode SIMP), obligatoire pour combiner statique + modal.
- **Fonction objectif (minimiser l'énergie de déformation normalisée)** :
  - **30 % Choc X** ($w_X = 0{,}30 / 1741{,}606$) + **30 % Choc Y** ($w_Y = 0{,}30 / 468{,}041$) + **20 % Poids Z** ($w_Z = 0{,}20 / 106{,}717$) + **20 % Torsion** ($w_T = 0{,}20 / 379{,}847$).
- **Contraintes** : **Volume $\le 32\,\%$** du plein (`DR_Volume`) et **$f_1 \ge 50\text{ Hz}$** (`DR_Freq1`, identifiant script `DYN_FREQ`).
- **Restrictions géométriques** : `Frozen area` sur `Set_Frozen_AB` (plots + `Set_Centre` + `Set_Cadre`) + double symétrie planaire (`XZ` et `YZ`).

## 3. Résultats obtenus au Cycle 35 (`Job_Baseline_035.odb`, Option 2 Méthode C monobloc)
- **Fraction volumique** : **$31{,}85\,\%$** ($97{,}52\text{ kg}$ en coque massive $45\text{ mm}$, soit $-68{,}15\,\%$ vs $306{,}18\text{ kg}$ plein).
- **Objectif normalisé** : $5{,}63$ (Cycle 0) $\rightarrow$ **$1{,}74$** (Cycle 35), soit **$-69{,}0\,\%$**.
- **Choc X ($28g$)** : $\sigma_{VM,\max} = \mathbf{30{,}25\text{ MPa}}$ ($n = 11{,}97 \ge 1{,}5$), $u_{\max} = \mathbf{0{,}342\text{ mm}}$ ($u_{RP} = 0{,}082\text{ mm}$).
- **Choc Y ($15g$)** : $\sigma_{VM,\max} = \mathbf{17{,}03\text{ MPa}}$ ($n = 21{,}26$), $u_{\max} = \mathbf{0{,}199\text{ mm}}$.
- **Torsion diagonale ($\pm 5\text{ kN}$)** : $\sigma_{VM,\max} = \mathbf{20{,}70\text{ MPa}}$ ($n = 17{,}49$), $u_{\max} = \mathbf{0{,}182\text{ mm}}$.
- **1ʳᵉ fréquence propre $f_1$** : **$59{,}27\text{ Hz}$** ($> 50\text{ Hz}$ validé, remontée depuis $33{,}22\text{ Hz}$ au cycle 0 ; $f_2 = 118{,}15\text{ Hz}$).
- **Séparation binaire & topologie monobloc** : **5 255 éléments** $\ge 0{,}35$ et **5 051** $\ge 0{,}50$ (sur 15 544) → structure **100 % reliée (monobloc)** : **cadre périphérique + grande croix en X complète à $44{,}5^\circ$ (B–A–Centre–A–B) + colonne centrale triangulée**.

### Synthèse comparative des 4 campagnes d'optimisation

| Campagne | Vol. / Masse | Objectif | Choc X `28g` ($\sigma_{VM}$ / $u_{\max}$) | Choc Y `15g` ($\sigma_{VM}$ / $u_{\max}$) | $f_1$ (Hz) | Continuité |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Initial** (`±520 mm`, 25 %) | `24,98 %` (`76,48 kg`) | `3,51` | `51,00 MPa` / `0,583 mm` | `16,38 MPa` / `0,175 mm` | `48,13` | Monobloc (croix + centre) |
| **Option 1** (vertical `±575 mm`, 25 %) | `24,96 %` (`76,41 kg`) | `3,27` | `43,39 MPa` / `0,513 mm` | `17,94 MPa` / `0,187 mm` | `46,93` | Monobloc (grille + centre) |
| **Option 2 libre** (radial `±732,74 mm`, 25 %) | `24,99 %` (`76,51 kg`) | `3,93` | `44,56 MPa` / `0,528 mm` | `22,05 MPa` / `0,206 mm` | `46,04` | 5 îlots déconnectés |
| **Option 2 Méthode C** (radial, `32 %`, **retenue**) | **`31,85 %` (`97,52 kg`)** | **`1,74`** | **`30,25 MPa` / `0,342 mm`** | **`17,03 MPa` / `0,199 mm`** | **`59,27`** | **100 % monobloc continu** |

## 4. Recette de visualisation dans Abaqus/Viewer
1. Ouvrir `abaqus/Optimisation_Topologique/modele/OptProcess_Support/SAVE.odb/Job_Baseline_035.odb`.
2. `Step_Modal` (dernier frame), variable **`MAT_PROP_NORMALIZED`**, affichage *Contours on Undeformed Shape*.
3. `Tools` → `Display Group` → `Create...` → `Item: Elements`, `Method: Result value`, `Field Output: MAT_PROP_NORMALIZED`, plage `0.35` à `1`, cliquer **`Replace`** (groupe enregistré `Treillis_Monobloc_035`, `5 255` éléments en vue `EXTERIOR`).

## Journal des ajouts
- **2026-12-03** : Capitalisation complète depuis `resultats/baseline_results.json`, `resultats/opt_summary.json`, `scripts/setup_optimization.py` et `guide_optimisation_topologique_abaqus.md`.
- **2026-12-03** : Recalcul complet (35 cycles, `Job_Baseline_035.odb`) après alignement colinéaire des fixations châssis **B1–B6** sur **A1–A6** à $X = \pm 575\text{ mm}$ ($\sigma_{VM,\max}$ sous 28g réduit de $51{,}0\text{ MPa}$ à $43{,}4\text{ MPa}$, objectif réduit à $3{,}27$).
- **2026-12-04** : Passage à l'**Option 2 (alignement radial par le centre)** à $X_B = \pm 732{,}74\text{ mm}$, recalculé via MCP Abaqus (`Job_Baseline_035.odb`) : $\sigma_{VM,\max}(28g) = 44{,}56\text{ MPa}$, $u_{\max} = 0{,}528\text{ mm}$, $f_1 = 46{,}04\text{ Hz}$, 4 pattes d'angle orientées à $44{,}5^\circ$ + colonne centrale (5 îlots séparés).
- **2026-12-04** : Application de la **Méthode C** sur l'Option 2 radiale (`R_CENTRE = 30 mm`, cadre périphérique figé `Set_Cadre` de $56\text{ mm}$, ajout cas `Step_Torsion`, volume $\le 32\,\%$, 35 cycles) : structure **100 % monobloc continue** (cadre + croix en X complète + colonne centrale), $\sigma_{VM,\max}(28g) = \mathbf{30{,}25\text{ MPa}}$, $u_{\max} = \mathbf{0{,}342\text{ mm}}$, $f_1 = \mathbf{59{,}27\text{ Hz}} > 50\text{ Hz}$ ; ajout du tableau comparatif des 4 campagnes et du groupe `Treillis_Monobloc_035`.
- **2026-12-13** : Structuration du répertoire dédié [../abaqus/Optimisation_Topologique/notes/](../abaqus/Optimisation_Topologique/notes/INDEX.md) regroupant le journal d'avancement (`00`), le guide (`01`), l'évolution des campagnes (`02`), les résultats Cycle 35 (`03`), le choix scientifique du profilé `RHS 56×55×4,0` (`04`) et la reconstruction CAO 3D CATIA V5 (`05`).

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Notes du pôle Optimisation Topologique](../abaqus/Optimisation_Topologique/notes/INDEX.md)
- [Cahier des charges et ONU R100](cahier-des-charges.md)
- [Pack batterie et fixations](pack-batterie.md)
- [Matériaux (Al 6010-T6 & DP600)](materiaux.md)
- [Décisions et soutenance](decisions-et-soutenance.md)
- [Équipe et workflow Git](equipe-git.md)
