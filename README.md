# Projet M357 — Support de Batterie de Véhicule Électrique (`projet-support-batterie-ev`)

Étude, dimensionnement, choix des matériaux, CAO et optimisation mécanique du **support sous-plancher de pack batterie (330 kg)** pour véhicule électrique (Module **M357 · Sujet n° 3 · Équipe n° 3**).

> **Travail en équipe & Git :** avant toute synchronisation (`pull`, `push`, `merge`), consultez obligatoirement le guide [CONTRIBUTION_AUX_SYNCHRONISATIONS.md](CONTRIBUTION_AUX_SYNCHRONISATIONS.md).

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

## Structure du dépôt

- [M357_Cadrage_Sujet3_Version_finale (2).pdf](M357_Cadrage_Sujet3_Version_finale%20(2).pdf) — Document de cadrage complet (QQOQCP, ONU R100, pieuvre, WBS, Gantt, RACI, risques)
- [Rapport_complet_choix_materiaux_CP (1).pdf](Rapport_complet_choix_materiaux_CP%20(1).pdf) — Sélection matériau sous Granta Selector + classement QFD (`Al 6010-T6` #1)
- [Support_groupes_dimensions.pdf](Support_groupes_dimensions.pdf) — Relevé géométrique des profilés creux (groupes G1–G7) et nœuds RDM7
- [guide_optimisation_topologique_abaqus.md](guide_optimisation_topologique_abaqus.md) — Guide manuel pas à pas illustré pour reproduire l'optimisation topologique 2,5D dans Abaqus/CAE
- `abaqus/` — Modèle Abaqus/CAE (`Support_Batterie_TopoOpt.cae`) et fichier d'optimisation Tosca (`OptProcess_Support.par`) *(les `.odb` lourds sont exclus par `.gitignore` et régénérables via les scripts)*
- `scripts/` — Scripts Python reproductibles (construction du modèle, paramétrage Tosca, extraction ODB, tracés)
- `images/` — Captures Abaqus/CAE étape par étape et courbes de convergence
- `resultats/` — Données extraites (`baseline_results.json`, `opt_history.csv`, `opt_summary.json`)

---

## Guide rapide Git pour l'équipe

```bash
# 1. Récupérer les dernières modifications avant de travailler
git pull

# 2. Ajouter et enregistrer vos modifications
git add .
git commit -m "Description claire de votre modification"

# 3. Envoyer sur GitHub
git push
```

> **Note Abaqus :** ne jamais pousser de fichiers `.odb`, `.sim`, `.prt` ou le dossier `abaqus/OptProcess_Support/` (ils sont automatiquement ignorés par `.gitignore`). Pour régénérer les calculs localement :
> ```bash
> cd abaqus
> abaqus cae noGUI=../scripts/build_model.py
> abaqus job=Job_Baseline cpus=2 interactive
> abaqus cae noGUI=../scripts/setup_optimization.py
> abaqus optimization task=OptProcess_Support job=OptProcess_Support cpus=2 interactive
> ```
