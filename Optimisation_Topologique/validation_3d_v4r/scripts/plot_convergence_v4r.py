# -*- coding: utf-8 -*-
"""
Analyse de convergence (Richardson / GCI + variations relatives) et generation des
2 planches de courbes de convergence de maillage V4 renforcee (C3D10).
Executer via : abaqus python plot_convergence_v4r.py
"""
import json
import math
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\Optimisation_Topologique\validation_3d_v4r"
IN_JSON = os.path.join(BASE_DIR, "resultats", "convergence_v4r_results.json")
IMG_DIR = os.path.join(BASE_DIR, "images")

with open(IN_JSON, "r") as f:
    data = json.load(f)

levels = sorted(data["levels"], key=lambda x: x["elements"])

# Extraction des series
names = [d["level"] for d in levels]
elems = np.array([d["elements"] for d in levels], dtype=float)
nodes = np.array([d["nodes"] for d in levels], dtype=float)
dofs = np.array([d["dof"] for d in levels], dtype=float)
h_eff = np.array([d["h_eff_mm"] for d in levels], dtype=float)
seeds = np.array([d["seed_mm"] for d in levels], dtype=float)

f1 = np.array([d["f1_Hz"] for d in levels], dtype=float)
f2 = np.array([d["f2_Hz"] for d in levels], dtype=float)
u_cx = np.array([d["Step_ChocX"]["U_max_mm"] for d in levels], dtype=float)
u_cb = np.array([d["Step_Combine"]["U_max_mm"] for d in levels], dtype=float)
allse_cx = np.array([d["Step_ChocX"]["ALLSE_Nmm"] for d in levels], dtype=float)
allse_cb = np.array([d["Step_Combine"]["ALLSE_Nmm"] for d in levels], dtype=float)
vm995_cx = np.array([d["Step_ChocX"]["S_VM_p995_MPa"] for d in levels], dtype=float)
vm999_cx = np.array([d["Step_ChocX"]["S_VM_p999_MPa"] for d in levels], dtype=float)
vmmax_cx = np.array([d["Step_ChocX"]["S_VM_max_MPa"] for d in levels], dtype=float)
vm995_cb = np.array([d["Step_Combine"]["S_VM_p995_MPa"] for d in levels], dtype=float)
vm999_cb = np.array([d["Step_Combine"]["S_VM_p999_MPa"] for d in levels], dtype=float)
vmmax_cb = np.array([d["Step_Combine"]["S_VM_max_MPa"] for d in levels], dtype=float)
ec3_cx = np.array([d["Step_ChocX"]["ec3_m12_max"] for d in levels], dtype=float)
ec3_cb = np.array([d["Step_Combine"]["ec3_m12_max"] for d in levels], dtype=float)


def successive_rel_pct(arr):
    out = [None]
    for i in range(1, len(arr)):
        out.append(round(100.0 * (arr[i] - arr[i - 1]) / arr[i - 1], 4))
    return out


