# Étude de Convergence Globale du Maillage — Modèle V3 (`Support_grille`)

**Structure :** Support batterie V3 — Parois renforcées 130 mm (`Support_grille`, alliage `Al 6010-T6`)  
**Exigences cahier des charges :**
- Fréquence propre fondamentale : $F_1 \ge 50{,}0\ \text{Hz}$
- Tenue statique : $\sigma_{\text{VM}} \le \sigma_{\text{adm}} = 241{,}3\ \text{MPa}$ ($R_e = 362{,}0\ \text{MPa}$, coefficient de sécurité $FS = 1{,}5$)
- Critère de convergence numérique : écart relatif $< 1{,}0\ \%$ entre maillages successifs

**Fichiers de référence produits :**
- Modèle CAE consolidé (4 cas × Statique & Modal) : `M357_V3_Convergence_Globale_4_Cas.cae`
- Synthèse numérique agrégée : `convergence_globale_summary.json`
- Courbe 1 (Fréquence $F_1$) : `Courbe_1_Convergence_F1_Hz.png`
- Courbe 2 (Contrainte Von Mises) : `Courbe_2_Convergence_VonMises_MPa.png`

---

## 1. Protocole de maillage et adaptation des tailles

Tous les cas sont dupliqués à l'identique depuis le modèle V3 source (`M357_Grille_130mm_Parois_Renforcees.cae`, modèles `M357_Batterie_1450x1259` et `M357_Analyse_modale`), en ne modifiant **que la taille globale de maillage (`Global Seed Size`)** sur la pièce `Support_grille`. Les éléments quadratiques tétraédriques **C3D10**, les paramètres de courbure (`deviationFactor = 0.12`, `minSizeFactor = 0.12`), le matériau, les 6 encastrements (`B1` à `B6`), les chargements statiques (4 steps) et l'analyse modale (10 modes) sont strictement identiques.

