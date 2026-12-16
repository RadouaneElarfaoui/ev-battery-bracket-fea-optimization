---
type: journal-decisions
tags: [soutenance, decisions, justifications, tosca, abaqus]
derniere_maj: 2026-12-16
liens:
  - INDEX.md
  - cahier-des-charges.md
  - pack-batterie.md
  - optimisation-topologique.md
---

# Décisions techniques et réponses de soutenance

## 1. Pondérations 30 % / 30 % / 20 % / 20 % dans Tosca — Méthode C (et non « 100 % »)
- **Les charges réelles sont bien appliquées à 100 %** ($28g$, $15g$, $1g$ et torsion $\pm 5\text{ kN}$).
- Initialement en 3 cas, la répartition était **35 % Choc X + 35 % Choc Y + 30 % Poids Z**. Avec la **Méthode C** (4 cas), elle passe à **30 % Choc X + 30 % Choc Y + 20 % Poids Z + 20 % Torsion** : ce sont les **poids d'importance normalisés** de la fonction objectif ($J = \sum w_i E_i / E_{i,0}$).
- Sans normalisation par `ALLSE` de référence (`Job_Baseline` Méthode C : $1\,741{,}61\text{ N}\cdot\text{mm}$ en Choc X, $468{,}04$ en Choc Y, $106{,}72$ en Poids Z et $379{,}85$ en Torsion), le choc $28g$ ($E \propto F^2$) dominerait et ferait disparaître la rigidité en flexion verticale $Z$ (et donc $f_1$) et en torsion.

## 2. Continuité monobloc : appui central (`Set_Centre`) et passage à la Méthode C
- **Essai 1 sans appui central** (`etape8_run1_sans_appui_central.png`) : A ($Y = \pm 565\text{ mm}$) et B ($Y = \pm 720\text{ mm}$) n'étant séparés que de $155\text{ mm}$, Tosca a généré **deux bandes horizontales déconnectées**.
- **Essai 2 avec `Set_Centre` ($R=60\text{ mm}$) + 30 % poids Z** : a forcé un noyau central, mais en **Option 2 libre (25 % vol)**, `Set_Centre` captait à lui seul ~55 % de l'aire couplée face aux 6 plots `A` ($\varnothing 44\text{ mm}$) et aucun cas ne sollicitait la liaison périphérique → **5 îlots déconnectés** (colonne centrale + 4 petites bielles d'angle à $44{,}5^\circ$).
- **Méthode C retenue (32 % vol)** : rééquilibrage `R_CENTRE = 30 mm` (~23,7 % vs 76,3 % pour A) + **cadre périphérique figé `Set_Cadre`** ($56\text{ mm}$) + **cas de torsion diagonale `Step_Torsion`** ($\pm 5\text{ kN}$) → **treillis 100 % monobloc continu** (cadre + grande croix en X complète à $44{,}5^\circ$ + colonne centrale triangulée). `Set_Centre` modélise un **appui/patin sous le fond du pack**, et non un trou de boulon dans les cellules.

## 3. Masse équivalente en coque $45\text{ mm}$ ($97{,}52\text{ kg}$) et validation $f_1 = 59{,}27\text{ Hz} > 50\text{ Hz}$
- La coque pleine d'épaisseur $45\text{ mm}$ ($306{,}18\text{ kg}$) sert de **domaine d'encombrement 2,5D pour révéler les chemins d'efforts**, pas de pièce finale usinée dans la masse (`97,52 kg` à $31{,}85\,\%$ de volume représente l'équivalent d'un bloc massif de $45\text{ mm}$ d'épaisseur).
- Contrairement aux campagnes à $25\,\%$ sans cadre ($f_1 = 46{,}04\text{--}48{,}13\text{ Hz}$), la **Méthode C atteint directement $f_1 = 59{,}27\text{ Hz} > 50\text{ Hz}$** ($+9{,}27\text{ Hz}$ de marge). En phase CAO suivante, l'extrusion en **profilés creux fermés** ($h = 48\text{ mm}$, paroi $3\text{--}4\text{ mm}$) réduit fortement la masse réelle tout en conservant cette raideur.

