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
├── V1_Origine_55mm/                             # Version 1 — Dimensions d'origine (Farid El Abisisi)
│   ├── CAO/                                     # STEP, plans DXF/PDF, SolidWorks/ & Images/ V1
│   └── Simulation_Abaqus/                       # Modèle .cae & Images/ V1 (.odb régénérable depuis le .cae)
├── V2_Grille_130mm/                             # Version 2 — Grille renforcée 130 mm (Farid El Abisisi)
│   ├── CAO/                                     # STEP, plans DXF/PDF, SolidWorks/ & Images/ V2
│   └── Simulation_Abaqus/                       # Modèles .cae & Images/ V2 (.odb régénérable depuis le .cae)
├── V3_Parois_Renforcees_130mm/                  # Version 3 — Parois renforcées 130 mm & V3.1 H90 (Farid El Abisisi)
│   ├── CAO/                                     # STEP, plans DXF/PDF, SolidWorks/, V31_CATIA_H90/ & Images/ V3
│   └── Simulation_Abaqus/                       # Modèles .cae, Images/ + études de convergence (scripts .py & JSON)
├── Optimisation_Topologique/                    # Optimisation topologique, CAO CATIA & validation 3D (Radouane Elarfaoui)
│   ├── cao/                                     # CATIA V5 (.CATPart), STEP V4 (24,23 kg) & V4 renforcée S9_Sweet_H80 (31,99 kg)
│   ├── modele/                                  # Support_Batterie_TopoOpt.cae & OptProcess_Support.par
│   ├── scripts/                                 # Scripts Python reproductibles (build, Tosca, extraction, rendus)
│   ├── images/                                  # Captures Abaqus/CAE & courbes de convergence
│   ├── resultats/                               # JSON & CSV extraits
│   ├── validation_3d_v4/                           # Validation EF 3D C3D10 de la V4
│   ├── validation_3d_v4r/                       # Validation EF 3D C3D10 & convergence 6 niveaux V4 renforcée (S9_Sweet_H80)
│   └── notes/                                   # Notes complètes (00 à 08 + INDEX.md)
├── Elements_Communs_CAO/                        # Recueil plans V1–V3 et Boulonnerie_SolidWorks/ (M10×70, M10×145, Ø20)
├── notes/                                       # Base mémoire globale interconnectée (.md)
├── Presentation/                                # Supports de soutenance (Presentation_Finale/, Version 38 diapositives/, Complements/)
├── Rapports/                                    # Rapports, guides et captures organisés
│   ├── Rapport final/                           # Rapport final DOCX / PDF & sources LaTeX (rapport_latex/)
│   ├── Conception et fabrication/               # Notes RDM, groupes G1-G7, boulonnerie, fabrication V3.1
│   ├── Guides et Methodologie Abaqus/           # Guides Abaqus, procédures P1/P2 et synthèses
│   └── Cadrage et Choix Materiaux/              # Cadrage sujet 3, rapport choix matériaux & Images/ Granta/QFD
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
| **V1 — Dimensions d'origine (55 mm)** | [V1_Origine_55mm/](V1_Origine_55mm/) | Farid El Abisisi | [CAO & plans](V1_Origine_55mm/CAO/) + [Modèle CAE initial](V1_Origine_55mm/Simulation_Abaqus/M357_Batterie_1450x1259_Avec_Cas_Combine.cae) |
| **V2 — Grille renforcée (130 mm)** | [V2_Grille_130mm/](V2_Grille_130mm/) | Farid El Abisisi | [CAO & plans](V2_Grille_130mm/CAO/) + [Modèle CAE renforcé](V2_Grille_130mm/Simulation_Abaqus/M357_Grille_130mm_4_Cas.cae) |
| **V3 — Parois renforcées (130 mm)** | [V3_Parois_Renforcees_130mm/](V3_Parois_Renforcees_130mm/) | Farid El Abisisi | [CAO, plans & CATIA V3.1 H90](V3_Parois_Renforcees_130mm/CAO/) + [Modèle CAE V3](V3_Parois_Renforcees_130mm/Simulation_Abaqus/M357_Grille_130mm_Parois_Renforcees.cae) et convergences |
| **Éléments communs CAO** | [Elements_Communs_CAO/](Elements_Communs_CAO/) | Farid El Abisisi | [Plans multi-versions](Elements_Communs_CAO/M357_Plans_Techniques_V1_V2_V3.pdf) et [boulonnerie SolidWorks](Elements_Communs_CAO/Boulonnerie_SolidWorks/) |
| **Optimisation topologique & V4 renforcée** | [Optimisation_Topologique/](Optimisation_Topologique/) | Radouane Elarfaoui | Tosca (`f1 = 59,27 Hz`), CAO CATIA V4 (`24,23 kg`) & **V4 renforcée `S9_Sweet_H80` (`31,99 kg`, `f1 = 56,91 Hz`, `n >= 1,99`, `EC3 = 0,789`)** — [index des notes](Optimisation_Topologique/notes/INDEX.md) |
| **Mémoire projet (`notes/`)** | [notes/](notes/INDEX.md) | Équipe M357 | Base de connaissances interconnectée et [journal des décisions](notes/decisions-et-soutenance.md) |
| **CAO & variantes** | *(à venir sur `Arkhis-cao-variantes`)* | Arkhis M'hammed | CAO paramétrée et reconstruction des variantes |

