---
type: composant
tags: [batterie, srsee, fixations, nissan-leaf, set-centre, dimensions]
derniere_maj: 2026-12-04
liens:
  - INDEX.md
  - cahier-des-charges.md
  - optimisation-topologique.md
  - simulations-v1-v2.md
  - decisions-et-soutenance.md
---

# Pack batterie (SRSEE) et interfaces de fixation

## 1. Caractéristiques du pack modélisé (maquette M357)
- **Type** : pack batterie sous-plancher générique (SRSEE catégorie M1 ; cellules, BMS et thermique hors périmètre).
- **Encombrement CAO** (`Assemblage_M357_boulonne.step`) : **$1\,450 \times 1\,259 \times 169\text{ mm}$** (volume $\approx 308{,}5\text{ L}$).
- **Masse retenue (hypothèse de cadrage)** : **$330\text{ kg}$** ($0{,}330\text{ tonne}$).
- **Centre de gravité (CG géométrique)** : **$(0 ; 0 ; +84{,}502)\text{ mm}$**.
- **Inerties (bloc homogène $0{,}330\text{ t}$)** : $I_{xx} = 44\,380$, $I_{yy} = 58\,600$, $I_{zz} = 101\,400\text{ tonne}\cdot\text{mm}^2$.

## 2. Coordonnées des 12 fixations (repère STEP centré)
Boulonnerie candidate : 12 vis **M10×70 classe 10.9** (perçages support $\varnothing 11\text{ mm}$, châssis $\varnothing 12\text{ mm}$, portées $\varnothing 44\text{ mm}$ soit $R = 22\text{ mm}$).

| Groupe | Points | Coordonnées $(X, Y)$ en mm | Rôle mécanique |
| :--- | :---: | :--- | :--- |
| **A1–A3** | 3 | $(-575, -565)$, $(0, -565)$, $(+575, -565)$ | Pack batterie $\leftrightarrow$ Support |
| **A4–A6** | 3 | $(-575, +565)$, $(0, +565)$, $(+575, +565)$ | Pack batterie $\leftrightarrow$ Support |
| **B1–B3** | 3 | $(-732{,}74, -720)$, $(0, -720)$, $(+732{,}74, -720)$ | Support $\leftrightarrow$ Châssis (`Encastre`, Option 2 radiale) |
| **B4–B6** | 3 | $(-732{,}74, +720)$, $(0, +720)$, $(+732{,}74, +720)$ | Support $\leftrightarrow$ Châssis (`Encastre`, Option 2 radiale) |

*(Note : le cadrage STEP initial avait `B` à $X = \pm 520\text{ mm}$ ; l'Option 1 l'a aligné verticalement à $X = \pm 575\text{ mm}$, puis l'Option 2 retenue dans le modèle d'optimisation l'a aligné radialement avec A et Centre à $X_B = \pm 732{,}74\text{ mm}$, voir [plan coté Option 2](../abaqus/Optimisation_Topologique/images/plan_cote_option2_radial.png).)*
- **Cotes géométriques clés (Option 2 Méthode C, pour reconstruction CAO)** : distance radiale d'angle $d_{AB} = 221{,}1\text{ mm}$, diagonale complète $B_1\text{–}B_6 = 2\,054{,}6\text{ mm}$, angle radial $44{,}5^\circ$, marges au bord de plaque $67{,}3\text{ mm}$ en $X$ / $67{,}5\text{ mm}$ en $Y$, et couronne du cadre périphérique `Set_Cadre` de largeur $56\text{ mm}$ ($[-760, 760] \times [-748, 748]\text{ mm}$ ext., $[-704, 704] \times [-692, 692]\text{ mm}$ int.).

## 3. Rôle de l'appui central (`Set_Centre`) vs trous de fixation
- Le pack M357 actuel possède **uniquement les 6 trous vissés latéraux A1–A6** : **il n'a pas de trou fileté au centre**.
- Dans les vrais packs EV (y compris Nissan Leaf), on évite de percer le milieu des modules de cellules (étanchéité IP67, isolation haute tension) ; les vis sont sur le pourtour/brides et traverses.
- Dans l'optimisation topologique, **`Set_Centre`** (rééquilibré à **$R = 30\text{ mm}$** en $(0,0)$ dans la Méthode C, contre $60\text{ mm}$ initialement, afin de ne capter que ~23,7 % de la surface couplée face à 76,3 % pour A1–A6) ne modélise donc **pas une vis traversante**, mais une **zone d'appui / patin central sous le fond du pack** associée au cadre périphérique figé **`Set_Cadre`** (largeur $56\text{ mm}$) pour garantir un treillis **100 % monobloc** avec $f_1 > 50\text{ Hz}$.

## 4. Comparaison avec des véhicules électriques réels
- **Nissan Leaf (Gen 2, 40 kWh)** : encombrement **$1\,547 \times 1\,188 \times 264\text{ mm}$**, masse **~303 kg** (très proche en dimensions et masse). *Remarque* : Nissan ne publie pas de plans cotés en mm des entraxes de perçages dans ses manuels publics (*Dismantling Guide*).
- **Renault Zoe (ZE50, 52 kWh)** : masse **~326 kg** (quasi identique à $330\text{ kg}$).
- **Peugeot e-208 / Opel Corsa-e (50 kWh)** : masse **~340–350 kg** (segment B, catégorie M1).

## Journal des ajouts
- **2026-12-03** : Enregistrement des données STEP/cadrage, de la comparaison Nissan Leaf / Zoe et de la distinction technique entre fixations latérales A1–A6 et appui central `Set_Centre`.
- **2026-12-03** : Réalignement colinéaire des attaches châssis **B1–B6** sur les attaches batterie fixes **A1–A6** à $X \in \{-575,\; 0,\; +575\}\text{ mm}$ ($Y = \pm 720\text{ mm}$) dans le modèle d'optimisation topologique.
- **2026-12-04** : Passage à l'**Option 2 (alignement radial passant par le centre)** avec **B1/B3/B4/B6** à $X_B = \pm 732{,}74\text{ mm}$, $Y_B = \pm 720\text{ mm}$ (`plan_cote_option2_radial.png`).
- **2026-12-04** : Dans le modèle topo Méthode C, rééquilibrage de `Set_Centre` à $R = 30\text{ mm}$ et ajout du cadre périphérique figé `Set_Cadre` ($56\text{ mm}$) autour des 6 attaches châssis B pour assurer la continuité monobloc (`d_AB = 221,1 mm`, diagonale `2 054,6 mm`, angle `44,5°`).

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Cahier des charges et ONU R100](cahier-des-charges.md)
- [Optimisation topologique](optimisation-topologique.md)
- [Simulations V1 et V2](simulations-v1-v2.md)
- [Décisions et soutenance](decisions-et-soutenance.md)
