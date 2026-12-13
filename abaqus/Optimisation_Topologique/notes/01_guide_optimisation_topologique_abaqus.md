# Guide complet — Optimisation topologique du support batterie M357 dans Abaqus/CAE

Ce guide est un **pas-à-pas reproductible** pour réaliser l'optimisation topologique « 2,5D » (plaque coque 3D `Shell` dans le plan $XY$) du support de batterie véhicule électrique **M357 (Sujet n° 3)** dans **Abaqus/CAE 2024** (module `Optimization` / moteur **Tosca Structure**).

- **Fichier Abaqus/CAE final** : `abaqus/Optimisation_Topologique/modele/Support_Batterie_TopoOpt.cae`
- **Modèle** : `Model-1`
- **Solveur / Optimiseur** : Abaqus/Standard + Tosca Structure (`GENERAL_OPTIMIZATION`)
- **Scripts reproductibles** : `scripts/build_model.py`, `scripts/setup_optimization.py`, `scripts/extract_baseline.py`, `scripts/extract_opt_results.py`, `scripts/plot_convergence.py`, `scripts/render_opt_results.py` (dans `abaqus/Optimisation_Topologique/`)
- **Système d'unités cohérent (`mm – N – s – tonne – MPa`)** :
  - Longueurs : $\text{mm}$
  - Forces : $\text{N}$
  - Contraintes / Modules : $\text{MPa}$ ($\text{N/mm}^2$)
  - Masses : $\text{tonne}$ ($1\text{ kg} = 10^{-3}\text{ tonne}$)
  - Masses volumiques : $\text{tonne/mm}^3$
  - Accélérations : $\text{mm/s}^2$ ($1g = 9\,810\text{ mm/s}^2$)
  - Inerties : $\text{tonne}\cdot\text{mm}^2$

> **Prérequis obligatoire avant de commencer dans Abaqus/CAE :**
> Régler le répertoire de travail sur le dossier `abaqus/Optimisation_Topologique/modele/` du projet afin d'éviter d'écrire dans `C:\Windows\system32` ou dans un autre projet :
> **`File` → `Set Work Directory...`** → `C:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique\modele`

---

## 1. Données d'entrée du modèle (cahier des charges M357)

