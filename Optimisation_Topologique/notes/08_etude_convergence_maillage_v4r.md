# Étude de convergence de maillage 3D (`C3D10`) — Support V4 renforcée (`S9_Sweet_H80`)

**Objectif** : Démontrer l'indépendance vis-à-vis du maillage de la validation EF 3D de la **V4 renforcée reconstruite (`S9_Sweet_H80` : $H = 80\text{ mm}$, 4 renforts d'angle, $31{,}99\text{ kg}$)** en traçant l'évolution de l'ensemble des grandeurs mécaniques sur **6 niveaux de maillage `C3D10`** (de `20 371` à `104 193` éléments) complétés par l'analyse **Richardson / GCI** et la **référence continue hybride coque `S4R` + noyaux solides `C3D4`**.

---

## 1. Protocole de l'étude de convergence

- **Géométrie** : [Support_Batterie_M357_V4_Renforce.stp](../cao/Support_Batterie_M357_V4_Renforce.stp) (`11 848 228,29 mm³`, `31,9902 kg` en `Al 6010-T6`, `COG = (0,0,0)`).
- **Script reproductible** : [run_convergence_v4r.py](../validation_3d_v4r/scripts/run_convergence_v4r.py) et tracé [plot_convergence_v4r.py](../validation_3d_v4r/scripts/plot_convergence_v4r.py).
- **Gestion mémoire / disque** : les niveaux `M1` à `M4` sont résolus dans le dossier scratch avec suppression immédiate des binaires (`.odb`, `.sim`, `.res`, `.stt`) juste après extraction, puis raccordés au maillage de validation finale `M5_Val` (`Job_Validation_3D_V4R.odb`, `104 193 C3D10`, régénérable via [build_validation_3d_v4r.py](../validation_3d_v4r/scripts/build_validation_3d_v4r.py)). *Le plafond à `104 193` éléments tient compte de la capacité du poste (`7,88 Go` RAM, `~4,1 Go` libres sur `C:`), les résolutions à `126k+` saturant l'espace temporaire Lanczos.*
- **Critères d'équilibre vérifiés sur chaque niveau** : $0$ élément défaillant (`Failed = 0`) et résidu d'équilibre statique $\varepsilon_{\text{éq}} \le 0{,}00045\,\%$ sur tous les cas.

---

## 2. Tableau complet des 6 maillages (`M1` $\rightarrow$ `M5_Val`) + Référence hybride

| Niveau | Taille globale / alésage (mm) | Éléments `C3D10` | Nœuds / DDL | $h_{\text{eff}} = (V/N)^{1/3}$ | $f_1$ (Hz) | $U_{\max}$ Choc X (mm) | ALLSE Choc X ($\text{N}\cdot\text{mm}$) | $\sigma_{p99,9}$ Choc X (MPa) | $\sigma_{\max}$ Choc X (MPa) | $U_{\max}$ Combiné (mm) | EC3 max Combiné (`B1`) |
| :---: | :---: |---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`M1`** | `42,0 / 10,0` | `20 371` | `38 493` / `115k` | `8,347 mm` | `62,042` | `0,6958` | `15 230,3` | `75,27` | `120,96` | `0,7204` | `0,7856` |
| **`M2`** | `33,0 / 8,0` | `31 316` | `58 461` / `175k` | `7,233 mm` | `60,882` | `0,7013` | `15 881,9` | `72,35` | `120,11` | `0,7518` | `0,7875` |
| **`M2b`** | `28,5 / 7,0` | `43 178` | `80 259` / `241k` | `6,498 mm` | `59,349` | `0,7134` | `16 659,4` | `79,53` | `141,75` | `0,7788` | `0,7875` |
| **`M3`** | `24,5 / 6,0` | `60 614` | `111 138` / `333k` | `5,804 mm` | `58,561` | `0,7282` | `16 997,7` | `80,44` | `157,51` | `0,7911` | `0,7881` |
| **`M4`** | `21,5 / 5,0` | `90 866` | `161 769` / `485k` | `5,071 mm` | `57,334` | `0,7433` | `17 549,7` | `79,93` | `165,93` | `0,8118` | `0,7888` |
| **`M5_Val`** | `19,0 / 4,5` | **`104 193`** | **`186 829` / `560k`** | **`4,845 mm`** | **`56,906`** | **`0,7488`** | **`17 782,8`** | **`81,14`** | **`175,91`** | **`0,8219`** | **`0,7893`** |
| **Hybride `S4R+C3D4`** | `16,5` coque + `15,0` noyau | `13 641 S4R + 9 897 C3D4` | — | continu mince | **`50,095`** *(brut)* / **`51,243`** *(cal.)* | — | — | — | — | — | — |

---

## 3. Courbes de convergence générées

![Convergence globale V4 renforcée](../validation_3d_v4r/images/val3d_v4r_convergence_maillage.png)

![Convergence contraintes et EC3 V4 renforcée](../validation_3d_v4r/images/val3d_v4r_convergence_contraintes_ec3.png)

---

## 4. Analyse de variation successive & Extrapolation de Richardson / GCI

### 4.1 Variations relatives entre maillages successifs

