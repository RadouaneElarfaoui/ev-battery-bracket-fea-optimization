---
type: calcul-ef
tags: [abaqus, 3d, c3d10, v1, v2, grille-130mm, farid-el-abisisi, lfs]
derniere_maj: 2026-12-16
liens:
  - INDEX.md
  - cahier-des-charges.md
  - pack-batterie.md
  - materiaux.md
  - equipe-git.md
---

# Simulations Abaqus 3D : V1 (initiale) et V2 (structure renforcée)

**Responsable** : Farid El Abisisi · **Rapports associés** : [../Rapports/](../Rapports/) (`Rapport_simulation_M357.pdf`, `M357_Methodologie_Abaqus_et_soutenance.pdf`, `M357_Comparaison_Dimensions_Origine_55mm_Grille_130mm.pdf`).

## 1. Version 1 — Simulation initiale (`V1_Origine_55mm/Simulation_Abaqus/`)
- *Remarque de nommage* : anciennement nommée `Simulation_finale_1450x1259/`, il s'agit bien de la **Version 1** (dimensions initiales).
- **Modèle principal** : `M357_Batterie_1450x1259_Avec_Cas_Combine.cae` (solide 3D `Support_grille`, $1\,600 \times 1\,575 \times 55\text{ mm}$, masse grille $40{,}41\text{ kg}$).
- **Maillage & méthode** : tétraèdres quadratiques `C3D10` (**117 801 éléments**, 231 854 nœuds, seed 15 mm) ; appuis couplés `Distributing` sur B1–B6 (`U1=U2=U3=0`, rotations libres) ; chargement réparti sur empreinte $1\,450 \times 1\,259\text{ mm}$ (aire matière $723\,041{,}5\text{ mm}^2$) + pression de renversement linéaire (bras de levier $h = 91{,}42\text{ mm}$).
- **Résultats clés (rapport `Rapport_simulation_M357.pdf`)** :
  - Poids ($1g$ $-Z$) : $|U|_{\max} = 0{,}624\text{ mm}$, $\sigma_{VM,\max} = 14{,}29\text{ MPa}$.
  - Longitudinal $+28g$ $X$ : $|U|_{\max} = \mathbf{2{,}873\text{ mm}}$, $\sigma_{VM,\max} = \mathbf{130{,}70\text{ MPa}}$ ($\sum RF_1 = -90\,644{,}1\text{ N}$).
  - Transversal $+15g$ $Y$ : $|U|_{\max} = 0{,}480\text{ mm}$, $\sigma_{VM,\max} = 39{,}31\text{ MPa}$.

## 2. Version 2 — Structure renforcée (`V2_Grille_130mm/Simulation_Abaqus/`)
- *Anciennement nommée `Amelioration_Grille_M357/`* : structure renforcée par augmentation d'épaisseur, largeur et hauteur (grille 130 mm).
- **Maillage V2** (`01_Statique_4_Cas.dat`) : **203 474 éléments `C3D10`**, **384 129 nœuds** ; 4 steps (`Poids`, `Longitudinal_X_pos_28g`, `Transversal_Y_pos_15g`, `Combine_Poids_X28g_Y15g`).
- **Stockage Git LFS (~4,6 Go au total sur V1 + V2)** :
  - Contient notamment `M357_Grille_Validee.odb.zip.part-001` à `part-003` (**~3,17 Go**, découpé en 3 tranches pour la limite GitHub de 2 Go par fichier — voir [../Rapports/04 - Guides et Methodologie Abaqus/RESTAURER_RESULTAT_ABAQUS.md](../Rapports/04%20-%20Guides%20et%20Methodologie%20Abaqus/RESTAURER_RESULTAT_ABAQUS.md)).
  - *Bonne pratique pour alléger les prochains `.odb`* : régler `Field Output Requests` sur `Last increment`, limiter les variables à `S`, `U`, `RF` et le domaine aux zones utiles ; ne plus pousser de nouveaux `.odb` géants sur GitHub.

## Journal des ajouts
- **2026-12-03** : Synthèse depuis les rapports PDF dans `Rapports/`, `01_Statique_4_Cas.dat` et `Rapports/RESTAURER_RESULTAT_ABAQUS.md`.
- **2026-12-16** : Mise à jour des chemins suite à la restructuration par version (`V1_Origine_55mm/`, `V2_Grille_130mm/`, `V3_Parois_Renforcees_130mm/`).

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Cahier des charges et ONU R100](cahier-des-charges.md)
- [Pack batterie et fixations](pack-batterie.md)
- [Matériaux (Al 6010-T6 & DP600)](materiaux.md)
- [Équipe et workflow Git](equipe-git.md)
