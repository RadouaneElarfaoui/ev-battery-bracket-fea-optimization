# -*- coding: utf-8 -*-
"""
Croquis comparatif matplotlib des deux options d'alignement des fixations chassis B
par rapport aux fixations batterie fixes A :
  - Option 1 : Alignement vertical (X_B = +-575 mm)
  - Option 2 : Alignement radial passant par le centre (X_B = +-732.7 mm)
"""
import math
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
OUT_PNG = os.path.join(BASE_DIR, "images", "comparaison_alignement_fixations.png")

PTS_A = {
    "A1": (-575.0, -565.0),
    "A2": (0.0, -565.0),
    "A3": (575.0, -565.0),
    "A4": (-575.0, 565.0),
    "A5": (0.0, 565.0),
    "A6": (575.0, 565.0),
}

XB_RAD = 720.0 * 575.0 / 565.0  # 732.743 mm

PTS_B_VERT = {
    "B1": (-575.0, -720.0),
    "B2": (0.0, -720.0),
    "B3": (575.0, -720.0),
    "B4": (-575.0, 720.0),
    "B5": (0.0, 720.0),
    "B6": (575.0, 720.0),
}

PTS_B_RAD = {
    "B1": (-XB_RAD, -720.0),
    "B2": (0.0, -720.0),
    "B3": (XB_RAD, -720.0),
    "B4": (-XB_RAD, 720.0),
    "B5": (0.0, 720.0),
    "B6": (XB_RAD, 720.0),
}


def draw_base(ax, title):
    # Support 1600 x 1575 mm
    sup = patches.Rectangle((-800, -787.5), 1600, 1575,
                            linewidth=2.0, edgecolor="#222222", facecolor="#F4F6F8", zorder=1)
    ax.add_patch(sup)

    # Empreinte pack batterie 1450 x 1259 mm
    bat = patches.Rectangle((-725, -629.5), 1450, 1259,
                            linewidth=1.5, linestyle="--", edgecolor="#2B6CB0",
                            facecolor="#EBF8FF", alpha=0.45, zorder=2)
    ax.add_patch(bat)

    # Axes repere passant par (0, 0)
    ax.axhline(0, color="#CBD5E0", linewidth=0.9, linestyle=":", zorder=2)
    ax.axvline(0, color="#CBD5E0", linewidth=0.9, linestyle=":", zorder=2)

    # Appui central Set_Centre (R = 60 mm)
    centre = patches.Circle((0, 0), 60.0, linewidth=1.6, edgecolor="#2F855A",
                            facecolor="#C6F6D5", zorder=4)
    ax.add_patch(centre)
    ax.text(0, -95, "Centre\n(0, 0) · R=60", ha="center", va="top",
            fontsize=8.5, fontweight="bold", color="#22543D",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85), zorder=6)

    # 6 attaches batterie fixes A1-A6 (R = 22 mm)
    for name, (x, y) in PTS_A.items():
        c = patches.Circle((x, y), 22.0, linewidth=1.5, edgecolor="#1A365D",
                           facecolor="#3182CE", zorder=5)
        ax.add_patch(c)
        dy = -42 if y < 0 else 42
        va = "top" if y < 0 else "bottom"
        if x == 0:
            dx = 34
            ha = "left"
            dy = 0
            va = "center"
        else:
            dx = 34 if x < 0 else -34
            ha = "left" if x < 0 else "right"
        ax.text(x + dx, y + dy * 0.2, name, ha=ha, va=va,
                fontsize=9, fontweight="bold", color="#1A365D", zorder=6)

    ax.set_title(title, fontsize=11.5, fontweight="bold", pad=12, color="#1A202C")
    ax.set_xlabel("X (mm)", fontsize=10)
    ax.set_ylabel("Y (mm)", fontsize=10)
    ax.set_xlim(-930, 930)
    ax.set_ylim(-940, 940)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, linestyle=":", linewidth=0.5, color="#CBD5E0", alpha=0.7)


def draw_B_holes(ax, pts_b, x_label_offset_mode):
    for name, (x, y) in pts_b.items():
        c = patches.Circle((x, y), 22.0, linewidth=1.5, edgecolor="#742A2A",
                           facecolor="#E53E3E", zorder=5)
        ax.add_patch(c)
        if x == 0:
            ax.text(x + 34, y, name, ha="left", va="center",
                    fontsize=9, fontweight="bold", color="#742A2A", zorder=6)
        else:
            if x_label_offset_mode == "vert":
                dx = -32 if x < 0 else 32
                ha = "right" if x < 0 else "left"
                ax.text(x + dx, y, name, ha=ha, va="center",
                        fontsize=9, fontweight="bold", color="#742A2A", zorder=6)
            else:
                dx = -34 if x < 0 else -34
                if x < 0:
                    ax.text(x - 30, y, name, ha="right", va="center",
                            fontsize=9, fontweight="bold", color="#742A2A", zorder=6)
                else:
                    ax.text(x - 32, y - 28 if y < 0 else y + 28, name, ha="right",
                            va="top" if y < 0 else "bottom",
                            fontsize=9, fontweight="bold", color="#742A2A", zorder=6)


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 8.8), dpi=200)
fig.patch.set_facecolor("white")