> **Adaptation de la grille cible (`20 / 15 / 10 / 5 mm` → `20 / 15 / 12 / 10 mm`) :**  
> Sur la station de calcul (15,8 Go de RAM, 8 threads), le maillage global C3D10 à **5 mm** s'est bloqué lors de la génération (> 300 s, projection $> 1{,}6$ à $2{,}4\ \text{M}$ d'éléments C3D10 soit $> 10\ \text{M}$ DDL et $> 100\ \text{Go}$ de RAM nécessaires). La séquence a été adaptée à 4 maillages résolubles et raffinés de manière monotone : **20 mm, 15 mm, 12 mm et 10 mm** (+31 %, +31 % et +26 % d'éléments successivement), conservant trois des quatre tailles cibles initiales.

---

## 2. Tableau comparatif complet (7 indicateurs clés)

> *Note sur les comptages ODB :* Les nombres de nœuds et d'éléments ci-dessous correspondent à la pièce structurale `SUPPORT` (100 % C3D10). L'assemblage ODB contient en plus 6 nœuds/éléments de référence et masses ponctuelles (`+6` sur chaque cas).

| Cas | Taille globale (`mm`) | Nœuds `SUPPORT` | Éléments C3D10 | $F_1$ (`Hz`) | Écart $\varepsilon_{F_1}$ (`%`) | $\sigma_{\text{VM,max}}$ (`MPa`) | Écart $\varepsilon_{\text{VM}}$ (`%`) | $\sigma_{\text{VM}}$ $P_{99{,}5}$ (`MPa`) | Écart $\varepsilon_{P_{99{,}5}}$ (`%`) | Temps CPU (`s`) (Stat + Mod) | Temps horloge actif (`s`) (Stat + Mod) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cas 1** | **20** | 419 317 | 231 928 | **59,791** | — | **148,97** | — | 63,74 | — | **332** (198 + 134) | **948** (269 + 679) |
| **Cas 2** | **15** | 561 575 | 303 924 | **58,581** | 2,02 % | **166,96** | 12,07 % | 66,67 | 4,60 % | **315** (193 + 122) | **511** (200 + 311) |
| **Cas 3** | **12** | 747 883 | 398 257 | **58,003** | **0,99 %** | **203,77** | 22,05 % | 68,67 | 3,00 % | **751** (393 + 358) | **3 466*** (2 391 + 1 075) |
| **Cas 4** | **10** | 951 297 | 500 678 | **57,705** | **0,51 %** | **218,22** | 7,09 % | 69,28 | **0,88 %** | **600** (306 + 294) | **5 315** (802 + 4 513) |

*\*Cas 3 Statique : le fichier `.dat` enregistre un temps horloge brut de 6 408 s incluant une suspension de 4 083 s due à une coupure temporaire du serveur de licence FlexNet ; le temps horloge actif de calcul est de 2 391 s (3 466 s au total avec le modal). Cas 4 Modal (2,85 M DDL) a nécessité un passage en `cpus=1` / mémoire virtuelle `20 000 Mo` pour éviter la saturation RAM, d'où 4 513 s d'I/O hors-cœur.*

### Détail par cas de charge statique ($\sigma_{\text{VM,max}}$ en MPa et flèche maximale $U_{\max}$ en mm)

Le pas de chargement dimensionnant est systématiquement **`Combine_Poids_X28g_Y15g`** sur les 4 maillages :

| Cas | `Poids` (`MPa`) | `Longitudinal_X_pos_28g` (`MPa`) | `Transversal_Y_pos_15g` (`MPa`) | `Combine_Poids_X28g_Y15g` (`MPa`) | $U_{\max}$ combiné (`mm`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Cas 1 (20 mm)** | 11,96 | 143,56 | 48,69 | **148,97** | 1,431 |
| **Cas 2 (15 mm)** | 12,78 | 147,60 | 55,15 | **166,96** | 1,524 |
| **Cas 3 (12 mm)** | 13,78 | 167,26 | 53,36 | **203,77** | 1,595 |
| **Cas 4 (10 mm)** | 14,55 | 171,61 | 55,80 | **218,22** | 1,621 |

---

## 3. Vérification du critère de convergence à 1 %

L'écart relatif entre deux maillages successifs est calculé par $\varepsilon = \frac{|X_i - X_{i-1}|}{|X_{i-1}|} \times 100$ :

| Transition | Ratio éléments | $\Delta F_1$ (`%`) | Critère $F_1 < 1\ \%$ | $\Delta \sigma_{\text{VM,max}}$ (`%`) | Critère pic $< 1\ \%$ | $\Delta P_{99{,}5}$ (`%`) | Critère champ nominal $< 1\ \%$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cas 1 (20 mm) → Cas 2 (15 mm)** | ×1,31 | −2,02 % | Non | +12,07 % | Non | +4,60 % | Non |
| **Cas 2 (15 mm) → Cas 3 (12 mm)** | ×1,31 | **−0,99 %** | **OUI** | +22,05 % | Non | +3,00 % | Non |
| **Cas 3 (12 mm) → Cas 4 (10 mm)** | ×1,26 | **−0,51 %** | **OUI** | +7,09 % | Non (concentration locale) | **+0,88 %** | **OUI** |

- **Fréquence fondamentale $F_1$ :** convergence monotone par valeurs supérieures (comportement classique éléments finis en déplacement). Le critère de **1 % est satisfait dès le Cas 3 (12 mm)** avec $\varepsilon = 0{,}99\ \%$, puis confirmé au Cas 4 (10 mm) avec $\varepsilon = 0{,}51\ \%$. À 10 mm, $F_1 = 57{,}705\ \text{Hz}$ offre une marge confortable de **+7,71 Hz (+15,4 %)** au-dessus de l'exigence de 50 Hz.
- **Contraintes statiques :** le champ de contrainte nominal hors singularité converge sous 1 % entre 12 mm et 10 mm ($\varepsilon_{P_{99{,}5}} = 0{,}88\ \%$, $\varepsilon_{P_{99}} = 0{,}63\ \%$, $\varepsilon_{P_{99{,}9}} = 0{,}54\ \%$). En revanche, le pic ponctuel $\sigma_{\text{VM,max}}$ varie encore de $+7{,}09\ \%$ entre 12 mm et 10 mm en raison d'une concentration géométrique locale détaillée en section 5.

---

## 4. Vérification de l'identité du mode propre comparé (Mode 1)

Pour garantir que l'étude compare strictement le **même mode propre** d'un maillage à l'autre, la direction dominante, la fraction d'énergie cinétique/déformation par axe, la masse effective modale $M_{\text{eff},Z}$ (extraite du `.dat`), le facteur de participation $\Gamma_Z$ et la position du nœud de déplacement maximal ont été vérifiés :

| Cas | Modes 1 à 5 (`Hz`) | Direction dominante Mode 1 | Énergie modale en Z (`%`) | $M_{\text{eff},Z}$ | $|\Gamma_Z|$ | Coordonnées `max(U)` Mode 1 (`mm`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cas 1 (20 mm)** | 59,79 / 65,36 / 75,98 / 76,62 / 105,93 | **Z** (flexion verticale) | 98,07 % | 0,36213 | 0,60177 | `(-800,0 ; +0,2 ; -42,7)` |
| **Cas 2 (15 mm)** | 58,58 / 64,45 / 75,47 / 75,70 / 105,41 | **Z** (flexion verticale) | 98,48 % | 0,36240 | 0,60200 | `(+800,0 ; -0,1 ; -51,1)` |
| **Cas 3 (12 mm)** | 58,00 / 64,06 / 74,96 / 75,57 / 105,19 | **Z** (flexion verticale) | 98,71 % | 0,36253 | 0,60210 | `(+800,0 ; +2,7 ; -49,5)` |
| **Cas 4 (10 mm)** | 57,71 / 63,85 / 74,73 / 75,49 / 105,09 | **Z** (flexion verticale) | 98,83 % | 0,36254 | 0,60211 | `(+800,0 ; +0,6 ; -55,1)` |

**Conclusion modale :** Il s'agit indiscutablement du **même mode fondamental de flexion globale selon Z** sur les 4 maillages :
- Plus de **98 %** de l'énergie de déformation est portée par l'axe Z sur chaque cas.
- La masse effective modale $M_{\text{eff},Z}$ est quasi invariante ($0{,}36213 \to 0{,}36254$, soit $< 0{,}12\ \%$ d'écart total).
- Le ventre de vibration se situe systématiquement à l'extrémité longitudinale libre ($|x| = 800\ \text{mm}$, $y \approx 0\ \text{mm}$ ; le signe $\pm 800\ \text{mm}$ résulte simplement de la symétrie gauche/droite du mode propre).
- *(Remarque annexe : une permutation d'ordre mineure existe entre les modes supérieurs 3 et 4, très rapprochés vers 75 Hz, entre 20 mm et 15 mm ; le Mode 1 reste parfaitement isolé avec plus de 5,5 Hz d'écart par rapport au Mode 2.)*

---

## 5. Analyse des singularités de contrainte (fixations et angles vifs)

| Cas | Élément pic (`Combine`) | Coordonnées (`mm`) | Distance BC la plus proche (`mm`) | Sur nœud BC ? | $\sigma_{\text{VM,max}}$ (`MPa`) | $P_{99{,}5}$ (`MPa`) | Ratio `Pic / P99.5` | Diagnostic |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Cas 1 (20 mm)** | `165474` | `(496,0 ; -481,9 ; -13,4)` | 239,5 | Non | 148,97 | 63,74 | 2,34 | Concentration géométrique locale (jonction G3/G7) |
| **Cas 2 (15 mm)** | `203376` | `(497,5 ; -682,3 ; -7,8)` | 44,1 | Non | 166,96 | 66,67 | 2,50 | Concentration géométrique locale (jonction G1/G3) |
| **Cas 3 (12 mm)** | `398014` | `(535,1 ; -702,6 ; -7,6)` | 23,3 | Non | 203,77 | 68,67 | 2,97 | Arête vive / raccord bossage fixation B3 |
| **Cas 4 (10 mm)** | `81012` | `(532,6 ; -700,8 ; -7,5)` | 23,3 | Non | 218,22 | 69,28 | 3,15 | Arête vive / raccord bossage fixation B3 |

**Interprétation physique et numérique :**
1. **Absence de singularité directe sur nœud encastré :** Aucun pic maximal du cas combiné ne se situe directement sur un nœud de condition aux limites (`peak_on_bc_node = false`).
2. **Présence d'une singularité/concentration d'arête vive à proximité du bossage B3 :** À partir du maillage 12 mm, le pic se verrouille à `(533 ; -701 ; -7,5)` mm, à `23,3 mm` du point de fixation `B3`, sur l'arête rentrante vive entre le bossage de fixation et la nervure adjacente. Le saut de +22,05 % entre 15 mm et 12 mm s'explique par la bascule du pic depuis la jonction G1/G3 vers cette arête vive mieux résolue.
3. **Preuve de la nature locale du pic :** Entre 20 mm et 10 mm, le ratio `Pic / P99.5` augmente continûment de **2,34 à 3,15**, alors que le champ structural hors pic ($P_{99{,}5}$) se stabilise à **69,3 MPa** ($\varepsilon = 0{,}88\ \%$ entre 12 mm et 10 mm). Ce comportement est caractéristique d'un angle rentrant sans congé (cohérent avec l'étude locale antérieure `Convergence_Locale_10_5_3_2mm`).
4. **Marge de sécurité conservée :** Même en retenant la valeur maximale locale non moyennée au maillage 10 mm (`218,22 MPa`), la contrainte reste **inférieure à la contrainte admissible $\sigma_{\text{adm}} = 241{,}3\ \text{MPa}$** (marge de $+23{,}1\ \text{MPa}$, soit $FS = 1{,}66$ vis-à-vis de $R_e = 362\ \text{MPa}$).

---

## 6. Courbes de convergence

- **Courbe 1 — Fréquence propre $F_1$ vs nombre d'éléments (avec seuil 50 Hz) :**  
  ![Convergence F1](./Courbe_1_Convergence_F1_Hz.png)
- **Courbe 2 — Contrainte de Von Mises max & $P_{99{,}5}$ vs nombre d'éléments :**  
  ![Convergence Von Mises](./Courbe_2_Convergence_VonMises_MPa.png)

---

## 7. Choix et justification du maillage optimal

| Maillage | Précision $F_1$ (vs 10 mm) | Précision champ nominal $P_{99{,}5}$ (vs 10 mm) | Coût horloge actif (Stat + Mod) | Recommandation |
| :--- | :---: | :---: | :---: | :--- |
| **Cas 1 — 20 mm** (232k élém.) | +3,62 % | −8,0 % | 15,8 min | Trop grossier (sous-estime fortement les contraintes locales) |
| **Cas 2 — 15 mm** (304k élém.) | +1,52 % | −3,8 % | **8,5 min** | Bon maillage d'exploration rapide, mais $\varepsilon_{F_1} > 1\ \%$ |
| **Cas 3 — 12 mm** (398k élém.) | **+0,52 %** ($\varepsilon = 0{,}99\ \%$) | **−0,87 %** | **57,8 min** | **MAILLAGE OPTIMAL (compromis précision / coût)** |
| **Cas 4 — 10 mm** (501k élém.) | Référence ($\varepsilon = 0{,}51\ \%$) | Référence ($\varepsilon = 0{,}88\ \%$) | 88,6 min (limite RAM) | Maillage de validation finale uniquement |

### Recommandation d'ingénierie

Le **Cas 3 — maillage global 12 mm (398 257 éléments C3D10 / 747 883 nœuds)** est retenu comme **maillage global optimal** pour la structure V3 :
1. **Critère de convergence atteint sur $F_1$ :** $\varepsilon_{F_1} = 0{,}99\ \% < 1\ \%$ (écart de seulement 0,30 Hz / 0,52 % par rapport au maillage 10 mm).
2. **Champ de contrainte représentatif :** le champ nominal $P_{99{,}5}$ est déjà à **0,87 %** du maillage 10 mm (`68,67` vs `69,28 MPa`) et la zone critique réelle au bossage `B3` est correctement capturée (`203,8 MPa`).
3. **Compromis temps de calcul / mémoire maîtrisé :** passer de 12 mm à 10 mm augmente le nombre de DDL de +27 % (2,85 M DDL) et multiplie par **×4,2** le temps horloge modal (`1 075 s` → `4 513 s`) à cause du basculement hors-cœur sur 15,8 Go de RAM, pour un gain inférieur à 0,9 % sur $F_1$ et $P_{99{,}5}$.
4. **Action complémentaire conseillée :** pour dimensionner précisément le pic local au pied du bossage `B3`, conserver le maillage global **12 mm** et modéliser le rayon de congé réel de fonderie avec un raffinement local ciblé (3–5 mm) uniquement sur cette arête.
