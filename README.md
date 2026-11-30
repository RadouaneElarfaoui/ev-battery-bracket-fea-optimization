# Projet M357 — Support de Batterie de Véhicule Électrique (`projet-support-batterie-ev`)

Étude, dimensionnement, choix des matériaux, CAO et optimisation mécanique du **support sous-plancher de pack batterie (330 kg)** pour véhicule électrique (Module **M357 · Sujet n° 3 · Équipe n° 3**).

> **Travail en équipe & Git :** avant toute synchronisation (`pull`, `push`, `merge`), consultez obligatoirement le guide [CONTRIBUTING.md](CONTRIBUTING.md).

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

## Structure du dépôt (par version et par pôle — `.cae` séparés)

### 1. Documents de cadrage, matériau et sources
- [M357_Cadrage_Sujet3_Version_finale (2).pdf](M357_Cadrage_Sujet3_Version_finale%20(2).pdf) — Document de cadrage complet (QQOQCP, ONU R100, pieuvre, WBS, Gantt, RACI, risques)
- [Rapport_complet_choix_materiaux_CP (1).pdf](Rapport_complet_choix_materiaux_CP%20(1).pdf) — Sélection matériau sous Granta Selector + classement QFD (`Al 6010-T6` #1)
- [Support_groupes_dimensions.pdf](Support_groupes_dimensions.pdf) — Relevé géométrique des profilés creux (groupes G1–G7) et nœuds RDM7
- [source projet/](source%20projet/) — CAO d’origine (`Assemblage_M357_boulonne.step`, `Plan_Assemblage_M357_Complet.dxf`), tableurs QFD et documents sources

### 2. Évolution des modèles Abaqus (chaque version dans son propre dossier)

| Version / Pôle | Dossier(s) | Responsable | Description |
| :--- | :--- | :--- | :--- |
| **V1 — Simulation initiale** | [V1_Simulation_Initiale/](V1_Simulation_Initiale/) | Farid El Abisisi | [Modèle CAE d'origine](V1_Simulation_Initiale/M357_Batterie_1450x1259_Avec_Cas_Combine.cae) aux **dimensions initiales** *(anciennement nommé « Simulation_finale_1450x1259 »)* |
| **V2 — Structure renforcée** | [V2_Structure_Renforcee_Grille_130mm/](V2_Structure_Renforcee_Grille_130mm/) | Farid El Abisisi | [Modèle CAE renforcé](V2_Structure_Renforcee_Grille_130mm/M357_Grille_130mm_4_Cas.cae) (épaisseur, largeur et hauteur augmentées, grille 130 mm), [CAO support](V2_Structure_Renforcee_Grille_130mm/M357_Grille_130mm_Support.step) et [assemblage STEP](V2_Structure_Renforcee_Grille_130mm/M357_Grille_130mm_Assemblage.step) |
| **Optimisation topologique** | [abaqus/](abaqus/), [scripts/](scripts/), [images/](images/), [resultats/](resultats/) | Radouane Elarfaoui | Modèle Abaqus/CAE `Support_Batterie_TopoOpt.cae`, fichier Tosca `OptProcess_Support.par`, scripts Python reproductibles et [guide pas à pas](guide_optimisation_topologique_abaqus.md) |
| **CAO & variantes** | *(à venir sur `Arkhis-cao-variantes`)* | Arkhis M'hammed | CAO paramétrée et reconstruction des variantes |

Le [rapport de simulation](Rapport_simulation_M357.pdf), le [rapport de méthodologie Abaqus](M357_Methodologie_Abaqus_et_soutenance.pdf) et la [comparaison des dimensions](V2_Structure_Renforcee_Grille_130mm/M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf) accompagnent les modèles V1/V2.

Les sorties de calcul V1/V2 (`.cae`, `.odb`) utilisent Git LFS ; le plus grand `.odb` est découpé en 3 parties (voir [RESTAURER_RESULTAT_ABAQUS.md](RESTAURER_RESULTAT_ABAQUS.md)).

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

> **Note Abaqus.** Ne jamais pousser les fichiers temporaires Abaqus (`*.rpy*`, `*.rec*`, `*.exception`, `*.com`, `*.sta`, `*.prt`, `*.ipm`, `*.log`, `abaqus/OptProcess_Support/`). Pour régénérer les calculs d'optimisation topologique (`abaqus/`) localement :
> ```bash
> cd abaqus
> abaqus cae noGUI=../scripts/build_model.py
> abaqus job=Job_Baseline cpus=2 interactive
> abaqus cae noGUI=../scripts/setup_optimization.py
> abaqus optimization task=OptProcess_Support job=OptProcess_Support cpus=2 interactive
> ```
