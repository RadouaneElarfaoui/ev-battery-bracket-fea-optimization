# -*- coding: utf-8 -*-
"""
Plan dimensionnel cote de l'Option 2 : alignement radial passant par le centre
(X_B = +-732.74 mm, Y_B = +-720 mm) pour le support batterie M357.
"""
import math
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
OUT_PNG = os.path.join(BASE_DIR, "images", "plan_cote_option2_radial.png")

XB = round(720.0 * 575.0 / 565.0, 2)  # 732.74 mm
YB = 720.0
XA = 575.0
YA = 565.0

PTS_A = {
    "A1": (-XA, -YA), "A2": (0.0, -YA), "A3": (XA, -YA),
    "A4": (-XA,  YA), "A5": (0.0,  YA), "A6": (XA,  YA),
}
PTS_B = {
    "B1": (-XB, -YB), "B2": (0.0, -YB), "B3": (XB, -YB),
    "B4": (-XB,  YB), "B5": (0.0,  YB), "B6": (XB,  YB),
}


def draw_dim_h(ax, x1, x2, y_line, y_ref1, y_ref2, label, color="#1A202C", text_dy=22):
    """Trace une cote horizontale avec lignes d'attache et fleches."""
    ax.plot([x1, x1], [y_ref1, y_line + (18 if y_line > y_ref1 else -18)],
            color=color, lw=0.8, ls="-", alpha=0.75, zorder=2)
    ax.plot([x2, x2], [y_ref2, y_line + (18 if y_line > y_ref2 else -18)],
            color=color, lw=0.8, ls="-", alpha=0.75, zorder=2)
    ax.annotate("", xy=(x1, y_line), xytext=(x2, y_line),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.2, shrinkA=0, shrinkB=0),
                zorder=6)
    ax.text(0.5 * (x1 + x2), y_line + text_dy, label, ha="center", va="center",
            fontsize=8.5, fontweight="bold", color=color,
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.92), zorder=7)


def draw_dim_v(ax, y1, y2, x_line, x_ref1, x_ref2, label, color="#1A202C", text_dx=28):
    """Trace une cote verticale avec lignes d'attache et fleches."""
    ax.plot([x_ref1, x_line + (18 if x_line > x_ref1 else -18)], [y1, y1],
            color=color, lw=0.8, ls="-", alpha=0.75, zorder=2)
    ax.plot([x_ref2, x_line + (18 if x_line > x_ref2 else -18)], [y2, y2],
            color=color, lw=0.8, ls="-", alpha=0.75, zorder=2)
    ax.annotate("", xy=(x_line, y1), xytext=(x_line, y2),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.2, shrinkA=0, shrinkB=0),
                zorder=6)
    ax.text(x_line + text_dx, 0.5 * (y1 + y2), label, ha="center", va="center",
            rotation=90, fontsize=8.5, fontweight="bold", color=color,
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.92), zorder=7)


fig, (ax, ax_tab) = plt.subplots(
    1, 2, figsize=(16.5, 9.2), dpi=200,
    gridspec_kw={"width_ratios": [2.25, 1.05]}
)
fig.patch.set_facecolor("white")

# 1. Enveloppes support et batterie
sup = patches.Rectangle((-800, -787.5), 1600, 1575,
                        lw=2.2, edgecolor="#1A202C", facecolor="#F7FAFC", zorder=1)
ax.add_patch(sup)

bat = patches.Rectangle((-725, -629.5), 1450, 1259,
                        lw=1.5, ls="--", edgecolor="#2B6CB0", facecolor="#EBF8FF", alpha=0.45, zorder=2)
ax.add_patch(bat)

ax.axhline(0, color="#A0AEC0", lw=0.9, ls="-.", zorder=2)
ax.axvline(0, color="#A0AEC0", lw=0.9, ls="-.", zorder=2)

# 2. Axes radiaux et axe central
ax.plot([-XB, XB], [-YB, YB], color="#C53030", lw=2.0, ls="-.", alpha=0.85, zorder=3)
ax.plot([XB, -XB], [-YB, YB], color="#C53030", lw=2.0, ls="-.", alpha=0.85, zorder=3)
ax.plot([0.0, 0.0], [-YB, YB], color="#C53030", lw=1.6, ls="-.", alpha=0.7, zorder=3)