> **Nomenclature des versions :** `V1` / `V2` / `V3` (grilles SolidWorks), puis `V4` (`24,23 kg`, `RHS 56×55×4,0`, `H = 55 mm`) et `V4 renforcée` (`S9_Sweet_H80`, `31,99 kg`, `H = 80 mm`, solution finale validée) issues de l'optimisation topologique (`Optimisation_Topologique/`). Cette appellation est la même dans le dépôt, les notes, le rapport final et la soutenance. Le sous-dossier `V3_Parois_Renforcees_130mm/CAO/V31_CATIA_H90/` est une étude annexe `H = 90 mm` rattachée à la V3, distincte de la V4 renforcée.

### 2. Rapports, présentation et sources (`Presentation/`, `Rapports/`, `source projet/`)
- [Presentation/](Presentation/) — Supports de soutenance : [présentation finale](Presentation/Presentation_Finale/ppt%20finale%20de%20support%20.pptx) ([PDF diapos](Presentation/Presentation_Finale/M357%20-%20Pr%C3%A9sentation%20finale.pdf), [PDF notes](Presentation/Presentation_Finale/M357%20-%20Pr%C3%A9sentation%20et%20notes%20du%20pr%C3%A9sentateur.pdf)), [vidéo finale](Presentation/Presentation_Finale/Video_Finale_Support_Batterie.mp4), `Version 38 diapositives/`, `Complements/`
- [Rapports/Rapport final/rapport-final.pdf](Rapports/Rapport%20final/rapport-final.pdf), [version DOCX](Rapports/Rapport%20final/M357_Rapport_de_projet_Support_Batterie_V1_V2_V3_Optimisation.docx) & [sources LaTeX](Rapports/Rapport%20final/rapport_latex/) — Rapport final complet du projet
- [Rapports/Cadrage et Choix Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf](Rapports/Cadrage%20et%20Choix%20Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf) — Document de cadrage complet (QQOQCP, ONU R100, pieuvre, WBS, Gantt, RACI, risques)
- [Rapports/Cadrage et Choix Materiaux/Rapport_complet_choix_materiaux_CP.pdf](Rapports/Cadrage%20et%20Choix%20Materiaux/Rapport_complet_choix_materiaux_CP.pdf) — Sélection matériau sous Granta Selector + classement QFD (`Al 6010-T6` #1)
- [Rapports/Conception et fabrication/Support_groupes_dimensions.pdf](Rapports/Conception%20et%20fabrication/Support_groupes_dimensions.pdf) — Relevé géométrique des profilés creux (groupes G1–G7) et nœuds RDM7
- [Rapports/Guides et Methodologie Abaqus/Rapport_simulation_M357.pdf](Rapports/Guides%20et%20Methodologie%20Abaqus/Rapport_simulation_M357.pdf) — Rapport de simulation V1/V2
- [Rapports/Guides et Methodologie Abaqus/M357_Methodologie_Abaqus_et_soutenance.pdf](Rapports/Guides%20et%20Methodologie%20Abaqus/M357_Methodologie_Abaqus_et_soutenance.pdf) — Méthodologie Abaqus et préparation soutenance
- [Rapports/Conception et fabrication/M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf](Rapports/Conception%20et%20fabrication/M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf) — Comparaison dimensionnelle V1 vs V2
- [Rapports/Guides et Methodologie Abaqus/M357_Comparatif_V1_V2_V3_Soutenance.pdf](Rapports/Guides%20et%20Methodologie%20Abaqus/M357_Comparatif_V1_V2_V3_Soutenance.pdf) — Comparatif V1 / V2 / V3 pour la soutenance
- [Rapports/Guides et Methodologie Abaqus/M357_Synthese_Ameliorations_V1_V2_V3.pdf](Rapports/Guides%20et%20Methodologie%20Abaqus/M357_Synthese_Ameliorations_V1_V2_V3.pdf) — Synthèse complète des améliorations V1 → V2 → V3
- [Rapports/Guides et Methodologie Abaqus/Rapport_final_methodologie_Abaqus_M357.docx](Rapports/Guides%20et%20Methodologie%20Abaqus/Rapport_final_methodologie_Abaqus_M357.docx) — Rapport Word modifiable
- [source projet/](source%20projet/) — CAO d’origine (`03_CAO_Sources_Initiales/Assemblage_M357_boulonne.step`, `Plan_Assemblage_M357_Complet.dxf`), tableurs QFD/Granta (`01_Choix_Materiaux_Granta_QFD/`) et documents sources (`02_Cadrage_et_Normes/`)

---

## Guide rapide Git pour l'équipe

Voir les règles complètes dans [CONTRIBUTING.md](CONTRIBUTING.md). En résumé :
- **Branches personnelles** : `Elarfaoui-optimisation-topologique` · `El-Abisisi-simulations-grille` · `Arkhis-cao-variantes`
- **Branche globale** : `main` (synchronisation par **Pull Request** sur GitHub uniquement)

```powershell
# Récupérer main dans sa branche (sans télécharger les .cae LFS ~185 Mo si inutile)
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