## 4. Pourquoi minimiser l'énergie de déformation plutôt que contraindre Von Mises
- En optimisation SIMP, contraindre directement $\sigma_{VM}$ souffre de singularités sur les éléments à faible densité et converge mal avec du modal. On **maximise la rigidité globale + impose $f_1 \ge 50\text{ Hz}$**, puis on **vérifie a posteriori** ($\sigma_{VM,\max} = 30{,}25\text{ MPa} \ll 241{,}3\text{ MPa}$, soit $n = 11{,}97 \ge 1{,}5$ en Option 2 Méthode C).

## 5. Comparatif des 4 campagnes topologiques (Vertical Option 1 vs Radial Option 2 libre vs Radial Méthode C)
- **Initial (`±520 mm`, 25 % vol, cycle 33)** : $\sigma_{VM,\max}(28g) = 51{,}00\text{ MPa}$, $u_{\max} = 0{,}583\text{ mm}$, $f_1 = 48{,}13\text{ Hz}$, objectif $3{,}51$.
- **Option 1 (vertical, $X_B = \pm 575\text{ mm}$, 25 % vol, cycle 35)** : liaison A–B la plus courte ($155\text{ mm}$), objectif $3{,}27$, choc X $43{,}39\text{ MPa}$ ($0{,}513\text{ mm}$), choc Y $17{,}94\text{ MPa}$, $f_1 = 46{,}93\text{ Hz}$.
- **Option 2 libre (radial, $X_B = \pm 732{,}74\text{ mm}$, 25 % vol, cycle 35)** : aligne **B–A–Centre–A–B** à $44{,}5^\circ$, donne $44{,}56\text{ MPa}$ ($0{,}528\text{ mm}$), $f_1 = 46{,}04\text{ Hz}$, mais produit 5 îlots non reliés (car `Set_Centre` à $R=60\text{ mm}$ captait ~55 % du couplage et aucun cas de torsion ne reliait le pourtour).
- **Option 2 Méthode C monobloc ($X_B = \pm 732{,}74\text{ mm}$, 32 % vol, cycle 35 — retenue finale)** : rééquilibrage `R_CENTRE = 30 mm` + cadre périphérique figé `Set_Cadre` ($56\text{ mm}$) + cas de torsion diagonale `Step_Torsion` ($\pm 5\text{ kN}$). Donne une pièce **100 % continue** (cadre + grande croix en X + colonne centrale triangulée), **$\sigma_{VM,\max}(28g) = 30{,}25\text{ MPa}$**, **$u_{\max} = 0{,}342\text{ mm}$**, **$f_1 = 59{,}27\text{ Hz} > 50\text{ Hz}$** (seuil modal atteint sans étape CAO corrective).