def richardson_analysis(vals, h_arr, label):
    """
    Calcule l'extrapolation de Richardson p=2 (theorique C3D10) sur les 2 derniers maillages
    (M4 -> M5_Val) ainsi que la regression puissance phi(h) = phi_0 + c * h^p sur M2..M5_Val
    et le triplet (M3, M4, M5_Val) si monotone.
    """
    phi_1 = float(vals[-1])  # plus fin (M5_Val)
    phi_2 = float(vals[-2])  # precedent (M4)
    phi_3 = float(vals[-3])  # M3
    r21_heff = float(h_arr[-2] / h_arr[-1])
    r32_heff = float(h_arr[-3] / h_arr[-2])

    # Richardson p=2 avec h_eff = (V/N)^(1/3)
    phi_ext_p2_heff = (r21_heff ** 2 * phi_1 - phi_2) / (r21_heff ** 2 - 1.0)
    err_p2_heff_pct = 100.0 * abs(phi_1 - phi_ext_p2_heff) / abs(phi_ext_p2_heff)
    gci_p2_heff_pct = 1.25 * abs((phi_1 - phi_2) / phi_1) / (r21_heff ** 2 - 1.0) * 100.0

    # Regression non-lineaire / grid search p in [0.5, 3.0] sur h_eff (tous les 6 points)
    best_sse = 1e30
    best_p, best_a, best_b = 2.0, phi_1, 0.0
    for p_cand in np.linspace(0.4, 3.0, 261):
        X = h_arr ** p_cand
        A = np.vstack([np.ones_like(X), X]).T
        coef, _, _, _ = np.linalg.lstsq(A, vals, rcond=None)
        pred = A.dot(coef)
        sse = float(np.sum((vals - pred) ** 2))
        if sse < best_sse:
            best_sse = sse
            best_p, best_a, best_b = float(p_cand), float(coef[0]), float(coef[1])

    # Aussi calcul p=2 sur seed_mm (parois minces 2D-like)
    r21_seed = float(seeds[-2] / seeds[-1])
    phi_ext_p2_seed = (r21_seed ** 2 * phi_1 - phi_2) / (r21_seed ** 2 - 1.0)
    gci_p2_seed_pct = 1.25 * abs((phi_1 - phi_2) / phi_1) / (r21_seed ** 2 - 1.0) * 100.0

    # Fit lineaire en seed (p=1 sur seed, tres courant sur parois minces mono-couche)
    A_s = np.vstack([np.ones_like(seeds), seeds]).T
    c_s, _, _, _ = np.linalg.lstsq(A_s, vals, rcond=None)
    phi_0_seed_lin = float(c_s[0])

    return {
        "metric": label,
        "M5_Val_value": round(phi_1, 4),
        "delta_M4_to_M5_pct": round(100.0 * (phi_1 - phi_2) / phi_2, 4),
        "r21_heff": round(r21_heff, 4),
        "richardson_p2_heff_asympt": round(phi_ext_p2_heff, 4),
        "err_M5_vs_p2_heff_pct": round(err_p2_heff_pct, 3),
        "GCI_fine_p2_heff_pct": round(gci_p2_heff_pct, 3),
        "r21_seed": round(r21_seed, 4),
        "richardson_p2_seed_asympt": round(phi_ext_p2_seed, 4),
        "GCI_fine_p2_seed_pct": round(gci_p2_seed_pct, 3),
        "best_power_fit_heff": {
            "p_fit": round(best_p, 2),
            "asymptote_phi0": round(best_a, 4),
            "err_M5_vs_phi0_pct": round(100.0 * abs(phi_1 - best_a) / abs(best_a), 3),
            "rmse": round(math.sqrt(best_sse / len(vals)), 4),
        },
        "linear_seed_limit_phi0": round(phi_0_seed_lin, 4),
    }


metrics_summary = {
    "successive_variations_pct": {
        "levels": names,
        "f1_Hz": successive_rel_pct(f1),
        "U_max_ChocX_mm": successive_rel_pct(u_cx),
        "ALLSE_ChocX_Nmm": successive_rel_pct(allse_cx),
        "S_VM_p999_ChocX_MPa": successive_rel_pct(vm999_cx),
        "S_VM_max_ChocX_MPa": successive_rel_pct(vmmax_cx),
        "EC3_ChocX": successive_rel_pct(ec3_cx),
        "EC3_Combine": successive_rel_pct(ec3_cb),
    },
    "richardson_and_gci": [
        richardson_analysis(f1, h_eff, "f1_Hz"),
        richardson_analysis(u_cx, h_eff, "U_max_ChocX_mm"),
        richardson_analysis(u_cb, h_eff, "U_max_Combine_mm"),
        richardson_analysis(allse_cx, h_eff, "ALLSE_ChocX_Nmm"),
        richardson_analysis(vm999_cx, h_eff, "S_VM_p999_ChocX_MPa"),
        richardson_analysis(ec3_cb, h_eff, "EC3_M12_Combine"),
    ],
}

data["convergence_analysis"] = metrics_summary
with open(IN_JSON, "w") as f:
    json.dump(data, f, indent=2)

print(json.dumps(metrics_summary, indent=2))

# === STYLE GLOBAL DES FIGURES ===
plt.rcParams.update({
    'font.size': 10,
    'axes.titlesize': 11,
    'axes.titleweight': 'bold',
    'axes.labelsize': 10,
    'legend.fontsize': 8.5,
    'grid.alpha': 0.35,
    'axes.grid': True,
})

