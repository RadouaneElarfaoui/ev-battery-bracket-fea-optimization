# Support de Batterie EV (330 kg) — Conception CAO, Simulation EF & Optimisation Topologique

> Projet d’ingénierie mécanique (**Module M357 — ENSA Fès, USMBA**) : étude complète, conception paramétrée, dimensionnement multi-physique conforme au règlement **ONU R100 (Annexe 9C)**, optimisation topologique et validation **Eurocode 3** d’un châssis support sous-plancher pour pack batterie de **330 kg** en **Aluminium 6010-T6**.

`CATIA V5` · `Abaqus/CAE (C3D10 / S4R+C3D4)` · `Tosca Topology Optimization` · `Ansys Granta Selector` · `Eurocode 3` · `ONU R100` · `LaTeX` · `Python`

---

## Résultats clés — Solution finale validée (`V4 renforcée · S9_Sweet_H80`)

| Indicateur clé | Valeur retenue (`V4 renforcée`) | Objectif / Critère | Gain vs référence grille `V3` (`45,50 kg`) |
| :--- | :---: | :---: | :---: |
| **Masse du support** | **`31,99 kg`** | Allègement $\ge 15\,\%$ | **`-29,7 %`** (`-13,51 kg` vs V3 · `-20,8 %` vs V1) |
| **Hauteur totale ($H$)** | **`80 mm`** | Compacité sous-plancher | **`-38,5 %`** (`80 mm` vs `130 mm`) |
| **Contrainte $\sigma_{\text{VM,max}}$ (cas combiné)** | **`181,57 MPa`** *(nominal $P_{99,9} = 89,38\text{ MPa}$)* | $\sigma_{\text{adm}} = 241,33\text{ MPa}$ | **`-10,9 %`** |
| **Coefficient de sécurité statique ($n$)** | **`1,99`** | $n = R_e / \sigma_{\text{VM,max}} \ge 1,50$ | **`+11,8 %` de marge** |
| **Déplacement maximal ($u_{\max}$)** | **`0,822 mm`** | $u_{\max} \le 3,0\text{ mm}$ | **`-48,5 %`** |
| **1ʳᵉ fréquence propre ($f_1$)** | **`56,91 Hz`** *(hybride `S4R+C3D4` : `50,10–51,24 Hz`)* | $f_1 > 50,0\text{ Hz}$ | Conforme ($+13,8\,\%$ vs seuil) |
| **Boulonnerie châssis `B1–B6` (M12 cl. 10.9)** | **`EC3 = 0,789`** *(attaches batterie `A1–A6` M10 : $n = 1,64$)* | $\text{EC3} \le 1,00$ | **+21,1 % de marge** |

---

## Cahier des charges & méthodologie