# 3. Appui central
centre = patches.Circle((0, 0), 60.0, lw=1.8, edgecolor="#22543D", facecolor="#C6F6D5", zorder=4)
ax.add_patch(centre)
ax.text(0, 0, "Ø120\nR60", ha="center", va="center", fontsize=7.8, fontweight="bold", color="#22543D", zorder=6)

# 4. Attaches A (fixes) et B (radiales)
for name, (x, y) in PTS_A.items():
    ax.add_patch(patches.Circle((x, y), 22.0, lw=1.5, ec="#1A365D", fc="#3182CE", zorder=5))
    if x == 0:
        ax.text(x + 32, y, name, ha="left", va="center", fontsize=8.8, fontweight="bold", color="#1A365D", zorder=6)
    else:
        dx = -34 if x > 0 else 34
        ha = "right" if x > 0 else "left"
        ax.text(x + dx, y, name, ha=ha, va="center", fontsize=8.8, fontweight="bold", color="#1A365D", zorder=6)

for name, (x, y) in PTS_B.items():
    ax.add_patch(patches.Circle((x, y), 22.0, lw=1.5, ec="#742A2A", fc="#E53E3E", zorder=5))
    if x == 0:
        ax.text(x + 32, y, name, ha="left", va="center", fontsize=8.8, fontweight="bold", color="#742A2A", zorder=6)
    else:
        dx = 32 if x < 0 else -32
        ha = "left" if x < 0 else "right"
        dy = 28 if y < 0 else -28
        va = "bottom" if y < 0 else "top"
        ax.text(x + dx, y + dy, name, ha=ha, va=va, fontsize=8.8, fontweight="bold", color="#742A2A", zorder=6)

# 5. Cotations dimensionnelles exactes
# Horizontales haut
draw_dim_h(ax, -800, 800, 965, 787.5, 787.5, "Support : 1 600 mm", color="#1A202C", text_dy=26)
draw_dim_h(ax, -725, 725, 885, 629.5, 629.5, "Pack batterie : 1 450 mm", color="#2B6CB0", text_dy=24)
draw_dim_h(ax, -XB, XB, 815, 720, 720, "Entraxe B : 1 465,5 mm (±732,74)", color="#9B2C2C", text_dy=22)

# Horizontale bas (entraxe A + marge bord)
draw_dim_h(ax, -XA, XA, -860, -565, -565, "Entraxe A : 1 150 mm (±575)", color="#2B6CB0", text_dy=-26)
draw_dim_h(ax, XB, 800, -825, -720, -787.5, "67,3", color="#4A5568", text_dy=-22)

# Verticales gauche & droite
draw_dim_v(ax, -787.5, 787.5, -965, -800, -800, "Support : 1 575 mm", color="#1A202C", text_dx=-28)
draw_dim_v(ax, -629.5, 629.5, -875, -725, -725, "Pack : 1 259 mm", color="#2B6CB0", text_dx=-26)
draw_dim_v(ax, -YA, YA, 875, XA, XA, "Entraxe A : 1 130 mm (±565)", color="#2B6CB0", text_dx=26)
draw_dim_v(ax, -YB, YB, 955, XB, XB, "Entraxe B : 1 440 mm (±720)", color="#9B2C2C", text_dx=28)
draw_dim_v(ax, YB, 787.5, 825, 800, 800, "67,5", color="#4A5568", text_dx=24)

# Cotation diagonale d_AB et longueur totale B1-B6
d_ab = math.hypot(XB - XA, YB - YA)
L_diag = 2.0 * math.hypot(XB, YB)
ang = math.degrees(math.atan2(YA, XA))

ax.annotate("", xy=(XA, YA), xytext=(XB, YB),
            arrowprops=dict(arrowstyle="<->", color="#9B2C2C", lw=1.4))