elems_k = elems / 1000.0
hyb_ref = data.get("hybrid_continuum_reference", {})
x_min = max(0.0, float(np.min(elems_k)) - 8.0)
x_max = float(np.max(elems_k)) + 10.0

# --- FIGURE 1 : 2x2 Grandeurs globales & Taux de variation ---
fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=300)
fig.suptitle(
    "Étude de convergence de maillage 3D (C3D10) — Support M357 V4 renforcee S9_Sweet_H80 (H = 80 mm, 31,99 kg)",
    fontsize=12.5, fontweight='bold', y=0.98
)

# 1.1 f1 (Hz)
ax = axes[0, 0]
r_f1 = metrics_summary["richardson_and_gci"][0]
ax.plot(elems_k, f1, 'o-', color='#1f4e78', lw=2.2, ms=7, label='f1 C3D10 (Step_Modal)')
ax.axhline(50.0, color='#c00000', ls='--', lw=1.6, label='Seuil minimal ONU R100 (50,0 Hz)')
if "f1_hyb_raw_Hz" in hyb_ref:
    f_raw = float(hyb_ref["f1_hyb_raw_Hz"])
    ax.axhline(f_raw, color='#548235', ls='-.', lw=1.6,
               label='Asymptote continue hybride S4R+C3D4 = %.2f Hz' % f_raw)
if "f1_hyb_calibrated_Hz" in hyb_ref:
    f_cal = float(hyb_ref["f1_hyb_calibrated_Hz"])
    ax.axhline(f_cal, color='#70ad47', ls=':', lw=1.6,
               label='Hybride calibrée (delta H_S1) = %.2f Hz' % f_cal)
ax.axhline(r_f1["richardson_p2_seed_asympt"], color='#2e75b6', ls=':', lw=1.4,
           label='Richardson p=2 (seed) = %.2f Hz' % r_f1["richardson_p2_seed_asympt"])
for x, y, nm in zip(elems_k, f1, names):
    ax.annotate('%s\n%.2f' % (nm, y), (x, y), textcoords='offset points', xytext=(0, 8),
                ha='center', fontsize=8, color='#1f4e78')
y_f1_min = min(48.0, float(np.min(f1)) - 2.0, float(hyb_ref.get("f1_hyb_raw_Hz", 50.0)) - 2.0)
y_f1_max = max(float(np.max(f1)) + 4.0, 66.0)
ax.set_title("1. Première fréquence propre f1 vs Nombre d'éléments")
ax.set_xlabel("Nombre d'éléments C3D10 (× 1 000)")
ax.set_ylabel("Fréquence propre f1 (Hz)")
ax.set_xlim(x_min, x_max)
ax.set_ylim(y_f1_min, y_f1_max)
ax.legend(loc='upper right', fontsize=8)

# 1.2 U_max (mm)
ax = axes[0, 1]
ax.plot(elems_k, u_cx, 's-', color='#2e75b6', lw=2.2, ms=6.5, label='Step_ChocX (28g X)')
ax.plot(elems_k, u_cb, 'D-', color='#ed7d31', lw=2.0, ms=6.0, label='Step_Combine (28g X + 15g Y)')
ax.axhline(3.0, color='#c00000', ls='--', lw=1.5, label='Seuil flèche admissible (3,00 mm)')
for x, y in zip(elems_k, u_cx):
    ax.annotate('%.2f' % y, (x, y), textcoords='offset points', xytext=(0, -14), ha='center', fontsize=8, color='#2e75b6')
for x, y in zip(elems_k, u_cb):
    ax.annotate('%.2f' % y, (x, y), textcoords='offset points', xytext=(0, 8), ha='center', fontsize=8, color='#c55a11')
ax.set_title("2. Déplacement maximal U_max vs Nombre d'éléments")
ax.set_xlabel("Nombre d'éléments C3D10 (× 1 000)")
ax.set_ylabel("Déplacement maximal U_max (mm)")
ax.set_xlim(x_min, x_max)
ax.set_ylim(max(0.0, float(np.min(u_cx)) - 0.35), max(3.2, float(np.max(u_cb)) + 0.45))
ax.legend(loc='upper left', bbox_to_anchor=(0.02, 0.88))