| Transition | $|\Delta f_1 / f_1|$ | $|\Delta U_{\max,\text{ChocX}} / U|$ | $|\Delta \text{ALLSE} / \text{ALLSE}|$ | $|\Delta \sigma_{p99,9} / \sigma_{p99,9}|$ | $|\Delta \text{EC3} / \text{EC3}|$ Combine |
| :--- |---:|---:|---:|---:|---:|
| `M1` $\rightarrow$ `M2` | `1,87 %` | `0,79 %` | `4,28 %` | `3,87 %` | `0,24 %` |
| `M2` $\rightarrow$ `M2b` | `2,52 %` | `1,73 %` | `4,90 %` | `9,92 %` | `0,00 %` |
| `M2b` $\rightarrow$ `M3` | `1,33 %` | `2,07 %` | `2,03 %` | `1,15 %` | `0,08 %` |
| `M3` $\rightarrow$ `M4` | `2,10 %` | `2,07 %` | `3,25 %` | `0,65 %` | `0,09 %` |
| **`M4` $\rightarrow$ `M5_Val`** | **`0,75 %`** | **`0,74 %`** | **`1,33 %`** | **`1,52 %`** | **`0,06 %`** |

Sur la dernière transition **`M4` $\rightarrow$ `M5_Val`**, **toutes les grandeurs critiques ont une variation inférieure à `1,6 %`** (`EC3 = 0,063 %`, $U_{\max} = 0{,}74\,\%$, $f_1 = 0{,}75\,\%$, `ALLSE` $= 1{,}33\,\%$, $\sigma_{p99,9} = 1{,}52\,\%$).

### 4.2 Asymptotes de Richardson ($p=2$ théorique `C3D10`) et GCI (`M4` $\rightarrow$ `M5_Val`)

| Grandeur | Valeur `M5_Val` | Asymptote Richardson $p=2$ (`seed`) | $\text{GCI}_{\text{fin}}$ (`seed`) | Asymptote Richardson $p=2$ ($h_{\text{eff}}$) | Fit linéaire en `seed` ($\phi_0$) | Conclusion ingénierie |
| :--- |---:|---:|---:|---:|---:| :--- |
| **`EC3 M12` Combine** | `0,7893` | **`0,7911`** | **`0,28 %`** | `0,7945` | `0,7920` | **Convergée (`< 0,3 %`), marge `21 %` sous `1,000`** |
| **$\sigma_{\text{VM},p99,9}$ Choc X** | `81,14 MPa` | **`85,49 MPa`** | `6,69 %` | `93,90 MPa` | `87,18 MPa` | **Largement sous ZAT `105–114 MPa` et $\sigma_{\text{adm}} = 241,3\text{ MPa}$** |
| **$U_{\max}$ Choc X** | `0,7488 mm` | **`0,7684 mm`** | `3,27 %` | `0,8064 mm` | `0,7908 mm` | **Convergée, `4×` sous la limite `3,00 mm`** |
| **$U_{\max}$ Combine** | `0,8219 mm` | **`0,8579 mm`** | `5,48 %` | `0,9277 mm` | `0,9051 mm` | **Convergée, `> 3,3×` sous `3,00 mm`** |
| **`ALLSE` Choc X** | `17 782,8` | `18 614,1` | `5,84 %` | `20 224,8` | `19 910,7` | Stabilité énergétique confirmée |
| **$f_1$ (`Step_Modal`)** | **`56,906 Hz`** | **`55,38 Hz`** | **`3,35 %`** | **`52,42 Hz`** | **`52,62 Hz`** | **Toutes les asymptotes `C3D10` $> 50\text{ Hz}$ ET hybride continue $50{,}10\text{--}51{,}24\text{ Hz} > 50\text{ Hz}$** |

---

## 5. Synthèse & différence décisive par rapport à l'ancienne `V4 renforcée H8`

1. **Pourquoi `S9_Sweet_H80` résout définitivement le doute asymptotique** : sur l'ancienne `V4 renforcée H8`, l'extrapolation de $f_1$ retombait à `47,7–49,5 Hz` et le contrôle hybride continu `S4R + C3D4` confirmait `46,894 Hz < 50 Hz`. Grâce à l'ajout des **4 contrefiches d'angle (`44 mm`)** fidèles au croquis et au passage à **`tf = 4,3 mm` / `col = 76 mm`**, **toutes** les estimations asymptotiques de `S9_Sweet_H80` — Richardson $p=2$ (`52,42–55,38 Hz`), extrapolation linéaire (`52,62 Hz`) **et** modèle continu hybride coque+noyaux (`50,095 Hz` brut / `51,243 Hz` calibré) — restent **strictement au-dessus du seuil ONU R100 de `50,0 Hz`**.
2. **Contraintes pic vs champ courant** : $\sigma_{\text{VM,max}}$ local (`175,9 MPa` en Choc X, `181,6 MPa` en Combiné) reste localisé sur l'arête vive non congée en face inférieure (`Z = -38,92 mm`) et conserve un facteur de sécurité $n_{\text{global}} = 1{,}994 \ge 1{,}50$ même sans congés de raccordement. Le champ courant à `99,9 %` reste à `81,1–89,4 MPa` ($n_{p99,9} \ge 4{,}05$).

**Données complètes JSON** : [convergence_v4r_results.json](../validation_3d_v4r/resultats/convergence_v4r_results.json).
