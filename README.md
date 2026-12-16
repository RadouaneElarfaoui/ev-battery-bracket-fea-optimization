# Projet M357 — Support de Batterie de Véhicule Électrique (`projet-support-batterie-ev`)

Étude, dimensionnement, choix des matériaux, CAO et optimisation mécanique du **support sous-plancher de pack batterie (330 kg)** pour véhicule électrique (Module **M357 · Sujet n° 3 · Équipe n° 3**).

> **Travail en équipe & Git :** avant toute synchronisation (`pull`, `push`, `merge`), consultez obligatoirement [CONTRIBUTING.md](CONTRIBUTING.md) et [agent.md](agent.md).

## Équipe & rôles (RACI)

| Membre | Rôle principal | Rôle secondaire |
| :--- | :--- | :--- |
| **Farid El Abisisi** | Chef de projet, cadrage & analyse vibratoire | Coordination norme |
| **Radouane Elarfaoui** | Calculs analytiques & éléments finis (Abaqus) | Essais de convergence, fixations |
| **Arkhis M'hammed** | CAO paramétrée & variantes géométriques | Suivi matériau 6010-T6 & assemblage |

---

## Cahier des charges mécanique

- **Matériau retenu** : Aluminium **6010-T6** ($E = 69\,000\text{ MPa}$, $\nu = 0{,}33$, $\rho = 2\,700\text{ kg/m}^3$, $R_e = 362\text{ MPa}$).
- **Encombrement support** : $1\,600 \times 1\,575 \times 55\text{ mm}$ ; pack batterie simplifié : $1\,450 \times 1\,259 \times 169\text{ mm}$ ($330\text{ kg}$).
- **Interfaces** : 6 attaches batterie↔support (**A1–A6**) et 6 attaches support↔châssis (**B1–B6**).
- **Sollicitations (ONU R100 Annexe 9C / 9A)** :
  - Poids propre : $1g$ selon $-Z$ ($9\,810\text{ mm/s}^2$)
  - Choc longitudinal : $\pm 28g$ selon $X$ ($274\,680\text{ mm/s}^2$)
  - Choc transversal : $\pm 15g$ selon $Y$ ($147\,150\text{ mm/s}^2$)
- **Critères de validation** :
  - Coefficient de sécurité statique équivalent : $n = R_e / \sigma_{VM,\max} \ge 1{,}5$ ($\sigma_{adm} = 241{,}3\text{ MPa}$)
  - Déplacement relatif cible : $u_{rel} \le 3\text{ mm}$
  - 1ʳᵉ fréquence propre : $f_1 > 50\text{ Hz}$
  - Gain de masse visé entre V0 et la meilleure architecture : $\ge 15\,\%$

---

## Structure du dépôt (organisée par pôle et par version)

```text
projet-support-batterie-ev/
├── CAO/                                         # Fichiers CAO classés par type et version
│   ├── 01_Modeles_STEP_V1_V2_V3/                # Modèles STEP de V1, V2, V3
│   ├── 02_SolidWorks_Modeles_et_Plans/          # Pièces .SLDPRT et mises en plan .SLDDRW
│   ├── 03_Plans_Techniques_DXF_PDF/             # Plans techniques DXF et PDF (V1, V2, V3)
│   └── 04_CATIA_V31_Renforcee_H90/              # CATPart, STEP et pack CATIA/Abaqus V3.1 H=90 mm
├── Simulations/                                 # Simulations Abaqus (.cae & .odb) par version
│   ├── V1_Simulation_Initiale/                  # V1 : simulation initiale (dimensions d'origine — Farid El Abisisi)
│   ├── V2_Structure_Renforcee_Grille_130mm/     # V2 : structure renforcée, grille 130 mm (Farid El Abisisi)
│   └── V3_Structure_Renforcee_130mm/            # V3 : parois renforcées 130 mm + études de convergence (Farid El Abisisi)
├── Optimisation_Topologique/                    # Optimisation topologique, CAO CATIA & validation 3D (Radouane Elarfaoui)
│   ├── cao/                                     # CATIA V5 (.CATPart), STEP V3.0 (24,23 kg) & V3.1 S9_Sweet_H80 (31,99 kg)
│   ├── modele/                                  # Support_Batterie_TopoOpt.cae & OptProcess_Support.par
│   ├── scripts/                                 # Scripts Python reproductibles (build, Tosca, extraction, rendus)
│   ├── images/                                  # Captures Abaqus/CAE & courbes de convergence
│   ├── resultats/                               # JSON & CSV extraits
│   ├── validation_3d/                           # Validation EF 3D C3D10 de la V3.0
│   ├── validation_3d_v31/                       # Validation EF 3D C3D10 & convergence 6 niveaux V3.1 (S9_Sweet_H80)
│   └── notes/                                   # Notes complètes (00 à 08 + INDEX.md)
├── notes/                                       # Base mémoire globale interconnectée (.md)
├── Rapports/                                    # Rapports, soutenance, guides et captures organisés
│   ├── 01 - Rapport final/                      # Rapport final DOCX / PDF et trame
│   ├── 02 - Soutenance/                         # Presentation_Finale/, Version 38 diapositives/, Complements/
│   ├── 03 - Conception et fabrication/          # Notes RDM, groupes G1-G7, boulonnerie, fabrication V3.1
│   ├── 04 - Guides et Methodologie Abaqus/      # Guides Abaqus, procédures P1/P2, synthèses et restauration LFS
│   ├── 05 - Cadrage et Choix Materiaux/         # Cadrage sujet 3, rapport choix matériaux, passation
│   └── 06 - Captures et Scripts PDF/            # Captures par chapitre, galerie V1/V2/V3 et scripts Python PDF
├── source projet/                               # Archives sources brutes classées
│   ├── 01_Choix_Materiaux_Granta_QFD/           # Tableurs QFD, rapports et bases Granta Selector (.ces)
│   ├── 02_Cadrage_et_Normes/                    # Cadrage DOCX/PDF, normes applicables et schémas initiaux
│   └── 03_CAO_Sources_Initiales/                # STEP et DXF de l'assemblage source initial
├── README.md
└── CONTRIBUTING.md                              # Règles de synchronisation Git de l'équipe
```

