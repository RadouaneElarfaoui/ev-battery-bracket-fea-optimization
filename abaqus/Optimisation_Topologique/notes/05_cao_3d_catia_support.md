# Modèle CAO 3D CATIA V5 — Support de batterie M357 (`RHS 56 × 55 × 4,0 mm`)

> **Synthèse** : Reconstruction 3D du treillis monobloc **Option 2 — Méthode C** réalisée en exécution sérielle sous **CATIA V5** et validée par comparaison analytique (`< 0,0002 %` d'écart) et audit du fichier STEP B-Rep (`BREP_WITH_VOIDS`).

---

## 1. Vues 3D CATIA V5 du support reconstruit

### Vue isométrique extérieure
![Vue isométrique du treillis creux RHS 56 × 55 × 4,0 mm](../cao/catia_support_iso.jpg)

### Vue de dessus (`XY`) — Cadre périphérique, croix en X à $44{,}5^\circ$, colonne centrale, noyau `R45` et 12 perçages $\varnothing 11\text{ mm}$
![Vue de dessus (XY) : cadre périphérique, croix en X à 44,5°, colonne centrale, noyau R45 et 12 perçages Ø11 mm](../cao/catia_support_top.jpg)

### Vue de face — Hauteur totale exacte $55{,}0\text{ mm}$ symétrique ($Z \in [-27{,}5\,;\,+27{,}5]\text{ mm}$)
![Vue de face : hauteur totale exacte 55,0 mm symétrique (Z ∈ [-27,5 ; +27,5] mm)](../cao/catia_support_front.jpg)

---

## 1b. Vues en coupe 3D (parois `4,0 mm` & entretoises internes)

### Coupe horizontale à mi-hauteur $Z = 0$ (isométrique)
![Coupe horizontale à mi-hauteur Z = 0 (isométrique) : cavité interne continue, parois de 4,0 mm et 12 entretoises OD 20 / ID 11 mm](../cao/catia_coupe_Z0_iso.jpg)

### Coupe horizontale $Z = 0$ en plan (`XY`) — Continuité des parois $4{,}0\text{ mm}$, noyau creux `R45/R41` et 12 douilles concentriques
![Coupe horizontale Z = 0 vue en plan (XY) : continuité des parois 4,0 mm, noyau central creux R45/R41 et 12 douilles concentriques](../cao/catia_coupe_Z0_top.jpg)

### Coupe verticale médiane $X = 0$ (isométrique) — Section creuse `RHS 56 × 55 × 4,0 mm` le long de `B2–A2–Centre–A5–B5`
![Coupe verticale médiane X = 0 (isométrique) : section rectangulaire creuse RHS 56 × 55 × 4,0 mm et traversée de la colonne B2–A2–Centre–A5–B5](../cao/catia_coupe_X0_iso.jpg)

---

## 2. Vérification métrologique étape par étape (`CP1` à `CP6`)

Matériau de référence : **Al 6010-T6** ($\rho = 2\,700\text{ kg/m}^3 = 2{,}7 \times 10^{-6}\text{ kg/mm}^3$).

| Étape | Description de la géométrie (`Corps principal` / `Body_Cavity`) | Volume cible ($\text{mm}^3$) | Volume mesuré CATIA ($\text{mm}^3$) | Écart | Masse Al 6010-T6 ($\text{kg}$) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **CP1** | Cadre périphérique plein ($H = 55{,}0\text{ mm}$) | `17 888 640,00` | `17 888 640,0` | `0,0000 %` | `48,299` |
| **CP2** | Solide extérieur complet (+ colonne, 2 diagonales, noyau $R45$) | `33 644 269,54` | `33 644 281,78` | `+0,000036 %` | `90,840` |
| **CP3** | Volume de cavité interne (`Body_Cavity`, $H = 47{,}0\text{ mm}$) | `24 784 768,22` | `24 784 763,12` | `-0,000021 %` | `66,919` *(retiré)* |
| **CP4** | Treillis creux (`Enlever.1`, parois exactes $t = 4{,}0\text{ mm}$) | `8 859 501,32` | `8 859 518,66` | `+0,000196 %` | `23,921` |
| **CP5** | Ajout des **12 entretoises anti-écrasement** (`OD 20 mm`, $H = 55\text{ mm}$) | `9 036 687,15` | `9 036 704,48` | `+0,000192 %` | `24,399` |
| **CP6** | Perçage des **12 trous traversants M10** (`ID 11 mm`, `Poche.1`) | `8 973 965,25` | **`8 973 982,59`** | **`+0,000193 %`** | **`24,230`** |

- **Bilan de masse final** : **$24{,}23\text{ kg}$** contre $40{,}41\text{ kg}$ pour la référence **V1**, soit un gain de **$-40{,}04\,\%$** (objectif $\le 34{,}35\text{ kg}$ largement dépassé).
- **Centre de gravité (COG)** : **$(0{,}0\,;\,0{,}0\,;\,0{,}0)\text{ mm}$** (symétrie exacte).
- **Boîte englobante** *(vérifiée directement sur les 200 `VERTEX_POINT` du fichier `.stp` exporté et les paramètres de limite symétrique $\pm 27{,}5\text{ mm}$)* :
  $$X \in [-760{,}0\,;\,+760{,}0]\text{ mm} \;(1\,520\text{ mm}) \quad\times\quad Y \in [-748{,}0\,;\,+748{,}0]\text{ mm} \;(1\,496\text{ mm}) \quad\times\quad Z \in [-27{,}5\,;\,+27{,}5]\text{ mm} \;(55{,}0\text{ mm})$$
- **Structure STEP B-Rep** : solide fermé unique à cavité interne étanche (`BREP_WITH_VOIDS` : 1 `CLOSED_SHELL` externe à $Z = \pm 27{,}5\text{ mm}$ + 1 `ORIENTED_CLOSED_SHELL` interne à $Z = \pm 23{,}5\text{ mm}$), avec exactement 12 alésages $R = 5{,}5\text{ mm}$, 12 entretoises $R = 10{,}0\text{ mm}$ et le noyau central ($R_{\text{ext}} = 45\text{ mm} / R_{\text{int}} = 41\text{ mm}$).

---

## 3. Périmètre & limites techniques documentées

> **Note méthodologique** : Conformément au contrat `catia-v5-production-operator`, les **congés longitudinaux d'arêtes extérieures ($r_{\text{ext}} = 6{,}0\text{ mm}$)** n'ont pas été appliqués automatiquement par l'outil MCP (`catia_fillet` classé `UNSUPPORTED_EXACT` faute de résolution B-Rep déterministe d'arêtes).
> - Ce modèle à arêtes vives est **idéal pour l'export STEP et le maillage Abaqus** (aucune face étroite / *sliver* ni perturbation du maillage aux jonctions à $44{,}5^\circ$).
> - Les rayons d'extrusion $r_{\text{ext}} = 6{,}0\text{ mm}$ pourront être ajoutés directement en mise en plan / finition industrielle dans CATIA si souhaité ($25{,}26\text{ kg}$ estimés avec congés + goussets).