## 6. Pièges techniques Abaqus/Tosca retenus
- **`Step_Torsion` piloté en force uniquement** : appliquer les couples de gauchissement par **pression** ($\pm 3{,}288325\text{ MPa}$, soit $\pm 5\,000\text{ N}$/plot sur `A1/A6` vs `A3/A4`) et jamais en déplacement imposé (sous déplacement imposé, minimiser `STRAIN_ENERGY` supprime de la raideur au lieu d'en ajouter).
- **Interaction `freezeLoadRegions=ON`** : ne jamais appliquer de charge sur `Set_Design` (cela gèlerait tout le domaine optimisable) ; n'appliquer les pressions que sur des faces déjà figées (`Set_A_Diag1`, `Set_A_Diag2`).
- **Exécution avec Abaqus/CAE ouvert** : ne pas lancer `abaqus cae script=...` en parallèle lorsque `Support_Batterie_TopoOpt.cae` est ouvert dans l'interface (blocage par verrou de fichier) ; piloter la session ouverte via `abaqus-mcp-server` (`execute_script`) sans `sys.exit(0)`, et utiliser `abaqus python` pour les scripts Matplotlib/ODB.

## 7. Choix du profilé CAO 3D pour la reconstruction du treillis Option 2 Méthode C
- **Étude comparative complète** ([04_choix_profil_cao_3d.md](../abaqus/Optimisation_Topologique/notes/04_choix_profil_cao_3d.md)) : évaluation analytique (59 configurations sur 7 familles, vérifiées par quadrature 20 000 tranches et modèle EF poutre 3D) croisée avec la matrice multicritère pondérée (100 %, fabrication/interface/CATIA V5/Abaqus `S4R`).
- **Profilé retenu (n° 1 — 4,25 / 5,00 [85,0 %] à $r_{\text{ext}}=6\text{ mm}$, ou 4,20 / 5,00 [84,0 %] à $r_{\text{ext}}=8\text{ mm}$)** : **tube creux rectangulaire fermé monocellule `RHS 56 × 55 × 4,0 mm`** (matériau modèle `Al_6010_T6`, équivalent industriel extrudé **EN AW-6061-T6 / 6082-T6**).
  - **Masse totale** ($L_{\text{net}} = 10{,}983\text{ m}$ + $1{,}64\text{ kg}$ d'entretoises/goussets/soudures) : **$25{,}26\text{ kg}$** ($r_{\text{ext}}=6\text{ mm}$, face plate exacte $44{,}0\text{ mm}$, **$-37{,}5\,\%$ vs V1**) ou **$24{,}85\text{ kg}$** ($r_{\text{ext}}=8\text{ mm}$, **$-38{,}5\,\%$ vs V1**), largement sous la cible $\le 34{,}35\text{ kg}$.
  - **Performances** : $I_x = 331\,705\text{ à }341\,763\text{ mm}^4$, $J = 563\,509\text{ à }565\,866\text{ mm}^4$, $f_1 = 48{,}2\text{--}55{,}9\text{ Hz}$ ($> 50\text{ Hz}$ avec goussets d'angle/centre), $\sigma_{VM,\max} = 64{,}7\text{ MPa}$ ($n = 5{,}59$, $n_{\text{ZAT}} \approx 1{,}78\text{--}1{,}93 > 1{,}5$), $u_{\max} = 1{,}19\text{ mm} \ll 3\text{ mm}$, Classe 2 EC9 ($\beta_f = 10{,}0\text{--}11{,}0$).
  - **Avantages décisifs** : zéro conflit d'âme centrale aux 12 perçages $\varnothing 11\text{ mm}$ + **12 entretoises anti-écrasement `OD 20 / ID 11 mm`** (indispensables sous précharge M10 cl. 10.9 de $35\text{--}42\text{ kN}$), soudage MIG propre aux onglets à $44{,}5^\circ$, et maillage coque `S4R` sur surface moyenne sans singularités.
- **Alternative OEM / grande série (n° 2 — 3,80 / 5,00 [76,0 %])** : **profilé extrudé bi-chambre `2Cell 56 × 55 × 3,5 mm + âme 3,0 mm`** (EN AW-6005A-T6, $26{,}56\text{ kg}$, Classe 1 EC9 $\beta_f = 5{,}57$, optimal au flambement local et au crash latéral mais impose filière multi-chambre et dégagement local de l'âme aux 12 entretoises).
- **Variante allégée 2 sections** : cadre `RHS 56 × 55 × 3,0 mm` + croix en X et colonne `RHS 56 × 55 × 4,0 mm` $\rightarrow$ **$22{,}09\text{ kg}$ ($-45{,}3\,\%$ vs V1)** à fréquence modale $f_1$ identique.
- **Disqualification des profilés ouverts (`C`, `U`, `I/H`, `OmegaOuvert`)** : $J \approx 3\,100\text{ mm}^4$ ($\sim 155\times$ trop faible), $\sigma_{VM} > 1\,160\text{ MPa}$ sous `Step_Torsion` ($n \approx 0{,}30$) et mode de torsion à $f_2 = 33{,}0\text{ Hz} < 50\text{ Hz}$.

## 8. Validation EF 3D Abaqus (`C3D10`) du STEP CATIA V5 (`V3.0`) et plan correctif **V3.1**
- **Rapport détaillé** : [06_validation_ef_3d_abaqus.md](../abaqus/Optimisation_Topologique/notes/06_validation_ef_3d_abaqus.md) (`Job_Validation_3D`, `149 617` éléments `C3D10`, `298 936` nœuds, `896 820` équations, masse vérifiée **`24,23 kg`** soit **`-40,04 %` vs V1**).
- **Acquis confirmés en 3D** : équilibre $\sum RF \le 0{,}00013\,\%$, déplacements largement conformes ($u_{\max} = 1{,}681\text{ mm}$ sous $28g$ $X$ et $2{,}133\text{ mm}$ en combiné $\le 3{,}0\text{ mm}$), et tenue en base vérifiée sur le champ courant (`p99.9` $= 146{,}7\text{ MPa}$ en $28g$ $X$ $\rightarrow n_{p99.9} = 2{,}47$ ; `160,2 MPa` en combiné $\rightarrow n_{p99.9} = 2{,}26$).
- **Écarts identifiés honnêtement sur la V3.0 brute (sans goussets)** :
  1. **Modal ($f_1 = 34{,}04\text{ Hz} < 50\text{ Hz}$)** : la souplesse locale des parois `4,0 mm` aux jonctions non goussetées (`Set_Centre`, `B2`/`B5`), le cisaillement des tubes `56×55×4` et le bras de levier réel du CG pack (`Z = +112,002 mm`) font chuter le 1ᵉʳ mode de pompage vertical $Z$ sous $50\text{ Hz}$ (`95,7 %` de masse effective), alors que les modes 2–10 sont à `57,63–180,42 Hz`.
  2. **Pics locaux et ZAT** : un pic singulier localisé en bord d'encastrement `B2`/`B5` (`Z = -26,5 mm`) atteint `298,6 MPa` ($28g$ $X$) et `357,7 MPa` (combiné), et dépasse localement la limite ZAT (`105–114 MPa`).
  3. **Vis `B1–B6` (M10 cl. 10.9)** : tous les cas ONU R100 séparés passent (`max 0,953 <= 1,0` en `28g X` ; `0,492` en `15g Y` ; `0,101` en torsion), mais le cas enveloppe simultané `Step_Combine` dépasse `1,0` en `B1` (`1,203`) et `B6` (`1,147`).
- **Décisions pour la V3.1** :
  - Ajouter des **goussets/platines de nœuds (`4–6 mm`)** à `Set_Centre`, `B1–B6` et `A1–A6`, une **traverse médiane / entretoisement sous `Set_Centre`–`A2–A5`** ou un épaississement local `t = 5–6 mm` des bras internes afin de remonter **$f_1 > 50\text{ Hz}$** tout en restant **`<= 27–28 kg`** (très sous la cible `34,35 kg`).
  - Passer les fixations châssis `B1–B6` en **`M12 cl. 10.9`** (ratio combiné abaissé à `0,828 <= 1,0`) si la sollicitation simultanée `28g X + 15g Y` est retenue au cahier des charges.

## 9. Itération V3.1 reconstruite (`S9_Sweet_H80`, 4 renforts d'angle, `Al 6010-T6`, `M12 cl. 10.9`)
- **Rapport complet** : [07_iteration_v31_cao_validation_3d.md](../abaqus/Optimisation_Topologique/notes/07_iteration_v31_cao_validation_3d.md) (`Job_Validation_3D_V31`, `104 193` `C3D10`, `186 829` nœuds).
- **Preuve du plafond `55 mm` et refonte suivant le croquis** : 12 pré-calculs `C3D10` (`C1–C5`, `P0–P7`) ont prouvé qu'un treillis `55 mm` 100 % plein (`90,64 kg`) plafonne à `53,10 Hz` (et les treillis creux sous `34,35 kg` à `48–49 Hz`), justifiant `H = 80,0 mm` (`-38,5 %` vs V2 `130 mm`). L'audit asymptotique hybride (`S4R+C3D4`) de la 1ʳᵉ V3.1 (`H8`) ayant révélé `f1_hyb = 46,894 Hz < 50 Hz` et un pic local Combiné à `245,9 MPa`, la V3.1 a été **reconstruite (`S9_Sweet_H80`)** avec **4 contrefiches d'angle (`44 mm`)** fidèles au croquis et au treillis Tosca, `tf = 4,3 mm`, `col = 76 mm`, `w_side = 36 mm` et bossages `A R20 / B R26`.
- **Résultats V3.1 (`S9_Sweet_H80`) — 100 % conformes** :
  - **Masse** : **`31,9902 kg`** (**`-20,84 %` vs V1 `40,41 kg`**, `-2,26 kg` vs V2 `34,25 kg`, `-2,36 kg` vs V3.0), vérifiée à `+0,0028 %` entre oracle, CATIA V5 (`11 848 266 mm³`) et STEP Abaqus (`11 848 228 mm³`) ;
  - **Modal** : **$f_{1,\text{C3D10}} = 56{,}906\text{ Hz} > 50\text{ Hz}$**, asymptote Richardson $p=2$ à `52,42–55,38 Hz`, **et vérification continue hybride `S4R+C3D4` à `50,095 Hz` brut / `51,243 Hz` calibré $> 50\text{ Hz}$** ;
  - **Statique, boulonnerie & convergence maillage** : $u_{\max} = 0{,}7488\text{ mm}$ (`28g X`) et `0,8219 mm` (`Combine`) $\le 3{,}0\text{ mm}$ ; $\sigma_{\text{VM,max}} = 175{,}91\text{ MPa}$ ($n = 2{,}058$) en Choc X et `181,57 MPa` (**$n_{\text{global}} = 1{,}994 \ge 1{,}50$**) en `Step_Combine` (`p99.9 = 89,38 MPa < ZAT`, $n_{p99,9} = 4{,}05$) ; **vis `M12 cl. 10.9` `B1–B6` conformes EC3 dans tous les cas (`max = 0,7893 <= 1,0` en `Step_Combine`)**. L'étude de convergence sur 6 maillages (`20k–104k C3D10`, [08_etude_convergence_maillage_v31.md](../abaqus/Optimisation_Topologique/notes/08_etude_convergence_maillage_v31.md)) confirme des variations `M4 -> M5_Val` toutes `< 1,6 %` (`EC3 GCI = 0,28 %`).

| Version | Masse | $f_1$ modal | $u_{\max}$ Combine | $\sigma_{\max}$ Combine ($n$) | EC3 vis Combine | Conformité globale |
| :--- |---:|---:|---:|---:|---:|:---:|
| **V1** (grille initiale) | `40,41 kg` | — | `2,87 mm` *(28g X)* | `130,7 MPa` ($2{,}77$) | — | Référence |
| **V2** (grille `130 mm`) | `34,25 kg` | — | — | — | — | Référence allégée (`-15,2 %`) |
| **V3.0** (`RHS 56×55×4`) | `24,23 kg` | `34,04 Hz` *(<50)* | `2,13 mm` | `357,7 MPa` ($1{,}01$) | `1,203` (`M10`) | Diagnostique |
| **V3.1 `S9_Sweet_H80`** | **`31,99 kg`** | **`56,91 Hz`** *(`50,1–51,2` hyb.)* | **`0,82 mm`** | **`181,6 MPa` ($1{,}994$)** | **`0,789` (`M12`)** | **✅ 100 % CONFORME** |

## Journal des ajouts
- **2026-12-03** : Compilation des décisions de modélisation et des arguments clés pour l'oral.
- **2026-12-03** : Décision d'aligner colinéairement **B1–B6** sur **A1–A6** à $X = \pm 575\text{ mm}$ et mise à jour des résultats (cycle 35).
- **2026-12-04** : Adoption de l'**Option 2 radiale** ($X_B = \pm 732{,}74\text{ mm}$) et comparaison chiffrée complète Initial (`±520`) vs Option 1 (`±575`) vs Option 2 (`±732,74`).
- **2026-12-04** : Validation de la **Méthode C monobloc** sur l'Option 2 radiale (`R_CENTRE = 30 mm` + `Set_Cadre` + `Step_Torsion` + vol $\le 32\,\%$) : treillis 100 % relié, $\sigma_{VM,\max}(28g) = 30{,}25\text{ MPa}$, $u_{\max} = 0{,}342\text{ mm}$, $f_1 = 59{,}27\text{ Hz} > 50\text{ Hz}$ ; capitalisation des pièges Abaqus/Tosca et mise à jour des sections 1–4.
- **2026-12-07** : Choix final du profilé CAO 3D pour l'Option 2 Méthode C ([04_choix_profil_cao_3d.md](../abaqus/Optimisation_Topologique/notes/04_choix_profil_cao_3d.md)) : sélection du **`RHS 56 × 55 × 4,0 mm`** ($24{,}85\text{--}25{,}26\text{ kg}$, $-37{,}5\text{ à }-38{,}5\,\%$ vs V1, entretoises `OD 20 / ID 11 mm`) devant le bi-chambre `2Cell 56×55×3,5+w3,0` ($26{,}56\text{ kg}$, Classe 1 EC9), et option allégée 2 sections ($22{,}09\text{ kg}$).
- **2026-12-13** : Reconstruction CAO 3D réalisée dans CATIA V5 et documentée dans le répertoire dédié ([05_cao_3d_catia_support.md](../abaqus/Optimisation_Topologique/notes/05_cao_3d_catia_support.md)) : solide creux `RHS 56 × 55 × 4,0 mm` (`8 973 982,59 mm³`, `24,23 kg`, `-40,04 %` vs V1), export STEP `BREP_WITH_VOIDS`, captures 3D et vues en coupe `Z=0` / `X=0` ; création de [abaqus/Optimisation_Topologique/notes/INDEX.md](../abaqus/Optimisation_Topologique/notes/INDEX.md).
- **2026-12-13** : Commit Étape 1 (`b0a14d9`) puis validation EF 3D Abaqus (`C3D10`, `149 617` éléments) documentée dans [06_validation_ef_3d_abaqus.md](../abaqus/Optimisation_Topologique/notes/06_validation_ef_3d_abaqus.md) : masse `24,23 kg` et $u_{\max} \le 2{,}133\text{ mm}$ confirmés, mais $f_1 = 34{,}04\text{ Hz} < 50\text{ Hz}$, pics locaux `B2`/`B5` (`298,6`/`357,7 MPa`) et `EC3 = 1,203` en `Step_Combine` sur M10 $\rightarrow$ ajout de la Section 8 avec plan correctif **V3.1** (goussets `4–6 mm`, traverse/renforts `<= 27–28 kg`, `M12 cl. 10.9`).
- **2026-12-14** : Commit Étape 2 (`09814f0`), preuve physique du plafond `h = 55 mm` (`21` pré-calculs `C1–P7–H9`), 1ʳᵉ validation V3.1 `H8` (`b9a8710`) & convergence (`fda2d11`).
- **2026-12-16** : Audit continu hybride `S4R+C3D4` sur `H8` (`f1_hyb = 46,89 Hz < 50 Hz`), pré-dimensionnement `S0..S10` et **refonte complète de la V3.1 selon le croquis à 4 renforts d'angle (`S9_Sweet_H80`)** : reconstruction CATIA V5 (`31,9902 kg`), audit STEP, validation 3D (`104 193 C3D10`, $f_1 = 56{,}91\text{ Hz}$, hybride `50,10–51,24 Hz`, $n \ge 1{,}994$ dans tous les 5 cas, `EC3 = 0,789`), convergence 6 niveaux (< 1,6 % de variation `M4 -> M5_Val`) dans [07_iteration_v31_cao_validation_3d.md](../abaqus/Optimisation_Topologique/notes/07_iteration_v31_cao_validation_3d.md) et [08_etude_convergence_maillage_v31.md](../abaqus/Optimisation_Topologique/notes/08_etude_convergence_maillage_v31.md).

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Notes du pôle Optimisation Topologique](../abaqus/Optimisation_Topologique/notes/INDEX.md)
- [Cahier des charges et ONU R100](cahier-des-charges.md)
- [Pack batterie et fixations](pack-batterie.md)
- [Optimisation topologique](optimisation-topologique.md)
- [Choix du profilé CAO 3D](../abaqus/Optimisation_Topologique/notes/04_choix_profil_cao_3d.md)
- [Modèle CAO 3D CATIA V5](../abaqus/Optimisation_Topologique/notes/05_cao_3d_catia_support.md)
- [Validation EF 3D Abaqus (C3D10)](../abaqus/Optimisation_Topologique/notes/06_validation_ef_3d_abaqus.md)
- [Itération V3.1 (`H = 80 mm`, `M12`)](../abaqus/Optimisation_Topologique/notes/07_iteration_v31_cao_validation_3d.md)
- [Étude de convergence de maillage V3.1](../abaqus/Optimisation_Topologique/notes/08_etude_convergence_maillage_v31.md)