# 1.3 ALLSE (N.mm)
ax = axes[1, 0]
r_e = metrics_summary["richardson_and_gci"][3]
allse_cx_k = allse_cx / 1000.0
allse_cb_k = allse_cb / 1000.0
ax.plot(elems_k, allse_cx_k, 'o-', color='#548235', lw=2.2, ms=6.5, label='ALLSE Step_ChocX (kN·mm)')
ax.plot(elems_k, allse_cb_k, '^-', color='#7f6000', lw=1.8, ms=6.0, label='ALLSE Step_Combine (kN·mm)')
ax.axhline(r_e["richardson_p2_seed_asympt"] / 1000.0, color='#385723', ls=':', lw=1.6,
           label='Richardson p=2 ChocX = %.2f kN·mm' % (r_e["richardson_p2_seed_asympt"] / 1000.0))
for x, y in zip(elems_k, allse_cx_k):
    ax.annotate('%.2f' % y, (x, y), textcoords='offset points', xytext=(0, -13), ha='center', fontsize=8, color='#385723')
for x, y in zip(elems_k, allse_cb_k):
    ax.annotate('%.2f' % y, (x, y), textcoords='offset points', xytext=(0, 7), ha='center', fontsize=8, color='#7f6000')
ax.set_title("3. Énergie globale de déformation ALLSE vs Nombre d'éléments")
ax.set_xlabel("Nombre d'éléments C3D10 (× 1 000)")
ax.set_ylabel("Énergie ALLSE (kN·mm)")
ax.set_xlim(x_min, x_max)
ax.set_ylim(float(np.min(allse_cx_k)) - 2.5, float(np.max(allse_cb_k)) + 3.0)
ax.legend(loc='lower right')

# 1.4 Ecart relatif successif (%)
ax = axes[1, 1]
ex_k = elems_k[1:]
s_f1 = [abs(v) for v in metrics_summary["successive_variations_pct"]["f1_Hz"][1:]]
s_u = [abs(v) for v in metrics_summary["successive_variations_pct"]["U_max_ChocX_mm"][1:]]
s_e = [abs(v) for v in metrics_summary["successive_variations_pct"]["ALLSE_ChocX_Nmm"][1:]]
s_vm = [abs(v) for v in metrics_summary["successive_variations_pct"]["S_VM_p999_ChocX_MPa"][1:]]
s_ec3 = [abs(v) for v in metrics_summary["successive_variations_pct"]["EC3_Combine"][1:]]
ax.plot(ex_k, s_f1, 'o-', lw=2.0, label='|Δf1 / f1| (%)')
ax.plot(ex_k, s_u, 's-', lw=2.0, label='|ΔU_max / U_max| ChocX (%)')
ax.plot(ex_k, s_e, '^-', lw=2.0, label='|ΔALLSE / ALLSE| ChocX (%)')
ax.plot(ex_k, s_vm, 'd--', lw=1.8, label='|Δσ_p99.9 / σ_p99.9| ChocX (%)')
ax.plot(ex_k, s_ec3, 'x:', lw=1.8, color='#7030a0', label='|ΔEC3 / EC3| Combine (%)')
ax.axhline(2.0, color='#c00000', ls='--', lw=1.3, label='Repère Δ = 2,0 %')
y_var_max = max(5.0, max(s_f1 + s_u + s_e + s_vm + s_ec3) + 1.5)
ax.set_title("4. Variation relative successive entre maillages (%)")
ax.set_xlabel("Nombre d'éléments du maillage raffiné (× 1 000)")
ax.set_ylabel("Variation relative absolue (%)")
ax.set_xlim(max(5.0, float(np.min(ex_k)) - 8.0), x_max)
ax.set_ylim(0.0, y_var_max)
ax.legend(loc='upper right', fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.95])
fig1_path = os.path.join(IMG_DIR, "val3d_v4r_convergence_maillage.png")
fig.savefig(fig1_path, dpi=300)
plt.close(fig)

# --- FIGURE 2 : 1x2 Contraintes (p99.5, p99.9, max) & Boulonnerie EC3 M12 ---
fig2, axes2 = plt.subplots(1, 2, figsize=(13.5, 5.4), dpi=300)
fig2.suptitle(
    "Convergence des contraintes Von Mises et des réactions boulonnerie M12 (V4 renforcee S9_Sweet_H80 C3D10)",
    fontsize=12.5, fontweight='bold', y=0.98
)

