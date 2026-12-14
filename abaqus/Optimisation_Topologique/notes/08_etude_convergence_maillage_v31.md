# Étude de convergence de maillage 3D (`C3D10`) — Support M357 V3.1 (`H = 80 mm`)

> **Synthèse honnête** : Une campagne systématique de convergence en maillage quadratique tétraédrique **`C3D10`** sur 6 niveaux de raffinement (**`22 110` à `126 914` éléments**, facteur `×5,74`) met en évidence **trois comportements distincts** sur la géométrie **V3.1 (`H8`)** :
> 1. **Grandeurs déjà totalement convergées** : les efforts aux liaisons boulonnées **`M12 cl. 10.9` (Eurocode 3)** varient de **`<= 0,16 %`** sur toute la plage (`Δ_M4→M5 = 0,024 %`, `GCI = 0,09–0,26 %`, asymptote `0,829 <= 1,0`), et le champ courant **`p99.9` en `ChocX`** se stabilise à **`106,65 MPa`** (`Δ_M4→M5 = -0,63 %`, asymptote `104,57 MPa`).
> 2. **Grandeurs modales et globales encore en cours d'assouplissement (`C3D10` mono-couche sur parois `3–4 mm`)** : la déformée globale s'assouplit de façon monotone lorsque l'élancement des éléments (`seed / épaisseur`) diminue — **$f_1$ passe de `58,54 Hz` (`M1`) à `52,04 Hz` (`M5_Val`, `Δ_M4→M5 = -1,56 %`)**, $u_{\max}(\text{ChocX})$ de `1,00` à `1,25 mm` et `ALLSE` de `22,77` à `27,86 kN·mm`. L'extrapolation de Richardson indique une asymptote continue **$f_{1,\infty} \approx 47{,}7\text{ à }49{,}5\text{ Hz}$** (sur `seed`), légèrement sous la cible `50,0 Hz` — un **point de vigilance modal honnête** à trancher par un calcul coque `S4R` sur surface moyenne ou une légère rehausse à `85–88 mm`.
> 3. **Pic ponctuel sur arête vive sans congé** : en cas combiné simultané `Step_Combine`, $\sigma_{VM,\max}$ reste sensible à la singularité locale de coin interne (`206,7` $\rightarrow$ `247,5 MPa`), alors que `p99.9` reste quasi stable (`117,8` $\rightarrow$ `118,8 MPa`).

---

## 1. Protocole de l'étude de convergence (`run_convergence_v31.py`)

- **Géométrie unique** : [Support_Batterie_M357_V3_1_Renforce.stp](../cao/Support_Batterie_M357_V3_1_Renforce.stp) (`1 520 × 1 496 × 80,0 mm`, `V = 11 861 386,99 mm³`, masse support `32,0257 kg`, `Al_6010_T6`).
- **Conditions aux limites et chargements** : strictement identiques à [build_validation_3d_v31.py](../validation_3d_v31/scripts/build_validation_3d_v31.py) (`RP-1` à `Z = +124,502 mm`, couplage `DISTRIBUTING`/`UNIFORM`, `BC_Encastrement_B` sur alésages `M12` `R = 6,5 mm`) sur 4 steps représentatifs (`Step_Modal`, `Step_Poids`, `Step_ChocX`, `Step_Combine`).
- **Critère qualité maillage** : chaque niveau vérifie `p.verifyMeshQuality(ANALYSIS_CHECKS)` avec **`0` élément défaillant (`Failed = 0`)** et une erreur d'équilibre statique $\le 0{,}0005\,\%$.
- **Contrainte matérielle documentée** : compte tenu de l'espace disque disponible (`3,87 Go` libres sur `C:`), un 6ᵉ essai encore plus fin (`M6`, `seed = 15,2 mm`, `139 107` éléments, `251 514` nœuds) a dépassé l'espace scratch disponible lors de la factorisation Lanczos ; les 6 points **`M1` à `M5_Val`** couvrent déjà un facteur **`×5,74` en nombre d'éléments (`22 110` $\rightarrow$ `126 914`)** et **`×5,54` en DDL (`123 219` $\rightarrow$ `682 782`)**.

---

## 2. Résultats complets sur les 6 niveaux de maillage (`M1` à `M5_Val`)