### 1. CAO, Simulations et Optimisation

| Pôle / Version | Dossier | Responsable | Description |
| :--- | :--- | :--- | :--- |
| **CAO (V1, V2, V3 + Plans)** | [CAO/](CAO/) | Farid El Abisisi / Arkhis M'hammed | [Modèles STEP V1–V3](CAO/01_Modeles_STEP_V1_V2_V3/), [SolidWorks](CAO/02_SolidWorks_Modeles_et_Plans/), [plans DXF/PDF](CAO/03_Plans_Techniques_DXF_PDF/) et [CATIA V3.1 H90](CAO/04_CATIA_V31_Renforcee_H90/) |
| **V1 — Simulation initiale** | [Simulations/V1_Simulation_Initiale/](Simulations/V1_Simulation_Initiale/) | Farid El Abisisi | [Modèle CAE initial](Simulations/V1_Simulation_Initiale/M357_Batterie_1450x1259_Avec_Cas_Combine.cae) aux **dimensions d'origine** |
| **V2 — Structure renforcée** | [Simulations/V2_Structure_Renforcee_Grille_130mm/](Simulations/V2_Structure_Renforcee_Grille_130mm/) | Farid El Abisisi | [Modèle CAE renforcé](Simulations/V2_Structure_Renforcee_Grille_130mm/M357_Grille_130mm_4_Cas.cae) (grille 130 mm) |
| **V3 — Parois renforcées 130 mm** | [Simulations/V3_Structure_Renforcee_130mm/](Simulations/V3_Structure_Renforcee_130mm/) | Farid El Abisisi | [Modèle CAE V3](Simulations/V3_Structure_Renforcee_130mm/M357_Grille_130mm_Parois_Renforcees.cae) et études de convergence (`Convergence_Locale_10_5_3_2mm/`, `Convergence_M1_17p75mm/`) |
| **Optimisation topologique & V3.1** | [Optimisation_Topologique/](Optimisation_Topologique/) | Radouane Elarfaoui | Tosca (`f1 = 59,27 Hz`), CAO CATIA V3.0 (`24,23 kg`) & **V3.1 `S9_Sweet_H80` (`31,99 kg`, `f1 = 56,91 Hz`, `n >= 1,99`, `EC3 = 0,789`)** — [index des notes](Optimisation_Topologique/notes/INDEX.md) |
| **Mémoire projet (`notes/`)** | [notes/](notes/INDEX.md) | Équipe M357 | Base de connaissances interconnectée et [journal des décisions](notes/decisions-et-soutenance.md) |
| **CAO & variantes** | *(à venir sur `Arkhis-cao-variantes`)* | Arkhis M'hammed | CAO paramétrée et reconstruction des variantes |