# 2.1 Contraintes Von Mises
ax = axes2[0]
ax.plot(elems_k, vmmax_cb, 'r^--', lw=1.8, ms=6.5, label='σ_VM,max Combine (coin vif)')
ax.plot(elems_k, vmmax_cx, 'o-', color='#c55a11', lw=2.2, ms=6.5, label='σ_VM,max ChocX 28g (pic global)')
ax.plot(elems_k, vm999_cb, 's--', color='#2e75b6', lw=1.8, ms=5.5, label='σ_VM,p99.9 Combine')
ax.plot(elems_k, vm999_cx, 's-', color='#1f4e78', lw=2.2, ms=5.5, label='σ_VM,p99.9 ChocX 28g')
ax.plot(elems_k, vm995_cx, 'd:', color='#548235', lw=1.8, ms=5.0, label='σ_VM,p99.5 ChocX 28g')
ax.axhline(241.3, color='#c00000', ls='--', lw=1.5, label='σ_adm = Re / 1,5 (241,3 MPa)')
ax.axhspan(105.0, 114.0, color='#ffd966', alpha=0.30, label='Bande ZAT soudée (105–114 MPa)')
for x, y in zip(elems_k, vmmax_cb):
    ax.annotate('%.1f' % y, (x, y), textcoords='offset points', xytext=(0, 7), ha='center', fontsize=7.5, color='#c00000')
for x, y in zip(elems_k, vmmax_cx):
    ax.annotate('%.1f' % y, (x, y), textcoords='offset points', xytext=(0, -13), ha='center', fontsize=7.5, color='#833c0c')
for x, y in zip(elems_k, vm999_cx):
    ax.annotate('%.1f' % y, (x, y), textcoords='offset points', xytext=(0, -12), ha='center', fontsize=7.5, color='#1f4e78')
ax.set_title("1. Contraintes Von Mises (champ courant vs pic local)")
ax.set_xlabel("Nombre d'éléments C3D10 (× 1 000)")
ax.set_ylabel("Contrainte de Von Mises (MPa)")
ax.set_xlim(x_min, x_max)
ax.set_ylim(40.0, max(275.0, float(np.max(vmmax_cb)) + 55.0))
ax.legend(loc='upper center', ncol=2, fontsize=7.5, framealpha=0.95)

# 2.2 Eurocode 3 M12 cl. 10.9
ax = axes2[1]
ax.plot(elems_k, ec3_cb, 'o-', color='#7030a0', lw=2.2, ms=7, label='EC3 max Step_Combine (B1)')
ax.plot(elems_k, ec3_cx, 's-', color='#2e75b6', lw=2.2, ms=6.5, label='EC3 max Step_ChocX (B1)')
ax.axhline(1.0, color='#c00000', ls='--', lw=1.6, label='Limite Eurocode 3 (1,000)')
for x, y in zip(elems_k, ec3_cb):
    ax.annotate('%.4f' % y, (x, y), textcoords='offset points', xytext=(0, 8), ha='center', fontsize=8, color='#7030a0')
for x, y in zip(elems_k, ec3_cx):
    ax.annotate('%.4f' % y, (x, y), textcoords='offset points', xytext=(0, 8), ha='center', fontsize=8, color='#2e75b6')
ax.set_title("2. Stabilité de la boulonnerie châssis M12 cl. 10.9 (EC3)")
ax.set_xlabel("Nombre d'éléments C3D10 (× 1 000)")
ax.set_ylabel("Ratio d'interaction Eurocode 3")
ax.set_xlim(x_min, x_max)
ax.set_ylim(max(0.40, float(np.min(ec3_cx)) - 0.12), 1.08)
ax.legend(loc='lower right')

plt.tight_layout(rect=[0, 0, 1, 0.93])
fig2_path = os.path.join(IMG_DIR, "val3d_v4r_convergence_contraintes_ec3.png")
fig2.savefig(fig2_path, dpi=300)
plt.close(fig2)

print("Saved:", fig1_path)
print("Saved:", fig2_path)