- **Pack batterie simplifié** : $1\,450 \times 1\,259 \times 169\text{ mm}$, masse **$330\text{ kg}$** ($I_{11}=44\,380$, $I_{22}=58\,600$, $I_{33}=101\,400\text{ t}\cdot\text{mm}^2$).
- **Interfaces mécaniques** : 6 attaches batterie↔support (**A1–A6**, vis M10 cl. 10.9) et 6 ancrages support↔châssis (**B1–B6**, requalifiés en M12 cl. 10.9 sur `V4 renforcée`).
- **Sélection matériau (Granta Selector + QFD)** : criblage d’Ashby de **387 matériaux** à **30 alliages d’aluminium corroyés**, puis classement multicritère QFD (#1 : **Aluminium 6010-T6**, $91{,}67/100$, $E = 69\,000\text{ MPa}$, $\nu = 0{,}33$, $\rho = 2\,700\text{ kg/m}^3$, $R_e = 362\text{ MPa}$).
- **Cas de charge (ONU R100 Annexe 9C + torsion)** :
  - Poids propre : $1g$ selon $-Z$ ($9\,810\text{ mm/s}^2$)
  - Choc longitudinal : $\pm 28g$ selon $X$ ($274\,680\text{ mm/s}^2$)
  - Choc transversal : $\pm 15g$ selon $Y$ ($147\,150\text{ mm/s}^2$)
  - Torsion diagonale ($\pm 5\,000\text{ N}$) & cas combiné ($1g + 28g\,X + 15g\,Y$)

---

## Évolution comparative des architectures (`V1` → `V4 renforcée`)

| Architecture | Hauteur | Masse (kg) | $\sigma_{\text{VM,max}}$ combiné | Facteur $n$ ($\ge 1,5$) | $u_{\max}$ ($\le 3,0\text{ mm}$) | $f_1$ ($> 50\text{ Hz}$) | Statut |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **V1** — Origine (SolidWorks) | $55\text{ mm}$ | $40,41$ | $160,04\text{ MPa}$ | $2,26$ | $3,364\text{ mm}$ | $39,05\text{ Hz}$ | Non conforme ($f_1$, $u_{\max}$) |
| **V2** — Grille allégée | $130\text{ mm}$ | $34,25$ | $238,38\text{ MPa}$ | $1,52$ | $1,851\text{ mm}$ | $51,84\text{ Hz}$ | Marge insuffisante *(pic Viewer $432\text{ MPa}$)* |
| **V3** — Parois renforcées | $130\text{ mm}$ | $45,50$ | $203,77\text{ MPa}$ | $1,78$ | $1,595\text{ mm}$ | $58,00\text{ Hz}$ | Conforme *(référence grille)* |
| **V4** — Topo initiale (`RHS 56×55×4,0`) | $55\text{ mm}$ | $24,23$ | $357,72\text{ MPa}$ | $1,01$ | $2,133\text{ mm}$ | $34,04\text{ Hz}$ | Non conforme ($f_1$, $n$, $\text{EC3} = 1,203$) |
| **`V4 renforcée` (`S9_Sweet_H80`)** | **$80\text{ mm}$** | **`31,99`** | **`181,57 MPa`** | **`1,99`** | **`0,822 mm`** | **`56,91 Hz`** | **Validée (`EC3 = 0,789` en M12 cl. 10.9)** |

---

## Aperçu visuel — Optimisation topologique & validation 3D (`V4 renforcée`)

<table>
  <tr>
    <td align="center" width="50%">
      <img src="Optimisation_Topologique/images/etape8b_resultat_treillis_filtre.png" alt="Treillis topologique filtré sous Abaqus/Tosca" />
      <br /><sub><b>Optimisation topologique 2.5D (Abaqus/Tosca)</b> — Treillis filtré (<i>f</i><sub>1</sub> = 59,27 Hz)</sub>
    </td>
    <td align="center" width="50%">
      <img src="Optimisation_Topologique/validation_3d_v4r/images/val3d_v4r_vonmises_chocX.png" alt="Contrainte de von Mises V4 renforcée sous choc 28g" />
      <br /><sub><b>Validation 3D C3D10 (V4 renforcée)</b> — Von Mises sous choc longitudinal 28g (175,91 MPa)</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="Optimisation_Topologique/validation_3d_v4r/images/val3d_v4r_mode1.png" alt="Premier mode propre V4 renforcée" />
      <br /><sub><b>Analyse modale (Lanczos)</b> — 1<sup>er</sup> mode propre de V4 renforcée à <b>56,91 Hz</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="Optimisation_Topologique/validation_3d_v4r/images/val3d_v4r_convergence_maillage.png" alt="Courbes de convergence de maillage sur 6 niveaux" />
      <br /><sub><b>Convergence maillage C3D10 (42 → 19 mm)</b> — Écart &lt; 0,75 % entre niveaux 5 et 6</sub>
    </td>
  </tr>
</table>

---

## Livrables principaux

- **Rapport technique complet (74 pages, LaTeX)** : [Rapports/Rapport final/rapport-final.pdf](Rapports/Rapport%20final/rapport-final.pdf) · [Sources LaTeX](Rapports/Rapport%20final/rapport_latex/)
- **Présentation finale de soutenance (38 diapositives)** : [Presentation/Presentation_Finale/ppt_finale_de_support_v3_7min.pptx](Presentation/Presentation_Finale/ppt_finale_de_support_v3_7min.pptx)
- **Vidéo de présentation** : [Presentation/Presentation_Finale/Video_Finale_Support_Batterie.mp4](Presentation/Presentation_Finale/Video_Finale_Support_Batterie.mp4)
- **Campagne complète d’optimisation topologique & validation 3D** : [Optimisation_Topologique/](Optimisation_Topologique/) ([index des notes](Optimisation_Topologique/notes/INDEX.md))
- **Rapports complémentaires** : [Choix des matériaux (Granta / QFD)](Rapports/Cadrage%20et%20Choix%20Materiaux/Rapport_complet_choix_materiaux_CP.pdf) · [Cadrage M357](Rapports/Cadrage%20et%20Choix%20Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf)

---

## Ma contribution au sein de l’équipe (Radouane Elarfaoui)

1. **Optimisation topologique 2.5D (Abaqus/Tosca)** : mise en place du modèle paramétré en Python, formulation monobloc (cadre figé + contrainte modale et torsion), extraction des chemins d’efforts radiaux (`f1 = 59,27 Hz`) et automatisation complète des études dans [Optimisation_Topologique/scripts/](Optimisation_Topologique/scripts/).
2. **Reconception CAO CATIA V5 (`V4` & `V4 renforcée`)** : reconstruction d’architectures industrialisables depuis le treillis topologique (`V4` à `24,23 kg`, puis `V4 renforcée S9_Sweet_H80` à `31,99 kg`, hauteur `80 mm`, ancrages d’angle repositionnés en alignement radial `X_B = ±732,74 mm`).
3. **Validation EF 3D `C3D10` & étude de convergence** : simulation complète sur 5 cas de charge + analyse modale, convergence maillage sur 6 raffinements (`42 → 19 mm`, `104 193` éléments / `560 487` ddl), extrapolation de Richardson et contre-vérification hybride coque/solide (`S4R+C3D4`).
4. **Dimensionnement normatif des fixations (Eurocode 3)** : qualification en cisaillement + traction combinés des attaches A1–A6 (`M10 cl. 10.9`) et requalification des ancrages châssis B1–B6 de M10 (`EC3 = 1,203`, surcharge sur V4) vers **M12 cl. 10.9** (`EC3 = 0,789`, +21,1 % de marge sur `V4 renforcée`) avec contrôle des zones affectées thermiquement (ZAT/HAZ).
5. **Documentation scientifique & soutenance** : rédaction et compilation du rapport final LaTeX (74 pages) et refonte des diapositives d’optimisation topologique, validation 3D et boulonnerie Eurocode 3.

---

## Équipe & Attribution

Projet réalisé dans le cadre du **Module M357** à l’**ENSA Fès (Université Sidi Mohamed Ben Abdellah)** sous l’encadrement de **Pr. Fatima Ezzahra Fekak**.

| Membre (Équipe n° 3) | Rôle & contributions principales |
| :--- | :--- |
| **Farid El Abisisi** | Chef de projet, cadrage & norme ONU R100, conceptions/simulations grilles **V1–V3**, analyse vibratoire & présentation initiale |
| **Radouane Elarfaoui** | Optimisation topologique (Tosca), CAO & validation EF 3D **V4 / V4 renforcée**, convergence 6 niveaux, boulonnerie Eurocode 3, rapport LaTeX |
| **Arkhis M’hammed** | CAO paramétrée, suivi matériau **Al 6010-T6** (Granta / QFD) & assemblage |

> **Transparence Git :** ce dépôt portfolio conserve l’intégralité de l’historique Git du projet d’équipe d’origine ([Arkspace659/Abaqus_Project_Support](https://github.com/Arkspace659/Abaqus_Project_Support)) avec l’ensemble des commits de l’équipe.

---

## Structure du dépôt & reproductibilité

```text
├── V1_Origine_55mm/                # Architecture V1 d'origine (55 mm, CAO & Abaqus)
├── V2_Grille_130mm/                # Architecture grille allégée V2 (130 mm)
├── V3_Parois_Renforcees_130mm/     # Architecture grille renforcée V3 (130 mm) & convergences
├── Optimisation_Topologique/       # Campagne Tosca, CAO CATIA V4/V4r, scripts & validation 3D C3D10
│   ├── cao/                        # Fichiers CATPart & STEP V4 (24,23 kg) / V4 renforcée (31,99 kg)
│   ├── scripts/                    # Scripts Python Abaqus/Tosca & post-traitement
│   ├── validation_3d_v4/           # Modèle et résultats EF 3D V4
│   ├── validation_3d_v4r/          # Modèle, convergence 6 niveaux et résultats EF 3D V4 renforcée
│   └── notes/                      # Documentation technique détaillée (notes 00 à 08)
├── Elements_Communs_CAO/           # Plans multi-versions et boulonnerie SolidWorks
├── Rapports/                       # Rapport final (PDF, DOCX, LaTeX), choix matériau & méthodologie
├── Presentation/                   # Supports de soutenance (v3 7 min, PDF, vidéo)
└── source projet/                  # Archives brutes Granta (.ces), QFD, cadrage et CAO initiale
```

Pour régénérer localement les modèles d’optimisation topologique sous Abaqus/CAE :

```bash
cd Optimisation_Topologique/modele
abaqus cae noGUI=../scripts/build_model.py
abaqus job=Job_Baseline cpus=2 interactive
abaqus cae noGUI=../scripts/setup_optimization.py
abaqus optimization task=OptProcess_Support job=OptProcess_Support cpus=2 interactive
```
