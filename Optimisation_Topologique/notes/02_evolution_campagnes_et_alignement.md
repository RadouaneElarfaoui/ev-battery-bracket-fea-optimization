# Évolution des 4 campagnes topologiques, alignement radial & Méthode C

Cette note retrace **le cheminement scientifique entre la 1ʳᵉ modélisation et la solution finale retenue**, les itérations sur les fixations châssis **B1–B6**, et les pièges numériques résolus sous **Abaqus / Tosca**.

---

## 1. Problème de départ : discontinuité sans appui central

Lors du premier essai sans zone d'appui centrale (`etape8_run1_sans_appui_central.png`), les attaches batterie **A1–A3 / A4–A6** ($Y = \pm 565\text{ mm}$) et les appuis châssis **B1–B3 / B4–B6** ($Y = \pm 720\text{ mm}$) n'étaient séparés que de $155\text{ mm}$ près des bords haut et bas. Tosca a placé toute la matière dans **deux bandes horizontales isolées**, laissant le centre vide et sans lien porteur continu.

![Premier essai sans appui central montrant deux bandes séparées](../images/etape8_run1_sans_appui_central.png)

L'introduction de **`Set_Centre`** en $(0, 0)$ (modélisant un patin d'appui sous le fond du pack, et non une vis traversante dans les cellules) a forcé la transmission des efforts vers le centre du support.

---

## 2. Évolution de l'alignement des fixations châssis (`B1–B6`)

Les 6 attaches pack batterie **A1–A6** ($X = \pm 575\text{ mm}, Y = \pm 565\text{ mm}$) étant imposées par le boîtier pack, trois configurations de fixations châssis **B1–B6** ($Y = \pm 720\text{ mm}$) ont été testées :

1. **Initial (`X_B = ±520 mm`, 25 % vol)** : les boulons d'angle B étaient décalés vers l'intérieur par rapport à A, créant un bras de levier parasite et un pic $\sigma_{VM,\max}(28g) = 51{,}00\text{ MPa}$ ($f_1 = 48{,}13\text{ Hz}$).
2. **Option 1 — Alignement vertical (`X_B = ±575 mm`, 25 % vol)** : B alignés sur A en $X$ (liaison A–B la plus courte : $155\text{ mm}$). Réduit la contrainte en choc X à $43{,}39\text{ MPa}$ (objectif `3,27`), mais génère une grille orthogonale plafonnant à $f_1 = 46{,}93\text{ Hz} < 50\text{ Hz}$.
3. **Option 2 — Alignement radial passant par le centre (`X_B = ±732,74 mm`, retenue)** :
   $$X_B = 720 \times \frac{575}{565} = \mathbf{732{,}74\text{ mm}} \qquad (\theta = 44{,}50^\circ)$$
   Les points **B1–A1–Centre–A6–B6** et **B3–A3–Centre–A4–B4** forment deux **diagonales rectilignes continues** ($d_{AB} = 221{,}1\text{ mm}$, diagonale totale $2\,054{,}6\text{ mm}$), réduisant de **$-22\,\%$** l'effort vertical d'arrachement sous choc longitudinal $28g$.

![Comparaison géométrique Option 1 (vertical) vs Option 2 (radial)](../images/comparaison_alignement_fixations.png)

![Plan coté dimensionnel Option 2 radial](../images/plan_cote_option2_radial.png)

> **Note de mise à jour sur le plan coté ci-dessus** : le schéma `plan_cote_option2_radial.png` (généré avant l'introduction de la Méthode C par [plot_plan_cote_option2.py](../scripts/plot_plan_cote_option2.py)) affiche `Set_Centre` à `R = 60 mm` ($\varnothing 120\text{ mm}$). Dans le modèle final retenu (**Méthode C**, [build_model.py](../scripts/build_model.py)), `Set_Centre` est rééquilibré à **`R = 30 mm`** ($\varnothing 60\text{ mm}$) et complété par le **cadre figé `Set_Cadre`** (largeur $56\text{ mm}$).

---

## 3. De l'Option 2 libre (5 îlots) à la **Méthode C monobloc**

En **Option 2 libre (25 % vol)**, `Set_Centre` à $R = 60\text{ mm}$ captait à lui seul $\sim 55\,\%$ de l'aire couplée face aux 6 plots `A` ($\varnothing 44\text{ mm}$) et aucun cas de charge ne sollicitait la périphérie du plateau : Tosca a convergé vers **5 îlots déconnectés** (une colonne centrale + 4 petites bielles d'angle, $f_1 = 46{,}04\text{ Hz}$).

