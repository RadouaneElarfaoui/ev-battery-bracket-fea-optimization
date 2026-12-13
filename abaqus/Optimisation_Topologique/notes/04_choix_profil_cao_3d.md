# Choix scientifique et industriel du profilé CAO 3D — Support de batterie M357 (Option 2 Méthode C)

**Projet** : M357 — Conception et dimensionnement d'un support de batterie pour véhicule électrique (catégorie M1)  
**Base géométrique** : Reconstruction CAO 3D du treillis monobloc issu de l'optimisation topologique **Option 2 — Méthode C** (`Cycle 35`, [guide_optimisation_topologique_abaqus.md](01_guide_optimisation_topologique_abaqus.md))  
**Date** : 2026-12-07  

---

## Résumé exécutif

À l'issue de l'optimisation topologique 2,5D (coque `S4R` d'encombrement $45\text{ mm}$), la topologie **Option 2 — Méthode C** fournit un treillis **100 % monobloc continu** composé d'un cadre périphérique (`56 mm`), d'une grande croix en X à $44{,}5^\circ$ et d'une colonne centrale (`B2–B5`), pour une longueur nette totale de **$10{,}983\text{ m}$**. La coque massive équivalente pèse $97{,}52\text{ kg}$ : l'objectif de la phase CAO 3D est de reconvertir cette topologie en un **assemblage de profilés extrudés en aluminium** respectant simultanément le cahier des charges ONU R100 M1 ($n \ge 1{,}5$, $u \le 3\text{ mm}$), le critère modal ($f_1 > 50\text{ Hz}$) et l'objectif d'allègement ($\ge 15\,\%$ sous la référence V1 de $40{,}41\text{ kg}$, soit **$M_{\text{tot}} \le 34{,}35\text{ kg}$**).

Une évaluation analytique et numérique (59 configurations réparties en 7 familles, vérifiées par quadrature numérique à 20 000 tranches à $< 0{,}012\,\%$ et par un modèle éléments finis poutre 3D Euler-Bernoulli à 13 nœuds), croisée avec l'analyse matériaux/procédés (Eurocode 9, ZAT, soudage MIG/FSW, corrosion galvanique, boulonnage M10 cl. 10.9 et constructibilité CATIA V5 / maillage Abaqus `S4R`), aboutit au classement pondéré suivant :

1. **Choix retenu (1ᵉʳ — 4,20 / 5,00 [84,0 %], ou 4,25 / 5,00 [85,0 %] avec $r_{\text{ext}}=6\text{ mm}$)** : **Profilé creux rectangulaire fermé monocellule `RHS 56 × 55 × 4,0 mm`** (alliage de référence Abaqus `Al 6010-T6` ; équivalent industriel extrudé **EN AW-6061-T6 / 6082-T6**).
   - **Masse totale** : **$24{,}85\text{ kg}$** ($r_{\text{ext}}=8\text{ mm}$, **$-38{,}5\,\%$ vs V1**) ou **$25{,}26\text{ kg}$** ($r_{\text{ext}}=6\text{ mm}$, **$-37{,}5\,\%$ vs V1**), incluant $+1{,}64\text{ kg}$ d'entretoises, goussets et cordons.
   - **Performances mécaniques** : $I_x = 331\,705\text{ mm}^4$ ($341\,763\text{ mm}^4$ à $r_{\text{ext}}=6\text{ mm}$), $J = 565\,866\text{ mm}^4$, $f_1 = 48{,}2\text{--}55{,}1\text{ Hz}$ ($f_{1,\text{FEa}} = 49{,}7\text{ Hz}$ sans goussets, $> 50\text{ Hz}$ avec goussets d'angle/centre ; $48{,}9\text{--}55{,}9\text{ Hz}$ à $r_{\text{ext}}=6\text{ mm}$), $\sigma_{VM,\max} = 64{,}7\text{ MPa}$ ($n = 5{,}59 \ge 1{,}5$ ; $n_{\text{ZAT}} \approx 1{,}78\text{--}1{,}93 > 1{,}5$), $u_{\max} = 1{,}19\text{ mm} \ll 3\text{ mm}$, **Classe 2 Eurocode 9** ($\beta_f = 10{,}0$).
   - **Avantage décisif d'intégration** : **aucune interférence avec une âme centrale** aux 12 perçages $\varnothing 11\text{ mm}$ (A1–A6, B1–B6), permettant l'insertion directe des 12 **entretoises anti-écrasement (`OD 20 / ID 11 mm`)**, un soudage MIG propre en onglet sans âme interne inaccessible, et un maillage coque `S4R` sur surface moyenne sans singularités.
2. **Alternative haute tenue au flambement / grande série OEM (2ᵉ — 3,80 / 5,00 [76,0 %])** : **Profilé extrudé bi-chambre fermé `2Cell 56 × 55 × 3,5 mm + âme verticale 3,0 mm`** (EN AW-6005A-T6).
   - **Masse totale** : **$26{,}56\text{ kg}$** (**$-34{,}3\,\%$ vs V1**), **Classe 1 Eurocode 9** ($\beta_f = 5{,}57 < \beta_{1,\text{soudé}} = 7{,}48$), $I_x = 329\,786\text{ mm}^4$, $J = 508\,670\text{ mm}^4$, $n = 5{,}26$. Surpasse le monocellule en absorption d'énergie au crash latéral et en immunité au voilement local, mais impose une filière multi-chambres sur mesure et un usinage local de l'âme centrale aux 12 plots boulonnés.
3. **Variante allégée bi-section (option d'optimisation avancée)** : Cadre périphérique en `RHS 56 × 55 × 3,0 mm` + Croix en X et colonne centrale en `RHS 56 × 55 × 4,0 mm` $\rightarrow$ **$22{,}09\text{ kg}$ ($-45{,}3\,\%$ vs V1)** à **fréquence modale $f_1$ strictement identique** ($f_{1,\text{FE}}$ inchangée car le cadre est directement encastré sur `B1–B6`).

---

## 1. Contexte, cahier des charges M357 et géométrie de référence

### 1.1 Exigences normatives et critères de validation

D'après [cahier-des-charges.md](../../../notes/cahier-des-charges.md), [pack-batterie.md](../../../notes/pack-batterie.md) et [materiaux.md](../../../notes/materiaux.md), le support porte un pack batterie générique (SRSEE) de **$330\text{ kg}$** ($1\,450 \times 1\,259 \times 169\text{ mm}$, CG à $(0\,;\,0\,;\,+84{,}502)\text{ mm}$, inerties $I_{xx} = 44\,380$, $I_{yy} = 58\,600$, $I_{zz} = 101\,400\text{ tonne}\cdot\text{mm}^2$) sur un véhicule particulier de catégorie **M1** (ONU R100 série 05) :

| Critère projet | Valeur / Seuil exigé | Origine |
| :--- | :--- | :--- |
| **Encombrement maximal support** | $1\,600 \times 1\,575 \times 55\text{ mm}$ ($h_{\max} = 55\text{ mm}$) | Cadrage M357 |
| **Choc longitudinal (ONU R100 Ann. 9C)** | $\pm 28g$ ($a_X = 274\,680\text{ mm/s}^2$, $F_{X,\text{bat}} = 90{,}64\text{ kN}$) + $1g$ $-Z$ | ONU R100 M1 |
| **Choc transversal (ONU R100 Ann. 9C)** | $\pm 15g$ ($a_Y = 147\,150\text{ mm/s}^2$, $F_{Y,\text{bat}} = 48{,}56\text{ kN}$) + $1g$ $-Z$ | ONU R100 M1 |
| **Poids propre / roulage normal** | $1g$ $-Z$ ($g_Z = -9\,810\text{ mm/s}^2$, $F_{Z,\text{bat}} = -3{,}24\text{ kN}$) | ONU R100 |
| **Torsion diagonale (`Step_Torsion`)** | $\pm 5{,}0\text{ kN}$/plot ($\pm 3{,}288325\text{ MPa}$) sur `A1/A6` vs `A3/A4` | Méthode C |
| **Coefficient de sécurité statique** | $n = R_e / \sigma_{VM,\max} \ge 1{,}5$ ($\sigma_{adm} = 241{,}3\text{ MPa}$ pour Al 6010-T6) | Cahier des charges |
| **Déplacement relatif cible** | $u_{\max} \le 3{,}0\text{ mm}$ | Cahier des charges |
| **Tenue vibratoire / modale** | $f_1 > 50{,}0\text{ Hz}$ (hors bande ONU R100 Ann. 9A $7\text{--}50\text{ Hz}$) | ONU R100 Ann. 9A |
| **Allègement vs V1 ($40{,}41\text{ kg}$)** | Gain $\ge 15{,}0\,\% \implies M_{\text{tot}} \le \mathbf{34{,}35\text{ kg}}$ (à Al 6010-T6 commun) | Cahier des charges |
| **Boulonnerie & interfaces** | $12 \times \text{M10}\times 70$ cl. 10.9 (perçages $\varnothing 11\text{ mm}$, portées $\varnothing 44\text{ mm}$) | STEP M357 |

### 1.2 Géométrie exacte du treillis Option 2 — Méthode C

D'après le script de référence [build_model.py](../scripts/build_model.py) et [optimisation-topologique.md](../../../notes/optimisation-topologique.md), l'architecture monobloc issue du Cycle 35 ($V = 31{,}85\,\%$, $97{,}52\text{ kg}$ en coque $45\text{ mm}$, $f_1 = 59{,}27\text{ Hz}$, $\sigma_{VM,\max} = 30{,}25\text{ MPa}$) s'organise autour des points suivants (repère STEP centré, en $\text{mm}$) :

| Groupe / Entité | Points | Coordonnées $(X, Y)$ ($\text{mm}$) | Rôle & conditions limites |
| :--- | :---: | :--- | :--- |
| **Attaches pack `A1–A3`** | 3 | $(-575,\,-565)$, $(0,\,-565)$, $(+575,\,-565)$ | Fixation pack $\leftrightarrow$ support ($\varnothing 44\text{ mm}$, trous $\varnothing 11\text{ mm}$) |
| **Attaches pack `A4–A6`** | 3 | $(-575,\,+565)$, $(0,\,+565)$, $(+575,\,+565)$ | Fixation pack $\leftrightarrow$ support ($\varnothing 44\text{ mm}$, trous $\varnothing 11\text{ mm}$) |
| **Attaches châssis `B1–B3`** | 3 | $(-732{,}74,\,-720)$, $(0,\,-720)$, $(+732{,}74,\,-720)$ | Appuis châssis DP600 (`Encastre`, alignement radial $44{,}5^\circ$) |
| **Attaches châssis `B4–B6`** | 3 | $(-732{,}74,\,+720)$, $(0,\,+720)$, $(+732{,}74,\,+720)$ | Appuis châssis DP600 (`Encastre`, alignement radial $44{,}5^\circ$) |
| **Appui central `Set_Centre`** | 1 | $(0,\,0)$, disque $R = 30\text{ mm}$ | Patin d'appui sous fond du pack (**sans vis traversante**) |
| **Cadre figé `Set_Cadre`** | — | Ext. $[-760, 760]\times[-748, 748]$ / Int. $[-704, 704]\times[-692, 692]$ | Couronne continue de largeur $b_f = 56\text{ mm}$ (fibre neutre $\pm 732, \pm 720$) |

![Plan coté dimensionnel Option 2 radial](../images/plan_cote_option2_radial.png)

#### Calcul des longueurs nettes du treillis (déduction des recouvrements aux nœuds)

Pour établir un bilan massique exact sans double-comptage aux intersections :
- **Cadre périphérique `Set_Cadre`** (coupe d'onglet à $90^\circ$ sur fibre neutre $X = \pm 732{,}0\text{ mm}$, $Y = \pm 720{,}0\text{ mm}$, largeur $b_f = 56\text{ mm}$) :
  $$L_{\text{cadre}} = 2 \times (1\,464 + 1\,440) = \mathbf{5\,808{,}0\text{ mm}} \quad \left(A_{2D} = 56 \times 5\,808 = 325\,248\text{ mm}^2\right)$$
- **Colonne centrale `B2–B5`** ($X = 0$, $Y \in [-720, +720]$) : longueur entre axes $1\,440{,}0\text{ mm}$, moins $2 \times (b_f/2) = 56{,}0\text{ mm}$ de recouvrement dans les traverses du cadre aux nœuds `B2` et `B5` :
  $$L_{\text{col,net}} = 1\,440{,}0 - 56{,}0 = \mathbf{1\,384{,}0\text{ mm}}$$
- **Diagonales en X `B1–B6` et `B3–B4`** ($\theta = \arctan(720 / 732{,}74) = \mathbf{44{,}50^\circ}$, demi-diagonale entre axes $\sqrt{732{,}74^2 + 720^2} = 1\,027{,}28\text{ mm}$) : chaque demi-bras perd $40{,}29\text{ mm}$ à l'intérieur de l'angle interne du cadre $(704,\,692)$ et $39{,}26\text{ mm}$ contre le flanc de la colonne centrale ($28 / \cos 44{,}50^\circ = 39{,}26\text{ mm} > R_{\text{centre}} = 30\text{ mm}$), soit $L_{\text{bras,net}} = 947{,}73\text{ mm}$ par demi-bras et pour les 4 demi-bras :
  $$L_{\text{diags,net}} = 4 \times 947{,}73 = \mathbf{3\,790{,}9\text{ mm}}$$
- **Longueur nette totale de profilé** :
  $$L_{\text{brut}} = 11\,357{,}1\text{ mm} \longrightarrow \mathbf{L_{\text{net}} = 10\,982{,}9\text{ mm} = 10{,}983\text{ m}} \quad (5{,}808\text{ m cadre} + 5{,}175\text{ m interne})$$
- **Forfait quincaillerie et jonctions ($M_{\text{hw}} = 1{,}64\text{ kg}$)** : 12 entretoises tubulaires anti-écrasement ($\approx 0{,}54\text{ kg}$) + platine centrale ($R = 30\text{ mm}$) et goussets d'angle/nœuds ($\approx 0{,}85\text{ kg}$) + cordons d'apport MIG ($\approx 0{,}25\text{ kg}$).

![Résultat topologique Option 2 Méthode C filtré](../images/etape8b_resultat_treillis_filtre.png)

---

## 2. Les 7 familles candidates et méthodologie scientifique

### 2.1 Les 7 familles de sections évaluées (59 géométries balayées)

Afin d'explorer exhaustivement l'espace de conception dans le gabarit $b \in [50, 60]\text{ mm}$ et $h \le 55\text{ mm}$ (avec $b_{\text{nom}} = 56\text{ mm}$ imposé par `Set_Cadre` et les portées $\varnothing 44\text{ mm}$), 7 familles ont été modélisées :
1. **Profilé creux rectangulaire fermé (`RHS`)** : balayage $h \in \{48, 50, 55\}\text{ mm}$, $b \in \{50, 56, 60\}\text{ mm}$, $t \in \{2{,}5\,;\,3{,}0\,;\,3{,}5\,;\,4{,}0\}\text{ mm}$, rayons réalistes $r_{\text{ext}} = 2t$, $r_{\text{int}} = t$ (et étude de sensibilité à $r_{\text{ext}} = 6\text{ mm}, r_{\text{int}} = 2\text{ mm}$).
2. **Profilé extrudé bi-chambre fermé (`2Cell`)** : enveloppe `RHS` + âme verticale centrale d'épaisseur $t_w \in \{2{,}5\,;\,3{,}0\}\text{ mm}$ (`56×50×3+w2.5`, `56×55×2.5+w2.5`, `60×50×3+w2.5`, `56×55×3.5+w3.0`, `60×55×3.5+w3.0`).
3. **Profilés ouverts en U / C (`C-Chan`, `U-Chan`)** : ex. `56 × 50 × 4,0 mm` (ailes horizontales pour `C`, âme horizontale vers le haut pour `U`).
4. **Profilé ouvert en I / H (`I-Beam`)** : ex. `56 × 50 × 4,0 mm` (âme verticale centrée).
5. **Profilé Oméga / Chapeau (`OmegaOpen` & `OmegaClosed`)** : chapeau embouti ouvert et caisson fermé par tôle inférieure soudée (`56×55×3,5 + tôle 3,0 mm`).
6. **Tube circulaire creux (`CHS`)** : `D50×3,0`, `D55×3,0`, `D55×4,0 mm`.
7. **Section pleine de référence (`Solid`)** : barreau plein `56 × 45 mm` et section équivalente topologique `73,1 × 45 mm` ($97{,}52\text{ kg}$).

### 2.2 Formules analytiques et validations croisées

Toutes les propriétés géométriques ont été calculées analytiquement en Python et **vérifiées par intégration numérique (quadrature à 20 000 tranches)** avec un écart maximal de **$0{,}009\,\%$ sur $A$** et **$0{,}012\,\%$ sur $I_x$**, puis injectées dans un **modèle éléments finis poutre 3D Euler-Bernoulli à 13 nœuds** (liaisons B1–B6 encastrées, masse batterie $330\text{ kg}$ + inerties couplées sur A1–A6 et `Centre`) :

- **Propriétés de section `RHS` avec congés** ($r_{\text{ext}}, r_{\text{int}}$) : décomposition exacte $A = A_{\text{ext}} - A_{\text{int}}$, $I_x = I_{x,\text{ext}} - I_{x,\text{int}}$. Constante de torsion de Saint-Venant / Bredt :
  $$J_{\text{RHS}} = \frac{4 A_m^2\, t}{s_m} + \frac{1}{3} s_m t^3, \quad A_m = (b-t)(h-t) - (4-\pi)r_m^2, \quad s_m = 2(b+h-2t) - (8-2\pi)r_m$$
- **Torsion de Bredt exacte pour profilé bi-chambre (`2Cell`)** : système matriciel $\mathbf{\Delta}\,\mathbf{q} = 2 G \theta' \mathbf{A}_m$ avec $\delta_{ii} = \frac{s_{\text{ext}}/2}{t} + \frac{h_m}{t_w}$ et $\delta_{12} = -\frac{h_m}{t_w}$, soit $J = 4(A_{m1} q_1 + A_{m2} q_2) + J_{\text{ouvert}}$.
  > *Enseignement mécanique clé* : par symétrie géométrique, $q_1 = q_2 \implies q_{\text{âme}} = q_1 - q_2 = 0$. L'âme centrale ne reprend **aucun flux de torsion de Bredt**, mais divise par deux l'élancement local des semelles ($\beta_f$) !
- **Estimation modale $f_1$ recalée sur l'Option 2 Méthode C** ($f_{1,\text{ref}} = 59{,}271\text{ Hz}$, $M_{\text{supp,ref}} = 97{,}52\text{ kg}$, $M_{\text{bat}} = 330\text{ kg}$, facteur de masse participante $\alpha = 0{,}50$) :
  $$f_1 = f_{1,\text{ref}} \sqrt{\frac{I_x}{I_{x,\text{ref}}} \cdot \frac{M_{\text{bat}} + \alpha M_{\text{supp,ref}}}{M_{\text{bat}} + \alpha M_{\text{supp}}}}$$
  Trois bornes cohérentes sont suivies : **$f_{1,c}$** (référence conservative à largeur équivalente topologique $b_{\text{eq}} = V_{\text{topo}} / (45 \cdot L_{\text{net}}) = 73{,}07\text{ mm} \implies I_{x,\text{ref}} = 554\,950\text{ mm}^4$), **$f_{1,\text{FEa}}$** (ratio exact du modèle poutre 3D recalé sur $59{,}271\text{ Hz}$), et **$f_{1,n}$** (référence nominale $b = 56\text{ mm} \implies I_{x,\text{ref}} = 425\,250\text{ mm}^4$).
- **Flambement local selon Eurocode 9 (EN 1999-1-1, Tableau 6.2, Classe A)** pour `Al 6010-T6` ($f_o = 362\text{ MPa} \implies \varepsilon = \sqrt{250 / 362} = 0{,}8310$) :
  - Parois internes non soudées : $\beta_1 = 9{,}14$, $\beta_2 = 13{,}30$, $\beta_3 = 18{,}28$.
  - Parois internes soudées : $\beta_1 = 7{,}48$, $\beta_2 = 10{,}80$, $\beta_3 = 14{,}96$.
  - Bords libres (ailes ouvertes) non soudés : $\beta_1 = 2{,}49$, $\beta_2 = 3{,}74$, $\beta_3 = 4{,}99$.
  - Tubes circulaires `CHS` : $D/t \le 50\varepsilon^2 = 34{,}5$ (Cl. 1), $70\varepsilon^2 = 48{,}3$ (Cl. 2), $90\varepsilon^2 = 62{,}2$ (Cl. 3).

---

## 3. Analyse mécanique quantitative comparative

### 3.1 Tableau synthétique des 7 familles et balayages clés (`Al 6010-T6`)

Données de base : $E = 69\,000\text{ MPa}$, $G = 25\,939{,}85\text{ MPa}$, $\rho = 2\,700\text{ kg/m}^3$, $R_e = 362\text{ MPa}$, $\sigma_{adm} = 241{,}3\text{ MPa}$, $L_{\text{net}} = 10{,}983\text{ m}$, $M_{\text{hw}} = 1{,}64\text{ kg}$, référence V1 $= 40{,}41\text{ kg}$ (cible $\le 34{,}35\text{ kg}$).

| Profilé ($b \times h \times t$) | $A$ ($\text{mm}^2$) | $m'$ ($\text{kg/m}$) | $I_x$ ($\text{mm}^4$) | $I_y$ ($\text{mm}^4$) | $W_{el,x}$ ($\text{mm}^3$) | $J$ ($\text{mm}^4$) | $I_x/A$ | $J/A$ | $\sqrt{I_x}/A$ | $M_{\text{tot}}$ ($\text{kg}$) | vs V1 | $f_{1,c}$ / $f_{1,\text{FEa}}$ / $f_{1,n}$ ($\text{Hz}$) | $\sigma_{VM,\max}$ ($\text{MPa}$) / $n$ | Classe EC9 ($\beta_f / \beta_3$) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :--- |
| **1. RHS 56×48×3,5** | 647,5 | 1,748 | 217 515 | 276 948 | 9 063 | 407 392 | 336,0 | 629,2 | 0,720 | 20,84 | -48,4 % | 39,1 / — / 44,7 | 85,0 / 4,26 | Cl. 2 (12,0 / 18,3) |
| **1. RHS 56×50×3,0** | 576,8 | 1,557 | 214 579 | 255 973 | 8 583 | 383 609 | 372,0 | 665,0 | 0,803 | 18,75 | -53,6 % | 38,9 / 40,3 / 44,5 | 91,2 / 3,97 | Cl. 3 (14,7 / 18,3) |
| **1. RHS 56×50×3,5** | 661,5 | 1,786 | 240 022 | 286 609 | 9 601 | 435 675 | 362,9 | 658,7 | 0,741 | 21,25 | -47,4 % | 41,1 / 42,4 / 47,0 | 80,7 / 4,48 | Cl. 2 (12,0 / 18,3) |
| **1. RHS 56×55×2,5** | 513,9 | 1,388 | 233 416 | 240 005 | 8 488 | 381 560 | 454,2 | 742,5 | 0,940 | 16,88 | -58,2 % | 40,7 / — / 46,5 | 94,5 / 3,83 | **Cl. 4** (18,4 > 18,3) |
| **1. RHS 56×55×3,0** | 606,8 | 1,638 | 269 415 | 277 063 | 9 797 | 446 762 | 444,0 | 736,2 | 0,855 | 19,63 | -51,4 % | 43,6 / 45,0 / 49,8 | 81,1 / 4,46 | Cl. 3 (14,7 / 18,3) |
| **1. RHS 56×55×3,5** | 696,5 | 1,880 | 302 138 | 310 762 | 10 987 | 508 206 | 433,8 | 729,7 | 0,789 | 22,29 | -44,8 % | 46,1 / 47,6 / **52,6** | 71,7 / 5,05 | Cl. 2 (12,0 / 18,3) |
| **1. RHS 56×55×4,0** *(r=8)* ★ | 782,8 | 2,114 | **331 705** | **341 223** | **12 062** | **565 866** | 423,7 | 722,9 | 0,736 | **24,85** | **-38,5 %** | 48,2 / **49,7** / **55,1** | **64,7 / 5,59** | **Cl. 2** (10,0 / 18,3) |
| **1. RHS 56×55×4,0** *(r=6)* ★ | 796,5 | 2,151 | **341 763** | **351 657** | **12 428** | **563 509** | 429,1 | 707,5 | 0,734 | **25,26** | **-37,5 %** | 48,9 / ~**50,4** / **55,9** | ~**63 / 5,7** | Cl. 2 (11,0 / 18,3) |
| **1. RHS 60×55×4,0** | 814,8 | 2,200 | 352 556 | 404 097 | 12 820 | 631 245 | 432,7 | 774,7 | 0,729 | 25,80 | -36,1 % | 49,7 / **51,2 / 56,7** | 60,5 / 5,99 | Cl. 2 (11,0 / 18,3) |
| **2. 2Cell 56×50×3,0+w2,5** | 686,8 | 1,854 | 232 326 | 256 030 | 9 293 | 383 854 | 338,3 | 558,9 | 0,702 | 22,01 | -45,5 % | 40,4 / 41,7 / 46,2 | 87,8 / 4,12 | Cl. 1 (6,9 / 18,3) |
| **2. 2Cell 56×55×2,5+w2,5** | 638,9 | 1,725 | 259 458 | 240 070 | 9 435 | 381 833 | 406,1 | 597,6 | 0,797 | 20,59 | -49,1 % | 42,8 / 44,2 / 48,8 | 90,1 / 4,02 | Cl. 1 (6,7 / 18,3) |
| **2. 2Cell 60×50×3,0+w2,5** | 710,8 | 1,919 | 245 598 | 302 626 | 9 824 | 426 517 | 345,5 | 600,0 | 0,697 | 22,72 | -43,8 % | 41,5 / — / 47,4 | 82,2 / 4,40 | Cl. 1 (7,6 / 18,3) |
| **2. 2Cell 56×55×3,0+w2,5** | 729,3 | 1,969 | 293 925 | 277 126 | 10 688 | 447 033 | 403,0 | 612,9 | 0,743 | 23,27 | -42,4 % | 45,4 / 46,9 / **51,9** | 77,9 / 4,65 | Cl. 1 (6,9 / 18,3) |
| **2. 2Cell 56×55×3,5+w3,0** | 840,5 | 2,269 | **329 786** | **310 870** | **11 992** | **508 670** | 392,4 | 605,2 | 0,683 | **26,56** | **-34,3 %** | 48,0 / **49,4** / **54,8** | **68,8 / 5,26** | **Cl. 1** (5,6 / 18,3) |
| **2. 2Cell 60×55×3,5+w3,0** | 868,5 | 2,345 | 348 381 | 367 475 | 12 668 | 566 807 | 401,2 | 652,7 | 0,680 | 27,39 | -32,2 % | 49,3 / **50,8 / 56,3** | 64,4 / 5,62 | Cl. 1 (6,1 / 18,3) |
| **3. C-Chan 56×50×4,0** *(ouvert)* | 616,0 | 1,663 | 262 285 | 199 896 | 10 491 | **3 285** | 425,8 | **5,3** | 0,831 | 19,91 | -50,7 % | 43,0 / 44,4 / 49,1 *(f₂=33)* | **1 167 / 0,31** | **Cl. 4** (13,0 > 5,0) |
| **3. U-Chan 56×50×4,0** *(ouvert)* | 592,0 | 1,598 | 152 216 | 307 797 | 4 689 | **3 157** | 257,1 | **5,3** | 0,659 | 19,20 | -52,5 % | 32,8 / — / 37,4 | **1 219 / 0,30** | **Cl. 4** (11,5 > 5,0) |
| **4. I-Beam 56×50×4,0** *(ouvert)* | 616,0 | 1,663 | 262 285 | 117 301 | 10 491 | **3 285** | 425,8 | **5,3** | 0,831 | 19,91 | -50,7 % | 43,0 / 44,4 / 49,1 *(f₂=33)* | **1 167 / 0,31** | **Cl. 4** (6,5 > 5,0) |
| **5a. OmegaOuvert 56(c36)×50×4** | 592,0 | 1,598 | 184 242 | 153 237 | 7 021 | **3 072** | 311,2 | **5,2** | 0,725 | 19,20 | -52,5 % | 36,1 / 37,3 / 41,2 *(f₂=33)* | **1 249 / 0,29** | Cl. 2 (2,5 / 5,0) |
| **5b. OmegaFermé 56(c40)×55×3,5+p3** | 703,5 | 1,899 | 295 877 | 208 547 | 9 696 | 276 131 | 420,6 | 392,5 | 0,773 | 22,50 | -44,3 % | 45,6 / 47,1 / 52,1 | 101,9 / 3,55 | Cl. 2 (9,4 / 15,0) |
| **6. CHS D50×3,0** | 443,0 | 1,196 | 122 812 | 122 812 | 4 912 | 245 624 | 277,2 | 554,5 | 0,791 | 14,78 | -63,4 % | 29,5 / — / 33,7 | 148,9 / 2,43 | Cl. 1 (16,7 / 62,2) |
| **6. CHS D55×3,0** | 490,1 | 1,323 | 166 201 | 166 201 | 6 044 | 332 402 | 339,1 | 678,2 | 0,832 | 16,17 | -60,0 % | 34,3 / — / 39,2 | 121,0 / 2,99 | Cl. 1 (18,3 / 62,2) |
| **6. CHS D55×4,0** | 640,9 | 1,730 | 209 649 | 209 649 | 7 624 | 419 299 | 327,1 | 654,2 | 0,714 | 20,64 | -48,9 % | 38,4 / 39,7 / 43,9 | 95,9 / 3,77 | Cl. 1 (13,8 / 62,2) |
| **7a. Plein 56×45** *(réf. cadre)* | 2 520,0 | 6,804 | 425 250 | 658 560 | 18 900 | 869 790 | 168,8 | 345,2 | 0,259 | 76,37 | +89,0 % | 52,6 / 53,1 / 60,1 | 57,5 / 6,29 | Plein (N/A) |
| **7b. Topo45mm Eq (73,1×45)** | 3 288,6 | 8,879 | 554 950 | 1 463 608 | 24 664 | 1 368 987 | 168,8 | 416,3 | 0,227 | 99,16 *(97,52)* | +145 % | **59,2** / **59,3** / 67,6 | 38,6 / 9,37 | Plein (N/A) |

### 3.2 Enseignements mécaniques majeurs

1. **Disqualification de tous les profilés ouverts (`C`, `U`, `I/H`, `OmegaOuvert`)** : leur constante de torsion vaut $J \approx 3\,072\text{--}3\,285\text{ mm}^4$, soit **$\sim 155\times$ plus faible** qu'un profilé fermé. Sous `Step_Torsion` ($\pm 5\text{ kN}$, couple de membre $T \approx 552{,}8\text{ N}\cdot\text{m}$), la contrainte de cisaillement atteint $\tau_t = 673\text{--}720\text{ MPa}$ ($\sigma_{VM} = 1\,167\text{--}1\,249\text{ MPa}$, **$n \approx 0{,}30 < 1{,}5$**, vrillage $\sim 372^\circ/\text{m}$), et le modèle EF 3D révèle un **mode de torsion antisymétrique chutant à $f_2 = 33{,}0\text{ Hz}$** en pleine bande vibratoire ONU R100 ($7\text{--}50\text{ Hz}$).
2. **Insuffisance de la hauteur $h = 48\text{--}50\text{ mm}$ pour $f_1 > 50\text{ Hz}$** : `RHS 56×48×3,5` ($f_1 = 39{,}1\text{--}44{,}7\text{ Hz}$) et `RHS 56×50×3,5` ($41{,}1\text{--}47{,}0\text{ Hz}$) restent sous $50\text{ Hz}$. Exploiter l'encombrement vertical maximal admissible **$h = 55\text{ mm}$** augmente $I_x$ de $+26\,\%$ à $+39\,\%$ et propulse `RHS 56×55×4,0` ($49{,}7\text{--}55{,}1\text{ Hz}$, voire $\sim 50{,}4\text{--}55{,}9\text{ Hz}$ à $r_{\text{ext}}=6\text{ mm}$) et `2Cell 56×55×3,5+w3,0` ($49{,}4\text{--}54{,}8\text{ Hz}$) au-dessus de **$50\text{ Hz}$** dès que les goussets de nœuds ($\varnothing \ge 60\text{ mm}$ au centre et goussets d'angle) rigidifient la portée libre de $221{,}1\text{ mm}$.
3. **Insuffisance modale des tubes `CHS`** : même à $D = 55\text{ mm}$, $e = 4\text{ mm}$, le tube circulaire n'atteint que $I_x = 209\,649\text{ mm}^4$ et **$f_{1,\text{FEa}} = 39{,}7\text{ Hz} < 50\text{ Hz}$** (indice d'Ashby $I_x/A = 327{,}1$ contre $423{,}7$ pour `RHS 56×55×4,0`), car trop peu de matière est placée aux fibres extrêmes $z = \pm h/2$.
4. **Comparaison détaillée des 4 cas ONU R100 sur les deux meilleurs profilés fermés** :

| Cas de charge ONU R100 M1 | `RHS 56×55×4,0` *(r=8)* | `2Cell 56×55×3,5+w3,0` | Critère M357 |
| :--- | :--- | :--- | :--- |
| **Choc X ($28g$ + $1g$ $-Z$)** | $\sigma_{VM} = \mathbf{61{,}7\text{ MPa}}$, $u_x = \mathbf{1{,}19\text{ mm}}$ | $\sigma_{VM} = \mathbf{59{,}8\text{ MPa}}$, $u_x = \mathbf{1{,}12\text{ mm}}$ | $\sigma \le 241{,}3\text{ MPa}$, $u \le 3\text{ mm}$ |
| **Choc Y ($15g$ + $1g$ $-Z$)** | $\sigma_{VM} = \mathbf{40{,}7\text{ MPa}}$ | $\sigma_{VM} = \mathbf{39{,}7\text{ MPa}}$ | $\sigma \le 241{,}3\text{ MPa}$ |
| **Poids propre ($1g$ $-Z$)** | $u_z = \mathbf{0{,}27\text{ mm}}$ | $u_z = \mathbf{0{,}27\text{ mm}}$ (EF : $0{,}43\text{ mm}$) | $u \le 3\text{ mm}$ |
| **Torsion ($\pm 5\text{ kN}$)** | $\tau_t = 26{,}4\text{ MPa}$, $\sigma_{VM} = \mathbf{64{,}7\text{ MPa}}$ ($\theta = 2{,}16^\circ/\text{m}$) | $\tau_t = 29{,}5\text{ MPa}$, $\sigma_{VM} = \mathbf{68{,}8\text{ MPa}}$ ($\theta = 2{,}40^\circ/\text{m}$) | $\sigma \le 241{,}3\text{ MPa}$ |
| **Facteur de sécurité min.** | **$n = 5{,}59$** ($n_{\text{ZAT}} \approx 1{,}78\text{--}1{,}93 > 1{,}5$) | **$n = 5{,}26$** ($n_{\text{ZAT}} \approx 1{,}67\text{--}1{,}82 > 1{,}5$) | $n \ge 1{,}5$ |

### 3.3 Option uniforme vs option différenciée à 2 sections (preuve EF poutre 3D)

Dans le modèle EF poutre 3D, les appuis `B1–B6` étant encastrés directement sur le cadre périphérique, la première fréquence propre $f_1$ est pilotée quasi exclusivement par les **diagonales en X** et la **colonne centrale `B2–B5`** :

| Architecture | Cadre périphérique (`5,808 m`) | Croix X + Colonne (`5,175 m`) | Masse totale | Gain vs V1 | $f_{1,\text{FE}}$ brute / recalée |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Uniforme `RHS 56×55×4,0`** | `RHS 56×55×4,0` | `RHS 56×55×4,0` | **$24{,}85\text{ kg}$** | **$-38{,}5\,\%$** | $26{,}94\text{ Hz}$ / **$49{,}7\text{--}55{,}1\text{ Hz}$** |
| **Uniforme `2Cell 56×55×3,5+w3,0`** | `2Cell 56×55×3,5+w3,0` | `2Cell 56×55×3,5+w3,0` | **$26{,}56\text{ kg}$** | **$-34{,}3\,\%$** | $26{,}81\text{ Hz}$ / **$49{,}4\text{--}54{,}8\text{ Hz}$** |
| **2 sections (Allégée RHS)** | `RHS 56×55×3,0` | `RHS 56×55×4,0` | **$22{,}09\text{ kg}$** | **$-45{,}3\,\%$** | **$26{,}94\text{ Hz}$** *(pénalité modale nulle !)* |
| **2 sections (Hybride)** | `RHS 56×55×3,0` | `2Cell 56×55×3,5+w3,0` | **$22{,}90\text{ kg}$** | **$-43{,}3\,\%$** | **$26{,}81\text{ Hz}$** *(pénalité modale nulle !)* |

*Compromis industriel* : un profilé uniforme réduit à **1 seule référence d'approvisionnement et d'outillage** ; l'architecture à 2 sections économise **$2{,}76\text{ à }3{,}66\text{ kg}$** supplémentaires à raideur modale identique (tout en gardant la même hauteur $h = 55\text{ mm}$ pour des assemblages affleurants).

### 3.4 Vérification d'écrasement sous précharge M10 classe 10.9 (justification des entretoises)

Une vis **M10 × 70 classe 10.9** serrée à $70\text{--}85\,\%$ de $R_{p0,2}$ exerce une précharge axiale **$F_v = 35\text{ à }42\text{ kN}$** à travers une rondelle ISO ($\varnothing 21\text{ mm}$) sur la face supérieure non étayée d'un profilé creux de largeur $56\text{ mm}$ ($b_{\text{plat}} = 56 - 4t$) :

- **Épaisseur $t = 2{,}5\text{ mm}$** : contrainte de flexion locale de semelle $\sigma_{\text{semelle}} = 4\,125\text{--}4\,950\text{ MPa} \gg R_e$, cisaillement de poinçonnement $\tau_{\text{poinç}} = 212\text{--}255\text{ MPa}$, flambement combiné des 2 âmes $P_{cr,\text{2âmes}} = 48{,}8\text{ kN}$ (marge quasi nulle).
- **Épaisseur $t = 3{,}5\text{ mm}$** : $\sigma_{\text{semelle}} = 1\,940\text{--}2\,328\text{ MPa} \gg 362\text{ MPa}$, $\tau_{\text{poinç}} = 152\text{--}182\text{ MPa}$, $P_{cr,\text{2âmes}} = 145{,}2\text{ kN}$.
- **Épaisseur $t = 4{,}0\text{ mm}$** : $\sigma_{\text{semelle}} = 1\,417\text{--}1\,701\text{ MPa} \gg 362\text{ MPa}$ !

**Conclusion mécanique impérative** : **toutes** les parois creuses ($2{,}5\text{--}4{,}0\text{ mm}$) s'effondrent plastiquement sous la précharge M10 cl. 10.9 sans étai interne, entraînant une perte totale de précontrainte. L'insertion de **12 entretoises tubulaires anti-écrasement (`OD 20 mm / ID 11 mm`, section $A = 219{,}1\text{ mm}^2$, longueur $= h = 55\text{ mm}$)** ramène la contrainte de compression à **$159{,}7\text{--}191{,}7\text{ MPa}$** ($n = 1{,}89\text{--}2{,}27$ en Al 6061/6010-T6, ou $< 25\,\%$ de $R_e$ en acier S355).

---

## 4. Analyse matériaux, procédés de fabrication et interfaces

### 4.1 Compatibilité Al 6010-T6 vs alliages d'extrusion et abattement ZAT (Eurocode 9)

Comme signalé dans [materiaux.md](../../../notes/materiaux.md) (ligne 24), l'**AA6010-T6** (Al-Mg-Si-Cu, QFD n° 1 dans Granta) est un **alliage de tôle automobile** (capots, ouvrants, pièces embouties T4/T6), **non disponible commercialement en profilés creux extrudés**. Trois leviers rigoureux permettent de concilier l'exigence académique et la réalité industrielle :

1. **Maintien de `Al_6010_T6` dans Abaqus pour la comparaison normative** : [cahier-des-charges.md](../../../notes/cahier-des-charges.md) impose d'évaluer le gain de masse $\ge 15\,\%$ vs V1 ($40{,}41\text{ kg}$) « à matériau 6010-T6 commun ».
2. **Invariance élastique et modale des séries 6xxx** : tous les alliages Al-Mg-Si (6010, 6005A, 6061, 6082) partagent $E \approx 69\text{--}70\text{ GPa}$, $\nu = 0{,}33$ et $\rho = 2\,700\text{ kg/m}^3$. Les raideurs, flèches $u_{\max}$ et la fréquence propre $f_1$ restent donc **strictement invariantes**.
3. **Équivalents industriels extrudés et abattement ZAT (EN 1999-1-1, Tableau 3.2b, $t \le 5\text{ mm}$, soudage MIG)** :

| Alliage extrudé (EN 1999-1-1) | $f_o$ ($\text{MPa}$) | $f_u$ ($\text{MPa}$) | $\rho_{o,\text{haz}}$ (MIG) | $f_{o,\text{haz}}$ ($\text{MPa}$) | Aptitude procédé |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **EN AW-6005A-T6** (`EP/H, ET`) | $215$ | $255$ | $0{,}51\text{--}0{,}53$ | **$115$** | **Meilleure extrudabilité** pour filières multi-chambres (`2Cell`) |
| **EN AW-6061-T6** (`EP/H, ET`) | $\approx 240$ | $\approx 260$ | $0{,}48$ | **$\approx 115$** | Standard universel du commerce en tubes `RHS` |
| **EN AW-6082-T6** (`EP, ET`) | $250$ | $290$ | $0{,}48$ | **$120\text{--}125$** | Résistance maximale (extrusion `RHS` monocellule plus adaptée) |

*(Note EN 1999-1-1 : le soudage TIG non qualifié subit un facteur pénalisant supplémentaire $\times 0{,}8$ en ZAT.)*  
Avec $\sigma_{VM,\max} = 64{,}7\text{ MPa}$ (`RHS 56×55×4,0`), la marge en zone soudée reste confortable : **$n_{\text{ZAT}} = 115\text{ à }125 / 64{,}7 = 1{,}78\text{ à }1{,}93 > 1{,}5$** (sous réserve de placer les cordons sur des goussets/onglets hors des points de concentration maximale).

#### Choix du procédé d'assemblage : MIG vs FSW
- **Soudage MIG (fil d'apport 4043/5356)** : ZAT de quelques centimètres ($\sim 50\,\%$ de perte sur $f_o$), nécessite un gabarit de bridage rigide sur $1\,520 \times 1\,496\text{ mm}$ contre le retrait thermique, mais reste **le seul procédé adapté aux nœuds 3D en onglet à $44{,}5^\circ$ et $90^\circ$** avec goussets rapportés.
- **Soudage par friction-malaxage (FSW)** : ZAT étroite à grains fins, meilleure tenue en fatigue et étanchéité IP67, idéal pour les longs cordons linéaires (fermeture d'un Oméga ou assemblage de grandes tôles), mais **inadapté aux intersections en X à $44{,}5^\circ$** faute d'accessibilité et d'enclume d'appui rigide interne sur profilé creux fermé.

### 4.2 Benchmark industriel EV (SRSEE) et protection contre la corrosion galvanique

- **Pratiques constructeurs (VW MEB, Nissan Leaf Gen 2, Renault Zoe ZE50, Stellantis e-CMP)** : les bacs EV M1 combinent un **cadre périphérique extrudé en 6xxx** (souvent multi-chambres sur les côtés pour l'absorption de choc latéral) et des **traverses internes** soudées par MIG/FSW, offrant des faces supérieures planes pour le joint d'étanchéité IP67 et des bossages de fixation déportés hors des cellules.
- **Corrosion galvanique (`Al 6xxx` / châssis `DP600` / vis `M10×70 cl. 10.9`)** : le zingage électrolytique standard est proscrit (piqûration galvanique de l'aluminium et risque de **fragilisation par l'hydrogène** sur classe 10.9 $\ge 320\text{--}380\text{ HV}$). La conception retient :
  - Visserie revêtue **lamellaire zinc sans Cr(VI) (ISO 10683, Geomet / Delta-Protekt)** avec lubrifiant contrôlé (ISO 16047) ;
  - **Rondelles épaulées et bagues isolantes polyamide (PA66-GF) ou composite** aux appuis `B1–B6` contre le châssis acier DP600 ;
  - Passivation **SurTec 650 / anodisation sélective** sur les portées aluminium + cire corps creux / mastic périphérique (en masquant les zones de mise à la masse avant cataphorèse DP600 à $\sim 180\,^\circ\text{C}$).

### 4.3 Ingénierie des interfaces boulonnées ($\varnothing 44\text{ mm}$) et de l'appui central (`Set_Centre`)

1. **Portées plates $\varnothing 44\text{ mm}$ ($R = 22\text{ mm}$) sur largeur $b = 56\text{ mm}$** :
   - Sur un profilé de largeur $b = 56\text{ mm}$, la largeur plate utile entre congés vaut $b_{\text{plat}} = 56 - 2 r_{\text{ext}}$.
   - Avec un congé standard $r_{\text{ext}} = 2t = 8{,}0\text{ mm}$ ($t = 4{,}0\text{ mm}$), $b_{\text{plat}} = 40{,}0\text{ mm}$ (nécessitant un **lamage local léger ou une rondelle/platine d'appui $\varnothing 44\text{ mm}$**).
   - En spécifiant un rayon d'extrusion contrôlé **$r_{\text{ext}} = 6{,}0\text{ mm}, r_{\text{int}} = 2{,}0\text{ mm}$**, on obtient **$b_{\text{plat}} = 56 - 12 = 44{,}0\text{ mm}$ exact** : les 12 portées $\varnothing 44\text{ mm}$ appuient à 100 % à plat sans débordement ni usinage de face !
   - *Longueur de vis $\text{M10}\times 70$* : pour $h = 55\text{ mm}$, le serrage traverse $55\text{ mm}$ d'entretoise + $\sim 4\text{ mm}$ de tôle/bride + rondelle + écrou, laissant un dépassement de filets de $\sim 3\text{--}5\text{ mm}$ (ou jusqu'à $\sim 10\text{ mm}$ si $h = 48\text{--}50\text{ mm}$ ; vérifier la pile exacte d'assemblage sur le STEP final).
2. **Conflit critique avec l'âme centrale du bi-chambre (`2Cell`)** : une âme verticale centrée en $x = 0$ intercepte frontalement les 12 perçages $\varnothing 11\text{ mm}$ et entretoises `OD 20 mm`, imposant un fraisage/dégagement local de l'âme à chaque point `A1–A6` et `B1–B6` (ou une double âme excentrée). Le **`RHS` monocellule** élimine totalement ce conflit.
3. **Appui central `Set_Centre` ($R = 30\text{ mm}$ en $(0,0)$)** : conformément à [pack-batterie.md](../../../notes/pack-batterie.md), **aucun perçage traversant** n'est réalisé au centre (protection IP67 / cellules). Une **platine octogonale/circulaire supérieure et inférieure ($\varnothing \ge 60\text{ mm}$, ép. $4\text{ mm}$)** lie la croix en X et la colonne `B2–B5`, surmontée d'un **patin élastomère EPDM ou cale d'appui ($2\text{--}3\text{ mm}$)** reprenant les $\sim 23{,}7\,\%$ d'effort vertical et modal sans usure par fretting.

### 4.4 Stratégie de reconstruction CATIA V5 et de maillage 3D Abaqus (`S4R` vs `C3D10`)

- **Reconstruction CATIA V5 (`Option 2 Méthode C`)** :
  1. **Set géométrique (`Skeleton`)** : plans de référence (`XY`, `XZ`, `YZ`), rectangle fibre neutre du cadre ($X = \pm 732{,}0\text{ mm}, Y = \pm 720{,}0\text{ mm}$), deux diagonales en X `B1–A1–Centre–A6–B6` et `B3–A3–Centre–A4–B4` ($44{,}50^\circ$), colonne centrale `B2–A2–Centre–A5–B5`.
  2. **Part Design multi-corps** : corps séparés (`Cadre_Peripherique`, `Diagonales_X`, `Colonne_Centrale`, `Goussets_Noeuds`, `Entretoises_OD20_ID11`). Balayage (`Rib` ou `Pad` + `Shell`/poche) de l'esquisse profilée sur le squelette ; ajustements en onglet à $90^\circ$ et $44{,}5^\circ$ ; ajout des **goussets de nœuds** (centre $\varnothing \ge 60\text{ mm}$, 4 angles, jonctions `A1–A6`/`B1–B6`) et des perçages $\varnothing 11\text{ mm}$ + entretoises. Conserver les congés structuraux ($R = 5\text{--}8\text{ mm}$) mais **supprimer les congés cosmétiques $< 2\text{ mm}$** avant export **STEP AP214**.
- **Stratégie Abaqus 3D — `S4R` sur surface moyenne (recommandée) vs `C3D10` volumique** :
  - **Recommandé : Maillage coque `S4R` (surface moyenne)** extrait depuis CATIA GSD (ou `Geometry → Edit → Midsurface` dans Abaqus) : graine globale $8\text{--}10\text{ mm}$ ($5\text{--}6$ éléments sur la hauteur $55\text{ mm}$), $4\text{--}5\text{ mm}$ autour des 12 trous $\varnothing 11\text{ mm}$ $\rightarrow$ **$\sim 30\,000\text{ à }45\,000$ éléments `S4R`**, sans blocage en cisaillement, épaisseurs exactes affectées par section, calculs modal + choc R100 rapides. Les entretoises sont modélisées par anneaux coques/solides locaux ou liaisons `MPC`/`BEAM`.
  - **Mise en garde contre `C3D10` sur parois minces** : avec $t = 3{,}5\text{--}4{,}0\text{ mm}$ sur $1{,}52\text{ m}$ d'envergure, imposer $\ge 2$ éléments dans l'épaisseur exige une taille $\le 1{,}7\text{ mm}$, soit **$> 500\,000\text{ à }1\text{ million}$ de tétraèdres `C3D10`** (contre $117\,801$ en V1 et $203\,474$ en V2 qui étaient beaucoup plus massifs) et des éléments dégénérés aux onglets à $44{,}5^\circ$. Réserver `C3D10` à un éventuel sous-modèle local d'un plot boulonné.

---

## 5. Matrice de décision multicritère pondérée (100 %)

La matrice ci-dessous combine exactement la grille proposée pour la fabricabilité/CAO (somme des poids $= 100\,\%$, notes entières de $1$ = médiocre à $5$ = optimal) et les résultats quantitatifs calculés sur les 7 familles :

| Critère | Poids | Barème de notation ($1 \rightarrow 5$) |
| :--- | :---: | :--- |
| **C1. Efficacité massique vs cible ($\le 34{,}35\text{ kg}$)** | **25 %** | `1`: $>45\text{ kg}$ ; `2`: $38\text{--}45\text{ kg}$ ; `3`: $34{,}4\text{--}38\text{ kg}$ ; `4`: $28\text{--}34{,}3\text{ kg}$ ; `5`: $<28\text{ kg}$ |
| **C2. Raideur modale ($f_1 > 50\text{ Hz}$) & flèche ($\le 3\text{ mm}$)** | **25 %** | `1`: $f_1<45\text{ Hz}$ (ou mode torsion $<50$) ; `2`: $45\text{--}50\text{ Hz}$ ; `3`: $50\text{--}55\text{ Hz}$ ; `4`: $55\text{--}62\text{ Hz}$ ; `5`: $>62\text{ Hz}$ & $u<1\text{ mm}$ |
| **C3. Résistance, flambement EC9 & marge ZAT ($n \ge 1{,}5$)** | **15 %** | `1`: $n<1{,}5$ ou Cl. 4 ; `3`: passe en base, limite en ZAT ; `4`: Cl. 2, $n_{\text{ZAT}} \ge 1{,}5$ ; `5`: Cl. 1 (ou plein), $n_{\text{ZAT}} \ge 1{,}5$ |
| **C4. Interface vis $\varnothing 44\text{ mm}$, IP67 & tenue au crash** | **15 %** | `1`: pas de face plate / conflit âme majeur ; `3`: bossages ou usinage âme requis ; `4`: plat local ou $r_{\text{ext}}$ à ajuster, zéro conflit âme ; `5`: face $\varnothing 44$ native + entretoise + IP67 |
| **C5. Fabricabilité, soudabilité & disponibilité alliage** | **10 %** | `1`: coût/distorsion élevés ; `2`: longs cordons/emboutissage ; `3`: filière multi-chambre sur mesure ; `4`: filière simple sur mesure ; `5`: `RHS` standard 6061/6082 + MIG propre |
| **C6. Reconstruction CATIA V5 & maillage Abaqus `S4R`** | **10 %** | `1`: grugeage 3D complexe ; `3`: jonctions T internes aux perçages ; `4`: assemblage multi-tôles ; `5`: balayage `Rib`/`Pad` propre & `S4R` sans biais |

### Tableau de notation et classement final

| Famille & meilleur candidat | C1 (25 %) | C2 (25 %) | C3 (15 %) | C4 (15 %) | C5 (10 %) | C6 (10 %) | **Score / 5,00** | **Score (%)** | **Rang** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1a. `RHS 56×55×4,0` ($r_{\text{ext}}=6\text{ mm}$, portée $44\text{ mm}$ native)** | 5 | 3 | 4 | 5 | 4 | 5 | **4,25** | **85,0 %** | **1ᵉʳ (Retenu)** |
| **1b. `RHS 56×55×4,0` ($r_{\text{ext}}=8\text{ mm}$ standard + lamage)** | 5 | 3 | 4 | 4 | 5 | 5 | **4,20** | **84,0 %** | **1ᵉʳ bis** |
| **2. `2Cell 56×55×3,5 + âme 3,0` (Bi-chambre extrudé)** | 5 | 3 | 5 | 3 | 3 | 3 | **3,80** | **76,0 %** | **2ᵉ (Alt. OEM)** |
| **5b. `OmegaFermé 56×55×3,5 + tôle 3,0`** | 5 | 2 | 4 | 4 | 2 | 3 | **3,45** | **69,0 %** | 3ᵉ |
| **7. Plaque pleine (`45 mm` topo eq. — $97{,}52\text{ kg}$)** | 1 | 4 | 5 | 3 | 2 | 5 | **3,15** | **63,0 %** | *Éliminé (masse)* |
| **6. Tube circulaire `CHS D55×4,0`** | 5 | 1 | 4 | 1 | 3 | 2 | **2,75** | **55,0 %** | 5ᵉ |
| **3. Profilé ouvert `C / U 56×50×4,0`** | 5 | 1 | 1 | 2 | 4 | 4 | **2,75** | **55,0 %** | *Éliminé (torsion)* |
| **5a. `OmegaOuvert 56×50×4,0`** | 5 | 1 | 1 | 2 | 3 | 3 | **2,55** | **51,0 %** | *Éliminé (torsion)* |
| **4. Profilé ouvert `I / H 56×50×4,0`** | 5 | 1 | 1 | 1 | 3 | 3 | **2,40** | **48,0 %** | *Éliminé (torsion+âme)* |

### Justification transparente du duel `RHS 56 × 55 × 4,0` vs `2Cell 56 × 55 × 3,5 + 3,0 mm`

L'arbitrage entre les deux seuls profilés atteignant pleinement les objectifs mécaniques est scientifiquement clair :
- Sur le plan **purement analytique de section**, `RHS 56 × 55 × 4,0 mm` fait jeu égal ou devance légèrement le bi-chambre en raideur de flexion ($I_x = 331\,705\text{ à }341\,763\text{ mm}^4$ vs $329\,786\text{ mm}^4$), en torsion ($J = 565\,866$ vs $508\,670\text{ mm}^4$, car l'âme centrale d'un profilé symétrique ne porte aucun flux de Bredt), en fréquence propre ($f_{1,\text{FEa}} = 49{,}7\text{ à }50{,}4\text{ Hz}$ vs $49{,}4\text{ Hz}$), en sécurité statique ($n = 5{,}59$ vs $5{,}26$) et en légèreté ($24{,}85\text{ à }25{,}26\text{ kg}$ vs $26{,}56\text{ kg}$).
- Le **`2Cell`** garde un avantage réel en **stabilité locale Eurocode 9** (**Classe 1** $\beta_f = 5{,}57 < \beta_{1,\text{soudé}} = 7{,}48$, contre **Classe 2** $\beta_f = 10{,}0$ pour `RHS`) et en absorption d'énergie lors d'un écrasement latéral sévère (usage OEM grande série).
- En revanche, sur les **axes d'intégration, de fabrication et de maillage**, le **`RHS 56 × 55 × 4,0 mm`** surclasse le bi-chambre : **zéro interférence d'âme centrale** au droit des 12 perçages $\varnothing 11\text{ mm}$ et entretoises `OD 20 / ID 11`, aucune filière multi-chambre complexe ni âme interne insoudable aux coupes d'onglet à $44{,}5^\circ$, et un maillage coque `S4R` nettement plus propre. Le **`RHS 56 × 55 × 4,0 mm`** s'impose donc comme le **choix optimal du projet M357**.

---

## 6. Choix final retenu et fiche de spécification CAO 3D (CATIA V5)

### 6.1 Fiche technique du profilé retenu (`RHS 56 × 55 × 4,0 mm`)

| Paramètre de définition | Spécification retenue | Variante standard alternative |
| :--- | :--- | :--- |
| **Désignation profilé** | **Tube creux rectangulaire fermé `RHS 56 × 55 × 4,0 mm`** | `RHS 56 × 55 × 4,0 mm` (congés standards $2t$) |
| **Largeur × Hauteur ($b \times h$)** | **$56{,}0 \times 55{,}0\text{ mm}$** (tolérance EN 755-9) | $56{,}0 \times 55{,}0\text{ mm}$ |
| **Épaisseur de paroi ($t$)** | **$4{,}0\text{ mm}$** | $4{,}0\text{ mm}$ |
| **Rayons de congé ($r_{\text{ext}} / r_{\text{int}}$)** | **$r_{\text{ext}} = 6{,}0\text{ mm}$ / $r_{\text{int}} = 2{,}0\text{ mm}$** *(face plate exacte $44{,}0\text{ mm}$)* | $r_{\text{ext}} = 8{,}0\text{ mm}$ / $r_{\text{int}} = 4{,}0\text{ mm}$ (+ lamage/rondelle $\varnothing 44$) |
| **Matériau modèle Abaqus** | **`Al_6010_T6`** ($E = 69\,000\text{ MPa}$, $\nu = 0{,}33$, $\rho = 2\,700\text{ kg/m}^3$, $R_e = 362\text{ MPa}$) | Idem |
| **Matériau industriel recommandé** | **EN AW-6061-T6** ou **EN AW-6082-T6** (profilés extrudés) | Idem |
| **Masse linéaire ($m'$)** | **$2{,}151\text{ kg/m}$** ($A = 796{,}5\text{ mm}^2$) | $2{,}114\text{ kg/m}$ ($A = 782{,}8\text{ mm}^2$) |
| **Masse totale support ($M_{\text{tot}}$)** | **$25{,}26\text{ kg}$** (**$-37{,}5\,\%$ vs V1 $40{,}41\text{ kg}$**) | **$24{,}85\text{ kg}$** (**$-38{,}5\,\%$ vs V1**) |
| **Option allégée 2 sections** | Cadre `RHS 56×55×3,0` + Croix/Colonne `RHS 56×55×4,0` $\rightarrow$ **$22{,}09\text{ kg}$ ($-45{,}3\,\%$)** | — |

### 6.2 Détails constructifs des nœuds, goussets et entretoises

1. **12 points de boulonnage `A1–A6` et `B1–B6`** :
   - Alésage traversant centré **$\varnothing 11{,}0\text{ mm}$** (tolérance H11) sur l'axe du profilé.
   - **12 entretoises internes anti-écrasement** : douilles en acier S355 (revêtues zinc-lamellaire ISO 10683) ou aluminium 6061-T6 épais, **$\text{OD } 20{,}0\text{ mm} / \text{ID } 11{,}0\text{ mm}$**, hauteur exacte **$55{,}0\text{ mm}$**, montées serrées et pointées par cordon périphérique sur les faces supérieure et inférieure.
   - Visserie **12 × M10×70 cl. 10.9** revêtement Geomet/Delta-Protekt + rondelles/bagues isolantes PA66-GF aux appuis châssis `B1–B6` (protection galvanique face au `DP600`).
2. **Nœud central `Set_Centre` en $(0, 0)$** :
   - Jonction des 4 demi-bras diagonaux à $44{,}50^\circ$ et de la colonne `B2–B5`, coiffée en faces supérieure et inférieure par **deux goussets de fermeture octogonaux/circulaires ($\varnothing \ge 60\text{ mm}$, ép. $4{,}0\text{ mm}$)** soudés en périphérie (MIG 4043/5356).
   - **Aucun trou central** ; collage d'un **patin d'appui EPDM / cale de $2\text{--}3\text{ mm}$** sur le gousset supérieur pour le contact réparti sous le fond du pack.
3. **Nœuds périphériques (`B1, B3, B4, B6`, `B2, B5`) et intermédiaires (`A1–A6`)** :
   - Coupes d'onglet à $90^\circ$ aux 4 coins du cadre et à $44{,}50^\circ$ sur les diagonales, renforcées par **goussets triangulaires supérieurs et inférieurs (ép. $4{,}0\text{ mm}$)** assurant la continuité de raideur en flexion hors plan ($f_1 > 50\text{ Hz}$).

### 6.3 Feuille de route CATIA V5 $\rightarrow$ STEP $\rightarrow$ Validation Abaqus 3D

1. **CATIA V5 (`Part Design` + `GSD`)** : construire le squelette filaire Option 2 Méthode C, extruder les 3 sous-ensembles (`Cadre`, `Diagonales_X`, `Colonne_Centrale`) en `RHS 56 × 55 × 4,0 mm` ($r_{\text{ext}} = 6\text{ mm}$), ajouter goussets et entretoises, nettoyer tout congé cosmétique $< 2\text{ mm}$, puis exporter en **STEP AP214** (et conserver les surfaces moyennes `GSD` pour le maillage EF).
2. **Abaqus/CAE 2024 (Modèle de validation finale 3D)** :
   - Importer les surfaces moyennes et mailler en **`S4R`** ($8\text{--}10\text{ mm}$ global, $4\text{ mm}$ autour des 12 trous $\varnothing 11\text{ mm}$, $\sim 35\,000\text{--}45\,000$ éléments).
   - Affecter `Al_6010_T6` ($t = 4{,}0\text{ mm}$) et rejouer les 5 steps exacts de [build_model.py](../scripts/build_model.py) : `Step_Modal` ($f_1 > 50\text{ Hz}$), `Step_Poids` ($1g$), `Step_ChocX` ($+28g$), `Step_ChocY` ($+15g$), `Step_Torsion` ($\pm 5\text{ kN}$) + cas combiné.
   - Vérifier en post-traitement que **$\sigma_{VM,\max}$ dans les zones soudées reste $< f_{o,\text{haz}} / \gamma_{M1} \approx 105\text{--}114\text{ MPa}$** et confirmer $f_1 > 50\text{ Hz}$ et $u_{\max} \le 3{,}0\text{ mm}$.

---

## 7. Références normatives et liens du projet

### Normes et référentiels techniques
- **ONU R100 (Série 05, Annexe 9A & Annexe 9C)** : prescriptions de sécurité électrique et tenue mécanique des SRSEE (catégorie M1 : $\pm 28g$ longitudinal, $\pm 15g$ transversal, vibrations $7\text{--}50\text{ Hz}$).
- **Eurocode 9 — EN 1999-1-1** : calcul des structures en aluminium (Tableau 3.2b pour les facteurs d'abattement ZAT $\rho_{o,\text{haz}}, \rho_{u,\text{haz}}$ des alliages 6xxx-T6 ; Tableau 6.2 pour la classification des parois $b/t$ au flambement local).
- **EN 755-2 / EN 755-9** : caractéristiques mécaniques et tolérances dimensionnelles des profilés filés en aluminium (`EN AW-6005A-T6`, `6061-T6`, `6082-T6`).
- **ISO 10683 & ISO 16047** : revêtements lamellaires de zinc sans chrome hexavalent et essais couple/tension de la boulonnerie haute résistance classe 10.9.

### Fichiers du projet liés
- [Index de la mémoire projet](../../../notes/INDEX.md)
- [Cahier des charges et ONU R100](../../../notes/cahier-des-charges.md)
- [Pack batterie et coordonnées de fixation](../../../notes/pack-batterie.md)
- [Matériaux retenus (Al 6010-T6 & DP600)](../../../notes/materiaux.md)
- [Optimisation topologique 2,5D (Option 2 Méthode C)](../../../notes/optimisation-topologique.md)
- [Simulations 3D V1 et V2](../../../notes/simulations-v1-v2.md)
- [Décisions techniques et soutenance](../../../notes/decisions-et-soutenance.md)
- [Guide pas-à-pas Abaqus/Tosca](01_guide_optimisation_topologique_abaqus.md)
- [Script de construction du modèle de référence](../scripts/build_model.py)
