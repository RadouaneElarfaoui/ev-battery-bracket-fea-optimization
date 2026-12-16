---
type: exigences
tags: [onu-r100, cahier-des-charges, m1, chocs, modal, criteres]
derniere_maj: 2026-12-03
liens:
  - INDEX.md
  - pack-batterie.md
  - materiaux.md
  - optimisation-topologique.md
  - simulations-v1-v2.md
  - decisions-et-soutenance.md
---

# Cahier des charges et exigence normative (M357)

## 1. Réglementation ONU R100 (série 05)
- **Catégorie du véhicule** : **M1** (voiture particulière).
  - *Important* : **M1/N1** imposent les chocs les plus sévères du règlement. Les catégories **M2/N2** (~$17g$) et **M3/N3** (~$12g$) concernent des véhicules plus lourds (minibus, bus, camions), pas des voitures plus petites.
- **Annexe 9C (chocs sur composant SRSEE)** — limites supérieures du corridor M1 :
  - **Choc longitudinal** : $\pm 28g$ ($a_X = 274{,}68\text{ m/s}^2 = 274\,680\text{ mm/s}^2$).
  - **Choc transversal** : $\pm 15g$ ($a_Y = 147{,}15\text{ m/s}^2 = 147\,150\text{ mm/s}^2$).
  - **Poids propre (roulage normal)** : $1g$ en $-Z$ ($g_Z = -9\,810\text{ mm/s}^2$).
  - *Attention méthodologique* : $28g$ et $15g$ servent au pré-dimensionnement statique équivalent ; une homologation complète exige les profils temporels $a_X(t), a_Y(t)$ ($100\text{--}120\text{ ms}$) et les essais physiques.
- **Annexe 9A (vibrations)** : bande de travail / screening $7\text{--}50\text{ Hz}$.

## 2. Critères de validation du projet
- **Encombrement support** : $1\,600 \times 1\,575 \times 55\text{ mm}$.
- **Coefficient de sécurité statique équivalent** : $n = R_e / \sigma_{VM,\max} \ge 1{,}5$ ($\sigma_{adm} = 241{,}3\text{ MPa}$ pour Al 6010-T6 à $R_e = 362\text{ MPa}$).
- **Déplacement relatif cible** : $u_{rel} \le 3\text{ mm}$ (cible provisoire à confronter au jeu réel).
- **Critère modal** : 1ʳᵉ fréquence propre de l'ensemble chargé **$f_1 > 50\text{ Hz}$**.
- **Allègement** : gain de masse visé $\ge 15\,\%$ entre V0 (référence) et la meilleure architecture, à matériau 6010-T6 commun.
- **Tenue des liaisons** : vérification des efforts dans les 6 attaches A et 6 attaches B (aucun détachement).

## Journal des ajouts
- **2026-12-03** : Initialisation depuis [Rapports/Cadrage et Choix Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf](../Rapports/Cadrage%20et%20Choix%20Materiaux/M357_Cadrage_Sujet3_Version_finale.pdf) et précision sur les catégories M1 vs M2/M3 de l'ONU R100.

## Liens associés
- [Index de la mémoire](INDEX.md)
- [Pack batterie et fixations](pack-batterie.md)
- [Matériaux (Al 6010-T6 & DP600)](materiaux.md)
- [Optimisation topologique](optimisation-topologique.md)
- [Simulations V1 et V2](simulations-v1-v2.md)
- [Décisions et soutenance](decisions-et-soutenance.md)
