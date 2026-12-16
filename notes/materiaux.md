---
type: materiaux
tags: [al-6010-t6, dp600, granta, qfd, proprietes-abaqus]
derniere_maj: 2026-12-03
liens:
  - INDEX.md
  - cahier-des-charges.md
  - optimisation-topologique.md
  - simulations-v1-v2.md
---

# Matériaux retenus et propriétés Abaqus

## 1. Support de batterie : Aluminium 6010-T6
Issue de la présélection **Ansys Granta Selector 2023 R2** (387 fiches → 30 fiches corroyées avec $R_e \ge 170\text{ MPa}$, $R_m \ge 240\text{ MPa}$, $A \ge 8\,\%$, $-40$ à $+80\,^\circ\text{C}$, soudabilité Good/Excellent, eau salée Acceptable/Excellent) puis classement multicritère **QFD** : **Al 6010-T6 classé n° 1 (91,67 / 100)** devant 6009-T6 (89,59) et 6022-T62 (88,93).

### Paramètres saisis dans Abaqus (système `mm – N – s – tonne – MPa`)
- **Module d'Young $E$** : `69000` MPa
- **Coefficient de Poisson $\nu$** : `0.33`
- **Module de cisaillement $G$** : $25\,939{,}85\text{ MPa}$
- **Masse volumique $\rho$** : `2.70e-9` $\text{tonne/mm}^3$ ($2\,700\text{ kg/m}^3$)
- **Limite élastique $R_e$** : $362\text{ MPa}$ ($R_m \ge 382\text{ MPa}$)
- **Contrainte admissible ($n \ge 1{,}5$)** : $\sigma_{adm} = 362 / 1{,}5 = \mathbf{241{,}3\text{ MPa}}$
- *Point de vigilance* : disponibilité en profilés extrudés et abattement dans les zones affectées thermiquement (ZAT) après soudage à confirmer pour la validation finale.

## 2. Châssis local (hypothèse de cadrage)
- **Matériau** : Acier **DP600** supposé ($E = 200\,000\text{ MPa}$, $\nu = 0{,}30$, $\rho = 7{,}85 \times 10^{-9}\text{ tonne/mm}^3 = 7\,850\text{ kg/m}^3$).

## Journal des ajouts
- **2026-12-03** : Synthèse depuis [Rapports/Cadrage et Choix Materiaux/Rapport_complet_choix_materiaux_CP.pdf](../Rapports/Cadrage%20et%20Choix%20Materiaux/Rapport_complet_choix_materiaux_CP.pdf) et [Rapports/Cadrage et Choix Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf](../Rapports/Cadrage%20et%20Choix%20Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf).

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Cahier des charges et ONU R100](cahier-des-charges.md)
- [Optimisation topologique](optimisation-topologique.md)
- [Simulations V1 et V2](simulations-v1-v2.md)