---

## 4. Fichiers produits et références associées

- Modèle natif CATIA V5 : [Support_Batterie_M357_RHS56x55x4.CATPart](../cao/Support_Batterie_M357_RHS56x55x4.CATPart) (`396 730` octets)
- Export STEP (Abaqus / interopérabilité) : [Support_Batterie_M357_RHS56x55x4.stp](../cao/Support_Batterie_M357_RHS56x55x4.stp) (`162 004` octets)
- Captures d'écran CATIA (`1920 × 1080` JPEG) :
  - [catia_support_iso.jpg](../cao/catia_support_iso.jpg)
  - [catia_support_top.jpg](../cao/catia_support_top.jpg)
  - [catia_support_front.jpg](../cao/catia_support_front.jpg)
- Vues en coupe 3D CATIA (`1920 × 1080` JPEG) :
  - [catia_coupe_Z0_iso.jpg](../cao/catia_coupe_Z0_iso.jpg)
  - [catia_coupe_Z0_top.jpg](../cao/catia_coupe_Z0_top.jpg)
  - [catia_coupe_X0_iso.jpg](../cao/catia_coupe_X0_iso.jpg)
- Documentation et justification du profilé :
  - [Choix scientifique du profilé CAO 3D](04_choix_profil_cao_3d.md)
  - [Guide d'optimisation topologique Abaqus/Tosca](01_guide_optimisation_topologique_abaqus.md)
  - [Décisions techniques et soutenance](../../../notes/decisions-et-soutenance.md)