ax.text(595, 675, "d_AB = %.1f mm" % d_ab, ha="right", va="bottom",
        fontsize=8.5, fontweight="bold", color="#9B2C2C",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#FEB2B2", alpha=0.95), zorder=7)

ax.text(-280, 290, "Diagonale B1–B6 = %.1f mm\nAngle = %.1f° (aligné sur Centre)" % (L_diag, ang),
        ha="center", va="center", rotation=44.5, fontsize=8.3, fontweight="bold", color="#9B2C2C",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#FEB2B2", alpha=0.92), zorder=7)

ax.set_title("Plan coté — Option 2 : Alignement radial par le centre (mm)",
             fontsize=12, fontweight="bold", pad=12, color="#1A202C")
ax.set_xlabel("X (mm)", fontsize=10)
ax.set_ylabel("Y (mm)", fontsize=10)
ax.set_xlim(-1060, 1060)
ax.set_ylim(-960, 1050)
ax.set_aspect("equal", adjustable="box")
ax.grid(True, ls=":", lw=0.5, color="#CBD5E0", alpha=0.7)

# 6. Cartouche technique et tableau des coordonnees
ax_tab.axis("off")
summary_txt = (
    "SPÉCIFICATIONS GÉOMÉTRIQUES — OPTION 2\n"
    "────────────────────────────────────────\n"
    "• Support plein     : 1 600 × 1 575 mm (e = 45 mm)\n"
    "• Pack batterie     : 1 450 × 1 259 × 169 mm (330 kg)\n"
    "• CG batterie       : (0 ; 0 ; +84,502) mm\n"
    "• Appui central     : (0 ; 0) · Ø 120 mm (R = 60 mm)\n"
    "• Pads A1–A6 & B1–B6: Ø 44 mm (R = 22 mm)\n"
    "• Distance A–B      : 221,1 mm (diagonale)\n"
    "• Diagonale totale  : 2 054,6 mm (angle 44,5°)\n"
    "• Marges bord (B)   : 67,3 mm (X) · 67,5 mm (Y)\n\n"
    "COORDONNÉES EXACTES (mm, repère centré)\n"
    "────────────────────────────────────────\n"
    "  Point    X (mm)     Y (mm)    Rôle\n"
    "  A1      -575,00    -565,00   Pack -> Support (fixe)\n"
    "  A2         0,00    -565,00   Pack -> Support (fixe)\n"
    "  A3      +575,00    -565,00   Pack -> Support (fixe)\n"
    "  A4      -575,00    +565,00   Pack -> Support (fixe)\n"
    "  A5         0,00    +565,00   Pack -> Support (fixe)\n"
    "  A6      +575,00    +565,00   Pack -> Support (fixe)\n"
    "  Centre     0,00       0,00   Appui central pack\n"
    "  B1      -732,74    -720,00   Support -> Châssis\n"
    "  B2         0,00    -720,00   Support -> Châssis\n"
    "  B3      +732,74    -720,00   Support -> Châssis\n"
    "  B4      -732,74    +720,00   Support -> Châssis\n"
    "  B5         0,00    +720,00   Support -> Châssis\n"
    "  B6      +732,74    +720,00   Support -> Châssis\n"
)
ax_tab.text(0.02, 0.96, summary_txt, va="top", ha="left", family="monospace",
            fontsize=8.7, color="#1A202C",
            bbox=dict(boxstyle="round,pad=0.6", fc="#F7FAFC", ec="#CBD5E0", lw=1.2),
            transform=ax_tab.transAxes)

handles = [
    patches.Patch(fc="#F7FAFC", ec="#1A202C", lw=1.5, label="Support (1 600 × 1 575 mm)"),
    patches.Patch(fc="#EBF8FF", ec="#2B6CB0", ls="--", lw=1.5, label="Pack batterie (1 450 × 1 259 mm)"),
    patches.Patch(fc="#3182CE", ec="#1A365D", label="Attaches batterie fixes A1–A6 (Ø44)"),
    patches.Patch(fc="#E53E3E", ec="#742A2A", label="Attaches châssis radiales B1–B6 (Ø44)"),
    patches.Patch(fc="#C6F6D5", ec="#22543D", label="Appui central Set_Centre (Ø120)"),
]
fig.legend(handles=handles, loc="lower center", ncol=5, frameon=True,
           fontsize=8.8, bbox_to_anchor=(0.5, 0.015))

fig.suptitle("Design coté dimensionnel — Support Batterie M357 (Option 2 : Alignement radial par le centre)",
             fontsize=13.5, fontweight="bold", y=0.975, color="#1A202C")

plt.tight_layout(rect=[0.01, 0.06, 0.99, 0.945])
plt.savefig(OUT_PNG, dpi=200)
print("Saved:", OUT_PNG)
