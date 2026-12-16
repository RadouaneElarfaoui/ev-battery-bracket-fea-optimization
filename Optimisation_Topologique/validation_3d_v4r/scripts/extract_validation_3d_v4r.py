# -*- coding: utf-8 -*-
"""
Extraction complete des resultats EF 3D V4 renforcee depuis Job_Validation_3D_V4R.odb.
Verification Eurocode 3 des vis chassis B1..B6 en M12 classe 10.9 (As = 84.3 mm2).
Executer via : abaqus python extract_validation_3d_v4r.py
"""
import json
import math
import os
import re
import numpy as np
from odbAccess import openOdb

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\Optimisation_Topologique\validation_3d_v4r"
ODB_PATH = os.path.join(BASE_DIR, "modele", "Job_Validation_3D_V4R.odb")
DAT_PATH = os.path.join(BASE_DIR, "modele", "Job_Validation_3D_V4R.dat")
STA_PATH = os.path.join(BASE_DIR, "modele", "Job_Validation_3D_V4R.sta")
OUT_JSON = os.path.join(BASE_DIR, "resultats", "validation_3d_v4r_results.json")

M_BAT_KG = 330.0
RE_MPA = 362.0
HAZ_MIN_MPA = 105.0
HAZ_MAX_MPA = 114.0

# Eurocode 3 M12 cl. 10.9 (As = 84.3 mm2, fub = 1000 MPa, gammaM2 = 1.25)
BOLT_SPEC = "M12 cl. 10.9"
BOLT_AS_MM2 = 84.3
BOLT_FUB_MPA = 1000.0
BOLT_FT_RD_N = 60700.0   # 0.9 * 1000 * 84.3 / 1.25 = 60.696 kN -> 60.70 kN
BOLT_FV_RD_N = 33720.0   # 0.5 * 1000 * 84.3 / 1.25 = 33.72 kN

sta_completed = False
if os.path.exists(STA_PATH):
    with open(STA_PATH, "r", errors="replace") as f:
        sta_completed = "THE ANALYSIS HAS COMPLETED SUCCESSFULLY" in f.read()

dat_total_mass_t = None
if os.path.exists(DAT_PATH):
    with open(DAT_PATH, "r", errors="replace") as f:
        dat_text = f.read()
    m_mass = re.search(r"TOTAL MASS OF MODEL\s+([0-9.E+-]+)", dat_text)
    if m_mass:
        dat_total_mass_t = float(m_mass.group(1))

odb = openOdb(path=ODB_PATH, readOnly=True)
inst = odb.rootAssembly.instances['SUPPORT_3D-1']
n_elems = len(inst.elements)
n_nodes = len(inst.nodes)

def get_elem_centroid(el_label):
    el = inst.getElementFromLabel(int(el_label))
    coords = []
    for nid in el.connectivity:
        nd = inst.getNodeFromLabel(int(nid))
        coords.append(nd.coordinates)
    arr = np.array(coords, dtype=float)
    c = arr.mean(axis=0)
    return [round(float(c[0]), 2), round(float(c[1]), 2), round(float(c[2]), 2)]

def sum_rf_blocks(field_obj):
    s = np.zeros(3, dtype=float)
    for b in field_obj.bulkDataBlocks:
        if b.data is not None and len(b.data) > 0:
            s += np.sum(b.data[:, :3], axis=0)
    return s

def max_u_blocks(field_obj):
    m = 0.0
    for b in field_obj.bulkDataBlocks:
        if b.data is not None and len(b.data) > 0:
            mags = np.sqrt(np.sum(b.data[:, :3] ** 2, axis=1))
            bm = float(np.max(mags))
            if bm > m:
                m = bm
    return m

