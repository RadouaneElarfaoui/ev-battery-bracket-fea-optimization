# -*- coding: utf-8 -*-
"""
Trace les courbes de convergence de l'optimisation topologique (etape 9)
a partir de resultats/opt_history.csv.
"""
import csv
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
HIST_CSV = os.path.join(BASE_DIR, "resultats", "opt_history.csv")
OUT_PNG = os.path.join(BASE_DIR, "images", "etape9_courbes_convergence.png")

cycles, obj, se_x, se_y, f1, vfrac = [], [], [], [], [], []
with open(HIST_CSV, 'r') as f:
    reader = csv.DictReader(f)
    for r in reader:
        cycles.append(int(r["cycle"]))
        obj.append(float(r["objective"]))
        se_x.append(float(r["SE_X_Nmm"]))
        se_y.append(float(r["SE_Y_Nmm"]))
        f1.append(float(r["f1_Hz"]))
        vfrac.append(float(r["vol_fraction"]) * 100.0)

fig, axes = plt.subplots(3, 1, figsize=(9.5, 10.5), sharex=True)
fig.patch.set_facecolor('white')

# 1. Objectif / Energies de deformation
ax1 = axes[0]
ax1.plot(cycles, obj, 'o-', color='#1f77b4', linewidth=2.2, markersize=5, label='Objectif multi-cas (normalise)')
ax1.set_ylabel('Objectif pondere (-)', fontsize=11, fontweight='bold')
ax1.set_title('Convergence de l optimisation topologique (OptProcess_Support)', fontsize=13, fontweight='bold', pad=10)
ax1.grid(True, linestyle='--', alpha=0.5)
ax1.legend(loc='upper right', fontsize=9.5)

# 2. Fraction volumique (%)
ax2 = axes[1]
ax2.plot(cycles, vfrac, 's-', color='#2ca02c', linewidth=2.2, markersize=5, label='Fraction volumique (%)')
ax2.axhline(32.0, color='#d62728', linestyle='--', linewidth=1.6, label='Contrainte cible max = 32,0 %')
ax2.set_ylabel('Volume conserve (%)', fontsize=11, fontweight='bold')
ax2.set_ylim(15.0, 40.0)
ax2.grid(True, linestyle='--', alpha=0.5)
ax2.legend(loc='lower right', fontsize=9.5)

# 3. 1ere frequence propre f1 (Hz)
ax3 = axes[2]
ax3.plot(cycles, f1, '^-', color='#9467bd', linewidth=2.2, markersize=5.5, label='1ere frequence propre f1 (Hz)')
ax3.axhline(50.0, color='#d62728', linestyle='--', linewidth=1.6, label='Seuil minimal projet f1 >= 50 Hz')
ax3.set_ylabel('Frequence f1 (Hz)', fontsize=11, fontweight='bold')
ax3.set_xlabel('Cycle de conception (Design Cycle)', fontsize=11, fontweight='bold')
ax3.set_ylim(0.0, max(125.0, max(f1) * 1.12))
tick_step = 3 if len(cycles) > 20 else 1
ticks = list(range(0, cycles[-1] + 1, tick_step))
if cycles[-1] not in ticks:
    ticks.append(cycles[-1])
ax3.set_xticks(ticks)
ax3.grid(True, linestyle='--', alpha=0.5)
ax3.legend(loc='lower right', fontsize=9.5)

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=180, bbox_inches='tight')
print("Saved convergence plot:", OUT_PNG)
