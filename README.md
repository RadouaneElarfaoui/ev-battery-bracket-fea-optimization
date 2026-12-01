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
├── abaqus/                                      # Toutes les étapes Abaqus (1 dossier par version/étape)
│   ├── V1_Simulation_Initiale/                  # V1 : simulation initiale (dimensions d'origine — Farid El Abisisi)
│   ├── V2_Structure_Renforcee_Grille_130mm/     # V2 : structure renforcée, grille 130 mm (Farid El Abisisi)
│   ├── V3_Structure_Renforcee_130mm/            # V3 : parois renforcées 130 mm & convergence de maillage (Farid El Abisisi)
│   └── Optimisation_Topologique/                # Optimisation topologique (Radouane Elarfaoui)
│       ├── modele/                              # Support_Batterie_TopoOpt.cae & OptProcess_Support.par
│       ├── scripts/                             # Scripts Python reproductibles (build, Tosca, extraction, rendus)
│       ├── images/                              # Captures Abaqus/CAE & courbes de convergence
│       ├── resultats/                           # JSON & CSV extraits
│       └── guide_optimisation_topologique_abaqus.md
├── docs/                                        # Tous les PDF, DOCX et guides documentaires du projet
├── source projet/                               # Archives sources brutes (STEP, DXF, Excel QFD, normes)
├── README.md
└── CONTRIBUTING.md                              # Règles de synchronisation Git de l'équipe
```

### 1. Étapes Abaqus (`abaqus/` — chaque `.cae` dans son propre dossier)

| Version / Étape | Dossier | Responsable | Description |
| :--- | :--- | :--- | :--- |
| **V1 — Simulation initiale** | [abaqus/V1_Simulation_Initiale/](abaqus/V1_Simulation_Initiale/) | Farid El Abisisi | [Modèle CAE initial](abaqus/V1_Simulation_Initiale/M357_Batterie_1450x1259_Avec_Cas_Combine.cae) aux **dimensions d'origine** *(anciennement nommé « Simulation_finale_1450x1259 »)* |
| **V2 — Structure renforcée** | [abaqus/V2_Structure_Renforcee_Grille_130mm/](abaqus/V2_Structure_Renforcee_Grille_130mm/) | Farid El Abisisi | [Modèle CAE renforcé](abaqus/V2_Structure_Renforcee_Grille_130mm/M357_Grille_130mm_4_Cas.cae) (épaisseur, largeur et hauteur augmentées, grille 130 mm), [CAO support](abaqus/V2_Structure_Renforcee_Grille_130mm/M357_Grille_130mm_Support.step) et [assemblage STEP](abaqus/V2_Structure_Renforcee_Grille_130mm/M357_Grille_130mm_Assemblage.step) |
| **V3 — Parois renforcées 130 mm** | [abaqus/V3_Structure_Renforcee_130mm/](abaqus/V3_Structure_Renforcee_130mm/) | Farid El Abisisi | [Modèle CAE V3](abaqus/V3_Structure_Renforcee_130mm/M357_Grille_130mm_Parois_Renforcees.cae), [CAO support STEP](abaqus/V3_Structure_Renforcee_130mm/V3_Renforcee_130mm_Support.step) et études de convergence locale (`10 / 5 / 3 / 2 mm` et `M1 17,75 mm`) |
| **Optimisation topologique** | [abaqus/Optimisation_Topologique/](abaqus/Optimisation_Topologique/) | Radouane Elarfaoui | Tout le pôle optimisation : [modèle `.cae` & `.par`](abaqus/Optimisation_Topologique/modele/), [scripts](abaqus/Optimisation_Topologique/scripts/), [images](abaqus/Optimisation_Topologique/images/), [résultats](abaqus/Optimisation_Topologique/resultats/) et [guide pas à pas](abaqus/Optimisation_Topologique/guide_optimisation_topologique_abaqus.md) |
| **CAO & variantes** | *(à venir sur `Arkhis-cao-variantes`)* | Arkhis M'hammed | CAO paramétrée et reconstruction des variantes |

### 2. Documents, rapports et sources (`docs/` et `source projet/`)
- [docs/M357_Cadrage_Sujet3_Version_finale (2).pdf](docs/M357_Cadrage_Sujet3_Version_finale%20(2).pdf) — Document de cadrage complet (QQOQCP, ONU R100, pieuvre, WBS, Gantt, RACI, risques)
- [docs/Rapport_complet_choix_materiaux_CP (1).pdf](docs/Rapport_complet_choix_materiaux_CP%20(1).pdf) — Sélection matériau sous Granta Selector + classement QFD (`Al 6010-T6` #1)
- [docs/Support_groupes_dimensions.pdf](docs/Support_groupes_dimensions.pdf) — Relevé géométrique des profilés creux (groupes G1–G7) et nœuds RDM7
- [docs/Rapport_simulation_M357.pdf](docs/Rapport_simulation_M357.pdf) — Rapport de simulation V1/V2
- [docs/M357_Methodologie_Abaqus_et_soutenance.pdf](docs/M357_Methodologie_Abaqus_et_soutenance.pdf) — Méthodologie Abaqus et préparation soutenance
- [docs/M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf](docs/M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf) — Comparaison dimensionnelle V1 vs V2
- [docs/M357_Comparatif_V1_V2_V3_Soutenance.pdf](docs/M357_Comparatif_V1_V2_V3_Soutenance.pdf) — Comparatif V1 / V2 / V3 pour la soutenance
- [docs/M357_Synthese_Ameliorations_V1_V2_V3.pdf](docs/M357_Synthese_Ameliorations_V1_V2_V3.pdf) — Synthèse complète des améliorations V1 → V2 → V3
- [docs/Plans_Techniques_DXF_PDF/](docs/Plans_Techniques_DXF_PDF/) — Plans techniques cotés (PDF et DXF) des versions V1, V2 et V3
- [docs/Rapport_final_methodologie_Abaqus_M357.docx](docs/Rapport_final_methodologie_Abaqus_M357.docx) — Rapport Word modifiable
- [docs/RESTAURER_RESULTAT_ABAQUS.md](docs/RESTAURER_RESULTAT_ABAQUS.md) — Guide de restauration de l'archive LFS `.odb` en 3 parties
- [source projet/](source%20projet/) — CAO d’origine (`Assemblage_M357_boulonne.step`, `Plan_Assemblage_M357_Complet.dxf`), tableurs QFD et documents sources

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

> **Note Abaqus.** Ne jamais pousser les fichiers temporaires Abaqus (`*.rpy*`, `*.rec*`, `*.exception`, `*.com`, `*.sta`, `*.prt`, `*.ipm`, `*.log`, `abaqus/Optimisation_Topologique/modele/OptProcess_Support/`). Pour régénérer les calculs d'optimisation topologique localement :
> ```bash
> cd abaqus/Optimisation_Topologique/modele
> abaqus cae noGUI=../scripts/build_model.py
> abaqus job=Job_Baseline cpus=2 interactive
> abaqus cae noGUI=../scripts/setup_optimization.py
> abaqus optimization task=OptProcess_Support job=OptProcess_Support cpus=2 interactive
> ```