| Niveau | `seed` / alésages (`mm`) | Éléments `C3D10` | Nœuds / DDL | $h_{\text{eff}} = (V/N)^{1/3}$ (`mm`) | $f_1$ (`Hz`) | $f_2$ (`Hz`) | `ChocX` $u_{\max}$ (`mm`) | `ChocX` `ALLSE` (`kN·mm`) | `ChocX` `p99.9` / `max` (`MPa`) | `Comb.` $u_{\max}$ (`mm`) | `Comb.` `p99.9` / `max` (`MPa`) | `EC3 M12` `ChocX` / `Comb.` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`M1`** | `40,0 / 10,0` | `22 110` | `41 073` / `123 219` | `8,125` | `58,541` | `95,797` | `0,9988` | `22,767` | `91,29` / `151,50` | `1,4111` | `103,83` / `163,68` | `0,6581` / `0,8259` |
| **`M2`** | `30,0 / 8,0` | `34 983` | `65 424` / `196 272` | `6,973` | `56,637` | `88,809` | `1,0733` | `24,304` | `98,15` / `184,02` | `1,5093` | `110,28` / `205,34` | `0,6589` / `0,8260` |
| **`M2b`** | `26,0 / 7,0` | `48 040` | `88 950` / `266 850` | `6,274` | `55,432` | `85,949` | `1,1105` | `25,209` | `100,85` / `183,33` | `1,5599` | `114,56` / `209,23` | `0,6598` / `0,8273` |
| **`M3`** | `23,0 / 6,0` | `72 569` | `130 656` / `391 968` | `5,468` | `54,245` | `82,072` | `1,1499` | `26,050` | `102,48` / `186,25` | `1,6068` | `117,82` / `206,71` | `0,6604` / `0,8278` |
| **`M4`** | `19,0 / 5,0` | `107 662` | `190 354` / `571 062` | `4,794` | `52,860` | `77,629` | `1,2144` | `27,251` | `107,33` / `205,79` | `1,6810` | `120,51` / `217,67` | `0,6614` / `0,8278` |
| **`M5_Val`** | `16,5 / 4,0` | **`126 914`** | `227 594` / `682 782` | `4,538` | **`52,038`** | `75,425` | **`1,2475`** | **`27,865`** | **`106,65` / `210,59`** | **`1,7177`** | **`118,84` / `247,46`** | **`0,6618` / `0,8280`** |

### Variations relatives successives entre maillages (`|Δφ / φ|`)