| Paramètre | Valeur retenue | Unité Abaqus | Origine / Remarque |
| :--- | :--- | :--- | :--- |
| Encombrement du support plein | $1\,600 \times 1\,575$ | $\text{mm}$ | $X \in [-800, +800]$, $Y \in [-787{,}5, +787{,}5]$ |
| Épaisseur équivalente coque (`Shell`) | $45{,}0$ | $\text{mm}$ | Cohérente avec la hauteur réelle $h = 48\text{ mm}$ des profilés ; donne $f_1 = 76{,}28\text{ Hz} > 50\text{ Hz}$ à l'état plein (Méthode C) |
| Matériau (`Al_6010_T6`) | $E = 69\,000$, $\nu = 0{,}33$ | $\text{MPa}$, — | Aluminium 6010-T6 retenu (QFD #1) |
| Densité aluminium 6010-T6 | $\rho = 2{,}70 \times 10^{-9}$ | $\text{tonne/mm}^3$ | $2\,700\text{ kg/m}^3$ |
| Limite élastique $R_e$ / Admissible | $R_e = 362$ / $\sigma_{adm} = 241{,}3$ | $\text{MPa}$ | Critère de sécurité projet $n = R_e / \sigma_{VM,\max} \ge 1{,}5$ |
| Masse batterie simplifiée (`RP-Batterie`) | $330\text{ kg} = 0{,}330$ | $\text{tonne}$ | Appliquée au CG $(0 ; 0 ; 84{,}502)\text{ mm}$ |
| Inerties batterie ($1450 \times 1259 \times 169$) | $I_{xx}=44\,380$, $I_{yy}=58\,600$, $I_{zz}=101\,400$ | $\text{tonne}\cdot\text{mm}^2$ | Bloc homogène $0{,}330\text{ t}$ |
| Zones de fixation ($\varnothing 44\text{ mm}$, $R = 22\text{ mm}$) | 6 attaches **A** + 6 attaches **B** | $\text{mm}$ | Zones figées (*Frozen Area*) |
| Zone d'appui central pack (`Set_Centre`) | Disque $R = 30\text{ mm}$ en $(0 ; 0)$ | $\text{mm}$ | Rééquilibré pour le couplage (~23,7 % vs 76,3 % sur A1–A6) afin d'éviter la sur-concentration au centre |
| Cadre périphérique figé (`Set_Cadre`) | Couronne rectangulaire $56\text{ mm}$ ($[-760,760]\times[-748,748]$ ext.) | $\text{mm}$ | Garantit la continuité monobloc autour des 6 attaches châssis B (`12,91 %` de la plaque) |
| Cas 1 — Poids propre ($1g$ en $-Z$) | $g_Z = -9\,810$ | $\text{mm/s}^2$ | Roulage normal |
| Cas 2 — Choc longitudinal ($+28g$ $X$ + $1g$ $-Z$) | $a_X = 274\,680$, $a_Z = -9\,810$ | $\text{mm/s}^2$ | ONU R100 Annexe 9C (pic enveloppe M1) |
| Cas 3 — Choc transversal ($+15g$ $Y$ + $1g$ $-Z$) | $a_Y = 147\,150$, $a_Z = -9\,810$ | $\text{mm/s}^2$ | ONU R100 Annexe 9C (pic enveloppe M1) |
| Cas 4 — Torsion diagonale (`Step_Torsion`) | $\pm 3{,}288325\text{ MPa}$ ($\pm 5\,000\text{ N}$/plot) | $\text{MPa}$ | Couple auto-équilibré sur A1/A6 vs A3/A4 forçant la croix en X |
| Critère modal | $f_1 > 50\text{ Hz}$ | $\text{Hz}$ | Fréquence propre de l'ensemble chargé (support + 330 kg) |

### Coordonnées des zones de fixation et d'appui (repère STEP centré)

| Groupe | Points | Coordonnées $(X, Y)$ en $\text{mm}$ | Rôle mécanique |
| :--- | :--- | :--- | :--- |
| **A1 – A3** | 3 disques ($R=22$) | $(-575, -565)$, $(0, -565)$, $(+575, -565)$ | Batterie $\rightarrow$ Support (couplage `Distributing`) |
| **A4 – A6** | 3 disques ($R=22$) | $(-575, +565)$, $(0, +565)$, $(+575, +565)$ | Batterie $\rightarrow$ Support (couplage `Distributing`) |
| **Centre** | 1 disque ($R=30$) | $(0, 0)$ | Appui central du pack sous le plancher (couplage `Distributing`, rééquilibré) |
| **B1 – B3** | 3 disques ($R=22$) | $(-732{,}74,\; -720)$, $(0, -720)$, $(+732{,}74,\; -720)$ | Support $\rightarrow$ Châssis (`Encastre`, alignés radialement sur A et Centre) |
| **B4 – B6** | 3 disques ($R=22$) | $(-732{,}74,\; +720)$, $(0, +720)$, $(+732{,}74,\; +720)$ | Support $\rightarrow$ Châssis (`Encastre`, alignés radialement sur A et Centre) |

![Plan coté dimensionnel Option 2 (alignement radial par le centre)](../images/plan_cote_option2_radial.png)

---

## 2. Construction pas à pas du modèle dans Abaqus/CAE

### Étape 1 — Module `Part` : plaque pleine et partitions des fixations + appui central

1. Aller dans **`Module: Part`** → **`Part` → `Create...`** :
   - **Name** : `Support_Plein`
   - **Modeling Space** : **`3D`**, **Type** : **`Deformable`**
   - **Base Feature** : **`Shell`**, **`Planar`**, **Approximate size** : `2500`
2. Esquisser un **rectangle** (`Create Lines: Rectangle`) entre **`(-800, -787.5)`** et **`(800, 787.5)`**, puis cliquer **`Done`** (plaque $1\,600 \times 1\,575\text{ mm}$ centrée à l'origine).
3. Partitionner les **12 disques A/B** ($R = 22\text{ mm}$), le **disque d'appui central** ($R = 30\text{ mm}$) et le **cadre périphérique `Set_Cadre`** (largeur $56\text{ mm}$) :
   - Menu **`Tools` → `Partition...`** → Type : **`Face`**, Method : **`Sketch`**.
   - Sélectionner la face de la plaque → **`Done`**, puis sélectionner l'arête verticale de droite ($X = 800$) pour orienter l'esquisse.
   - Tracer les deux rectangles concentriques du cadre (`(-760, -748) → (760, 748)` et `(-704, -692) → (704, 692)`), les **12 cercles** de rayon `22` mm aux coordonnées A1–A6 et B1–B6, plus **1 cercle** de rayon `30` mm centré en `(0, 0)`, puis valider (**`Done`**).
4. Créer les **Sets** dans l'arbre (`Parts → Support_Plein → Sets`) :
   - `Set_A` : les **6 disques A** (ainsi que `Set_A_Diag1` pour A1/A6 et `Set_A_Diag2` pour A3/A4).
   - `Set_B` : les **6 disques B**.
   - `Set_Centre` : le **disque central** en `(0, 0)`.
   - `Set_Cadre` : la **couronne périphérique** englobant les 6 plots B.
   - `Set_Frozen_AB` : les **13 disques + le cadre** (`Set_A` + `Set_B` + `Set_Centre` + `Set_Cadre`, zones figées pour l'optimisation).
   - `Set_Design` : les faces optimisables (intérieure + bordure externe).
   - `Set_All` : **toutes les 16 faces**.

![Géométrie et partitions des 13 zones figées](../images/etape1_geometrie_partitions.png)

---

### Étape 2 — Module `Property` : matériau Aluminium 6010-T6 et section coque

1. Aller dans **`Module: Property`**.
2. **`Material` → `Create...`** → **Name** : `Al_6010_T6` :
   - **`General` → `Density`** : `2.70e-9` ($\text{tonne/mm}^3$).
   - **`Mechanical` → `Elasticity` → `Elastic`** : Young's Modulus = `69000`, Poisson's Ratio = `0.33`.
3. **`Section` → `Create...`** → **Name** : `Sec_Support_Shell` :
   - **Category** : **`Shell`**, **Type** : **`Homogeneous`**
   - **Shell thickness** (`Value`) : **`45`** ($\text{mm}$ — épaisseur équivalente représentative de la raideur de flexion des profilés de hauteur $h = 48\text{ mm}$, garantissant $f_1 > 50\text{ Hz}$ à l'état plein avant allègement)
   - **Material** : `Al_6010_T6`
   - **Integration rule** : `Simpson`, **Thickness integration points** : `5`
4. **`Assign` → `Section`** : sélectionner **`Set_All`** et affecter **`Sec_Support_Shell`** (*Middle surface*).

![Affectation de la section coque Al 6010-T6](../images/etape2_section_proprietes.png)

---

### Étape 3 — Modules `Assembly` et `Interaction` : masse batterie 330 kg et couplage

1. Aller dans **`Module: Assembly`**.
2. **`Instance` → `Create...`** : sélectionner `Support_Plein` (**`Dependent (mesh on part)`**) → `OK`.
3. **`Tools` → `Reference Point...`** : saisir les coordonnées du centre de gravité de la batterie **`0, 0, 84.502`** (création de `RP-1`).
4. Créer un Set sur ce point (`Assembly → Sets → Create`) nommé **`Set_RP_Batterie`**.
5. Aller dans **`Module: Interaction`** :
   - **`Special` → `Inertia` → `Create...`** → Name : `Mass_Batterie`, Type : **`Point mass/inertia`** :
     - Sélectionner **`Set_RP_Batterie`**.
     - **Mass** (`Isotropic`) : **`0.330`** ($\text{tonne} = 330\text{ kg}$).
     - **Rotary Inertia** : $I_{11} = \text{44380}$, $I_{22} = \text{58600}$, $I_{33} = \text{101400}$ ($\text{tonne}\cdot\text{mm}^2$).
   - **`Constraint` → `Create...`** → Name : `Coupling_Batterie_A`, Type : **`Coupling`** :
     - **Control point** : **`Set_RP_Batterie`**.
     - **Surface** : sélectionner les **6 disques A + le disque central** (`Support_Plein-1.Set_A` + `Support_Plein-1.Set_Centre`, face supérieure *Brown / Side1*).
     - **Coupling type** : **`Distributing`** (*Weighting method* : `Uniform`), tous les DDL cochés (`U1, U2, U3, UR1, UR2, UR3`).
     - *Pourquoi `Distributing` ?* Contrairement à `Kinematic`, il transmet la masse et les efforts d'inertie sans rigidifier artificiellement la plaque entre les points d'appui.

![Assemblage avec RP batterie et couplage Distributing](../images/etape3_assemblage_rp_coupling.png)

---

### Étape 4 — Modules `Step` et `Load` : cas modal, poids propre et chocs 28g / 15g

1. Aller dans **`Module: Step`**.
2. Créer 5 steps successifs (`Step → Create...`) :
   - **`Step_Modal`** (après `Initial`) : Type **`Linear perturbation → Frequency`**, Eigensolver **`Lanczos`**, Number of eigenvalues requested = **`10`**.
   - **`Step_Poids`** (après `Step_Modal`) : Type **`General → Static, General`** (`Nlgeom: Off`).
   - **`Step_ChocX`** (après `Step_Poids`) : Type **`General → Static, General`** (`Nlgeom: Off`).
   - **`Step_ChocY`** (après `Step_ChocX`) : Type **`General → Static, General`** (`Nlgeom: Off`).
   - **`Step_Torsion`** (après `Step_ChocY`) : Type **`General → Static, General`** (`Nlgeom: Off`) — torsion diagonale auto-équilibrée.
3. **`Output` → `Field Output Requests`** : dans `F-Output-Static` (créé à `Step_Poids`, propagé jusqu'à `Step_Torsion`), vérifier que **`S`**, **`E`**, **`U`**, **`RF`** et **`ENER`** (*Strain energy*, indispensable pour l'optimisation) sont cochés.
4. Aller dans **`Module: Load`** :
   - **`BC` → `Create...`** (`BC_Encastrement_B`, dans `Initial`) : Type **`Symmetry/Antisymmetry/Encastre`**, région **`Support_Plein-1.Set_B`**, choisir **`ENCASTRE`**.
   - **`Load` → `Create...`** :
     - **Règle importante pour le module `Optimization`** : Abaqus interdit l'option *Whole Model* sur une charge `Gravity` en optimisation topologique, et interdit d'inclure un Reference Point dans la région d'une `Gravity`. On sépare donc proprement :
       1. **`Gravity`** appliquée uniquement sur la plaque (**`Support_Plein-1.Set_All`**) pour l'inertie propre du support :
          - `Grav_Poids` (`Step_Poids`) : `Component 3 = -9810` → désactiver dans `Step_ChocX`.
          - `Grav_ChocX` (`Step_ChocX`) : `Component 1 = 274680`, `Component 3 = -9810` → désactiver dans `Step_ChocY`.
          - `Grav_ChocY` (`Step_ChocY`) : `Component 2 = 147150`, `Component 3 = -9810` → désactiver dans `Step_Torsion`.
       2. **`Concentrated force`** appliquée sur **`Set_RP_Batterie`** pour les efforts d'inertie des $330\text{ kg}$ de la batterie :
          - `CF_Bat_Poids` (`Step_Poids`) : `CF3 = -3237.3` → désactiver dans `Step_ChocX`.
          - `CF_Bat_ChocX` (`Step_ChocX`) : `CF1 = 90644.4`, `CF3 = -3237.3` → désactiver dans `Step_ChocY`.
          - `CF_Bat_ChocY` (`Step_ChocY`) : `CF2 = 48559.5`, `CF3 = -3237.3` → désactiver dans `Step_Torsion`.
       3. **`Pressure`** dans `Step_Torsion` (couple de gauchissement diagonal piloté en force sur les plots A déjà figés) :
          - `Press_Tors_Pos` sur `Surf_A_Diag1` (A1, A6) : $+3{,}288325\text{ MPa}$ ($+5\,000\text{ N}$/plot).
          - `Press_Tors_Neg` sur `Surf_A_Diag2` (A3, A4) : $-3{,}288325\text{ MPa}$ ($-5\,000\text{ N}$/plot).

![Conditions aux limites et chargement dans Step_ChocX](../images/etape4_charges_cl.png)

---

### Étape 5 — Module `Mesh` : maillage coque `S4R` raffiné aux fixations

1. Aller dans **`Module: Mesh`** (sélectionner **`Object: Part → Support_Plein`**).
2. **`Seed` → `Part...`** : Approximate global size = **`25`**.
3. **`Seed` → `Edges...`** : sélectionner les **13 cercles** (Size = **`10`**, Constraint = **`Finer`**) et les **8 arêtes du cadre** `Set_Cadre` (Size = **`15`**, Constraint = **`Finer`**).
4. **`Mesh` → `Controls...`** : sélectionner toutes les faces → **Quad-dominated**, Technique = **`Free`**.
5. **`Mesh` → `Element Type...`** : sélectionner toutes les faces → **`Standard`**, **`Linear`**, **`Shell`** (`S4R` / `S3`).
6. **`Mesh` → `Part` (`Yes`)** : maillage généré avec **15 389 nœuds** et **15 542 éléments coques** (`S4R` / `S3`).
7. Enregistrer le modèle : **`File` → `Save As...`** → `Support_Batterie_TopoOpt.cae`.

![Maillage S4R avec raffinement local aux zones de fixation et au centre](../images/etape5_maillage.png)

---

### Étape 6 — Module `Job` : calcul de référence (`Job_Baseline`) et vérification

Avant de lancer l'optimisation topologique, on vérifie la physique du modèle plein (`Support_Batterie_TopoOpt.cae`).

1. Aller dans **`Module: Job`** → **`Job` → `Create...`** :
   - **Name** : `Job_Baseline`, **Model** : `Model-1`.
   - Onglet **`Parallelization`** : cocher *Use multiple processors* = **`2`** (nombre de CPU de la machine).
2. **`Job` → `Submit`** (ou en terminal : `abaqus job=Job_Baseline cpus=2 interactive`).
3. Dans **`Module: Visualization`**, ouvrir `Job_Baseline.odb` et contrôler :

| Grandeur vérifiée (plaque pleine $45\text{ mm}$, $m_{plaque} = 306{,}18\text{ kg}$) | `Step_Poids` ($1g$ $-Z$) | `Step_ChocX` ($28g$ $X$) | `Step_ChocY` ($15g$ $Y$) | `Step_Torsion` ($\pm 5\,\text{kN}$) |
| :--- | :---: | :---: | :---: | :---: |
| Somme des réactions $\sum RF$ ($\text{N}$) | $RF_Z = +6\,240{,}93$ | $RF_X = -174\,745{,}89$ | $RF_Y = -93\,614{,}00$ | $[0 ; 0 ; 0]$ (auto-équilibré) |
| Contrainte Von Mises max $\sigma_{VM,\max}$ ($\text{MPa}$) | $6{,}65$ | $19{,}93$ | $14{,}84$ | $10{,}32$ |
| Déplacement max $u_{\max}$ ($\text{mm}$) | $0{,}077$ | $0{,}134$ | $0{,}078$ | $0{,}043$ |
| Déplacement du CG batterie $u_{RP}$ ($\text{mm}$) | $0{,}032$ | $0{,}039$ | $0{,}033$ | $0{,}000$ |
| Énergie de déformation `ALLSE` ($\text{N}\cdot\text{mm}$) | $106{,}72$ | $1\,741{,}61$ | $468{,}04$ | $379{,}85$ |

- **Fréquences propres (`Step_Modal`)** : **$f_1 = 76{,}28\text{ Hz}$**, $f_2 = 110{,}39\text{ Hz}$, $f_3 = 181{,}94\text{ Hz}$, $f_4 = 220{,}12\text{ Hz}$, $f_5 = 262{,}15\text{ Hz}$.
- **Conclusion de vérification** : l'équilibre global $\sum R = F$ est exact à $0{,}00\,\%$ près et $f_1 = 76{,}28\text{ Hz} > 50\text{ Hz}$.

![Contraintes de Von Mises de référence sous choc longitudinal 28g](../images/etape6_baseline_vonmises_chocX.png)

![Premier mode propre de référence (f1 = 76,28 Hz)](../images/etape6b_baseline_mode1.png)

---

### Étape 7 — Module `Optimization` : paramétrage de l'optimisation topologique

1. Aller dans **`Module: Optimization`**.
2. **`Task` → `Create...`** :
   - **Name** : `Opt_Support_Treillis`, **Type** : **`Topology`**, **Region** : **`Whole Model`**.
   - Onglet **`Basic`** : **Algorithm** = **`General (Sensitivity-based)`** *(obligatoire pour combiner cas statiques + analyse modale)*.
   - Cocher *Freeze boundary condition regions* et *Freeze load regions*.
3. **`Design Response` → `Create...`** (créer 6 réponses dans `Opt_Support_Treillis`) :
   - `DR_SE_X` : Type `Single-term`, Variable = **`Strain energy`**, Step = `Step_ChocX`, Group operation = `Sum`.
   - `DR_SE_Y` : Type `Single-term`, Variable = **`Strain energy`**, Step = `Step_ChocY`, Group operation = `Sum`.
   - `DR_SE_Z` : Type `Single-term`, Variable = **`Strain energy`**, Step = `Step_Poids`, Group operation = `Sum`.
   - `DR_SE_Tors` : Type `Single-term`, Variable = **`Strain energy`**, Step = `Step_Torsion`, Group operation = `Sum`.
   - `DR_Volume` : Type `Single-term`, Variable = **`Volume`**, Group operation = `Sum`.
   - `DR_Freq1` : Type `Single-term`, Variable = **`Eigenfrequency`** *(en script Python Abaqus 2024, l'identifiant interne exact est `identifier='DYN_FREQ'` avec `operation=NONE`)*, Step = `Step_Modal`, Mode `1` à `1`.
4. **`Objective Function` → `Create...`** → Name : `Obj_Rigidite_MultiCas`, **Target** : **`Minimize sum of design response values`** :
   - Ajouter les 4 énergies de déformation avec des poids normalisés par leurs `ALLSE` de référence (`Job_Baseline`) : **30 % Choc X**, **30 % Choc Y**, **20 % Poids Z**, **20 % Torsion** :
     - `DR_SE_X` : poids $= 0{,}30 / 1741{,}606 = \mathbf{1{,}72255 \times 10^{-4}}$
     - `DR_SE_Y` : poids $= 0{,}30 / 468{,}041 = \mathbf{6{,}40969 \times 10^{-4}}$
     - `DR_SE_Z` : poids $= 0{,}20 / 106{,}717 = \mathbf{1{,}87412 \times 10^{-3}}$
     - `DR_SE_Tors` : poids $= 0{,}20 / 379{,}847 = \mathbf{5{,}26528 \times 10^{-4}}$
5. **`Constraint` → `Create...`** (2 contraintes) :
   - `Const_Volume` : Design Response = `DR_Volume`, **`A fraction of the initial value` (`<=`)** = **`0.32`** (conserver 32 % de matière : `13,38 %` zones figées + cadre et `18,62 %` treillis interne libre).
   - `Const_Freq1` : Design Response = `DR_Freq1`, **`Greater than or equal to` (`>=`)** = **`50.0`** ($\text{Hz}$).
6. **`Geometric Restriction` → `Create...`** (3 restrictions) :
   - `GR_Frozen_AB` : Type **`Frozen area`**, Région = **`Support_Plein-1.Set_Frozen_AB`** (les 12 disques A/B + l'appui central + le cadre `Set_Cadre`).
   - `GR_Sym_XZ` : Type **`Planar symmetry`**, Normal = **`Axis 2`** ($Y$), repère global (symétrie haut/bas).
   - `GR_Sym_YZ` : Type **`Planar symmetry`**, Normal = **`Axis 1`** ($X$), repère global (symétrie gauche/droite).
7. **`Optimization Process` → `Create...`** :
   - **Name** : `OptProcess_Support`, **Model** : `Model-1`, **Task** : `Opt_Support_Treillis`, **Prototype job** : `Job_Baseline` (2 CPUs), **Max design cycles** = **`35`**.
8. Enregistrer le `.cae` et lancer : **`Optimization Process` → `Submit`** (ou en terminal depuis `abaqus/Optimisation_Topologique/modele/` : `abaqus optimization task=OptProcess_Support job=OptProcess_Support cpus=2 interactive`).

![Configuration du module Optimization avec zones figées et symétries](../images/etape7_optimisation_config.png)

---

### Étape 8 — Module `Visualization` : extraction visuelle du treillis optimal

1. Une fois l'optimisation terminée (`OptProcess_Support` sur **35 cycles**), combiner les résultats ou ouvrir le dernier ODB généré dans `OptProcess_Support/SAVE.odb/Job_Baseline_035.odb` (**`File` → `Open...`**).
2. Dans la barre supérieure de `Visualization` :
   - Sélectionner le dernier pas/frame (**`Step_Modal`**, dernier frame).
   - Variable de champ primaire (**`Field Output`**) : **`MAT_PROP_NORMALIZED`** (densité matérielle normalisée de $0{,}001$ = vide à $1{,}0$ = plein).
   - Mode d'affichage : **`Plot Contours on Undeformed Shape`**.
3. Pour **isoler uniquement le treillis** (masquer le bleu où la matière a été retirée) :
   - Aller dans **`Tools` → `Display Group` → `Create...`** :
     - **Item** : **`Elements`**, **Method** : **`Result value`**.
     - Sélectionner **`MAT_PROP_NORMALIZED`**, filtre **`>= 0.35`** (ou `0.50` — ici 5 255 éléments ont $\rho \ge 0{,}35$ et 5 051 ont $\rho \ge 0{,}50$, preuve d'une séparation quasi binaire très nette).
     - Cliquer **`Replace`**.

![Carte complète de densité topologique MAT_PROP_NORMALIZED au cycle 35](../images/etape8_resultat_topologie_densite.png)

![Treillis optimal extrait après filtrage des éléments de densité >= 0,35 (vue XY)](../images/etape8b_resultat_treillis_filtre.png)

![Treillis optimal filtré en vue isométrique](../images/etape8c_resultat_treillis_iso.png)

> **Remarque d'ingénierie importante — Pourquoi l'appui central (`Set_Centre`) était indispensable :**
> Lors d'un premier essai sans appui central (couplage uniquement aux 6 points A en $Y = \pm 565\text{ mm}$), les points batterie A et châssis B ($Y = \pm 720\text{ mm}$) n'étaient distants que de $155\text{ mm}$ et le couplage unique `RP-1` rigidifiait déjà la traversée en $Y$. Abaqus a donc logiquement généré **deux bandes horizontales déconnectées** en haut et en bas sans traverser le centre (figure ci-dessous). L'ajout de `Set_Centre` et d'un poids de 30 % sur la flexion $Z$ a forcé le solveur à bâtir une **architecture monobloc continue** reliant le centre, les points médians et les 4 angles.
>
> ![Premier essai sans appui central montrant deux bandes séparées](../images/etape8_run1_sans_appui_central.png)

---

## 3. Synthèse chiffrée, courbes de convergence et suite du projet

### Tableau comparatif : Plaque pleine vs Topologie optimisée (Cycle 35, Option 2 radiale — Méthode C monobloc)

| Critère | Plaque pleine (`Job_Baseline`, $t=45\text{ mm}$) | Topologie Méthode C (Cycle 35) | Évolution / Statut |
| :--- | :---: | :---: | :--- |
| Fraction volumique conservée | $100{,}0\,\%$ | **$31{,}85\,\%$** | Cible $\le 32\,\%$ respectée |
| Masse équivalente support (coque $45\text{ mm}$) | $306{,}18\text{ kg}$ | **$97{,}52\text{ kg}$** | **$-68{,}15\,\%$** vs plaque pleine |
| Objectif multi-cas normalisé (Cycle 0 $\rightarrow$ 35) | — | $5{,}63 \rightarrow \mathbf{1{,}74}$ | **$-69{,}0\,\%$** d'énergie pondérée |
| Choc X ($28g$) : $\sigma_{VM,\max}$ ($\text{MPa}$) | $19{,}93$ | **$30{,}25$** | $\ll 241{,}3\text{ MPa}$ ($n = 11{,}97 \ge 1{,}5$) |
| Choc X ($28g$) : déplacement $u_{\max}$ / $u_{RP}$ ($\text{mm}$) | $0{,}134$ / $0{,}039$ | **$0{,}342$ / $0{,}082$** | $\ll 3{,}0\text{ mm}$ cible |
| Choc Y ($15g$) : $\sigma_{VM,\max}$ ($\text{MPa}$) | $14{,}84$ | **$17{,}03$** | $\ll 241{,}3\text{ MPa}$ ($n = 21{,}26 \ge 1{,}5$) |
| Choc Y ($15g$) : déplacement $u_{\max}$ / $u_{RP}$ ($\text{mm}$) | $0{,}078$ / $0{,}033$ | **$0{,}199$ / $0{,}065$** | $\ll 3{,}0\text{ mm}$ cible |
| Torsion diagonale ($\pm 5\text{ kN}$) : $\sigma_{VM,\max}$ / $u_{\max}$ | $10{,}32\text{ MPa}$ / $0{,}043\text{ mm}$ | **$20{,}70\text{ MPa}$ / $0{,}182\text{ mm}$** | $\ll 241{,}3\text{ MPa}$ ($n = 17{,}49 \ge 1{,}5$) |
| Poids propre ($1g$ $-Z$) : $\sum RF_Z$ ($\text{N}$) | $6\,240{,}9$ | **$4\,191{,}6$** | Équilibre exact ($330 + 97{,}52\text{ kg}$) |
| **1ʳᵉ fréquence propre $f_1$** ($\text{Hz}$) | $76{,}28$ | **$59{,}27$** ($f_2 = 118{,}15\text{ Hz}$) | **$> 50\text{ Hz}$ validé** ($+9{,}27\text{ Hz}$ de marge) |

![Courbes de convergence sur les 35 cycles d'optimisation](../images/etape9_courbes_convergence.png)

### Lecture du treillis optimal et lien avec les variantes V0 – V4

L'image filtrée (`etape8b_resultat_treillis_filtre.png`, Option 2 Méthode C) révèle un **treillis 100 % monobloc continu** sans aucun îlot séparé, articulé autour de **trois sous-ensembles continus** :
1. **Un cadre périphérique continu (`Set_Cadre`)** englobant solidairement les 6 attaches châssis **B1–B6**.
2. **Une croix diagonale en X complète à $44{,}5^\circ$ (`B1–A1–Centre–A6–B6` et `B3–A3–Centre–A4–B4`)** passant directement par le noyau central pour encaisser la torsion diagonale, les chocs et la flexion.
3. **Une colonne centrale triangulée (`B2–A2–Centre–A5–B5`)** reprenant la flexion verticale ($1g$ $Z$) et le premier mode propre ($f_1 = 59{,}27\text{ Hz} > 50\text{ Hz}$).

Par rapport au premier essai radial à $25\,\%$ (où 5 îlots restaient séparés et plafonnaient à $f_1 = 46{,}04\text{ Hz}$), l'application de la **Méthode C** réduit la contrainte en choc X ($44{,}56 \rightarrow \mathbf{30{,}25\text{ MPa}}$), la flèche ($0{,}528 \rightarrow \mathbf{0{,}342\text{ mm}}$) et garantit une architecture **directement constructible** en CAO.

### Comparatif global des 4 campagnes d'optimisation

| Campagne | Vol. / Masse | Objectif | Choc X `28g` (`σ_VM` / `u_max`) | Choc Y `15g` (`σ_VM` / `u_max`) | `f1` (Hz) | Continuité |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Initial** (`±520 mm`, 25 %) | `24,98 %` (`76,48 kg`) | `3,51` | `51,00 MPa` / `0,583 mm` | `16,38 MPa` / `0,175 mm` | `48,13 Hz` | Monobloc (croix + centre) |
| **Option 1** (vertical `±575 mm`, 25 %) | `24,96 %` (`76,41 kg`) | `3,27` | `43,39 MPa` / `0,513 mm` | `17,94 MPa` / `0,187 mm` | `46,93 Hz` | Monobloc (grille + centre) |
| **Option 2 libre** (radial `±732,74 mm`, 25 %) | `24,99 %` (`76,51 kg`) | `3,93` | `44,56 MPa` / `0,528 mm` | `22,05 MPa` / `0,206 mm` | `46,04 Hz` | 5 îlots déconnectés |
| **Option 2 Méthode C** (radial, `32 %`, **retenue**) | **`31,85 %` (`97,52 kg`)** | **`1,74`** | **`30,25 MPa` / `0,342 mm`** | **`17,03 MPa` / `0,199 mm`** | **`59,27 Hz`** | **100 % monobloc continu** |

### Étapes suivantes pour boucler le projet M357
1. **Reconstruction CAO (SolidWorks / CATIA)** : tracer un cadre périmétrique et deux diagonales droites continues **B–A–Centre–A–B** en profilés rectangulaires creux **Al 6010-T6** ($h = 48\text{ mm}$), reliés à la colonne centrale (variantes V2 / V3 / V4).
2. **Calcul EF 3D de validation** : vérifier sur le treillis réel en `Al 6010-T6` les critères finaux : $n = R_e/\sigma_{VM,\max} \ge 1{,}5$, flèche $\le 3\text{ mm}$, $f_1 > 50\text{ Hz}$, et efforts de traction/cisaillement dans les 12 vis M10.
3. **Choc transitoire ONU R100 (Annexe 9C)** : appliquer les courbes temporelles $a_X(t)$ et $a_Y(t)$ du corridor M1 sur la variante retenue pour vérifier la tenue dynamique finale.
