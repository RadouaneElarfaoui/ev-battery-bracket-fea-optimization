# Validation EF 3D Abaqus (`C3D10`) — Support de batterie M357 (`RHS 56 × 55 × 4,0 mm`)

> **Synthèse honnête** : L'analyse éléments finis 3D solide (`149 617` éléments `C3D10`, `Job_Validation_3D`) menée directement sur le STEP CATIA V5 ([Support_Batterie_M357_RHS56x55x4.stp](../cao/Support_Batterie_M357_RHS56x55x4.stp)) confirme une **masse exacte de `24,23 kg` (`-40,04 %` vs V1)**, un équilibre numérique parfait ($\le 0{,}00013\,\%$) et des déplacements maîtrisés ($u_{\max} \le 2{,}133\text{ mm} \le 3{,}0\text{ mm}$ dans tous les cas). En revanche, la géométrie **V4 brute (sans goussets ni traverse médiane)** met en évidence trois points critiques à traiter en **V4 renforcée** : (1) une première fréquence propre **$f_1 = 34{,}04\text{ Hz} < 50\text{ Hz}$**, (2) des **pics locaux de contrainte singuliers** en bord d'encastrement `B2`/`B5` (`298,6 MPa` sous $28g$ $X$ et `357,7 MPa` en combiné, alors que `p99.9` vaut `146,7 MPa` et `160,2 MPa`), et (3) un dépassement Eurocode 3 des vis **M10 cl. 10.9** uniquement dans le cas enveloppe simultané `Step_Combine` (`1,203` en `B1` et `1,147` en `B6`, tous les cas ONU R100 séparés passant à $\le 0{,}953$).

---

## 1. Modèle éléments finis 3D Abaqus (`build_validation_3d.py`)

### 1.1 Géométrie importée, masse et matériau
- **Import STEP CATIA V5** : [Support_Batterie_M357_RHS56x55x4.stp](../cao/Support_Batterie_M357_RHS56x55x4.stp) (`Support_3D`, solide fermé unique à cavité interne `BREP_WITH_VOIDS`, enveloppe `1 520 × 1 496 × 55,0 mm`, `Z ∈ [-27,5 ; +27,5] mm`, 12 entretoises `OD 20 / ID 11 mm`).
- **Volume & masse vérifiés** :
  - Volume importé : **`8 973 982,58 mm³`** (identique à la métrologie CATIA `CP6` à `< 0,000001 %`).
  - Matériau **`Al_6010_T6`** ($E = 69\,000\text{ MPa}$, $\nu = 0{,}33$, $\rho = 2{,}70 \times 10^{-9}\text{ t/mm}^3$, $R_e = 362\text{ MPa}$, $\sigma_{\text{adm}} = R_e / 1{,}5 = 241{,}3\text{ MPa}$).
  - **Masse exacte du support** : `24,2298 kg` (Abaqus/CAE), `24,2295 kg` (`.dat`), `24,2294 kg` (déduite de $\sum RF_Z$ sous `Step_Poids`), soit **`24,23 kg` (`-40,04 %` vs V1 `40,41 kg`)**, largement sous la cible projet de `34,35 kg`.
  - **Masse totale du système** (`support + pack batterie 330,0 kg`) : **`354,2295 kg`** (`0,3542295 t` dans `Job_Validation_3D.dat`).

### 1.2 Maillage quadratique `C3D10`
- **Discrétisation** : tétraèdres quadratiques à 10 nœuds **`C3D10`** (maillage libre `TET`, graine globale `10,0 mm`, raffinement local `4,0 mm` avec `constraint=FINER` sur les **`48` arêtes semi-circulaires** des 12 alésages $\varnothing 11\text{ mm}$).
- **Taille du modèle** :
  - **`149 617` éléments `C3D10`** (`149 620` éléments au total dans `.dat` en incluant masse/inertie/couplage),
  - **`298 936` nœuds** sur le solide (`298 937` nœuds utilisateur avec `RP-1`, `298 938` avec nœud interne),
  - **`896 820` équations** (variables totales dans `Job_Validation_3D.dat`).

