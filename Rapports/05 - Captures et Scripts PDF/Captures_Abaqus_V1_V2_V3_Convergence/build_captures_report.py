#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_captures_report.py
Copies all 16 PNGs (6 V1/V2/V3 + 8 V3 convergence renders + 2 convergence curves)
into both the Rapports folder and the coordinator artifact captures folder,
generates the 4-page landscape A4 PDF report:
  Rapports/M357_Captures_Abaqus_V1_V2_V3_et_Convergence.pdf
and the Markdown gallery:
  Rapports/Captures_Abaqus_V1_V2_V3_Convergence/Galerie_Captures_V1_V2_V3_Convergence.md
"""

import json
import os
import shutil

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

CONV_DIR = r"c:\Users\farid\Desktop\PROJET SUPPORT\Simulations\V3_Structure_Renforcee_130mm\Convergence_Globale_20_15_10_5mm"
CAPTURES_DIR = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\Captures_Abaqus_V1_V2_V3_Convergence"
ARTIFACT_CAPTURES_DIR = r"C:\Users\farid\.gemini\antigravity\brain\96ef4d91-b740-4bc1-9122-0f9cab241c69\captures"
PDF_OUT = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\M357_Captures_Abaqus_V1_V2_V3_et_Convergence.pdf"
MD_OUT = os.path.join(CAPTURES_DIR, "Galerie_Captures_V1_V2_V3_Convergence.md")

ALL_16_PNGS = [
    "V1_VonMises_Combine.png",
    "V1_Mode1_F1.png",
    "V2_VonMises_Combine.png",
    "V2_Mode1_F1.png",
    "V3_VonMises_Combine.png",
    "V3_Mode1_F1.png",
    "Cas1_20mm_VonMises.png",
    "Cas1_20mm_Mode1_F1.png",
    "Cas2_15mm_VonMises.png",
    "Cas2_15mm_Mode1_F1.png",
    "Cas3_12mm_VonMises.png",
    "Cas3_12mm_Mode1_F1.png",
    "Cas4_10mm_VonMises.png",
    "Cas4_10mm_Mode1_F1.png",
    "Courbe_1_Convergence_F1_Hz.png",
    "Courbe_2_Convergence_VonMises_MPa.png",
]


def add_header_footer(fig, title, subtitle, page_num, total_pages=5):
    fig.text(
        0.03, 0.962, title,
        fontsize=13.5, fontweight="bold", color="#14365d", ha="left", va="top",
    )
    fig.text(
        0.03, 0.934, subtitle,
        fontsize=9.2, color="#4a5568", ha="left", va="top",
    )
    fig.add_artist(plt.Line2D([0.03, 0.97], [0.916, 0.916], color="#1f4e79", lw=1.2, transform=fig.transFigure))
    fig.add_artist(plt.Line2D([0.03, 0.97], [0.042, 0.042], color="#cbd5e0", lw=0.8, transform=fig.transFigure))
    fig.text(
        0.03, 0.022,
        "Projet M357 — Support Batterie (Al 6010-T6) | Exigences : F1 > 50 Hz, sigma_adm = 241,3 MPa (Re = 362 MPa, n >= 1,5), u_max <= 3,0 mm",
        fontsize=7.8, color="#4a5568", ha="left", va="center",
    )
    fig.text(
        0.97, 0.022,
        f"Page {page_num} / {total_pages}",
        fontsize=8.2, fontweight="bold", color="#14365d", ha="right", va="center",
    )


def plot_img_panel(ax, img_path, caption, title_fs=8.0):
    img = mpimg.imread(img_path)
    ax.imshow(img)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_edgecolor("#cbd5e0")
        sp.set_linewidth(0.9)
    ax.set_title(caption, fontsize=title_fs, fontweight="bold", color="#1a202c", pad=4)


def main():
    os.makedirs(CAPTURES_DIR, exist_ok=True)
    os.makedirs(ARTIFACT_CAPTURES_DIR, exist_ok=True)

    # 1. Copy the two convergence curves into CAPTURES_DIR
    for cname in ("Courbe_1_Convergence_F1_Hz.png", "Courbe_2_Convergence_VonMises_MPa.png"):
        src = os.path.join(CONV_DIR, cname)
        dst = os.path.join(CAPTURES_DIR, cname)
        if not os.path.isfile(src):
            raise FileNotFoundError(f"Missing curve: {src}")
        shutil.copy2(src, dst)

    # 2. Verify all 16 PNGs exist in CAPTURES_DIR and copy to ARTIFACT_CAPTURES_DIR
    for fname in ALL_16_PNGS:
        src = os.path.join(CAPTURES_DIR, fname)
        if not os.path.isfile(src) or os.path.getsize(src) < 1024:
            raise FileNotFoundError(f"Missing or empty PNG: {src}")
        shutil.copy2(src, os.path.join(ARTIFACT_CAPTURES_DIR, fname))
    print(f"[OK] Verified & copied all 16 PNGs to {ARTIFACT_CAPTURES_DIR}")

    # Load convergence summary JSON
    with open(os.path.join(CONV_DIR, "convergence_globale_summary.json"), "r", encoding="utf-8") as f:
        summary = json.load(f)
    cases = summary["cases"]

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
    })

    # 3. Generate 4-page landscape A4 PDF
    with PdfPages(PDF_OUT) as pdf:
        # ---------------- PAGE 1 : V1, V2, V3 ----------------
        fig = plt.figure(figsize=(11.69, 8.27), facecolor="white")
        add_header_footer(
            fig,
            "1. Évolution de la conception — Captures Abaqus V1, V2 et V3",
            "Comparaison des champs de contrainte de Von Mises (cas combiné Poids + 28g X + 15g Y) et du Mode propre 1 (flexion Z)",
            page_num=1,
        )
        gs = fig.add_gridspec(3, 2, left=0.04, right=0.96, top=0.895, bottom=0.06, hspace=0.20, wspace=0.06)

        p1_items = [
            (0, 0, "V1_VonMises_Combine.png", "V1 (55 mm) — Von Mises : 160,0 MPa (IP) / 153,6 MPa (Viewer 75%)"),
            (0, 1, "V1_Mode1_F1.png",         "V1 (55 mm) — Mode 1 : F1 = 39,05 Hz (NON CONFORME < 50 Hz)"),
            (1, 0, "V2_VonMises_Combine.png", "V2 (130 mm) — Von Mises : 238,4 MPa (IP) / 432,0 MPa (Viewer 75%)"),
            (1, 1, "V2_Mode1_F1.png",         "V2 (130 mm) — Mode 1 : F1 = 51,84 Hz (CONFORME, +3,7 % vs 50 Hz)"),
            (2, 0, "V3_VonMises_Combine.png", "V3 (130 mm renf.) — Von Mises : 167,0 MPa (IP) / 227,8 MPa (Viewer 75%)"),
            (2, 1, "V3_Mode1_F1.png",         "V3 (130 mm renf.) — Mode 1 : F1 = 58,58 Hz (CONFORME, +17,2 % vs 50 Hz)"),
        ]
        for r, c, fn, cap in p1_items:
            ax = fig.add_subplot(gs[r, c])
            plot_img_panel(ax, os.path.join(CAPTURES_DIR, fn), cap, title_fs=7.8)

        pdf.savefig(fig, dpi=200)
        plt.close(fig)

        # ---------------- PAGE 2 : V3 Convergence Von Mises (Cas 1-4) ----------------
        fig = plt.figure(figsize=(11.69, 8.27), facecolor="white")
        add_header_footer(
            fig,
            "2. Convergence globale du maillage V3 — Contrainte de Von Mises (Cas 1 à Cas 4)",
            "Cas critique : Combine_Poids_X28g_Y15g (éléments C3D10, seule la taille globale de maillage varie : 20 / 15 / 12 / 10 mm)",
            page_num=2,
        )
        gs = fig.add_gridspec(2, 2, left=0.04, right=0.96, top=0.89, bottom=0.06, hspace=0.14, wspace=0.06)

        vm_files = [
            "Cas1_20mm_VonMises.png",
            "Cas2_15mm_VonMises.png",
            "Cas3_12mm_VonMises.png",
            "Cas4_10mm_VonMises.png",
        ]
        for idx, (cs, fn) in enumerate(zip(cases, vm_files)):
            r, col = divmod(idx, 2)
            ax = fig.add_subplot(gs[r, col])
            err_s = f" | ε = {cs['rel_err_VM_pct']:.2f}%" if cs["rel_err_VM_pct"] is not None else " (réf.)"
            el_str = f"{cs['support_elements']:,}".replace(",", " ")
            cap = (
                f"{cs['case_id']} ({cs['seed_mm']:g} mm, {el_str} él.) : "
                f"VM = {cs['max_mises_mpa']:.1f} MPa | P99,5 = {cs['p995_mises_mpa']:.1f} MPa{err_s}"
            )
            plot_img_panel(ax, os.path.join(CAPTURES_DIR, fn), cap, title_fs=7.9)

        pdf.savefig(fig, dpi=200)
        plt.close(fig)

        # ---------------- PAGE 3 : V3 Convergence Mode 1 F1 (Cas 1-4) ----------------
        fig = plt.figure(figsize=(11.69, 8.27), facecolor="white")
        add_header_footer(
            fig,
            "3. Convergence globale du maillage V3 — Mode propre 1 / F1 (Cas 1 à Cas 4)",
            "Vérification d'identité modale : même mode fondamental de flexion globale Z (>98 % énergie Z, M_eff,Z = 0,3621 à 0,3625)",
            page_num=3,
        )
        gs = fig.add_gridspec(2, 2, left=0.04, right=0.96, top=0.89, bottom=0.06, hspace=0.14, wspace=0.06)

        mod_files = [
            "Cas1_20mm_Mode1_F1.png",
            "Cas2_15mm_Mode1_F1.png",
            "Cas3_12mm_Mode1_F1.png",
            "Cas4_10mm_Mode1_F1.png",
        ]
        for idx, (cs, fn) in enumerate(zip(cases, mod_files)):
            r, col = divmod(idx, 2)
            ax = fig.add_subplot(gs[r, col])
            err_s = f" | ε_F1 = {cs['rel_err_F1_pct']:.2f}%" if cs["rel_err_F1_pct"] is not None else " | réf."
            ez = cs["mode1_verification"]["energy_fraction"]["Z"] * 100.0
            cap = (
                f"{cs['case_id']} ({cs['seed_mm']:g} mm — {cs['support_elements']:,} élém.) : "
                f"F1 = {cs['F1_hz']:.3f} Hz (Z: {ez:.1f}%){err_s}"
            ).replace(",", " ")
            plot_img_panel(ax, os.path.join(CAPTURES_DIR, fn), cap)

        pdf.savefig(fig, dpi=200)
        plt.close(fig)

        # ---------------- PAGE 4 : Convergence Curves + Clean 8-Column Summary Table ----------------
        fig = plt.figure(figsize=(11.69, 8.27), facecolor="white")
        add_header_footer(
            fig,
            "4. Courbes de convergence globale V3 et tableau de synthèse",
            "Critère de convergence 1 % atteint sur F1 dès le Cas 3 (12 mm : 0,99 %) — Toutes exigences ONU R100 / M357 CONFORMES",
            page_num=4,
        )
        gs_top = fig.add_gridspec(1, 2, left=0.032, right=0.968, top=0.892, bottom=0.415, wspace=0.045)
        ax1 = fig.add_subplot(gs_top[0, 0])
        plot_img_panel(ax1, os.path.join(CAPTURES_DIR, "Courbe_1_Convergence_F1_Hz.png"), "Courbe 1 — Convergence F1 (Exigence : F1 > 50,0 Hz)", title_fs=8.6)

        ax2 = fig.add_subplot(gs_top[0, 1])
        plot_img_panel(ax2, os.path.join(CAPTURES_DIR, "Courbe_2_Convergence_VonMises_MPa.png"), "Courbe 2 — Convergence Von Mises IP (Exigence : σ_adm ≤ 241,3 MPa)", title_fs=8.6)

        ax_tbl = fig.add_axes([0.035, 0.105, 0.93, 0.275])
        ax_tbl.axis("off")

        col_labels = [
            "Cas", "Taille\n(mm)", "Nœuds\nSUPPORT", "Éléments\nC3D10",
            "F1\n(Hz)", "ε_F1\n(%)", "VM max\n(MPa)", "ε_VM\n(%)"
        ]
        rows = []
        for cs in cases:
            rows.append([
                cs["case_id"],
                f"{cs['seed_mm']:g}",
                f"{cs['support_nodes']:,}".replace(",", " "),
                f"{cs['support_elements']:,}".replace(",", " "),
                f"{cs['F1_hz']:.3f}",
                "—" if cs["rel_err_F1_pct"] is None else f"{cs['rel_err_F1_pct']:.2f} %",
                f"{cs['max_mises_mpa']:.2f}",
                "—" if cs["rel_err_VM_pct"] is None else f"{cs['rel_err_VM_pct']:.2f} %",
            ])

        tbl = ax_tbl.table(
            cellText=rows,
            colLabels=col_labels,
            loc="center",
            cellLoc="center",
            bbox=[0.0, 0.04, 1.0, 0.92],
        )
        tbl.auto_set_font_size(False)
        tbl.set_fontsize(9.0)
        for (row, col), cell in tbl.get_celld().items():
            cell.set_edgecolor("#cbd5e0")
            if row == 0:
                cell.set_facecolor("#1f4e79")
                cell.set_text_props(color="white", fontweight="bold")
            elif row == 3:  # Cas 3 optimal highlighted
                cell.set_facecolor("#e8f4fd")
                if col in (0, 4, 5, 6):
                    cell.set_text_props(fontweight="bold", color="#14365d")
            elif row % 2 == 0:
                cell.set_facecolor("#f8fafc")

        fig.text(
            0.5, 0.068,
            "Maillage optimal recommandé : Cas 3 (12 mm, 398 257 élém. C3D10) — F1 = 58,003 Hz convergé < 1 % (ε = 0,99 %, +16,0 % vs 50 Hz)\n"
            "et VM max = 203,77 MPa < 241,3 MPa (n = 1,78).",
            ha="center", va="center", fontsize=8.0, fontweight="bold", color="#14365d",
        )

        pdf.savefig(fig, dpi=200)
        plt.close(fig)

        # ---------------- PAGE 5 : Synthèse des Évolutions (V1 -> V2 -> V3) & Conformité ----------------
        fig = plt.figure(figsize=(11.69, 8.27), facecolor="white")
        add_header_footer(
            fig,
            "5. Synthèse des Évolutions (V1 → V2 → V3) & Conformité au Cahier des Charges",
            "Évolutions géométriques CAO (Al 6010-T6, pack 330 kg) et vérification de conformité aux exigences ONU R100 / M357",
            page_num=5,
        )

        # Section A header
        fig.text(
            0.035, 0.895,
            "A. Ce qui a été changé entre les trois versions (V1 → V2 → V3)",
            fontsize=10.8, fontweight="bold", color="#14365d", ha="left", va="top",
        )

        # Two side-by-side cards for V1->V2 and V2->V3
        from matplotlib.patches import FancyBboxPatch

        # Card 1: V1 -> V2
        ax_c1 = fig.add_axes([0.035, 0.495, 0.452, 0.372])
        ax_c1.set_xlim(0, 1)
        ax_c1.set_ylim(0, 1)
        ax_c1.axis("off")
        ax_c1.add_patch(FancyBboxPatch((0.0, 0.0), 1.0, 1.0, boxstyle="round,pad=0.015,rounding_size=0.025",
                                       facecolor="#f4f8fc", edgecolor="#2e75b6", linewidth=1.3))
        ax_c1.add_patch(FancyBboxPatch((0.0, 0.855), 1.0, 0.145, boxstyle="round,pad=0.015,rounding_size=0.025",
                                       facecolor="#1f4e79", edgecolor="#1f4e79", linewidth=0.5))
        ax_c1.text(0.03, 0.925, "ÉTAPE 1 : Évolutions V1 (55 mm) → V2 (130 mm)",
                   fontsize=9.5, fontweight="bold", color="white", va="center", ha="left")
        v1_v2_lines = [
            ("Objectif :", "augmenter la rigidité (F1 > 50 Hz) tout en allégeant."),
            ("Hauteur :", "55 → 130 mm (+75 mm) ; profilés 48 → 84 à 120 mm."),
            ("Parois :", "G1–G5 : 3–4 → 2,0–2,2 mm ; G6–G7 : 3 → 1,89–1,90 mm."),
            ("Largeurs :", "profilés G3, G4 et G7 réduits de 4 à 8 mm."),
            ("Renforts :", "6 plaques internes 3,2 mm (appuis B) + congés R = 4,5 / 6 mm."),
            ("Gains :", "masse 40,41 → 34,25 kg (−15,2 %), flèche −45 % (3,36 → 1,85 mm),"),
            ("", "fréquence propre F1 : 39,05 → 51,84 Hz (+32,8 %)."),
            ("Limite :", "contrainte limite à l'angle vif G1/G3 (238,38 MPa IP, n = 1,52)."),
        ]
        y_pos = 0.785
        for bold_k, rest in v1_v2_lines:
            if bold_k:
                ax_c1.text(0.03, y_pos, f"• {bold_k}", fontsize=7.6, fontweight="bold", color="#14365d", va="top", ha="left")
                ax_c1.text(0.22, y_pos, rest, fontsize=7.5, color="#1a202c", va="top", ha="left")
            else:
                ax_c1.text(0.22, y_pos, rest, fontsize=7.5, color="#1a202c", va="top", ha="left")
            y_pos -= 0.095 if bold_k else 0.085

        # Card 2: V2 -> V3
        ax_c2 = fig.add_axes([0.513, 0.495, 0.452, 0.372])
        ax_c2.set_xlim(0, 1)
        ax_c2.set_ylim(0, 1)
        ax_c2.axis("off")
        ax_c2.add_patch(FancyBboxPatch((0.0, 0.0), 1.0, 1.0, boxstyle="round,pad=0.015,rounding_size=0.025",
                                       facecolor="#f2faf5", edgecolor="#1e6b34", linewidth=1.3))
        ax_c2.add_patch(FancyBboxPatch((0.0, 0.855), 1.0, 0.145, boxstyle="round,pad=0.015,rounding_size=0.025",
                                       facecolor="#1e6b34", edgecolor="#1e6b34", linewidth=0.5))
        ax_c2.text(0.03, 0.925, "ÉTAPE 2 : Évolutions V2 (130 mm) → V3 (130 mm renforcée)",
                   fontsize=9.5, fontweight="bold", color="white", va="center", ha="left")
        v2_v3_lines = [
            ("Objectif :", "réduire les concentrations de contraintes et sécuriser F1."),
            ("Base CAO :", "1 600 × 1 575 × 130 mm, 6 A / 6 B et plaques internes B gardés."),
            ("Parois :", "G1–G5 portées à 3,0 mm (+0,8 à +1,0 mm) ; G6–G7 à 2,0 mm."),
            ("Congés :", "rayons R = 12 mm sur 104 arêtes (vs 24 en V2, incl. G1/G3)."),
            ("Statique :", "contrainte IP −30 % à 15 mm (238,38 → 166,96 MPa, n = 2,17),"),
            ("", "203,77 MPa à 12 mm (n = 1,78), 218,22 MPa à 10 mm (n = 1,66)."),
            ("Modal :", "F1 = 58,58 Hz (15 mm) / 58,00 Hz (12 mm) ; flèche 1,52–1,62 mm."),
            ("Masse :", "45,50 kg (+11,25 kg vs V2 ; +5,09 kg vs V1), conformité totale."),
        ]
        y_pos = 0.785
        for bold_k, rest in v2_v3_lines:
            if bold_k:
                ax_c2.text(0.03, y_pos, f"• {bold_k}", fontsize=7.6, fontweight="bold", color="#166534", va="top", ha="left")
                ax_c2.text(0.22, y_pos, rest, fontsize=7.5, color="#1a202c", va="top", ha="left")
            else:
                ax_c2.text(0.22, y_pos, rest, fontsize=7.5, color="#1a202c", va="top", ha="left")
            y_pos -= 0.095 if bold_k else 0.085

        # Section B header
        fig.text(
            0.035, 0.455,
            "B. Tableau comparatif de conformité au cahier des charges (V1, V2, V3)",
            fontsize=10.8, fontweight="bold", color="#14365d", ha="left", va="top",
        )

        ax_comp = fig.add_axes([0.035, 0.142, 0.93, 0.292])
        ax_comp.axis("off")

        comp_cols = [
            "Version",
            "Contrainte max Von Mises (MPa) & Coeff. n\n[IP — cas combiné, n = Re / σ_VM,max]",
            "1re Fréquence propre F1 (Hz)\n[Mode 1 — flexion Z]",
            "Statut\n(Conforme / Non conforme)",
        ]
        comp_rows = [
            [
                "V1 — Grille originale\n(55 mm, 40,41 kg)",
                "160,04 MPa  →  n = 2,26\n(≤ σ_adm = 241,3 MPa)",
                "39,05 Hz\n(−21,9 % vs 50 Hz)",
                "NON CONFORME\nF1 = 39,05 Hz < 50 Hz",
            ],
            [
                "V2 — Grille améliorée\n(130 mm, 34,25 kg)",
                "238,38 MPa  →  n = 1,52\n(très proche de σ_adm = 241,3 MPa)",
                "51,84 Hz\n(+3,7 % vs 50 Hz)",
                "CONFORME (LIMITE)\nF1 > 50 Hz | σ_VM ≈ σ_adm",
            ],
            [
                "V3 — Grille 130 mm renforcée\n(parois 3/2 mm, R=12 mm, 45,50 kg)",
                "15 mm : 166,96 MPa (n=2,17) | 12 mm : 203,77 MPa (n=1,78)\n10 mm : 218,22 MPa (n = 1,66 ≥ 1,5)",
                "58,58 Hz (15 mm) | 58,00 Hz (12 mm)\n57,71 Hz (10 mm) — +15,4 à +17,2 %",
                "CONFORME\nF1 > 50 Hz & σ_VM < 241,3 MPa",
            ],
        ]

        ctbl = ax_comp.table(
            cellText=comp_rows,
            colLabels=comp_cols,
            loc="center",
            cellLoc="center",
            colWidths=[0.22, 0.36, 0.22, 0.20],
            bbox=[0.0, 0.0, 1.0, 1.0],
        )
        ctbl.auto_set_font_size(False)
        ctbl.set_fontsize(7.8)
        for (row, col), cell in ctbl.get_celld().items():
            cell.set_edgecolor("#cbd5e0")
            if row == 0:
                cell.set_facecolor("#14365d")
                cell.set_text_props(color="white", fontweight="bold", fontsize=8.3)
            elif col == 0:
                cell.set_facecolor("#f8fafc" if row != 3 else "#eef8f0")
                cell.set_text_props(fontweight="bold", color="#14365d")
            elif col == 3:
                if row == 1:
                    cell.set_facecolor("#fde8e8")
                    cell.set_text_props(color="#9b1c1c", fontweight="bold")
                elif row == 2:
                    cell.set_facecolor("#fef3c7")
                    cell.set_text_props(color="#92400e", fontweight="bold")
                elif row == 3:
                    cell.set_facecolor("#def7ec")
                    cell.set_text_props(color="#166534", fontweight="bold")
            else:
                cell.set_facecolor("white" if row != 3 else "#f7fcf9")

        # Crisp formula & requirements reminder bar at bottom of Page 5
        ax_bar = fig.add_axes([0.035, 0.052, 0.93, 0.074])
        ax_bar.set_xlim(0, 1)
        ax_bar.set_ylim(0, 1)
        ax_bar.axis("off")
        ax_bar.add_patch(FancyBboxPatch((0.0, 0.0), 1.0, 1.0, boxstyle="round,pad=0.01,rounding_size=0.08",
                                        facecolor="#edf2f7", edgecolor="#1f4e79", linewidth=1.1))
        ax_bar.text(
            0.5, 0.70,
            r"Critère statique (Al 6010-T6, $R_e = 362\ \mathrm{MPa}$, $n_{\min} = 1{,}5$) :   "
            r"$n = R_e / \sigma_{\mathrm{VM,max}} \geq n_{\min} \;\;\Leftrightarrow\;\; \sigma_{\mathrm{VM,max}} \leq \sigma_{\mathrm{adm}} = R_e / n_{\min} = 362 / 1{,}5 = 241{,}3\ \mathrm{MPa}$",
            ha="center", va="center", fontsize=8.4, fontweight="bold", color="#14365d",
        )
        ax_bar.text(
            0.5, 0.26,
            r"Exigences ONU R100 / M357 :   $F_1 > 50{,}0\ \mathrm{Hz}$   |   $\sigma_{\mathrm{VM,max}}\ (\mathrm{IP}) \leq 241{,}3\ \mathrm{MPa}\ (n \geq 1{,}5)$   |   $u_{\max} \leq 3{,}0\ \mathrm{mm}$",
            ha="center", va="center", fontsize=8.2, color="#2d3748",
        )

        pdf.savefig(fig, dpi=200)
        plt.close(fig)

    print(f"[OK] Wrote PDF: {PDF_OUT} ({os.path.getsize(PDF_OUT):,} bytes)")

    # 4. Generate Markdown gallery
    md_lines = [
        "# Galerie des Captures Abaqus — V1, V2, V3 et Convergence Globale V3",
        "",
        "**Projet :** Support Batterie M357 (`Al 6010-T6`, $R_e = 362\\ \\text{MPa}$, $\\sigma_{\\text{adm}} = 241{,}3\\ \\text{MPa}$ ($n \\ge 1{,}5$), $F_1 > 50\\ \\text{Hz}$, $u_{\\max} \\le 3{,}0\\ \\text{mm}$)  ",
        "**Rapport PDF compilé :** [`M357_Captures_Abaqus_V1_V2_V3_et_Convergence.pdf`](../M357_Captures_Abaqus_V1_V2_V3_et_Convergence.pdf)",
        "",
        "---",
        "",
        "## 1. Comparaison des versions V1, V2 et V3",
        "",
        "| Version | Géométrie | $F_1$ (Hz) | Statut modal ($\\ge 50\\ \\text{Hz}$) | $\\sigma_{\\text{VM,max}}$ IP (MPa) | $\\sigma_{\\text{VM,max}}$ Viewer Avg 75% (MPa) |",
        "| :--- | :--- | :---: | :---: | :---: | :---: |",
        "| **V1** | Grille originale 55 mm | **39,049** | Non conforme (−21,9 %) | 160,04 | 153,62 |",
        "| **V2** | Grille renforcée 130 mm | **51,839** | Conforme (+3,7 %) | 238,38 | 432,03 |",
        "| **V3** | Grille 130 mm parois renforcées | **58,581** | Conforme (+17,2 %) | 166,96 | 227,82 |",
        "",
        "### V1 — Grille originale 55 mm",
        "![V1 Von Mises Combiné](./V1_VonMises_Combine.png)",
        "![V1 Mode 1 F1](./V1_Mode1_F1.png)",
        "",
        "### V2 — Grille 130 mm",
        "![V2 Von Mises Combiné](./V2_VonMises_Combine.png)",
        "![V2 Mode 1 F1](./V2_Mode1_F1.png)",
        "",
        "### V3 — Grille 130 mm parois renforcées",
        "![V3 Von Mises Combiné](./V3_VonMises_Combine.png)",
        "![V3 Mode 1 F1](./V3_Mode1_F1.png)",
        "",
        "---",
        "",
        "## 2. V3 Convergence Globale — Contrainte de Von Mises (Cas 1 à Cas 4)",
        "",
        "Cas critique : `Combine_Poids_X28g_Y15g` (éléments C3D10, maillages 20 / 15 / 12 / 10 mm).",
        "",
        "### Cas 1 (20 mm — 231 928 éléments C3D10) : $\\sigma_{\\text{VM,max}} = 148{,}97\\ \\text{MPa}$ ($P_{99{,}5} = 63{,}74\\ \\text{MPa}$)",
        "![Cas 1 20mm Von Mises](./Cas1_20mm_VonMises.png)",
        "",
        "### Cas 2 (15 mm — 303 924 éléments C3D10) : $\\sigma_{\\text{VM,max}} = 166{,}96\\ \\text{MPa}$ ($\\varepsilon = 12{,}07\\ \\%$, $P_{99{,}5} = 66{,}67\\ \\text{MPa}$)",
        "![Cas 2 15mm Von Mises](./Cas2_15mm_VonMises.png)",
        "",
        "### Cas 3 (12 mm — 398 257 éléments C3D10) : $\\sigma_{\\text{VM,max}} = 203{,}77\\ \\text{MPa}$ ($\\varepsilon = 22{,}05\\ \\%$, $P_{99{,}5} = 68{,}67\\ \\text{MPa}$)",
        "![Cas 3 12mm Von Mises](./Cas3_12mm_VonMises.png)",
        "",
        "### Cas 4 (10 mm — 500 678 éléments C3D10) : $\\sigma_{\\text{VM,max}} = 218{,}22\\ \\text{MPa}$ ($\\varepsilon = 7{,}09\\ \\%$, $P_{99{,}5} = 69{,}28\\ \\text{MPa}$, $\\varepsilon_{P_{99{,}5}} = 0{,}88\\ \\%$)",
        "![Cas 4 10mm Von Mises](./Cas4_10mm_VonMises.png)",
        "",
        "---",
        "",
        "## 3. V3 Convergence Globale — Mode propre 1 / $F_1$ (Cas 1 à Cas 4)",
        "",
        "### Cas 1 (20 mm) : $F_1 = 59{,}791\\ \\text{Hz}$ (flexion Z, 98,1 % énergie Z)",
        "![Cas 1 20mm Mode 1](./Cas1_20mm_Mode1_F1.png)",
        "",
        "### Cas 2 (15 mm) : $F_1 = 58{,}581\\ \\text{Hz}$ ($\\varepsilon = 2{,}02\\ \\%$, 98,5 % énergie Z)",
        "![Cas 2 15mm Mode 1](./Cas2_15mm_Mode1_F1.png)",
        "",
        "### Cas 3 (12 mm) : $F_1 = 58{,}003\\ \\text{Hz}$ ($\\varepsilon = 0{,}99\\ \\% < 1\\ \\%$, 98,7 % énergie Z)",
        "![Cas 3 12mm Mode 1](./Cas3_12mm_Mode1_F1.png)",
        "",
        "### Cas 4 (10 mm) : $F_1 = 57{,}705\\ \\text{Hz}$ ($\\varepsilon = 0{,}51\\ \\% < 1\\ \\%$, 98,8 % énergie Z)",
        "![Cas 4 10mm Mode 1](./Cas4_10mm_Mode1_F1.png)",
        "",
        "---",
        "",
        "## 4. Courbes de convergence globale V3 et tableau récapitulatif",
        "",
        "![Courbe 1 Convergence F1](./Courbe_1_Convergence_F1_Hz.png)",
        "![Courbe 2 Convergence Von Mises](./Courbe_2_Convergence_VonMises_MPa.png)",
        "",
        "| Cas | Taille (mm) | Nœuds `SUPPORT` | Éléments C3D10 | $F_1$ (Hz) | $\\varepsilon_{F_1}$ (%) | $\\sigma_{\\text{VM,max}}$ (MPa) | $\\varepsilon_{\\text{VM}}$ (%) | $P_{99{,}5}$ (MPa) | $\\varepsilon_{P_{99{,}5}}$ (%) | CPU (s) | Wall actif (s) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for cs in cases:
        ef1 = "—" if cs["rel_err_F1_pct"] is None else f"{cs['rel_err_F1_pct']:.2f} %"
        evm = "—" if cs["rel_err_VM_pct"] is None else f"{cs['rel_err_VM_pct']:.2f} %"
        ep = "—" if cs["rel_err_p995_pct"] is None else f"{cs['rel_err_p995_pct']:.2f} %"
        md_lines.append(
            f"| **{cs['case_id']}** | {cs['seed_mm']:g} | {cs['support_nodes']:,} | {cs['support_elements']:,} | "
            f"**{cs['F1_hz']:.3f}** | {ef1} | **{cs['max_mises_mpa']:.2f}** | {evm} | "
            f"{cs['p995_mises_mpa']:.2f} | {ep} | {cs['timing']['total_cpu_s']:.0f} | {cs['timing']['total_wall_s']:.0f} |"
            .replace(",", " ")
        )

    md_lines.extend([
        "",
        "**Maillage optimal retenu :** **Cas 3 (12 mm, 398 257 éléments C3D10)** — critère $< 1\\ \\%$ atteint sur $F_1$ (`0,99 %`), champ nominal $P_{99{,}5}$ à `0,87 %` du 10 mm, évitant le surcoût modal hors-cœur (`×4,2`) du Cas 4 (10 mm).",
        "",
    ])

    with open(MD_OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
    print(f"[OK] Wrote Markdown gallery: {MD_OUT}")


if __name__ == "__main__":
    main()
