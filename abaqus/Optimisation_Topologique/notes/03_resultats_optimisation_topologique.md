# Résultats complets de l'optimisation topologique — Option 2 radiale (Méthode C, Cycle 35)

> **Référence calcul** : `OptProcess_Support.par` · `Job_Baseline_035.odb` — fixations châssis **B1–B6** alignées radialement à $X_B = \pm 732{,}74\text{ mm}$ ($44{,}50^\circ$), appui central `Set_Centre` ($R = 30\text{ mm}$), cadre périphérique figé `Set_Cadre` ($56\text{ mm}$), cas `Step_Torsion` ($\pm 5\text{ kN}$), contrainte de volume $\le 32\,\%$ et $f_1 \ge 50\text{ Hz}$.

---

## 1. Visualisation de la topologie optimisée (Cycle 35)

### Treillis monobloc filtré (`MAT_PROP_NORMALIZED >= 0,35`)
![Treillis monobloc filtré (MAT_PROP_NORMALIZED >= 0,35 — 5 255 éléments)](../images/etape8b_resultat_treillis_filtre.png)

### Vue isométrique du treillis monobloc filtré
![Vue isométrique du treillis monobloc filtré (Cycle 35)](../images/etape8c_resultat_treillis_iso.png)

### Carte complète des densités normalisées (15 544 éléments)
![Carte complète des densités normalisées (MAT_PROP_NORMALIZED, 15 544 éléments)](../images/etape8_resultat_topologie_densite.png)

- **Continuité géométrique** : structure **100 % monobloc continue** composée du cadre périphérique complet, d'une grande croix en X à $44{,}50^\circ$ reliant `B–A–Centre–A–B`, et d'une colonne centrale triangulée.
- **Netteté binaire (`density_stats`)** : sur `15 544` éléments au total (`min = 0,001`, `max = 1,000`), **`5 255` éléments** ont une densité $\ge 0{,}35$ et **`5 051` éléments** $\ge 0{,}50$.

---

## 2. Courbes de convergence (Cycles 0 à 35)

![Courbes de convergence de l'optimisation topologique](../images/etape9_courbes_convergence.png)

| Indicateur | Cycle 0 (Initial) | Cycle 35 (Final) | Évolution / Cible |
| :--- | :---: | :---: | :--- |
| **Objectif multi-cas normalisé** | `5,628` | **`1,742`** | **$-69{,}0\,\%$** |
| **Fraction volumique** | `32,00 %` | **`31,85 %`** | Cible $\le 32{,}0\,\%$ respectée |
| **Volume / Masse équivalente ($e = 45\text{ mm}$)** | `36,29 L` (`97,98 kg`) | **`36,12 L` (`97,52 kg`)** | $-68{,}15\,\%$ vs plaque pleine (`306,18 kg`) |
| **1ʳᵉ fréquence propre $f_1$** | `33,22 Hz` | **`59,27 Hz`** | **$+26{,}05\text{ Hz}$** (seuil $> 50\text{ Hz}$ validé) |
| **Énergie Choc X ($28g$)** | `10 505,32 N·mm` | `3 086,03 N·mm` | $-70{,}6\,\%$ |
| **Énergie Choc Y ($15g$)** | `2 596,21 N·mm` | `688,62 N·mm` | $-73{,}5\,\%$ |
| **Énergie Poids Z ($1g$)** | `401,06 N·mm` | `119,87 N·mm` | $-70{,}1\,\%$ |
| **Énergie Torsion ($\pm 5\text{ kN}$)** | `2 663,44 N·mm` | `1 034,83 N·mm` | $-61{,}1\,\%$ |

---

## 3. Performance sur les 4 cas de charge (Cycle 35 vs Baseline pleine)

> Le matériau retenu (**Al 6010-T6**) a une limite élastique $R_{p0,2} = 362\text{ MPa}$, soit une contrainte admissible de $241{,}3\text{ MPa}$ pour un facteur de sécurité minimal $n \ge 1{,}5$. Le déplacement maximal doit rester $u_{\max} \le 3{,}0\text{ mm}$.

| Cas de charge | Modèle | $\sigma_{VM,\max}$ (MPa) | Facteur $n = R_{p0,2}/\sigma_{VM}$ | $u_{\max}$ (mm) | $u_{RP,\text{mag}}$ (mm) | Énergie `ALLSE` (N·mm) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Step_Poids** ($1g$ $-Z$) | **Cycle 35** | `6,84` | `52,91` | `0,192` | `0,062` | `119,87` |
| | Baseline plein | `6,65` | `54,44` | `0,077` | `0,032` | `106,72` |
| **Step_ChocX** ($28g$ $X$) | **Cycle 35** | **`30,25`** | **`11,97`** | **`0,342`** | `0,082` | `3 086,03` |
| | Baseline plein | `19,93` | `18,17` | `0,134` | `0,039` | `1 741,61` |
| **Step_ChocY** ($15g$ $Y$) | **Cycle 35** | **`17,03`** | **`21,26`** | **`0,199`** | `0,065` | `688,62` |
| | Baseline plein | `14,84` | `24,40` | `0,078` | `0,033` | `468,04` |
| **Step_Torsion** ($\pm 5\text{ kN}$) | **Cycle 35** | **`20,70`** | **`17,49`** | **`0,182`** | `0,0001` | `1 034,83` |
| | Baseline plein | `10,32` | `35,06` | `0,043` | `0,000` | `379,85` |

---

## 4. Analyse modale : 5 premières fréquences propres

| Mode | Cycle 35 optimisé (Hz) | Baseline plein (Hz) | Critère cahier des charges |
| :---: | :---: | :---: | :--- |
| **Mode 1 ($f_1$)** | **`59,27`** | `76,28` | **$f_1 > 50\text{ Hz}$ validé** ($+9{,}27\text{ Hz}$ de marge) |
| **Mode 2** | `118,15` | `110,39` | — |
| **Mode 3** | `142,16` | `181,94` | — |
| **Mode 4** | `161,49` | `220,12` | — |
| **Mode 5** | `175,66` | `262,15` | — |

---

## 5. Recette de visualisation dans Abaqus/Viewer

1. Ouvrir `abaqus/Optimisation_Topologique/modele/OptProcess_Support/SAVE.odb/Job_Baseline_035.odb`.
2. Sélectionner `Step_Modal` (dernier frame), variable **`MAT_PROP_NORMALIZED`**, affichage *Contours on Undeformed Shape*.
3. `Tools` $\rightarrow$ `Display Group` $\rightarrow$ `Create...` $\rightarrow$ `Item: Elements`, `Method: Result value`, `Field Output: MAT_PROP_NORMALIZED`, plage `0.35` à `1`, cliquer **`Replace`** (groupe enregistré `Treillis_Monobloc_035`, `5 255` éléments en vue `EXTERIOR`).

---

## 6. Fichiers sources associés

- Synthèse JSON finale : [opt_summary.json](../resultats/opt_summary.json)
- Historique des 35 cycles : [opt_history.csv](../resultats/opt_history.csv)
- Référence baseline pleine : [baseline_results.json](../resultats/baseline_results.json)
- Guide complet d'optimisation : [01_guide_optimisation_topologique_abaqus.md](01_guide_optimisation_topologique_abaqus.md)
- Passage à la CAO 3D : [04_choix_profil_cao_3d.md](04_choix_profil_cao_3d.md) & [05_cao_3d_catia_support.md](05_cao_3d_catia_support.md)