### 2. Rapports et sources (`Rapports/` et `source projet/`)
- [Rapports/01 - Rapport final/Rapport final complet - M357.pdf](Rapports/01%20-%20Rapport%20final/Rapport%20final%20complet%20-%20M357.pdf) & [version DOCX](Rapports/01%20-%20Rapport%20final/M357_Rapport_de_projet_Support_Batterie_V1_V2_V3_Optimisation.docx) — Rapport final complet du projet
- [Rapports/02 - Soutenance/](Rapports/02%20-%20Soutenance/) — Supports de soutenance (`Presentation_Finale/`, `Version 38 diapositives/`, `Complements/`)
- [Rapports/05 - Cadrage et Choix Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf](Rapports/05%20-%20Cadrage%20et%20Choix%20Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf) — Document de cadrage complet (QQOQCP, ONU R100, pieuvre, WBS, Gantt, RACI, risques)
- [Rapports/05 - Cadrage et Choix Materiaux/Rapport_complet_choix_materiaux_CP.pdf](Rapports/05%20-%20Cadrage%20et%20Choix%20Materiaux/Rapport_complet_choix_materiaux_CP.pdf) — Sélection matériau sous Granta Selector + classement QFD (`Al 6010-T6` #1)
- [Rapports/03 - Conception et fabrication/Support_groupes_dimensions.pdf](Rapports/03%20-%20Conception%20et%20fabrication/Support_groupes_dimensions.pdf) — Relevé géométrique des profilés creux (groupes G1–G7) et nœuds RDM7
- [Rapports/04 - Guides et Methodologie Abaqus/Rapport_simulation_M357.pdf](Rapports/04%20-%20Guides%20et%20Methodologie%20Abaqus/Rapport_simulation_M357.pdf) — Rapport de simulation V1/V2
- [Rapports/04 - Guides et Methodologie Abaqus/M357_Methodologie_Abaqus_et_soutenance.pdf](Rapports/04%20-%20Guides%20et%20Methodologie%20Abaqus/M357_Methodologie_Abaqus_et_soutenance.pdf) — Méthodologie Abaqus et préparation soutenance
- [Rapports/03 - Conception et fabrication/M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf](Rapports/03%20-%20Conception%20et%20fabrication/M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf) — Comparaison dimensionnelle V1 vs V2
- [Rapports/04 - Guides et Methodologie Abaqus/M357_Comparatif_V1_V2_V3_Soutenance.pdf](Rapports/04%20-%20Guides%20et%20Methodologie%20Abaqus/M357_Comparatif_V1_V2_V3_Soutenance.pdf) — Comparatif V1 / V2 / V3 pour la soutenance
- [Rapports/04 - Guides et Methodologie Abaqus/M357_Synthese_Ameliorations_V1_V2_V3.pdf](Rapports/04%20-%20Guides%20et%20Methodologie%20Abaqus/M357_Synthese_Ameliorations_V1_V2_V3.pdf) — Synthèse complète des améliorations V1 → V2 → V3
- [Rapports/04 - Guides et Methodologie Abaqus/Rapport_final_methodologie_Abaqus_M357.docx](Rapports/04%20-%20Guides%20et%20Methodologie%20Abaqus/Rapport_final_methodologie_Abaqus_M357.docx) — Rapport Word modifiable
- [Rapports/04 - Guides et Methodologie Abaqus/RESTAURER_RESULTAT_ABAQUS.md](Rapports/04%20-%20Guides%20et%20Methodologie%20Abaqus/RESTAURER_RESULTAT_ABAQUS.md) — Guide de restauration de l'archive LFS `.odb` en 3 parties
- [Rapports/06 - Captures et Scripts PDF/](Rapports/06%20-%20Captures%20et%20Scripts%20PDF/) — Captures par chapitre, galerie Abaqus et scripts générateurs PDF
- [source projet/](source%20projet/) — CAO d’origine (`03_CAO_Sources_Initiales/Assemblage_M357_boulonne.step`, `Plan_Assemblage_M357_Complet.dxf`), tableurs QFD/Granta (`01_Choix_Materiaux_Granta_QFD/`) et documents sources (`02_Cadrage_et_Normes/`)

---

## Guide rapide Git pour l'équipe

Voir les règles complètes dans [CONTRIBUTING.md](CONTRIBUTING.md). En résumé :
- **Branches personnelles** : `Elarfaoui-optimisation-topologique` · `El-Abisisi-simulations-grille` · `Arkhis-cao-variantes`
- **Branche globale** : `main` (synchronisation par **Pull Request** sur GitHub uniquement)

```powershell
# Récupérer main dans sa branche (sans télécharger les ~4,6 Go LFS)
$env:GIT_LFS_SKIP_SMUDGE="1"
git fetch origin
git merge origin/main

# Pousser son travail sur sa branche (puis ouvrir une Pull Request vers main)
git status
git add <mes_fichiers>
git commit -m "Description claire de votre modification"
git push
```

> **Note Abaqus.** Ne jamais pousser les fichiers temporaires Abaqus (`*.rpy*`, `*.rec*`, `*.exception`, `*.com`, `*.sta`, `*.prt`, `*.ipm`, `*.log`, `Optimisation_Topologique/modele/OptProcess_Support/`). Pour régénérer les calculs d'optimisation topologique localement :
> ```bash
> cd Optimisation_Topologique/modele
> abaqus cae noGUI=../scripts/build_model.py
> abaqus job=Job_Baseline cpus=2 interactive
> abaqus cae noGUI=../scripts/setup_optimization.py
> abaqus optimization task=OptProcess_Support job=OptProcess_Support cpus=2 interactive
> ```
