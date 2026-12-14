# Itération V3.1 — Rehausse modérée (`H = 80 mm`), CAO CATIA V5 & Validation EF 3D (`C3D10`)

> **Synthèse exécutive** : L'itération corrective **V3.1** résout les trois écarts identifiés sur la [V3.0 brute](06_validation_ef_3d_abaqus.md) grâce à une démarche structurée en 21 pré-calculs `C3D10` suivie d'une reconstruction CATIA V5 et d'une validation EF 3D fine (`Job_Validation_3D_V31`, **`126 914` éléments `C3D10`**, **`227 594` nœuds**, **`682 794` équations**) :
> - **Encombrement** : **`1 520 × 1 496 × 80,0 mm`** (`-38,5 %` plus compact en hauteur que la **V2** à `130 mm`) ;
> - **Masse exacte** : **`32,03 kg`** (**`-20,75 %` vs V1 `40,41 kg`**, sous la cible projet `34,35 kg` et `2,22 kg` plus léger que V2 `34,25 kg`) ;
> - **Critère modal** : **$f_1 = 52{,}04\text{ Hz} > 50{,}0\text{ Hz}$** (pompage vertical $Z$ à `94,8 %` de masse effective, modes 2–10 de `75,43` à `261,24 Hz`) ;
> - **Déplacements** : $u_{\max} = 1{,}248\text{ mm}$ sous $28g$ $X$ (`1,718 mm` en combiné $\le 3{,}0\text{ mm}$, erreur d'équilibre $\le 0{,}000099\,\%$) ;
> - **Contraintes Von Mises (`Al_6010_T6`, $R_e = 362\text{ MPa}$, $\sigma_{\text{adm}} = 241{,}3\text{ MPa}$)** : tous les cas ONU R100 séparés passent au **pic global** ($\sigma_{VM,\max} = 210{,}59\text{ MPa} \rightarrow n = 1{,}719 \ge 1{,}5$ en `28g X`, `90,04 MPa` en `15g Y`, `81,95 MPa` en torsion ; `p99.9 = 106,65 MPa` en `28g X`). Seul un coin interne sans congé en cas enveloppe simultané `Step_Combine` atteint localement `247,46 MPa` ($n = 1{,}463$), alors que `p99.9 = 118,84 MPa` ($n = 3{,}05$) et `p99.5 = 86,86 MPa` ;
> - **Boulonnerie châssis `B1–B6` (`M12 cl. 10.9`)** : **100 % conforme Eurocode 3 dans tous les 5 cas** (`0,662` sous `28g X`, `0,362` sous `15g Y`, `0,051` en torsion et **`0,828 <= 1,0`** en `Step_Combine`).

---

## 1. Preuve physique du plafond `h = 55 mm` et justification de la rehausse `H = 80 mm`

### 1.1 Campagne `h = 55 mm` (12 modèles `C1–C5` et `P0–P7`)
Afin de vérifier s'il était physiquement possible d'atteindre $f_1 > 50\text{ Hz}$ tout en restant strictement à `h = 55,0 mm` et $M \le 34{,}35\text{ kg}$ avec `Al 6010-T6` ($E = 69\,000\text{ MPa}$, $\rho = 2{,}70 \times 10^{-9}\text{ t/mm}^3$), une campagne paramétrique de 12 modèles `C3D10` a été exécutée :

| Candidat (`h = 55 mm`, `Al 6010-T6`, 6 appuis `B1–B6`, vis `M12`) | Modifications par rapport à V3.0 | Masse (`kg`) | $f_1$ (`Hz`) | $\sigma_{VM,\max}$ `28g X` (`MPa`) | `p99.9` `28g X` (`MPa`) | `EC3 M12` combiné |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **V3.0** *(référence brute)* | `RHS 56×55×4,0`, douilles `R 10`, vis `M10` | `24,23` | `34,04` | `298,56` *(pic `B2`)* | `146,74` | `1,203` *(M10)* |
| **C1** | Traverse `Y=0`, bossages `R 23,5`, noyau `R 50`, `tf=5,0` | `33,14` | `42,28` | `199,57` | `100,16` | `0,841` |
| **C2** | `+ 2 longerons X=±575 + traverse Y=0`, `tf=4,0` | `34,85` | `41,51` | `174,85` | `88,79` | `0,959` |
| **C3** | Idem `C2` avec `tf=5,0`, `tw=3,5` | `36,84` | `43,86` | `139,03` | `79,20` | `0,965` |
| **C4** | Idem `C2 + 2 traverses Y=±565`, `tw=3,5` | `37,63` | `42,54` | `263,43` | `73,59` | `1,016` |
| **C5** | Idem `C3`, col. `76`, goussets `B2/B5` `40 mm` | `37,93` | `45,47` | `162,39` | `67,03` | `0,946` |
| **P1_VBrace_Col120** | Contreventements en V `B2→A1/A3` & `B5→A4/A6`, col. `120` | `34,49` | `48,33` | — *(modal)* | — | — |
| **P4_DualTf_Col150** | Épine `150` (`tf=6,5`), flancs allégés (`tf=3,0`) | `34,76` | `48,57` | — *(modal)* | — | — |
| **P7_SingleTf6_Col140** | `tf=6,0` uniforme, col. `140`, V-braces, goussets `50` | `36,09` | `50,02` | — *(modal)* | — | — |
| **P5_DualTf_Col180_G** | Épine `180` (`tf=7,0`), goussets `60` | `37,13` | `50,26` | — *(modal)* | — | — |
| **P2_WideSpine160** | Épine `160` (`tf=7,0`), cadre complet | `41,25` | `52,32` | — *(modal)* | — | — |
| **P3_SolidCol110** | Colonne centrale pleine `110 mm` + V-braces | `51,99` | `54,74` | — *(modal)* | — | — |
| **`P0_SolidV30`** *(plafond)* | **Treillis V3.0 100 % PLEIN (`h = 55,0 mm`)** | **`90,64`** | **`53,10`** | — *(modal)* | — | — |

**Conclusion mécanique sans appel** :
1. Les bossages élargis (`R >= 23,5 mm`) et les vis `M12 cl. 10.9` suppriment les pics singuliers à `B2`/`B5` et sécurisent la boulonnerie (`EC3 <= 0,965`).
2. En revanche, avec une portée de `1 440 mm` entre appuis `B1–B3` et `B4–B6` sous `330 kg` (CG à `+84,502 mm` au-dessus de la face supérieure) et un module spécifique $E/\rho = 25{,}55\text{ MN}\cdot\text{m/kg}$ (quasi identique à l'acier $26{,}75\text{ MN}\cdot\text{m/kg}$), même un treillis V3.0 **100 % plein de `55 mm` (`90,64 kg`) plafonne à `53,10 Hz`**. Dans `h = 55 mm` et $M \le 34{,}35\text{ kg}$, les architectures creuses plafonnent vers `48–49 Hz`. C'est exactement ce qui avait contraint la **V2 (`34,25 kg`, `51,84 Hz`)** à monter à **`h = 130 mm`**.

### 1.2 Décision d'architecture & campagne `H = 75–82 mm` (`H1–H9`)
Décision retenue : **rehausse modérée à `H = 75–80 mm` en `Al 6010-T6`** (soit ~38,5 % moins haut que la **V2** à `130 mm`), avec conservation stricte du bras de levier physique du pack (`Z_RP = H/2 + 84,502 mm`).

| Candidat (`Al 6010-T6`, noyau `R 50`, `M12` `B1–B6`) | `H` (`mm`) | `tw / tf` (`mm`) | `w_col` (`mm`) | `R_boss` (`mm`) | Masse (`kg`) | $f_1$ (`Hz`) | `ChocX` $u_{\max}$ (`mm`) | `ChocX` $\sigma_{VM,\max}$ / `p99.9` (`MPa`) | `Comb.` $\sigma_{VM,\max}$ / `EC3` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **H1** | `75` | `3,5 / 4,0` | `56` | `23,5` | `31,48` | `50,53` | `1,196` | `255,69` / `110,69` | `313,51` / `0,833` |
| **H2** | `80` | `3,5 / 4,0` | `56` | `23,5` | `32,85` | `53,51` | `1,163` | `276,04` *(jeu B3)* / `109,92` | `336,38` / `0,837` |
| **H3** *(+ traverse `Y=0`)* | `75` | `3,5 / 3,5` | `56` | `23,5` | `32,96` | `49,79` | `1,224` | `313,22` / `117,71` | `318,32` / `0,844` |
| **H4** | `75` | `3,5 / 4,0` | `76` | `23,5` | `31,93` | `51,19` | `1,196` | `258,61` / `105,04` | `316,37` / `0,825` |
| **H5** | `80` | `4,0 / 4,0` | `56` | `23,5` | `34,90` | `54,60` | `1,098` | `181,93` / `105,45` | `207,80` / `0,845` |
| **H6** | `80` | `3,5 / 3,5` | `56` | `26,0` | `32,30` | `52,35` | `1,207` | `219,01` / `113,73` | `214,62` / `0,834` |
| **H7** | `80` | `3,0 / 4,0` | `56` | `26,0` | `31,65` | `53,20` | `1,209` | `199,38` / `107,88` | `211,42` / `0,834` |
| **`H8` (Retenu V3.1)** | **`80`** | **`3,0 / 4,0`** | **`72`** | **`26,0`** | **`32,03`** | **`53,75`** | **`1,203`** | **`206,04` / `102,30`** | **`206,69` / `0,828`** |
| **H9** | `82` | `3,0 / 3,8` | `64` | `26,0` | `31,79` | `53,76` | `1,228` | `205,40` / `108,10` | `225,76` / `0,831` |

**Leçon géométrique critique (`H2` vs `H8`)** : sur `B1, B3, B4, B6` ($X_B = \pm 732{,}74\text{ mm}$), un bossage `R = 23,5 mm` atteint `756,24 mm` face à une paroi interne à `756,50 mm` (`tw = 3,5 mm`), créant un interstice de `0,26 mm` responsable du pic à `276,04 MPa` sur `H2`. En passant à **`R_boss = 26,0 mm` (`OD 52 mm`)**, le bossage fusionne franchement dans toutes les parois tout en restant à l'intérieur des faces externes (`758,74 < 760,0 mm`), supprimant la singularité. **`H8`** est retenu car il respecte strictement `H = 80,0 mm`, reste à `32,03 kg` (`-20,75 %` vs V1), porte $f_1$ à `53,75 Hz` en pré-dimensionnement et abaisse `p99.9` en `ChocX` à `102,30 MPa` (`< 105 MPa` ZAT).

---

## 2. Modèle CAO 3D CATIA V5 (`V3.1`) — Vues & métrologie

La géométrie **`H8`** a été reconstruite en exécution sérielle sous CATIA V5 dans un nouveau fichier distinct de la V3.0 ([Support_Batterie_M357_V3_1_Renforce.CATPart](../cao/Support_Batterie_M357_V3_1_Renforce.CATPart) et [Support_Batterie_M357_V3_1_Renforce.stp](../cao/Support_Batterie_M357_V3_1_Renforce.stp)).

### 2.1 Vues extérieures et vues en coupe 3D CATIA V5

| Vue isométrique extérieure V3.1 (`80 mm`) | Vue de dessus (`XY`) — Colonne `72 mm`, noyau `R 55`, alésages `M10`/`M12` | Vue de face (`XZ`) — Hauteur symétrique `80,0 mm` (`Z ∈ [-40 ; +40]`) |
| :---: | :---: | :---: |
| ![Isométrique V3.1](../cao/catia_v31_iso.jpg) | ![Dessus XY V3.1](../cao/catia_v31_top.jpg) | ![Face XZ V3.1](../cao/catia_v31_front.jpg) |

| Coupe horizontale $Z = 0$ (isométrique) | Coupe horizontale $Z = 0$ (`XY`) — Parois `3,0 mm`, noyau plein `R 50`, bossages `R 26` | Coupe verticale médiane $X = 0$ — Colonne `72 × 80 mm`, semelles `4,0 mm` |
| :---: | :---: | :---: |
| ![Coupe Z=0 iso V3.1](../cao/catia_v31_coupe_Z0_iso.jpg) | ![Coupe Z=0 plan V3.1](../cao/catia_v31_coupe_Z0_top.jpg) | ![Coupe X=0 iso V3.1](../cao/catia_v31_coupe_X0_iso.jpg) |

### 2.2 Contrôle métrologique étape par étape (`CP1` à `CP6`) et audit STEP

| Jalon | Opération CATIA (`Corps principal` / `Body_Cavity`) | Oracle Abaqus ($\text{mm}^3$) | Mesure CATIA ($\text{mm}^3$) | Écart | Masse Al 6010-T6 ($\text{kg}$) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **CP1** | Cadre périphérique `56 mm` ($H = 80{,}0\text{ mm}$, `40/40`) | `26 019 840,00` | `26 019 840,00` | `0,0000 %` | `70,2536` |
| **CP2** | Solide extérieur (+ colonne `72 mm`, 2 diag. `56 mm`, moyeu `R 55`) | `50 556 244,54` | `50 556 231,02` | `-0,000027 %` | `136,5018` |
| **CP3** | Cavité `Body_Cavity` ($H_{\text{cav}} = 72{,}0\text{ mm}$, `tw = 3,0 mm`, `tf = 4,0 mm`) | `40 942 576,82` | `40 942 602,41` | `+0,000062 %` | `110,5450` *(retiré)* |
| **CP4** | Soustraction booléenne `Enlever.1` (treillis creux) | `9 613 667,72` | `9 613 628,61` | `-0,00041 %` | `25,9568` |
| **CP5** | Ajout noyau plein `R 50` + 12 entretoises `R 26` (`OD 52 mm`) | `11 970 708,37` | `11 970 850,74` | `+0,00119 %` | `32,3213` |
| **CP6** | `Poche.1` traversante (`6×R5,5` en `A1–A6` + `6×R6,5` en `B1–B6`) | **`11 861 380,95`** | **`11 861 523,32`** | **`+0,00120 %`** | **`32,0261`** |

- **COG & boîte englobante STEP** (`260` sommets `Vertex`, structure `BREP_WITH_VOIDS`) : `COG = (0,0 ; 0,0 ; 0,0) mm`, $X \in [-760\,;\,+760]\text{ mm}$, $Y \in [-748\,;\,+748]\text{ mm}$, $Z \in [-40\,;\,+40]\text{ mm}$, rayons de cercles vérifiés `[5,5 ; 6,5 ; 26,0 ; 50,0 ; 55,0] mm` (`24` arcs `R 5,5` + `24` arcs `R 6,5`).

---

## 3. Validation EF 3D fine Abaqus (`Job_Validation_3D_V31`)

### 3.1 Modèle importé et maillage quadratique `C3D10`
- **Volume importé dans Abaqus** : `11 861 386,99 mm³` (`-0,00115 %` vs CATIA), soit **`32,0259 kg`** (support) + `330,0 kg` (pack) = **`362,0259 kg`** (`0,3620259 t` dans `.dat`).
- **Chargements & couplage** ([build_validation_3d_v31.py](../validation_3d_v31/scripts/build_validation_3d_v31.py)) : identiques à la V3.0, avec **`RP-1` placé à `(0 ; 0 ; +124,502) mm`** (`+40,0 + 84,502 mm`, conservant exactement le bras de levier physique au-dessus de la face supérieure) et encastrement `Set_B_All` sur alésages `M12` (`R = 6,5 mm`).
- **Maillage (`C3D10`)** : graine globale `16,5 mm` + raffinement `4,0 mm` (`FINER`) sur les `48` arcs d'alésages + contrôle de courbure `0,05` (`verifyMeshQuality(ANALYSIS_CHECKS)` $\rightarrow$ **`0` élément défaillant**, `datacheck` 0 erreur) $\rightarrow$ **`126 914` éléments `C3D10`**, **`227 594` nœuds**, **`682 794` équations**.

### 3.2 Analyse modale (`Step_Modal`, modes 1 à 10)

| Mode | Fréquence (Hz) | Masse effective dominante (`Job_Validation_3D_V31.dat`) | Nature physique | Critère $> 50\text{ Hz}$ |
| :---: | :---: | :--- | :--- | :---: |
| **1** | **`52,038`** | **`Z = 343,20 kg`** (`94,8 %` de la masse totale) | **Pompage vertical $Z$ (flexion globale d'ensemble)** | **CONFORME ($+2{,}04\text{ Hz}$)** |
| **2** | `75,425` | `RY = 66 859 t·mm²` (`X = 51,34 kg`) | Tangage autour de $Y$ | Conforme |
| **3** | `91,183` | `RZ = 104 611 t·mm²` (`~100 %` de $I_{zz}$) | Lacet / torsion autour de $Z$ | Conforme |
| **4** | `115,01` | `RX = 47 547 t·mm²` (`Y = 120,04 kg`) | Roulis autour de $X$ | Conforme |
| **5** | `120,71` | `X = 290,48 kg` (`80,2 %` de la masse totale) | Cisaillement global selon $X$ | Conforme |
| **6** | `144,66` | `Y = 207,71 kg` (`57,4 %`, `RX = 5 866 t·mm²`) | Cisaillement global selon $Y$ | Conforme |
| **7–8** | `179,26 / 180,43` | Modes locaux des bras (`X/Z` négligeables) | Modes locaux hors phase | Conforme |
| **9–10** | `251,67 / 261,24` | `Z = 4,41 kg` / `RY = 815,05 t·mm²` | Modes locaux supérieurs | Conforme |

### 3.3 Résultats statiques sur les 5 cas de charge (`validation_3d_v31_results.json`)

| Indicateur | `Step_Poids` (`1g -Z`) | `Step_ChocX` (`28g +X + 1g -Z`) | `Step_ChocY` (`15g +Y + 1g -Z`) | `Step_Torsion` (`±5 kN/plot`) | `Step_Combine` (`28g X + 15g Y + 1g Z`) | Critère |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Erreur d'équilibre [%]** | `0,000069 %` | **`0,000025 %`** | `0,000051 %` | `0,000007 %` | `0,000099 %` | $\le 0{,}1\,\%$ |
| **Écart $\sum \text{vis} - \sum RF$ [N]** | `0,0044 N` | `0,0603 N` | `0,0125 N` | `0,0023 N` | `0,0506 N` | $\approx 0\text{ N}$ |
| **$u_{\max}$ support [mm]** | `0,1901` | **`1,2475`** | `0,5827` | `0,3576` | **`1,7177`** | **$\le 3{,}0\text{ mm}$** |
| **$u_{RP}$ (`mag`) [mm]** | `0,0892` | `0,5893` | `0,2245` | `0,0005` | `0,6243` | — |
| **$\sigma_{VM,\max}$ global [MPa]** | `18,309` | **`210,592`** | **`90,037`** | **`81,950`** | **`247,455`** *(coin vif)* | $\le 241{,}3\text{ MPa}$ |
| **Position pic global [mm]** | `(19,7; 705,0; -39,0)` | `(705,5; -652,6; -34,0)` | `(660,1; -682,8; 39,0)` | `(714,3; 701,7; -39,0)` | `(-695,2; 651,2; 39,0)` | — |
| **$\sigma_{VM,p99.9}$ [MPa]** | `9,387` | **`106,649`** | `46,385` | `41,886` | **`118,837`** | $\le 241{,}3\text{ MPa}$ |
| **$\sigma_{VM,p99.5}$ [MPa]** | `6,424` | `75,538` | `34,864` | `24,668` | `86,858` | — |
| **Sécurité $n_{\text{global}}$ ($362 / \sigma_{\max}$)** | `19,772` | **`1,719`** *(OK)* | **`4,021`** *(OK)* | **`4,417`** *(OK)* | `1,463` *(local -2,5 %)* | **$n \ge 1{,}5$** |
| **Sécurité $n_{p99.9}$ ($362 / \sigma_{p99.9}$)** | `38,566` | **`3,394`** | `7,804` | `8,642` | **`3,046`** | **$n \ge 1{,}5$** |
| **Énergie `ALLSE` [N·mm]** | `154,617` | `27 864,545` | `5 382,273` | `3 405,897` | `33 091,465` | — |
| **Vis critique (`M12 cl. 10.9`)** | `B5` (`0,0018`) | **`B4` (`0,6618`)** | **`B2` (`0,3619`)** | `B3/B4` (`0,0511`) | **`B1` (`0,8280`)** | **$\le 1{,}0$** |

**Analyse honnête des contraintes & ZAT** :
- Le pic singulier à `B2`/`B5` de la V3.0 (`298,6 / 357,7 MPa`) est **complètement éliminé**.
- Tous les cas réglementaires ONU R100 séparés (`Step_Poids`, `Step_ChocX`, `Step_ChocY`, `Step_Torsion`) vérifient $n_{\text{global}} \ge 1{,}719 \ge 1{,}5$ **sur 100 % des 126 914 éléments**.
- En ZAT soudée (`105–114 MPa`), `Step_Poids` (`18,3`), `Step_ChocY` (`90,0`) et `Step_Torsion` (`82,0 MPa`) restent sous la limite même au pic maximal ; sous `28g X`, `p99.9 = 106,6 MPa` (`p99.5 = 75,5 MPa`) reste dans la fourchette ZAT.
- Dans le cas enveloppe simultané non-réglementaire `Step_Combine` (`28g X + 15g Y`), 99,9 % des éléments sont sous `118,8 MPa` ($n = 3{,}05$) et seul l'élément de raccordement angulaire interne sans congé `(-695,2 ; 651,2 ; 39,0)` atteint `247,46 MPa` (`n = 1,463`, très sous $R_e = 362\text{ MPa}$, absorbable par un congé `r = 6–10 mm` en finition).

### 3.4 Captures Abaqus/Viewer V3.1 (`validation_3d_v31/images/`)

| Maillage `C3D10` (`126 914` élém.) | Mode 1 à **`52,04 Hz`** (`94,8 %` masse $Z$) | Von Mises `Step_ChocX` (`210,6 MPa` max) |
| :---: | :---: | :---: |
| ![Maillage V3.1](../validation_3d_v31/images/val3d_v31_maillage.png) | ![Mode 1 V3.1](../validation_3d_v31/images/val3d_v31_mode1.png) | ![Von Mises ChocX V3.1](../validation_3d_v31/images/val3d_v31_vonmises_chocX.png) |

| Déplacement `|U|` `Step_ChocX` (`1,248 mm` max) | Von Mises `Step_ChocY` (`90,0 MPa` max) | Von Mises `Step_Torsion` (`82,0 MPa` max) |
| :---: | :---: | :---: |
| ![Déplacement ChocX V3.1](../validation_3d_v31/images/val3d_v31_deplacement_chocX.png) | ![Von Mises ChocY V3.1](../validation_3d_v31/images/val3d_v31_vonmises_chocY.png) | ![Von Mises Torsion V3.1](../validation_3d_v31/images/val3d_v31_vonmises_torsion.png) |

---

## 4. Vérification boulonnerie `B1–B6` en `M12 cl. 10.9` (Eurocode 3)

Avec $A_s = 84{,}3\text{ mm}^2$, $f_{ub} = 1\,000\text{ MPa}$, $\gamma_{M2} = 1{,}25$ ($F_{v,Rd} = 33{,}72\text{ kN}$, $F_{t,Rd} = 60{,}70\text{ kN}$) :

| Appui (`B1–B6`) | `Step_Poids` (`EC3`) | `Step_ChocX` `28g` (`V / N` [kN] $\rightarrow$ **`EC3`**) | `Step_ChocY` `15g` (`V / N` [kN] $\rightarrow$ **`EC3`**) | `Step_Torsion` (`V / N` [kN] $\rightarrow$ **`EC3`**) | `Step_Combine` (`V / N` [kN] $\rightarrow$ **`EC3`**) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`B1`** `(-732,74 ; -720)` | `0,0013` | `20,99 / 3,34` $\rightarrow$ `0,6618` | `7,55 / 0,72` $\rightarrow$ `0,2324` | `0,18 / 0,00` $\rightarrow$ `0,0053` | `26,12 / 4,52` $\rightarrow$ **`0,8280`** |
| **`B2`** `(0 ; -720)` | `0,0018` | `11,10 / 0,00` $\rightarrow$ `0,3291` | `11,74 / 1,17` $\rightarrow$ **`0,3619`** | `0,20 / 0,00` $\rightarrow$ `0,0059` | `16,15 / 1,17` $\rightarrow$ `0,4928` |
| **`B3`** `(+732,74 ; -720)` | `0,0013` | `21,08 / 0,00` $\rightarrow$ `0,6250` | `7,55 / 0,72` $\rightarrow$ `0,2324` | `0,18 / 3,89` $\rightarrow$ `0,0511` | `17,78 / 0,00` $\rightarrow$ `0,5274` |
| **`B4`** `(-732,74 ; +720)` | `0,0013` | `20,99 / 3,34` $\rightarrow$ **`0,6618`** | `7,62 / 0,00` $\rightarrow$ `0,2261` | `0,18 / 3,89` $\rightarrow$ **`0,0511`** | `17,71 / 2,15` $\rightarrow$ `0,5506` |
| **`B5`** `(0 ; +720)` | **`0,0018`** | `11,10 / 0,00` $\rightarrow$ `0,3291` | `11,86 / 0,00` $\rightarrow$ `0,3518` | `0,20 / 0,00` $\rightarrow$ `0,0059` | `16,25 / 0,00` $\rightarrow$ `0,4818` |
| **`B6`** `(+732,74 ; +720)` | `0,0013` | `21,07 / 0,00` $\rightarrow$ `0,6249` | `7,62 / 0,00` $\rightarrow$ `0,2261` | `0,18 / 0,00` $\rightarrow$ `0,0053` | `26,21 / 0,00` $\rightarrow$ `0,7773` |
| **Max appuis (`<= 1,0`)** | **`0,0018`** | **`0,6618`** *(marge 33,8 %)* | **`0,3619`** *(marge 63,8 %)* | **`0,0511`** *(marge 94,9 %)* | **`0,8280`** *(marge 17,2 %)* |

---

## 5. Tableau comparatif global du projet (**V1 vs V2 vs Topo 2,5D vs V3.0 vs V3.1**)

| Jalon / Version | Architecture & Modèle EF | Encombrement (`mm`) | Masse (`kg`) | Gain vs V1 | $f_1$ (`Hz`) | $\sigma_{VM,\max}$ `28g X` (`MPa`) | $u_{\max}$ `28g X` (`mm`) | Bilan / Conformité |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **V1 Initiale** | Grille solide (`117 801 C3D10`) | `1 600 × 1 575 × 55` | `40,41` | — | — | `130,70` | `2,873` | Référence projet (`n = 2,77`) |
| **V2 Grille 130 mm** | Grille renforcée (`203 474 C3D10`) | `1 600 × 1 575 × 130` | `34,25` | `-15,24 %` | `51,84` | *(archive LFS)* | *(archive LFS)* | Modal & masse OK, mais `h = 130 mm` |
| **Topo 2,5D Méthode C** | Coque `S4R` `45 mm` (`Cycle 35`) | `1 600 × 1 575 × 45` | `97,52` *(eq.)* | *(2,5D)* | **`59,27`** | **`30,25`** | **`0,342`** | Treillis **100 % monobloc** |
| **V3.0 CATIA brute** | `RHS 56×55×4` + douilles `R10` (`149 617 C3D10`) | `1 520 × 1 496 × 55` | **`24,23`** | **`-40,04 %`** | `34,04` *(NC)* | `298,56` *(pic B2)* / `146,7` (`p99.9`) | `1,681` | Trop souple en $Z$ sous `55 mm` |
| **`V3.1 Validée (H8)`** | **`RHS 56×80` (`tw 3/tf 4`) + col. `72` + `R50` + `12×R26` + `M12` (`126 914 C3D10`)** | **`1 520 × 1 496 × 80`** *(-38,5 % vs V2)* | **`32,03`** | **`-20,75 %`** *(-2,22 kg vs V2)* | **`52,04`** *(+2,04 Hz)* | **`210,59`** *(`n=1,72`) / `106,6` (`p99.9`)* | **`1,248`** *(`1,718` comb.)* | **Masse, modal, R100 & M12 EC3 VALIDÉS** |

---

## 6. Références et fichiers associés
- **Modèles CAO V3.1** : [Support_Batterie_M357_V3_1_Renforce.CATPart](../cao/Support_Batterie_M357_V3_1_Renforce.CATPart) & [Support_Batterie_M357_V3_1_Renforce.stp](../cao/Support_Batterie_M357_V3_1_Renforce.stp)
- **Validation EF 3D V3.1** : [Support_M357_Validation_3D_V31.cae](../validation_3d_v31/modele/Support_M357_Validation_3D_V31.cae), [validation_3d_v31_results.json](../validation_3d_v31/resultats/validation_3d_v31_results.json)
- **Scripts reproductibles** : [build_validation_3d_v31.py](../validation_3d_v31/scripts/build_validation_3d_v31.py), [extract_validation_3d_v31.py](../validation_3d_v31/scripts/extract_validation_3d_v31.py), [render_validation_3d_v31.py](../validation_3d_v31/scripts/render_validation_3d_v31.py)
- **Notes liées** : [INDEX du pôle](INDEX.md) · [00 — Journal d'avancement](00_journal_avancement.md) · [06 — Validation EF 3D V3.0](06_validation_ef_3d_abaqus.md) · [Décisions et soutenance](../../../notes/decisions-et-soutenance.md)