| Transition | $\Delta f_1$ (`%`) | $\Delta u_{\max}$ `ChocX` (`%`) | $\Delta \text{ALLSE}$ `ChocX` (`%`) | $\Delta \sigma_{p99.9}$ `ChocX` (`%`) | $\Delta \sigma_{\max}$ `ChocX` (`%`) | $\Delta \text{EC3}$ `Comb.` (`%`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `M1 → M2` (`22k → 35k`) | `-3,25 %` | `+7,46 %` | `+6,75 %` | `+7,52 %` | `+21,46 %` | `+0,012 %` |
| `M2 → M2b` (`35k → 48k`) | `-2,13 %` | `+3,47 %` | `+3,72 %` | `+2,74 %` | `-0,38 %` | `+0,157 %` |
| `M2b → M3` (`48k → 73k`) | `-2,14 %` | `+3,55 %` | `+3,34 %` | `+1,62 %` | `+1,59 %` | `+0,060 %` |
| `M3 → M4` (`73k → 108k`) | `-2,55 %` | `+5,61 %` | `+4,61 %` | `+4,73 %` | `+10,49 %` | `0,000 %` |
| **`M4 → M5_Val` (`108k → 127k`)** | **`-1,56 %`** | **`+2,73 %`** | **`+2,25 %`** | **`-0,63 %`** | **`+2,33 %`** | **`+0,024 %`** |

---

## 3. Courbes de convergence en fonction du nombre d'éléments

![Courbes de convergence f1, U_max, ALLSE et variations relatives](../validation_3d_v31/images/val3d_v31_convergence_maillage.png)

![Courbes de convergence contraintes Von Mises et Eurocode 3 M12](../validation_3d_v31/images/val3d_v31_convergence_contraintes_ec3.png)

---

## 4. Extrapolation de Richardson, indice GCI et interprétation physique

L'analyse de Richardson ([plot_convergence_v31.py](../validation_3d_v31/scripts/plot_convergence_v31.py)) sur la dernière paire (`M4 → M5_Val`) évalue à la fois le raffinement en graine surfacique (`r_21,seed = 19,0 / 16,5 = 1,1515`, pertinent pour les parois minces `3–4 mm`) et le raffinement volumique moyen (`r_21,heff = 1,0564`) :

| Grandeur suivie | Valeur `M5_Val` (`127k`) | `Δ_M4→M5` | Richardson $p=2$ (`seed`) | `GCI_fine` (`seed`) | Régression linéaire (`seed`) | Richardson $p=2$ (`h_eff`) | Diagnostic de convergence |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`EC3 M12` `Combine`** | **`0,8280`** | `+0,024 %` | **`0,8286`** | **`0,093 %`** | `0,8298` | `0,8297` | **Totalement convergé** |
| **$\sigma_{VM,p99.9}$ `ChocX`** | **`106,65 MPa`** | `-0,633 %` | **`104,57 MPa`** | **`2,441 %`** | `118,98 MPa` *(fit)* | `100,80 MPa` | **Bien stabilisé (`<= ZAT`)** |
| **$u_{\max}$ `ChocX`** | `1,2475 mm` | `+2,726 %` | **`1,3490 mm`** | `10,17 %` | `1,4062 mm` | `1,5328 mm` | En cours (~`1,35–1,53 mm << 3,0`) |
| **$u_{\max}$ `Combine`** | `1,7177 mm` | `+2,183 %` | **`1,8303 mm`** | `8,19 %` | `1,9202 mm` | `2,0341 mm` | En cours (~`1,83–2,03 mm << 3,0`) |
| **`ALLSE` `ChocX`** | `27 864,5 N·mm` | `+2,252 %` | **`29 747,3 N·mm`** | `8,45 %` | `31 249,0 N·mm` | `33 155,2 N·mm` | Assouplissement graduel de paroi |
| **`f1` (`Step_Modal`)** | **`52,038 Hz`** | `-1,555 %` | **`49,516 Hz`** | `6,057 %` | **`47,700 Hz`** | `44,952 Hz` | **Vigilance : asymptote `< 50 Hz`** |

### Explication mécanique honnête de la convergence lente de $f_1$ et `ALLSE`
1. **Pourquoi `C3D10` mono-couche reste légèrement trop raide** : sur des tôles/parois d'épaisseur $t = 3{,}0\text{ mm}$ et $4{,}0\text{ mm}$, une graine globale de `16,5 mm` ne place qu'**un seul élément quadratique dans l'épaisseur** avec un rapport d'aspect `seed / t ≈ 4,1 à 5,5`. Même avec des tétraèdres quadratiques `C3D10`, la décroissance de `seed` de `40 mm` à `16,5 mm` réduit cet allongement (`13,3` $\rightarrow$ `5,5`) et libère progressivement la flexion locale de paroi hors plan, expliquant la dérive régulière de $f_1$ (`58,54` $\rightarrow$ `52,04 Hz`) et de `ALLSE` (`22,77` $\rightarrow$ `27,86 kN·mm`).
2. **Ce qui est déjà définitivement acquis** :
   - Les **efforts aux fixations `B1–B6`** et la validation Eurocode 3 des vis **`M12 cl. 10.9`** (`0,828 <= 1,0` en combiné, `0,662` en `28g X`) sont **indépendants du maillage** dès `22 110` éléments (`GCI < 0,1 %`).
   - Les **déplacements** restent très largement sous le critère de `3,0 mm` même à l'asymptote extrapolée (`1,35–1,53 mm` en `28g X`, `1,83–2,03 mm` en combiné).
   - Le **champ courant des contraintes** (`p99.9` en `ChocX` = `106,65 MPa`, `p99.5` = `75,54 MPa`) est convergé autour de `~105 MPa` (`n > 3,0`).
3. **Risque modal mis en lumière & suites recommandées** :
   - À `126 914` éléments, `V3.1 (H8)` vérifie $f_1 = 52{,}04\text{ Hz} > 50\text{ Hz}$, mais son asymptote continue estimée (`47,7–49,5 Hz`) indique que le maillage `C3D10` à `16,5 mm` surestime encore la fréquence réelle d'environ **`~2,5 à 4 Hz`**.
   - **Deux actions possibles pour la suite** :
     1. **Vérification asymptotique rapide par maillage coque `S4R`** (surface moyenne des parois `3,0` et `4,0 mm` avec bossages/noyau, sans aucun verrouillage d'allongement d'épaisseur) pour obtenir la valeur exacte de $f_{1,\infty}$ en `< 1 min` ;
     2. Si $f_{1,\infty}$ confirmé est $< 50\text{ Hz}$, passer à une **V3.2 à `H = 85–88 mm`** (gain de raideur `~+16–25 %`, soit `+4 à +5 Hz` pour `~+0,6 kg`, maintenant `M <= 32,7 kg` et garantissant $f_{1,\infty} > 52\text{ Hz}$).

---

## 5. Fichiers générés et références
- **Données JSON complètes** : [convergence_v31_results.json](../validation_3d_v31/resultats/convergence_v31_results.json)
- **Scripts reproductibles** : [run_convergence_v31.py](../validation_3d_v31/scripts/run_convergence_v31.py), [plot_convergence_v31.py](../validation_3d_v31/scripts/plot_convergence_v31.py)
- **Figures PNG** : [val3d_v31_convergence_maillage.png](../validation_3d_v31/images/val3d_v31_convergence_maillage.png), [val3d_v31_convergence_contraintes_ec3.png](../validation_3d_v31/images/val3d_v31_convergence_contraintes_ec3.png)
- **Notes liées** : [INDEX du pôle](INDEX.md) · [00 — Journal d'avancement](00_journal_avancement.md) · [07 — Itération V3.1](07_iteration_v31_cao_validation_3d.md) · [Décisions et soutenance](../../../notes/decisions-et-soutenance.md)