La **Méthode C monobloc** résout simultanément la continuité géométrique et la contrainte modale $f_1 > 50\text{ Hz}$ grâce à quatre leviers combinés :
1. **Rééquilibrage du couplage central (`R_CENTRE = 30 mm`)** : la part de surface couplée sur `Set_Centre` passe à $\sim 23{,}7\,\%$ contre $76{,}3\,\%$ répartis sur les 6 plots `A1–A6`.
2. **Cadre périphérique figé (`Set_Cadre`, largeur $56\text{ mm}$)** : couronne continue $[-760, 760] \times [-748, 748]\text{ mm}$ ext. / $[-704, 704] \times [-692, 692]\text{ mm}$ int. reliant solidairement les 6 appuis châssis `B1–B6`.
3. **Cas de charge de torsion diagonale (`Step_Torsion`)** : couple de gauchissement par **pression** ($\pm 3{,}288325\text{ MPa}$, soit $\pm 5\,000\text{ N}$/plot sur `Set_A_Diag1` `A1/A6` vs `Set_A_Diag2` `A3/A4`) avec pondération **30 % Choc X / 30 % Choc Y / 20 % Poids Z / 20 % Torsion**.
4. **Enveloppe de domaine $e = 45\text{ mm}$ et fraction volumique $\le 32\,\%$** : donne directement **$f_1 = 59{,}27\text{ Hz} > 50\text{ Hz}$** et une pièce **100 % monobloc continue** (cadre + grande croix en X + colonne centrale triangulée).

---

## 4. Comparatif des 4 campagnes d'optimisation

| Campagne | Vol. / Masse eq. | Objectif | Choc X `28g` ($\sigma_{VM}$ / $u_{\max}$) | Choc Y `15g` ($\sigma_{VM}$ / $u_{\max}$) | $f_1$ (Hz) | Continuité |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Initial** (`±520 mm`, 25 %) | `24,98 %` (`76,48 kg`) | `3,51` | `51,00 MPa` / `0,583 mm` | `16,38 MPa` / `0,175 mm` | `48,13` | Monobloc (croix + centre) |
| **2. Option 1** (vertical `±575 mm`, 25 %) | `24,96 %` (`76,41 kg`) | `3,27` | `43,39 MPa` / `0,513 mm` | `17,94 MPa` / `0,187 mm` | `46,93` | Monobloc (grille + centre) |
| **3. Option 2 libre** (radial `±732,74 mm`, 25 %) | `24,99 %` (`76,51 kg`) | `3,93` | `44,56 MPa` / `0,528 mm` | `22,05 MPa` / `0,206 mm` | `46,04` | 5 îlots déconnectés |
| **4. Option 2 Méthode C** (radial, `32 %`, **retenue**) | **`31,85 %` (`97,52 kg`)** | **`1,74`** | **`30,25 MPa` / `0,342 mm`** | **`17,03 MPa` / `0,199 mm`** | **`59,27`** | **100 % monobloc continu** |

---

## 5. Pièges numériques Abaqus / Tosca à retenir

- **Torsion pilotée en force et jamais en déplacement imposé** : sous déplacement imposé, minimiser l'énergie de déformation (`STRAIN_ENERGY`) conduit l'optimiseur à *retirer* de la matière (assouplissement) au lieu d'en ajouter. La pression $\pm 3{,}288325\text{ MPa}$ garantit un chargement en force pure.
- **Interaction `freezeLoadRegions=ON`** : ne jamais appliquer de charge distribuée sur `Set_Design` sous peine de geler tout le domaine optimisable ; appliquer les pressions uniquement sur des faces déjà figées (`Set_A_Diag1`, `Set_A_Diag2`).
- **Normalisation par `ALLSE` de référence** : chaque terme d'énergie dans `OptProcess_Support.par` est pondéré par $w_i / E_{i,\text{baseline}}$ (`1 741,606` en X, `468,041` en Y, `106,717` en Z, `379,847` en torsion) afin que le choc $28g$ ($E \propto F^2$) n'écrase pas la rigidité verticale et torsionnelle.
- **Verrou `.cae` lors des lancements scriptés** : ne pas lancer `abaqus cae script=...` en parallèle si `Support_Batterie_TopoOpt.cae` est ouvert dans l'interface graphique ; utiliser `abaqus python` pour le post-traitement ODB/Matplotlib.