poids_fr = odb.steps['Step_Poids'].frames[-1]
rf_poids = sum_rf_blocks(poids_fr.fieldOutputs['RF'])
m_total_from_rf_kg = float(rf_poids[2]) / 9.81
m_supp_from_rf_kg = m_total_from_rf_kg - M_BAT_KG
if dat_total_mass_t is not None:
    m_supp_kg = dat_total_mass_t * 1000.0 - M_BAT_KG
else:
    m_supp_kg = m_supp_from_rf_kg

res = {
    "version": "V4 renforcee (S9_Sweet_H80 : H=80, tw=3.0, tf=4.3, col=76, diag=56, 4 braces=44, hub R55/R50, boss A R20 / B R26, M12 B1-B6)",
    "status_completed": sta_completed,
    "bolt_spec_chassis": BOLT_SPEC,
    "mesh": {
        "element_type": "C3D10",
        "elements": n_elems,
        "nodes": n_nodes
    },
    "mass_kg": {
        "support_from_dat_or_rf": round(m_supp_kg, 4),
        "support_from_step_poids_rf": round(m_supp_from_rf_kg, 4),
        "battery_kg": M_BAT_KG,
        "total_system_kg": round(M_BAT_KG + m_supp_kg, 4)
    },
    "modal_frequencies_Hz": [],
    "steps": {}
}

modal_step = odb.steps['Step_Modal']
for i, fr in enumerate(modal_step.frames):
    if i == 0:
        continue
    res["modal_frequencies_Hz"].append({
        "mode": i,
        "frequency_Hz": round(float(fr.frequency), 4),
        "description": str(fr.description)
    })

m_tot_t = (M_BAT_KG + m_supp_kg) / 1000.0
EXPECTED_APPLIED_N = {
    "Step_Poids":   (0.0, 0.0, -m_tot_t * 9810.0),
    "Step_ChocX":   (m_tot_t * 274680.0, 0.0, -m_tot_t * 9810.0),
    "Step_ChocY":   (0.0, m_tot_t * 147150.0, -m_tot_t * 9810.0),
    "Step_Torsion": (0.0, 0.0, 0.0),
    "Step_Combine": (m_tot_t * 274680.0, m_tot_t * 147150.0, -m_tot_t * 9810.0),
}

rp_reg = odb.rootAssembly.nodeSets['SET_RP_BATTERIE']
supp_reg = inst.nodeSets['SET_ALL']
bolt_sets = {("B%d" % k): inst.nodeSets["SET_B%d" % k] for k in range(1, 7)}

