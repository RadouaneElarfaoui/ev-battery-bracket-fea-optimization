# Galerie des Captures Abaqus — V1, V2, V3 et Convergence Globale V3

**Projet :** Support Batterie M357 (`Al 6010-T6`, $R_e = 362\ \text{MPa}$, $\sigma_{\text{adm}} = 241{,}3\ \text{MPa}$ ($n \ge 1{,}5$), $F_1 > 50\ \text{Hz}$, $u_{\max} \le 3{,}0\ \text{mm}$)  
**Rapport PDF compilé :** [`M357_Captures_Abaqus_V1_V2_V3_et_Convergence.pdf`](../M357_Captures_Abaqus_V1_V2_V3_et_Convergence.pdf)

---

## 1. Comparaison des versions V1, V2 et V3

| Version | Géométrie | $F_1$ (Hz) | Statut modal ($\ge 50\ \text{Hz}$) | $\sigma_{\text{VM,max}}$ IP (MPa) | $\sigma_{\text{VM,max}}$ Viewer Avg 75% (MPa) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **V1** | Grille originale 55 mm | **39,049** | Non conforme (−21,9 %) | 160,04 | 153,62 |
| **V2** | Grille renforcée 130 mm | **51,839** | Conforme (+3,7 %) | 238,38 | 432,03 |
| **V3** | Grille 130 mm parois renforcées | **58,581** | Conforme (+17,2 %) | 166,96 | 227,82 |

### V1 — Grille originale 55 mm
![V1 Von Mises Combiné](./V1_VonMises_Combine.png)
![V1 Mode 1 F1](./V1_Mode1_F1.png)

### V2 — Grille 130 mm
![V2 Von Mises Combiné](./V2_VonMises_Combine.png)
![V2 Mode 1 F1](./V2_Mode1_F1.png)

### V3 — Grille 130 mm parois renforcées
![V3 Von Mises Combiné](./V3_VonMises_Combine.png)
![V3 Mode 1 F1](./V3_Mode1_F1.png)

---

## 2. V3 Convergence Globale — Contrainte de Von Mises (Cas 1 à Cas 4)

Cas critique : `Combine_Poids_X28g_Y15g` (éléments C3D10, maillages 20 / 15 / 12 / 10 mm).

### Cas 1 (20 mm — 231 928 éléments C3D10) : $\sigma_{\text{VM,max}} = 148{,}97\ \text{MPa}$ ($P_{99{,}5} = 63{,}74\ \text{MPa}$)
![Cas 1 20mm Von Mises](./Cas1_20mm_VonMises.png)

### Cas 2 (15 mm — 303 924 éléments C3D10) : $\sigma_{\text{VM,max}} = 166{,}96\ \text{MPa}$ ($\varepsilon = 12{,}07\ \%$, $P_{99{,}5} = 66{,}67\ \text{MPa}$)
![Cas 2 15mm Von Mises](./Cas2_15mm_VonMises.png)

### Cas 3 (12 mm — 398 257 éléments C3D10) : $\sigma_{\text{VM,max}} = 203{,}77\ \text{MPa}$ ($\varepsilon = 22{,}05\ \%$, $P_{99{,}5} = 68{,}67\ \text{MPa}$)
![Cas 3 12mm Von Mises](./Cas3_12mm_VonMises.png)

### Cas 4 (10 mm — 500 678 éléments C3D10) : $\sigma_{\text{VM,max}} = 218{,}22\ \text{MPa}$ ($\varepsilon = 7{,}09\ \%$, $P_{99{,}5} = 69{,}28\ \text{MPa}$, $\varepsilon_{P_{99{,}5}} = 0{,}88\ \%$)
![Cas 4 10mm Von Mises](./Cas4_10mm_VonMises.png)

---

## 3. V3 Convergence Globale — Mode propre 1 / $F_1$ (Cas 1 à Cas 4)

### Cas 1 (20 mm) : $F_1 = 59{,}791\ \text{Hz}$ (flexion Z, 98,1 % énergie Z)
![Cas 1 20mm Mode 1](./Cas1_20mm_Mode1_F1.png)

### Cas 2 (15 mm) : $F_1 = 58{,}581\ \text{Hz}$ ($\varepsilon = 2{,}02\ \%$, 98,5 % énergie Z)
![Cas 2 15mm Mode 1](./Cas2_15mm_Mode1_F1.png)

### Cas 3 (12 mm) : $F_1 = 58{,}003\ \text{Hz}$ ($\varepsilon = 0{,}99\ \% < 1\ \%$, 98,7 % énergie Z)
![Cas 3 12mm Mode 1](./Cas3_12mm_Mode1_F1.png)

### Cas 4 (10 mm) : $F_1 = 57{,}705\ \text{Hz}$ ($\varepsilon = 0{,}51\ \% < 1\ \%$, 98,8 % énergie Z)
![Cas 4 10mm Mode 1](./Cas4_10mm_Mode1_F1.png)

---

## 4. Courbes de convergence globale V3 et tableau récapitulatif

![Courbe 1 Convergence F1](./Courbe_1_Convergence_F1_Hz.png)
![Courbe 2 Convergence Von Mises](./Courbe_2_Convergence_VonMises_MPa.png)

| Cas | Taille (mm) | Nœuds `SUPPORT` | Éléments C3D10 | $F_1$ (Hz) | $\varepsilon_{F_1}$ (%) | $\sigma_{\text{VM,max}}$ (MPa) | $\varepsilon_{\text{VM}}$ (%) | $P_{99{,}5}$ (MPa) | $\varepsilon_{P_{99{,}5}}$ (%) | CPU (s) | Wall actif (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cas1** | 20 | 419 317 | 231 928 | **59.791** | — | **148.97** | — | 63.74 | — | 332 | 948 |
| **Cas2** | 15 | 561 575 | 303 924 | **58.581** | 2.02 % | **166.96** | 12.07 % | 66.67 | 4.60 % | 315 | 511 |
| **Cas3** | 12 | 747 883 | 398 257 | **58.003** | 0.99 % | **203.77** | 22.05 % | 68.67 | 3.00 % | 751 | 3466 |
| **Cas4** | 10 | 951 297 | 500 678 | **57.705** | 0.51 % | **218.22** | 7.09 % | 69.28 | 0.88 % | 600 | 5315 |

**Maillage optimal retenu :** **Cas 3 (12 mm, 398 257 éléments C3D10)** — critère $< 1\ \%$ atteint sur $F_1$ (`0,99 %`), champ nominal $P_{99{,}5}$ à `0,87 %` du 10 mm, évitant le surcoût modal hors-cœur (`×4,2`) du Cas 4 (10 mm).