# --- PANNEAU 1 : Option 1 (Verticale) ---
draw_base(ax1, "Option 1 : Alignement vertical (X_B = ±575 mm)")
for x_col in (-575.0, 0.0, 575.0):
    ax1.plot([x_col, x_col], [-720.0, 720.0], color="#E53E3E", linewidth=2.0,
             linestyle="-.", alpha=0.85, zorder=3)
draw_B_holes(ax1, PTS_B_VERT, "vert")

# Cotations Option 1
ax1.annotate("", xy=(-575, -565), xytext=(-575, -720),
             arrowprops=dict(arrowstyle="<->", color="#9B2C2C", lw=1.4))
ax1.text(-605, -642, "d_AB = 155 mm", ha="right", va="center",
         fontsize=8.5, fontweight="bold", color="#9B2C2C",
         bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#FEB2B2", alpha=0.95), zorder=7)

ax1.text(0, 845, "X_B = X_A = -575 ; 0 ; +575 mm   |   Y_A = ±565 mm   |   Y_B = ±720 mm",
         ha="center", va="center", fontsize=8.5, color="#2D3748",
         bbox=dict(boxstyle="round,pad=0.25", fc="#EDF2F7", ec="#CBD5E0"))

ax1.text(0, -860, "Avantages : liaison courte (155 mm), idéale pour grille droite & choc Y",
         ha="center", va="center", fontsize=8.8, fontweight="bold", color="#2B6CB0")

# --- PANNEAU 2 : Option 2 (Radiale par le centre) ---
draw_base(ax2, "Option 2 : Alignement radial par le centre (X_B ≈ ±732,7 mm)")
ax2.plot([-XB_RAD, XB_RAD], [-720.0, 720.0], color="#E53E3E", linewidth=2.0,
         linestyle="-.", alpha=0.85, zorder=3)
ax2.plot([XB_RAD, -XB_RAD], [-720.0, 720.0], color="#E53E3E", linewidth=2.0,
         linestyle="-.", alpha=0.85, zorder=3)
ax2.plot([0.0, 0.0], [-720.0, 720.0], color="#E53E3E", linewidth=2.0,
         linestyle="-.", alpha=0.85, zorder=3)
draw_B_holes(ax2, PTS_B_RAD, "rad")

d_rad = math.hypot(XB_RAD - 575.0, 720.0 - 565.0)
ang = math.degrees(math.atan2(565.0, 575.0))

ax2.annotate("", xy=(575, 565), xytext=(XB_RAD, 720),
             arrowprops=dict(arrowstyle="<->", color="#9B2C2C", lw=1.4))
ax2.text(645, 648, "d_AB ≈ %.0f mm" % d_rad, ha="right", va="bottom",
         fontsize=8.5, fontweight="bold", color="#9B2C2C",
         bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#FEB2B2", alpha=0.95), zorder=7)

ax2.annotate("", xy=(800, -720), xytext=(XB_RAD, -720),
             arrowprops=dict(arrowstyle="<->", color="#4A5568", lw=1.2))
ax2.text(812, -720, "marge\n67 mm", ha="left", va="center",
         fontsize=7.8, color="#4A5568",
         bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#CBD5E0", alpha=0.95), zorder=7)

ax2.text(0, 845, "X_B ≈ ±732,7 mm (angle %.1f°)   |   Alignement B–A–Centre–A–B droit" % ang,
         ha="center", va="center", fontsize=8.5, color="#2D3748",
         bbox=dict(boxstyle="round,pad=0.25", fc="#EDF2F7", ec="#CBD5E0"))

ax2.text(0, -860, "Avantages : -22% effort vertical sous 28g X, poutres en X continues",
         ha="center", va="center", fontsize=8.8, fontweight="bold", color="#9B2C2C")

# Legende commune en bas
handles = [
    patches.Patch(facecolor="#F4F6F8", edgecolor="#222222", lw=1.5, label="Support (1 600 × 1 575 mm)"),
    patches.Patch(facecolor="#EBF8FF", edgecolor="#2B6CB0", ls="--", lw=1.5, label="Pack batterie fixe (1 450 × 1 259 mm)"),
    patches.Patch(facecolor="#3182CE", edgecolor="#1A365D", label="Attaches batterie fixes A1–A6 (R=22)"),
    patches.Patch(facecolor="#E53E3E", edgecolor="#742A2A", label="Attaches châssis B1–B6 (R=22)"),
    patches.Patch(facecolor="#C6F6D5", edgecolor="#2F855A", label="Appui central Set_Centre (R=60)"),
]
fig.legend(handles=handles, loc="lower center", ncol=5, frameon=True,
           fontsize=9, bbox_to_anchor=(0.5, 0.01))

fig.suptitle("Comparaison géométrique des alignements de fixations — Support Batterie M357",
             fontsize=14, fontweight="bold", y=0.975, color="#1A202C")

plt.tight_layout(rect=[0.01, 0.075, 0.99, 0.94])
plt.savefig(OUT_PNG, dpi=200)
print("Saved:", OUT_PNG)