for sname in ['Step_Poids', 'Step_ChocX', 'Step_ChocY', 'Step_Torsion', 'Step_Combine']:
    st = odb.steps[sname]
    fr = st.frames[-1]

    rf_field = fr.fieldOutputs['RF']
    rf_sum = sum_rf_blocks(rf_field)

    f_app = EXPECTED_APPLIED_N[sname]
    res_unbal = [float(rf_sum[i]) + f_app[i] for i in range(3)]
    unbal_norm = math.sqrt(sum(x * x for x in res_unbal))
    f_app_norm = math.sqrt(sum(x * x for x in f_app))
    if f_app_norm > 1.0:
        eq_error_pct = 100.0 * unbal_norm / f_app_norm
    else:
        eq_error_pct = 100.0 * unbal_norm / 20000.0

    u_field = fr.fieldOutputs['U']
    u_max_all = max_u_blocks(u_field)
    u_max_supp = max_u_blocks(u_field.getSubset(region=supp_reg))

    u_rp = [0.0, 0.0, 0.0]
    u_rp_vals = u_field.getSubset(region=rp_reg).values
    if len(u_rp_vals) > 0:
        d = u_rp_vals[0].data
        u_rp = [float(d[0]), float(d[1]), float(d[2])]
    u_rp_mag = math.sqrt(sum(x * x for x in u_rp))

    s_field = fr.fieldOutputs['S']
    vm_arrays = []
    el_arrays = []
    for b in s_field.bulkDataBlocks:
        if b.mises is not None and len(b.mises) > 0:
            vm_arrays.append(b.mises)
            el_arrays.append(b.elementLabels)
    all_vm = np.concatenate(vm_arrays)
    all_el = np.concatenate(el_arrays)

    idx_max = int(np.argmax(all_vm))
    vm_max = float(all_vm[idx_max])
    vm_max_el = int(all_el[idx_max])
    vm_p995, vm_p999 = [float(x) for x in np.percentile(all_vm, [99.5, 99.9])]
    peak_coords = get_elem_centroid(vm_max_el)

    sf_global = RE_MPA / vm_max if vm_max > 0 else None
    sf_p999 = RE_MPA / vm_p999 if vm_p999 > 0 else None

    bolts_out = {}
    bolt_sum_check = np.zeros(3, dtype=float)
    max_util = 0.0
    max_util_bolt = None
    for bname, breg in sorted(bolt_sets.items()):
        rf_b = sum_rf_blocks(rf_field.getSubset(region=breg))
        bolt_sum_check += rf_b

        v_shear = math.hypot(float(rf_b[0]), float(rf_b[1]))
        n_tens = max(0.0, -float(rf_b[2]))
        util = (v_shear / BOLT_FV_RD_N) + (n_tens / (1.4 * BOLT_FT_RD_N))
        if util > max_util:
            max_util = util
            max_util_bolt = bname

        bolts_out[bname] = {
            "RF_N": [round(float(rf_b[0]), 2), round(float(rf_b[1]), 2), round(float(rf_b[2]), 2)],
            "V_shear_N": round(v_shear, 2),
            "N_tension_N": round(n_tens, 2),
            "V_over_FvRd": round(v_shear / BOLT_FV_RD_N, 4),
            "N_over_FtRd": round(n_tens / BOLT_FT_RD_N, 4),
            "EC3_interaction": round(util, 4)
        }

    allse = None
    for hr_name, hr in st.historyRegions.items():
        if 'ALLSE' in hr.historyOutputs:
            allse = float(hr.historyOutputs['ALLSE'].data[-1][1])
            break

    res["steps"][sname] = {
        "RF_sum_N": [round(float(x), 2) for x in rf_sum],
        "expected_applied_N": [round(x, 2) for x in f_app],
        "equilibrium_error_pct": round(eq_error_pct, 6),
        "bolt_sum_check_diff_N": round(float(np.linalg.norm(rf_sum - bolt_sum_check)), 4),
        "U_max_mm": round(u_max_all, 4),
        "U_max_support_mm": round(u_max_supp, 4),
        "U_RP_mm": [round(x, 4) for x in u_rp],
        "U_RP_mag_mm": round(u_rp_mag, 4),
        "S_VM_max_MPa": round(vm_max, 3),
        "S_VM_max_elem": vm_max_el,
        "S_VM_max_coords_mm": peak_coords,
        "S_VM_p995_MPa": round(vm_p995, 3),
        "S_VM_p999_MPa": round(vm_p999, 3),
        "safety_factor_global": round(sf_global, 3) if sf_global else None,
        "safety_factor_p999": round(sf_p999, 3) if sf_p999 else None,
        "exceeds_HAZ_105_MPa_global": vm_max > HAZ_MIN_MPA,
        "exceeds_HAZ_114_MPa_global": vm_max > HAZ_MAX_MPA,
        "exceeds_HAZ_105_MPa_p999": vm_p999 > HAZ_MIN_MPA,
        "exceeds_HAZ_114_MPa_p999": vm_p999 > HAZ_MAX_MPA,
        "ALLSE_Nmm": round(allse, 3) if allse is not None else None,
        "bolts_B1_to_B6": bolts_out,
        "max_bolt_EC3_interaction": round(max_util, 4),
        "critical_bolt": max_util_bolt
    }

odb.close()
with open(OUT_JSON, "w") as f:
    json.dump(res, f, indent=2)

print(json.dumps(res, indent=2))