![Maillage EF 3D C3D10 du support CATIA](../validation_3d_v4/images/val3d_maillage.png)

### 1.3 Chargements, couplage et conditions aux limites (6 steps)
- **Pack batterie (`RP-1`)** : nœud de référence placé au centre de gravité réel du pack à **`(0 ; 0 ; +112,002) mm`** (soit **`84,502 mm`** au-dessus de la face supérieure du support à `Z = +27,5 mm`), portant `Mass_Batterie = 0,330 t` et les inerties $I_{11} = 44\,380$, $I_{22} = 58\,600$, $I_{33} = 101\,400\text{ t}\cdot\text{mm}^2$.
- **Couplage `DISTRIBUTING` (`Coupling_Batterie_A`)** : pondération `UNIFORM` (6 DDL `u1–u3, ur1–ur3`) reliant `RP-1` à `Surf_Pack_Contact` sur `Z = +27,5 mm` (6 portées annulaires `A1–A6` de $R = 5{,}5$ à $22{,}0\text{ mm}$ + disque central `Set_Centre` de $R = 30{,}0\text{ mm}$).
- **Encastrements châssis (`BC_Encastrement_B`)** : condition `ENCASTRE` sur **`Set_B_All`** regroupant `B1–B6` (`18` faces = 6 portées annulaires inférieures à `Z = -27,5 mm` + 12 demi-cylindres d'alésages $\varnothing 11\text{ mm}$).
- **Séquence des 6 steps** (`Job_Validation_3D`, `cpus=2` : `THE ANALYSIS HAS COMPLETED SUCCESSFULLY`, 1 itération linéaire par step statique) :
  1. `Step_Modal` : extraction Lanczos des 10 premiers modes propres (`vectors=20`).
  2. `Step_Poids` : gravité $1g$ $-Z$ (`-9 810 mm/s²` sur `Set_All` + `-3 237,3 N` sur `RP-1`).
  3. `Step_ChocX` : choc longitudinal $28g$ $+X$ + poids $1g$ $-Z$ (`+274 680 mm/s²` sur `Set_All` + `+90 644,4 N` en $X$ sur `RP-1`).
  4. `Step_ChocY` : choc transversal $15g$ $+Y$ + poids $1g$ $-Z$ (`+147 150 mm/s²` sur `Set_All` + `+48 559,5 N` en $Y$ sur `RP-1`).
  5. `Step_Torsion` : gauchissement diagonal $\pm 5\,000\text{ N}$/plot via pressions uniformes $\pm 3{,}507547\text{ MPa}$ sur `Surf_A_Diag1` (`A1/A6`) vs `Surf_A_Diag2` (`A3/A4`).
  6. `Step_Combine` : cas enveloppe simultané $28g$ $+X$ + $15g$ $+Y$ + $1g$ $-Z$.

---

## 2. Résultats modaux (`Step_Modal`, modes 1 à 10)

### 2.1 Fréquences propres et nature physique des modes (`Job_Validation_3D.dat`)

| Mode | Fréquence (Hz) | Masse effective / Composante dominante | Nature physique du mode | Critère $> 50\text{ Hz}$ |
| :---: | :---: | :--- | :--- | :---: |
| **1** | **`34,038`** | **`Z = 339,09 kg`** (`95,7 %` de la masse totale) | **Pompage vertical $Z$ (flexion hors plan de la croix centrale / `Set_Centre`)** | **Non conforme ($< 50\text{ Hz}$)** |
| **2** | `57,634` | `RY = 66 087 t·mm²` (`X = 28,7 kg`) | Tangage / basculement du pack autour de $Y$ | Conforme |
| **3** | `82,630` | `RZ = 103 423 t·mm²` (`~100 %` de $I_{zz}$) | Lacet / torsion d'ensemble autour de $Z$ | Conforme |
| **4** | `90,029` | `RX = 50 896 t·mm²` (`Y = 40,1 kg`) | Roulis / basculement du pack autour de $X$ | Conforme |
| **5** | `106,02` | `X = 310,07 kg` (`87,5 %` de la masse totale) | Cisaillement / translation globale selon $X$ | Conforme |
| **6** | `129,38` | `Y = 286,92 kg` (`81,0 %` de la masse totale) | Cisaillement / translation globale selon $Y$ | Conforme |
| **7** | `170,09` | Masses effectives négligeables | Mode local de respiration / flexion des bras | Conforme |
| **8** | `172,36` | Masses effectives négligeables (`RY` mineur) | Mode local des bras | Conforme |
| **9** | `175,54` | `Z = 3,39 kg` | Mode local symétrique hors plan des bras | Conforme |
| **10** | `180,42` | `RY = 660,7 t·mm²` | Mode local couplé bras / cadre | Conforme |

![Déformée modale Mode 1 à 34,04 Hz](../validation_3d_v4/images/val3d_mode1.png)

### 2.2 Explication physique de l'écart avec l'estimation analytique (`34,04 Hz` vs `48,2–55,9 Hz`)
Dans [04_choix_profil_cao_3d.md](04_choix_profil_cao_3d.md), les estimations analytiques et poutre 1D recalées prévoyaient $f_1 \in [48{,}2\,;\,55{,}9]\text{ Hz}$. L'écart mesuré en EF 3D solide (**$-14\text{ à }-22\text{ Hz}$**) est **physiquement cohérent** et s'explique par trois phénomènes que le modèle poutre 1D idéal ne captait pas :

1. **Souplesse locale des parois minces (`4,0 mm`) aux jonctions non goussetées** : sur la figure `val3d_mode1.png`, la déformée montre un enfoncement concentré au nœud central `Set_Centre` et à l'emplanture des 4 bras diagonaux + colonne `B2–B5`, tandis que le cadre périphérique reste quasi immobile. Sans goussets ni platines de nœuds (`A1–A6`, `B1–B6`, centre), les jonctions en `T` et en `X` transfèrent les moments hors plan par **flexion locale des semelles de `4,0 mm` et distorsion des âmes**, ce qui réduit fortement la rigidité effective de nœud par rapport à l'encastrement interne parfait d'un nœud poutre 1D.
2. **Rigidité de cisaillement et torsion locale des tubes `56 × 55 × 4,0 mm` à l'intersection `44,5°`** : le modèle analytique recalait directement sur la coque massive 2,5D (`59,27 Hz`, épaisseur pleine `45 mm` et largeur de brin `~73 mm` à nœuds pleins). En 3D creux sans congés ni goussets, les parois se déforment en cisaillement de membrane et en gauchissement local aux nœuds à `44,5°`.
3. **Bras de levier réel du CG pack (`Z = +112,002 mm`) et couplage sur le treillis nu** : le CG batterie situé à `84,502 mm` au-dessus de la face supérieure (`+112,002 mm` du plan moyen) est couplé via `DISTRIBUTING` à `Set_Centre` + `A1–A6` et mobilise **`95,7 %` de la masse totale (`339,09 kg`)** dans le premier mode de pompage vertical $Z$. Comme $f_1 \propto \sqrt{k_Z / m_{\text{eff}}}$, cette perte de rigidité nodale de l'ordre d'un facteur `~2,1–2,5` ramène mécaniquement $f_1$ à `34,04 Hz`, en pleine bande vibratoire ONU R100 Annexe 9A (`7–50 Hz`).

### 2.3 Feuille de route chiffrée pour atteindre $f_1 > 50\text{ Hz}$ en **V4 renforcée**
Pour passer de $34{,}04\text{ Hz}$ à $> 50\text{ Hz}$ (cible de sécurité $\ge 52\text{--}55\text{ Hz}$), la raideur modale verticale $k_Z$ doit augmenter d'un facteur $\ge (50 / 34{,}038)^2 = 2{,}16\times$ (idéalement `2,4–2,6×`) :

- **Action 1 — Goussets et platines de nœuds (`+1,2 à +1,8 kg`)** :
  - Ajouter des **platines supérieure et inférieure (`ép. 4–6 mm`, $\varnothing \ge 140\text{--}160\text{ mm}$ ou forme étoilée)** au nœud central `Set_Centre` pour empêcher la flexion locale des semelles à la convergence des 6 branches.
  - Ajouter des **goussets triangulaires supérieurs et inférieurs (`ép. 4–6 mm`)** aux jonctions en T (`B2`, `B5`), aux 4 angles (`B1, B3, B4, B6`) et au droit des appuis pack `A1–A6` afin de restaurer la continuité de flexion hors plan des parois `4,0 mm`.
- **Action 2 — Traverse médiane transversale ou entretoisement sous `Set_Centre` / `A2–A5` (`+1,5 à +2,9 kg`)** :
  - Relier les longerons gauche et droit du cadre (`X = ±732 mm`) par une **traverse centrale selon $X$** à $Y = 0$ passant par `Set_Centre` (ou des nervures/entretoisements reliant `Set_Centre` et les zones `A2–A5`), ce qui divise la portée libre en flexion $Z$ et bloque le pompage central.
- **Action 3 — Épaississement local ciblé (`t = 5–6 mm` sur bras internes, `+1,2 à +2,0 kg`)** :
  - Augmenter localement l'épaisseur de paroi des **bras internes** (diagonales en X et colonne centrale `B2–B5`, $L_{\text{net}} = 5{,}175\text{ m}$) de `4,0 mm` à **`5,0–6,0 mm`** (ou profilé nervuré), tout en laissant le cadre périphérique à `4,0 mm` (directement encastré sur `B1–B6`, donc peu influent sur $f_1$).
- **Bilan massique V4 renforcée projeté** : en combinant goussets + traverse/nervurage ou passage local à `t = 5 mm` sur les bras internes, la masse totale reste **`<= 27–28 kg`** (soit **`-31 à -33 %` vs V1 `40,41 kg`**), encore très nettement sous l'objectif projet de **`34,35 kg`**.

---

## 3. Résultats statiques sur les 5 cas de charge

### 3.1 Tableau synthétique (`validation_3d_results.json`)

| Indicateur | `Step_Poids` (`1g -Z`) | `Step_ChocX` (`28g +X + 1g -Z`) | `Step_ChocY` (`15g +Y + 1g -Z`) | `Step_Torsion` (`±5 kN/plot`) | `Step_Combine` (`28g X + 15g Y + 1g Z`) | Critère / Seuil |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$\sum RF$ (`X ; Y ; Z`) [N]** | `(0,0 ; 0,0 ; 3 474,99)` | `(-97 299,63 ; 0,0 ; 3 474,99)` | `(0,0 ; -52 124,88 ; 3 474,99)` | `(0,0 ; 0,0 ; 0,0)` | `(-97 299,78 ; -52 124,91 ; 3 474,98)` | Équilibre |
| **Erreur d'équilibre [%]** | `0,000029 %` | **`0,000130 %`** | `0,000023 %` | `0,000009 %` | `0,000045 %` | $\le 0{,}1\,\%$ |
| **Écart $\sum \text{vis} - \sum RF$ [N]** | `0,0026 N` | `0,1546 N` | `0,0046 N` | `0,0055 N` | `0,0414 N` | $\approx 0\text{ N}$ |
| **$u_{\max}$ support [mm]** | `0,5360` | **`1,6808`** | `0,7455` | `0,6711` | **`2,1330`** | **$\le 3{,}0\text{ mm}$** |
| **$u_{RP}$ (`mag`) [mm]** | `0,2100` `(0;0;-0,210)` | `0,7638` `(0,734;0;-0,210)` | `0,3200` `(0;0,241;-0,210)` | `0,0003` `(0;0;0,0003)` | `0,8011` `(0,734;0,241;-0,211)` | — |
| **$\sigma_{VM,\max}$ global [MPa]** | `34,477` | **`298,556`** | `131,937` | `127,316` | **`357,722`** | $\le 241{,}3\text{ MPa}$ |
| **Position pic global [mm]** | `(19,61 ; -704,71 ; -26,50)` (`B2`) | `(19,61 ; -704,71 ; -26,50)` (`B2`) | `(-709,12 ; 715,10 ; -26,50)` (`B4`) | `(-713,42 ; -703,85 ; -26,50)` (`B1`) | `(18,27 ; 704,81 ; -26,50)` (`B5`) | — |
| **$\sigma_{VM,p99.9}$ [MPa]** | `17,440` | **`146,744`** | `62,443` | `64,424` | **`160,156`** | $\le 241{,}3\text{ MPa}$ |
| **$\sigma_{VM,p99.5}$ [MPa]** | `11,449` | `99,224` | `42,035` | `43,004` | `106,008` | — |
| **Sécurité $n_{\text{global}}$ ($362 / \sigma_{\max}$)** | `10,500` | **`1,213`** *(< 1,5)* | `2,744` | `2,843` | **`1,012`** *(< 1,5)* | **$n \ge 1{,}5$** |
| **Sécurité $n_{p99.9}$ ($362 / \sigma_{p99.9}$)** | `20,757` | **`2,467`** *(OK)* | `5,797` | `5,619` | **`2,260`** *(OK)* | **$n \ge 1{,}5$** |
| **Dépassement ZAT (`105–114 MPa`)** | Non / Non | **Oui** *(global & p99.9)* | **Pic local oui** / *p99.9 non* | **Pic local oui** / *p99.9 non* | **Oui** *(global & p99.9)* | $\le 105\text{–}114\text{ MPa}$ |
| **Énergie `ALLSE` [N·mm]** | `356,956` | `35 013,332` | `6 431,017` | `6 347,292` | `41 088,879` | — |
| **Vis critique (M10 cl. 10.9)** | `B2` (`0,0088`) | `B1` (`0,9526`) | `B5` (`0,4919`) | `B3`/`B4` (`0,1010`) | **`B1` (`1,2028`)** | $\le 1{,}0$ |

### 3.2 Analyse mécanique honnête : rigidité vs pics locaux en bord d'encastrement et ZAT

1. **Déplacements validés dans les 5 cas** : le maximum global atteint `1,681 mm` sous `Step_ChocX` (`28g`) et `2,133 mm` sous `Step_Combine`, soit nettement en deçà du seuil de **`3,0 mm`** (et le déplacement du `RP-1` reste $\le 0{,}801\text{ mm}$). Sous `Step_ChocX`, la déformée montre une flexion en S des bras diagonaux due au moment de renversement $M_Y = 90\,644{,}4 \times 84{,}502 \approx 7{,}66\text{ kN}\cdot\text{m}$ repris par `Coupling_Batterie_A` sur la face supérieure `Z = +27,5 mm`.
2. **Distinction champ courant (`p99.9` / `p99.5`) vs pic singulier local (`B2` / `B5`)** :
   - Sur `99,9 %` des points d'intégration du modèle (`p99.9`), les contraintes restent dans le domaine admissible du matériau de base **`Al_6010_T6`** ($R_e = 362\text{ MPa}$, $\sigma_{\text{adm}} = 241{,}3\text{ MPa}$) : **`146,7 MPa`** en `28g X` ($n_{p99.9} = 2{,}47 \ge 1{,}5$) et **`160,2 MPa`** en `Step_Combine` ($n_{p99.9} = 2{,}26 \ge 1{,}5$). À `p99.5`, les contraintes retombent déjà à `99,2 MPa` (`28g X`) et `106,0 MPa` (`Combine`).
   - Toutefois, **un pic très localisé à `Z = -26,50 mm`** (1 mm au-dessus de la face inférieure) apparaît au **bord de la portée encastrée `B2`** (`(19,61 ; -704,71 ; -26,50) mm`, élément `35188`) en `Step_ChocX` (**`298,56 MPa`**, $n = 1{,}213 < 1{,}5$) et au **bord symétrique de `B5`** (`(18,27 ; +704,81 ; -26,50) mm`, élément `25069`) en `Step_Combine` (**`357,72 MPa`**, $n = 1{,}012 < 1{,}5$, juste sous $R_e = 362\text{ MPa}$).
   - *Origine physique et numérique* : d'une part, la condition `ENCASTRE` sur le disque annulaire plat `R = 22 mm` bloque brutalement tous les déplacements de la paroi mince `4,0 mm` (singularité de transition encastré/libre en bord de rondelle) ; d'autre part, ce point coïncide avec la jonction en `T` entre la colonne centrale `B2–B5` et la traverse du cadre qui reçoit un cisaillement important sans gousset ni semelle épaissie.
3. **Vérification en zone affectée thermiquement (ZAT soudée : `105–114 MPa`)** :
   - En `Step_ChocY` (`p99.9 = 62,4 MPa`) et `Step_Torsion` (`p99.9 = 64,4 MPa`), seul le pic local ponctuel (`131,9` et `127,3 MPa`) dépasse la limite ZAT.
   - En revanche, sous **`Step_ChocX` (`p99.9 = 146,7 MPa`)** et **`Step_Combine` (`p99.9 = 160,2 MPa`)**, les zones fortement sollicitées aux jonctions dépassent `105–114 MPa`.
   - *Action requise en V4 renforcée* : ajouter des **platines/goussets de semelle aux appuis `B1–B6`** (répartissant la réaction d'encastrement sur une surface plus large et augmentant l'épaisseur locale sous rondelle) et déporter les cordons de soudure hors des zones d'angle vives.

### 3.3 Captures Abaqus/Viewer (`validation_3d_v4/images/`)

| Contrainte Von Mises — `Step_ChocX` (`28g X`) | Déplacement `|U|` — `Step_ChocX` (`28g X`) |
| :---: | :---: |
| ![Von Mises Step_ChocX](../validation_3d_v4/images/val3d_vonmises_chocX.png) | ![Déplacement Step_ChocX](../validation_3d_v4/images/val3d_deplacement_chocX.png) |

| Contrainte Von Mises — `Step_ChocY` (`15g Y`) | Contrainte Von Mises — `Step_Torsion` (`±5 kN`) |
| :---: | :---: |
| ![Von Mises Step_ChocY](../validation_3d_v4/images/val3d_vonmises_chocY.png) | ![Von Mises Step_Torsion](../validation_3d_v4/images/val3d_vonmises_torsion.png) |

*(Note de lecture : Abaqus/Viewer affiche par défaut les contours extrapolés aux nœuds avec lissage `Avg 75%`, ex. `3,013e+02 MPa` sur `val3d_vonmises_chocX.png`, alors que l'extraction exacte aux points d'intégration dans `validation_3d_results.json` donne `298,556 MPa`.)*

---

## 4. Vérification des vis châssis M10×70 classe 10.9 (`B1–B6`)

### 4.1 Hypothèses et critère Eurocode 3 (`extract_validation_3d.py`)
- Vis **M10 × 70 classe 10.9** : section résistante $A_s = 58{,}0\text{ mm}^2$, $f_{ub} = 1\,000\text{ MPa}$, $\gamma_{M2} = 1{,}25$ :
  $$F_{v,Rd} = 23{,}20\text{ kN} \;(23\,200\text{ N}), \qquad F_{t,Rd} = 41{,}76\text{ kN} \;(41\,760\text{ N})$$
- **Cisaillement résultant** : $V = \sqrt{RF_X^2 + RF_Y^2}$.
- **Traction nette de soulèvement** : $N = \max(0\,;\,-RF_Z)$ (un $RF_Z < 0$ signifie que le châssis retient le support vers le bas contre le renversement ; un $RF_Z > 0$ correspond à un appui en compression sur le châssis, donc $N = 0$ dans la vis hors précharge initiale).
- **Critère d'interaction Eurocode 3 (EN 1993-1-8)** :
  $$\text{Ratio EC3} = \frac{V}{F_{v,Rd}} + \frac{N}{1{,}4\,F_{t,Rd}} \le 1{,}0$$

### 4.2 Tableau détaillé par appui (`B1` à `B6`)

| Appui | `Step_Poids` (`EC3`) | `Step_ChocX` `28g` (`V` / `N` [kN] $\rightarrow$ **`EC3`**) | `Step_ChocY` `15g` (`V` / `N` [kN] $\rightarrow$ **`EC3`**) | `Step_Torsion` `±5 kN` (`V` / `N` [kN] $\rightarrow$ **`EC3`**) | `Step_Combine` `28g+15g` (`V` / `N` [kN] $\rightarrow$ **`EC3`**) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`B1`** `(-732,74 ; -720)` | `0,0087` | `20,86 / 3,13` $\rightarrow$ **`0,9526`** | `7,48 / 0,70` $\rightarrow$ `0,3344` | `0,76 / 0,00` $\rightarrow$ `0,0326` | `26,20 / 4,29` $\rightarrow$ **`1,2028`** *(> 1,0)* |
| **`B2`** `(0 ; -720)` | `0,0088` | `10,02 / 0,00` $\rightarrow$ `0,4319` | `11,01 / 0,98` $\rightarrow$ `0,4911` | `0,88 / 0,00` $\rightarrow$ `0,0378` | `14,88 / 0,99` $\rightarrow$ `0,6584` |
| **`B3`** `(+732,74 ; -720)` | `0,0086` | `21,22 / 0,00` $\rightarrow$ `0,9146` | `7,48 / 0,70` $\rightarrow$ `0,3344` | `0,76 / 4,00` $\rightarrow$ **`0,1010`** | `17,62 / 0,00` $\rightarrow$ `0,7596` |
| **`B4`** `(-732,74 ; +720)` | `0,0086` | `20,86 / 3,13` $\rightarrow$ **`0,9525`** | `7,83 / 0,00` $\rightarrow$ `0,3375` | `0,76 / 4,00` $\rightarrow$ **`0,1010`** | `17,34 / 1,97` $\rightarrow$ `0,7810` |
| **`B5`** `(0 ; +720)` | `0,0087` | `10,02 / 0,00` $\rightarrow$ `0,4318` | `11,41 / 0,00` $\rightarrow$ **`0,4919`** | `0,88 / 0,00` $\rightarrow$ `0,0379` | `15,18 / 0,00` $\rightarrow$ `0,6544` |
| **`B6`** `(+732,74 ; +720)` | `0,0087` | `21,23 / 0,00` $\rightarrow$ `0,9149` | `7,84 / 0,00` $\rightarrow$ `0,3377` | `0,76 / 0,00` $\rightarrow$ `0,0328` | `26,60 / 0,00` $\rightarrow$ **`1,1465`** *(> 1,0)* |
| **Max appuis** | **`0,0088`** *(OK)* | **`0,9526`** (`B1`, *OK*) | **`0,4919`** (`B5`, *OK*) | **`0,1010`** (`B3/B4`, *OK*) | **`1,2028`** (`B1`, *Dépasse*) |

### 4.3 Interprétation et recommandation boulonnerie (`M12 cl. 10.9`)
- **Cas réglementaires séparés ONU R100** : **toutes les vis M10 cl. 10.9 passent** (`0,953 <= 1,0` sous `28g X` ; `0,492` sous `15g Y` ; `0,101` en torsion). La marge sous $28g$ $X$ reste toutefois réduite (`~4,7 %` sur `B1`/`B4`) car le cisaillement atteint `20,86–21,23 kN` face à $F_{v,Rd} = 23{,}20\text{ kN}$.
- **Cas enveloppe simultané `Step_Combine`** (`28g X + 15g Y + 1g Z`) : le cisaillement diagonal s'additionne vectoriellement aux angles chargés **`B1` (`26,20 kN`, ratio `1,2028 > 1,0`)** et **`B6` (`26,60 kN`, ratio `1,1465 > 1,0`)**, dépassant la capacité en cisaillement d'une M10 cl. 10.9.
- **Recommandation** :
  - Si le cahier des charges exige le **cas combiné simultané `28g X + 15g Y`**, passer les 6 fixations châssis `B1–B6` en **`M12 cl. 10.9`** ($A_s = 84{,}3\text{ mm}^2 \implies F_{v,Rd} = 33{,}72\text{ kN}, F_{t,Rd} = 60{,}70\text{ kN}$), ce qui abaisse le ratio maximal en `Step_Combine` à **`0,828 <= 1,0`** sur `B1` (`0,789` sur `B6`) — ou ajouter des douilles/pions de cisaillement épaulés pour reprendre l'effort plan hors filetage.
  - Note : les 6 vis côté batterie (`A1–A6`) reprennent des efforts moindres grâce au partage avec l'appui central `Set_Centre`.

---

## 5. Tableau comparatif global du projet (**V1 vs V2 vs Topo 2,5D vs Validation EF 3D**)

| Jalon / Version | Architecture & Modèle EF | Encombrement (`mm`) | Masse support (`kg`) | Gain vs V1 | $f_1$ (`Hz`) | $\sigma_{VM,\max}$ `28g X` (`MPa`) | $u_{\max}$ `28g X` (`mm`) | Bilan / Statut |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **V1 Initiale** | Grille solide d'origine (`117 801 C3D10`) | `1 600 × 1 575 × 55` | `40,41 kg` | — | — | `130,70` | `2,873` | Référence projet (`n = 2,77`) |
| **V2 Grille 130 mm** | Grille renforcée (`203 474 C3D10`) | `1 600 × 1 575 × 130` *(hors gabarit 55)* | `34,25 kg` | `-15,24 %` | `51,84` | *(non extrait, archive LFS)* | *(non extrait, archive LFS)* | Conforme masse/modal, mais hauteur `130 mm` |
| **Topo 2,5D Méthode C** *(Cycle 35)* | Coque `S4R/S3` `45 mm` (`15 542` élém., `31,85 %` vol.) | `1 600 × 1 575 × 45` | `97,52 kg` *(eq. massif 2,5D)* | *(domaine 2,5D)* | **`59,27`** | **`30,25`** | **`0,342`** | Treillis conceptuel **100 % monobloc** |
| **V4 Validation EF 3D CATIA** *(brute sans goussets)* | STEP `RHS 56×55×4` + 12 douilles (`149 617 C3D10`) | **`1 520 × 1 496 × 55`** | **`24,23 kg`** | **`-40,04 %`** | **`34,04`** *(< 50 Hz)* | **`146,74` (`p99.9`)** *(pic local `298,56` à `B2`)* | **`1,681`** *(`2,133` comb.)* | **Masse & flèche validées ; goussets/traverse & `M12` requis** |
| **V4 renforcée Recommandée** *(cible corrective)* | V4 + goussets `4–6 mm` + traverse médiane + `M12` `B1–B6` | `1 520 × 1 496 × 55` | **`<= 27–28 kg`** | **`~ -31 à -33 %`** | **Cible $> 50\text{ Hz}$** | Cible $< 241{,}3$ (pic) / $< 105$ ZAT | Cible $< 1{,}5$ | Étape suivante avant choc transitoire R100 |

---

## 6. Références, scripts et fichiers associés

- **Données extraites** : [validation_3d_results.json](../validation_3d_v4/resultats/validation_3d_results.json)
- **Modèle CAO STEP source** : [Support_Batterie_M357_RHS56x55x4.stp](../cao/Support_Batterie_M357_RHS56x55x4.stp)
- **Scripts Abaqus 3D reproductibles** :
  - Construction modèle & maillage : [build_validation_3d.py](../validation_3d_v4/scripts/build_validation_3d.py)
  - Extraction ODB/DAT & calcul EC3 : [extract_validation_3d.py](../validation_3d_v4/scripts/extract_validation_3d.py)
  - Rendu des 6 captures PNG : [render_validation_3d.py](../validation_3d_v4/scripts/render_validation_3d.py)
- **Notes du pôle & mémoire projet** :
  - [Index du pôle Optimisation Topologique](INDEX.md)
  - [00 — Journal d'avancement](00_journal_avancement.md)
  - [04 — Choix scientifique du profilé CAO 3D](04_choix_profil_cao_3d.md)
  - [05 — Modèle CAO 3D CATIA V5](05_cao_3d_catia_support.md)
  - [Décisions techniques et soutenance](../../notes/decisions-et-soutenance.md)
