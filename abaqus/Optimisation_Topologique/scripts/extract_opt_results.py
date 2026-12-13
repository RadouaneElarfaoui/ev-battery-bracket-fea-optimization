# -*- coding: utf-8 -*-
"""
Extraction de l'historique d'optimisation (TOSCA_POST/*.tab) et des grandeurs
mecaniques finales du dernier cycle (Job_Baseline_*.odb).
"""
import csv
import glob
import json
import math
import os
from odbAccess import openOdb

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
OPT_DIR = os.path.join(BASE_DIR, "modele", "OptProcess_Support")
POST_DIR = os.path.join(OPT_DIR, "TOSCA_POST")
odb_files = sorted(glob.glob(os.path.join(OPT_DIR, "SAVE.odb", "Job_Baseline_*.odb")))
ODB_FINAL_PATH = odb_files[-1]
HIST_CSV = os.path.join(BASE_DIR, "resultats", "opt_history.csv")
SUM_JSON = os.path.join(BASE_DIR, "resultats", "opt_summary.json")

def read_tab(fname):
    rows = {}
    with open(os.path.join(POST_DIR, fname), 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = [float(x) for x in line.split(',')]
            rows[int(parts[0])] = parts[1:]
    return rows

t_obj = read_tab("001_OBJ_FUNC_REPORT_1.tab")   # obj, se_x, se_y, se_z[, se_tors]
t_freq = read_tab("002_CONSTR_VAL_REPORT_1.tab") # target, f1_Hz
t_vol = read_tab("003_CONSTR_VAL_REPORT_1.tab")  # target, vol_frac

var_tabs = sorted(glob.glob(os.path.join(POST_DIR, "*_VAR_DRESP_VAL_REPORT.tab")))
t_vabs = None
for vt in var_tabs:
    rows = read_tab(os.path.basename(vt))
    if rows:
        first_vals = next(iter(rows.values()))
        if first_vals and first_vals[0] > 1.0e6:
            t_vabs = rows
            break
if t_vabs is None:
    fallback = "007_VAR_DRESP_VAL_REPORT.tab" if os.path.exists(os.path.join(POST_DIR, "007_VAR_DRESP_VAL_REPORT.tab")) else "006_VAR_DRESP_VAL_REPORT.tab"
    t_vabs = read_tab(fallback)

cycles = sorted(t_obj.keys())
history = []
with open(HIST_CSV, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(["cycle", "objective", "SE_X_Nmm", "SE_Y_Nmm", "SE_Z_Nmm", "SE_Tors_Nmm",
                "f1_Hz", "vol_fraction", "vol_mm3", "mass_support_kg"])
    for c in cycles:
        vals_obj = t_obj[c]
        obj, sex, sey, sez = vals_obj[:4]
        setors = vals_obj[4] if len(vals_obj) >= 5 else 0.0
        f1 = t_freq[c][1]
        vfrac = t_vol[c][1]
        vmm3 = t_vabs[c][0]
        mass_kg = vmm3 * 2.70e-9 * 1000.0
        row = [c, round(obj, 6), round(sex, 3), round(sey, 3), round(sez, 3), round(setors, 3),
               round(f1, 3), round(vfrac, 5), round(vmm3, 1), round(mass_kg, 2)]
        w.writerow(row)
        history.append({
            "cycle": c, "objective": row[1], "SE_X_Nmm": row[2],
            "SE_Y_Nmm": row[3], "SE_Z_Nmm": row[4], "SE_Tors_Nmm": row[5],
            "f1_Hz": row[6], "vol_fraction": row[7], "vol_mm3": row[8],
            "mass_support_kg": row[9]
        })

# Inspect final cycle ODB
print("Opening final ODB:", ODB_FINAL_PATH)
odb = openOdb(path=ODB_FINAL_PATH, readOnly=True)
print("NodeSets:", list(odb.rootAssembly.nodeSets.keys()))

# Density field in Step_Modal (frame -1)
dens_map = {}
dens_vals = []
if 'MAT_PROP_NORMALIZED' in odb.steps['Step_Modal'].frames[-1].fieldOutputs:
    for v in odb.steps['Step_Modal'].frames[-1].fieldOutputs['MAT_PROP_NORMALIZED'].values:
        dens_map[v.elementLabel] = float(v.data)
        dens_vals.append(float(v.data))
print("MAT_PROP_NORMALIZED count:", len(dens_vals),
      "min:", round(min(dens_vals), 4), "max:", round(max(dens_vals), 4),
      ">=0.35:", sum(1 for x in dens_vals if x >= 0.35),
      ">=0.50:", sum(1 for x in dens_vals if x >= 0.50))

modal_freqs = []
for i, fr in enumerate(odb.steps['Step_Modal'].frames):
    if i == 0:
        continue
    modal_freqs.append({"mode": i, "frequency_Hz": round(float(fr.frequency), 4)})

# Find RP node set if present
rp_key = None
for k in odb.rootAssembly.nodeSets.keys():
    if 'RP_BATTERIE' in k.upper() or 'REFERENCE_POINT' in k.upper():
        rp_key = k
        break

step_res = {}
for sname in ['Step_Poids', 'Step_ChocX', 'Step_ChocY', 'Step_Torsion']:
    if sname not in odb.steps:
        continue
    st = odb.steps[sname]
    fr = st.frames[-1]
    rf_sum = [0.0, 0.0, 0.0]
    for v in fr.fieldOutputs['RF'].values:
        rf_sum[0] += float(v.data[0])
        rf_sum[1] += float(v.data[1])
        rf_sum[2] += float(v.data[2])
    u_max = 0.0
    for v in fr.fieldOutputs['U'].values:
        mag = math.sqrt(float(v.data[0])**2 + float(v.data[1])**2 + float(v.data[2])**2)
        if mag > u_max:
            u_max = mag

    u_rp = None
    u_rp_mag = None
    if rp_key:
        rp_reg = odb.rootAssembly.nodeSets[rp_key]
        u_rp_vals = fr.fieldOutputs['U'].getSubset(region=rp_reg).values
        if len(u_rp_vals) > 0:
            u_rp = [round(float(x), 4) for x in u_rp_vals[0].data]
            u_rp_mag = round(math.sqrt(sum(x*x for x in u_rp)), 4)

    vm_max_all = max(float(v.mises) for v in fr.fieldOutputs['S'].values)
    vm_dense = [float(v.mises) for v in fr.fieldOutputs['S'].values
                if dens_map.get(v.elementLabel, 0.0) >= 0.35]
    vm_max_dense = max(vm_dense) if vm_dense else vm_max_all

    step_res[sname] = {
        "RF_sum_N": [round(x, 2) for x in rf_sum],
        "U_max_mm": round(u_max, 4),
        "U_RP_mm": u_rp,
        "U_RP_mag_mm": u_rp_mag,
        "S_VM_max_all_MPa": round(vm_max_all, 3),
        "S_VM_max_dense_MPa": round(vm_max_dense, 3)
    }

odb.close()

summary = {
    "final_cycle": history[-1],
    "initial_cycle": history[0],
    "modal_frequencies_final_Hz": modal_freqs[:5],
    "steps_final": step_res,
    "density_stats": {
        "count": len(dens_vals),
        "min": round(min(dens_vals), 5),
        "max": round(max(dens_vals), 5),
        "ge_0_35": sum(1 for x in dens_vals if x >= 0.35),
        "ge_0_50": sum(1 for x in dens_vals if x >= 0.50)
    }
}
with open(SUM_JSON, 'w') as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
