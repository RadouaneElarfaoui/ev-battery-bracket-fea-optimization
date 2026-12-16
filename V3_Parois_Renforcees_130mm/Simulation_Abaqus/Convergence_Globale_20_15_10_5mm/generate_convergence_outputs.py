#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
generate_convergence_outputs.py
Aggregates Cas1..Cas4 results.json into convergence_globale_summary.json
and generates the two publication-quality PNG convergence curves:
  - Courbe_1_Convergence_F1_Hz.png
  - Courbe_2_Convergence_VonMises_MPa.png
"""

import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

BASE_DIR = r"c:\Users\farid\Desktop\PROJET SUPPORT\Simulations\V3_Structure_Renforcee_130mm\Convergence_Globale_20_15_10_5mm"

CASE_ORDER = [
    ("Cas1", "Cas1_20mm"),
    ("Cas2", "Cas2_15mm"),
    ("Cas3", "Cas3_12mm"),
    ("Cas4", "Cas4_10mm"),
]


def fmt_int_fr(x):
    return f"{int(round(x)):,}".replace(",", " ")


def rel_err(curr, prev):
    if prev is None or prev == 0 or curr is None:
        return None, None
    signed = 100.0 * (curr - prev) / abs(prev)
    return round(abs(signed), 3), round(signed, 3)


def main():
    meta_path = os.path.join(BASE_DIR, "build_metadata.json")
    with open(meta_path, "r", encoding="utf-8") as f:
        build_meta = json.load(f)

    cases = []
    transitions = []

    prev = None
    for cid, folder in CASE_ORDER:
        res_path = os.path.join(BASE_DIR, folder, "results.json")
        if not os.path.isfile(res_path):
            raise FileNotFoundError(f"Missing results.json: {res_path}")
        with open(res_path, "r", encoding="utf-8") as f:
            r = json.load(f)

        sup = r.get("instances", {}).get("SUPPORT", {})
        sup_nodes = int(sup.get("num_nodes", r["num_nodes"]))
        sup_elems = int(sup.get("num_elements", r["num_elements"]))

        f1 = r["modal"]["F1_hz"]
        vm = r["static"]["max_mises_mpa"]
        p99 = r["static"]["p99_mises_mpa"]
        p995 = r["static"]["p995_mises_mpa"]
        p999 = r["static"]["p999_mises_mpa"]

        err_f1_abs, err_f1_sgn = rel_err(f1, prev["F1_hz"] if prev else None)
        err_vm_abs, err_vm_sgn = rel_err(vm, prev["max_mises_mpa"] if prev else None)
        err_p995_abs, err_p995_sgn = rel_err(p995, prev["p995_mises_mpa"] if prev else None)
        err_p99_abs, err_p99_sgn = rel_err(p99, prev["p99_mises_mpa"] if prev else None)

        steps_max = {
            sname: {
                "max_mises_mpa": sdata["max_mises_mpa"],
                "p995_mises_mpa": sdata["p995_mises_mpa"],
                "max_element_label": sdata["max_element_label"],
                "max_element_coords_mm": sdata["max_element_coords_mm"],
                "dist_to_bc_mm": sdata["dist_to_bc_mm"],
                "peak_location_type": sdata["peak_location_type"],
                "max_U_mm": sdata["max_U_mm"],
            }
            for sname, sdata in r["static"]["steps"].items()
        }

        entry = {
            "case_id": cid,
            "case_name": r["case_name"],
            "seed_mm": r["seed_mm"],
            "support_nodes": sup_nodes,
            "support_elements": sup_elems,
            "total_odb_nodes": r["num_nodes"],
            "total_odb_elements": r["num_elements"],
            "F1_hz": f1,
            "modes_1_to_5_hz": [m["frequency_hz"] for m in r["modal"]["modes_1_to_5"]],
            "mode1_verification": r["modal"]["mode1_verification"],
            "critical_step": r["static"]["critical_step"],
            "max_mises_mpa": vm,
            "max_element_label": r["static"]["max_element_label"],
            "max_element_coords_mm": r["static"]["max_element_coords_mm"],
            "p99_mises_mpa": p99,
            "p995_mises_mpa": p995,
            "p999_mises_mpa": p999,
            "peak_to_p99_ratio": r["static"]["peak_to_p99_ratio"],
            "peak_to_p995_ratio": r["static"]["peak_to_p995_ratio"],
            "dist_to_bc_mm": r["static"]["dist_to_bc_mm"],
            "peak_on_bc_node": r["static"]["peak_on_bc_node"],
            "peak_near_bc": r["static"]["peak_near_bc"],
            "peak_location_type": r["static"]["peak_location_type"],
            "max_U_mm": r["static"]["max_U_mm"],
            "steps_summary": steps_max,
            "timing": r["timing"],
            "rel_err_F1_pct": err_f1_abs,
            "delta_F1_pct": err_f1_sgn,
            "rel_err_VM_pct": err_vm_abs,
            "delta_VM_pct": err_vm_sgn,
            "rel_err_p995_pct": err_p995_abs,
            "delta_p995_pct": err_p995_sgn,
            "rel_err_p99_pct": err_p99_abs,
            "delta_p99_pct": err_p99_sgn,
        }
        cases.append(entry)

        if prev is not None:
            transitions.append({
                "from_case": prev["case_id"],
                "to_case": cid,
                "label": f"{prev['case_id']} ({prev['seed_mm']:g} mm) -> {cid} ({r['seed_mm']:g} mm)",
                "elem_ratio": round(sup_elems / prev["support_elements"], 3),
                "rel_err_F1_pct": err_f1_abs,
                "delta_F1_pct": err_f1_sgn,
                "F1_converged_1pct": bool(err_f1_abs is not None and err_f1_abs < 1.0),
                "rel_err_VM_pct": err_vm_abs,
                "delta_VM_pct": err_vm_sgn,
                "VM_converged_1pct": bool(err_vm_abs is not None and err_vm_abs < 1.0),
                "rel_err_p995_pct": err_p995_abs,
                "delta_p995_pct": err_p995_sgn,
                "p995_converged_1pct": bool(err_p995_abs is not None and err_p995_abs < 1.0),
                "rel_err_p99_pct": err_p99_abs,
                "delta_p99_pct": err_p99_sgn,
            })

        prev = entry

    summary = {
        "study": "Etude de convergence globale du maillage - Modele V3 (Support_grille, C3D10)",
        "consolidated_cae": build_meta["consolidated_cae"],
        "source_cae_original_path": build_meta["source_cae_original_path"],
        "size_adaptation_note": build_meta["size_adaptation_note"],
        "requirements": {
            "F1_min_hz": 50.0,
            "convergence_criterion_pct": 1.0,
            "material": "Al 6010-T6",
            "Re_mpa": 362.0,
            "safety_factor": 1.5,
            "sigma_adm_mpa": 241.3,
            "u_max_mm": 3.0,
        },
        "cases": cases,
        "transitions": transitions,
    }

    summary_path = os.path.join(BASE_DIR, "convergence_globale_summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(f"[OK] Wrote {summary_path}")

    # Common matplotlib styling
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10.5,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "axes.labelweight": "bold",
        "legend.fontsize": 9.5,
        "figure.dpi": 300,
    })

    elems = [c["support_elements"] for c in cases]
    seeds = [c["seed_mm"] for c in cases]
    f1s = [c["F1_hz"] for c in cases]
    vms = [c["max_mises_mpa"] for c in cases]
    p995s = [c["p995_mises_mpa"] for c in cases]

    # ------------------------------------------------------------------
    # COURBE 1 : Convergence F1 (Hz) vs Nombre d'elements
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.plot(
        elems, f1s,
        color="#1f4e79", marker="o", markersize=8.5, linewidth=2.4,
        markerfacecolor="#2e75b6", markeredgecolor="#0f2c47", markeredgewidth=1.3,
        label="Première fréquence propre $F_1$ (Mode 1 — flexion Z)",
        zorder=4,
    )

    # 50 Hz requirement line
    ax.axhline(
        50.0, color="#c00000", linestyle="--", linewidth=2.0,
        label="Exigence cahier des charges : $F_1 \\geq 50{,}0\\ \\mathrm{Hz}$",
        zorder=3,
    )
    ax.axhspan(47.0, 50.0, color="#c00000", alpha=0.07, zorder=1)
    ax.text(
        elems[0] - 15000, 49.4,
        "Zone non conforme (< 50 Hz)",
        color="#900000", fontsize=9, fontweight="bold", va="top", ha="left",
    )

    # Smart non-overlapping annotations for each point
    f1_offsets = [
        (0, 14),
        (0, 14),
        (0, 14),
        (-10, 14),
    ]
    for i, c in enumerate(cases):
        err_str = f"\n$\\varepsilon = {c['rel_err_F1_pct']:.2f}\\ \\%$" if c["rel_err_F1_pct"] is not None else "\n(référence grossière)"
        txt = f"{c['case_id']} ({c['seed_mm']:g} mm)\n{c['F1_hz']:.3f} Hz{err_str}"
        dx, dy = f1_offsets[i]
        ha = "center" if i < 3 else "right"
        ax.annotate(
            txt,
            xy=(elems[i], f1s[i]),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha, va="bottom",
            fontsize=8.8,
            bbox=dict(boxstyle="round,pad=0.32", facecolor="#f7fbff", edgecolor="#2e75b6", alpha=0.95, lw=0.9),
            arrowprops=dict(arrowstyle="-", color="#2e75b6", lw=0.9),
            zorder=5,
        )

    # Margin callout at finest mesh
    margin_pct = 100.0 * (f1s[-1] - 50.0) / 50.0
    ax.annotate(
        "",
        xy=(elems[-1], 50.0),
        xytext=(elems[-1], f1s[-1]),
        arrowprops=dict(arrowstyle="<->", color="#1e6b34", lw=1.6, shrinkA=6, shrinkB=4),
        zorder=4,
    )
    ax.text(
        elems[-1] - 10000, 0.5 * (50.0 + f1s[-1]),
        f"Marge : +{f1s[-1] - 50.0:.2f} Hz\n(+{margin_pct:.1f} %)",
        color="#1e6b34", fontsize=9, fontweight="bold", ha="right", va="center",
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#eef8f0", edgecolor="#1e6b34", lw=0.9),
        zorder=5,
    )

    ax.set_title("Convergence globale du maillage V3 — Première fréquence propre $F_1$ (Hz)", pad=14)
    ax.set_xlabel("Nombre d'éléments C3D10 (Support_grille)")
    ax.set_ylabel("Première fréquence propre $F_1$ (Hz)")
    ax.set_xlim(min(elems) - 32000, max(elems) + 42000)
    ax.set_ylim(47.0, max(f1s) + 5.5)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, pos: fmt_int_fr(x)))
    ax.grid(True, which="major", linestyle=":", linewidth=0.8, color="#b0b8c0")
    ax.legend(loc="lower left", frameon=True, facecolor="white", edgecolor="#cccccc")

    plt.tight_layout()
    c1_path = os.path.join(BASE_DIR, "Courbe_1_Convergence_F1_Hz.png")
    plt.savefig(c1_path, dpi=300)
    plt.close(fig)
    print(f"[OK] Wrote {c1_path}")

    # ------------------------------------------------------------------
    # COURBE 2 : Convergence Von Mises Max (MPa) vs Nombre d'elements
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10.5, 6.4))

    ax.plot(
        elems, vms,
        color="#b84a00", marker="s", markersize=8.5, linewidth=2.4,
        markerfacecolor="#ed7d31", markeredgecolor="#7a2e00", markeredgewidth=1.3,
        label="Contrainte de Von Mises max $\\sigma_{\\mathrm{VM,max}}$ (IP, cas combiné)",
        zorder=4,
    )
    ax.plot(
        elems, p995s,
        color="#2e75b6", marker="^", markersize=7.5, linewidth=1.9, linestyle="-.",
        markerfacecolor="#5b9bd5", markeredgecolor="#1f4e79", markeredgewidth=1.1,
        label="Contrainte de Von Mises $P_{99{,}5}$ (IP, champ nominal hors pic local)",
        zorder=4,
    )

    # Admissible and Re lines + non-compliant zone shading
    ax.axhline(
        241.3, color="#c00000", linestyle="--", linewidth=2.0,
        label="Exigence cahier des charges : $\\sigma_{\\mathrm{adm}} = 241{,}3\\ \\mathrm{MPa}$ ($n \\geq 1{,}5$)",
        zorder=3,
    )
    ax.axhspan(241.3, 395.0, color="#c00000", alpha=0.06, zorder=1)
    ax.text(
        max(elems) + 32000, 248.0,
        "Zone non conforme ($n < 1{,}5$)",
        color="#900000", fontsize=9.0, fontweight="bold", va="bottom", ha="right",
        zorder=4,
    )
    ax.axhline(
        362.0, color="#7f0000", linestyle=":", linewidth=2.0,
        label="Limite élastique $R_e = 362{,}0\\ \\mathrm{MPa}$ (Al 6010-T6)",
        zorder=3,
    )

    # Green margin arrow at Cas 4 (between 218.22 MPa and 241.3 MPa)
    margin_mpa = 241.3 - vms[-1]
    sf_cas4 = 362.0 / vms[-1]
    ax.annotate(
        "",
        xy=(elems[-1], 241.3),
        xytext=(elems[-1], vms[-1]),
        arrowprops=dict(arrowstyle="<->", color="#1e6b34", lw=1.6, shrinkA=5, shrinkB=2),
        zorder=5,
    )
    ax.text(
        elems[-1] - 10000, 229.8,
        f"Marge : -{margin_mpa:.1f} MPa\n($n = {sf_cas4:.2f} \\geq 1{{,}}5$)",
        color="#1e6b34", fontsize=8.4, fontweight="bold", ha="right", va="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#eef8f0", edgecolor="#1e6b34", lw=0.9),
        zorder=5,
    )

    vm_offsets = [
        (0, 14, "bottom", "center"),
        (0, 14, "bottom", "center"),
        (0, -18, "top", "center"),
        (-8, -18, "top", "right"),
    ]
    for i, c in enumerate(cases):
        err_str = f"\n$\\varepsilon = {c['rel_err_VM_pct']:.2f}\\ \\%$" if c["rel_err_VM_pct"] is not None else "\n(référence grossière)"
        txt = f"{c['case_id']} ({c['seed_mm']:g} mm)\n{c['max_mises_mpa']:.1f} MPa{err_str}"
        dx, dy, va, ha = vm_offsets[i]
        ax.annotate(
            txt,
            xy=(elems[i], vms[i]),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha, va=va,
            fontsize=8.6,
            bbox=dict(boxstyle="round,pad=0.30", facecolor="#fff8f2", edgecolor="#ed7d31", alpha=0.95, lw=0.9),
            arrowprops=dict(arrowstyle="-", color="#b84a00", lw=0.9),
            zorder=5,
        )

    for i, c in enumerate(cases):
        err_p = f" ({c['rel_err_p995_pct']:.2f}%)" if c["rel_err_p995_pct"] is not None else ""
        ax.annotate(
            f"{c['p995_mises_mpa']:.1f} MPa{err_p}",
            xy=(elems[i], p995s[i]),
            xytext=(0, -18),
            textcoords="offset points",
            ha="center", va="top",
            fontsize=8.2, color="#1f4e79", fontweight="bold",
        )

    ax.set_title("Convergence globale du maillage V3 — Contrainte de Von Mises maximale (MPa)", pad=14)
    ax.set_xlabel("Nombre d'éléments C3D10 (Support_grille)")
    ax.set_ylabel("Contrainte équivalente de Von Mises (MPa)")
    ax.set_xlim(min(elems) - 32000, max(elems) + 42000)
    ax.set_ylim(25.0, 395.0)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, pos: fmt_int_fr(x)))
    ax.grid(True, which="major", linestyle=":", linewidth=0.8, color="#b0b8c0")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#cccccc")

    plt.tight_layout()
    c2_path = os.path.join(BASE_DIR, "Courbe_2_Convergence_VonMises_MPa.png")
    plt.savefig(c2_path, dpi=300)
    plt.close(fig)
    print(f"[OK] Wrote {c2_path}")


if __name__ == "__main__":
    main()
