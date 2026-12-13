# -*- coding: utf-8 -*-
"""
Extraction des resultats de reference depuis Job_Baseline.odb.
"""
import json
import os
import math
from odbAccess import openOdb

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
ODB_PATH = os.path.join(BASE_DIR, "modele", "Job_Baseline.odb")
OUT_JSON = os.path.join(BASE_DIR, "resultats", "baseline_results.json")

odb = openOdb(path=ODB_PATH, readOnly=True)
res = {"modal_frequencies_Hz": [], "steps": {}}

# 1. Modal step
modal_step = odb.steps['Step_Modal']
for i, fr in enumerate(modal_step.frames):
    if i == 0:
        continue
    res["modal_frequencies_Hz"].append({
        "mode": i,
        "frequency_Hz": round(float(fr.frequency), 4),
        "description": str(fr.description)
    })

# 2. Static steps
for sname in ['Step_Poids', 'Step_ChocX', 'Step_ChocY', 'Step_Torsion']:
    st = odb.steps[sname]
    fr = st.frames[-1]

    # Total Reaction Forces
    rf_field = fr.fieldOutputs['RF']
    rf_sum = [0.0, 0.0, 0.0]
    for v in rf_field.values:
        rf_sum[0] += float(v.data[0])
        rf_sum[1] += float(v.data[1])
        rf_sum[2] += float(v.data[2])

    # Max Displacement & RP displacement
    u_field = fr.fieldOutputs['U']
    u_max = 0.0
    u_rp = [0.0, 0.0, 0.0]
    for v in u_field.values:
        mag = math.sqrt(float(v.data[0])**2 + float(v.data[1])**2 + float(v.data[2])**2)
        if mag > u_max:
            u_max = mag

    # RP node set
    rp_reg = odb.rootAssembly.nodeSets['SET_RP_BATTERIE']
    u_rp_vals = u_field.getSubset(region=rp_reg).values
    if len(u_rp_vals) > 0:
        d = u_rp_vals[0].data
        u_rp = [round(float(d[0]), 4), round(float(d[1]), 4), round(float(d[2]), 4)]
    u_rp_mag = math.sqrt(sum(x*x for x in u_rp))

    # Max Von Mises
    s_field = fr.fieldOutputs['S']
    vm_max = 0.0
    for v in s_field.values:
        if float(v.mises) > vm_max:
            vm_max = float(v.mises)

    # Global Strain Energy ALLSE from historyOutputs
    allse = None
    for hr_name, hr in st.historyRegions.items():
        if 'ALLSE' in hr.historyOutputs:
            allse = float(hr.historyOutputs['ALLSE'].data[-1][1])
            break

    res["steps"][sname] = {
        "RF_sum_N": [round(x, 2) for x in rf_sum],
        "U_max_mm": round(u_max, 4),
        "U_RP_mm": u_rp,
        "U_RP_mag_mm": round(u_rp_mag, 4),
        "S_VM_max_MPa": round(vm_max, 3),
        "ALLSE_Nmm": round(allse, 3) if allse is not None else None
    }

odb.close()
with open(OUT_JSON, 'w') as f:
    json.dump(res, f, indent=2)

print(json.dumps(res, indent=2))
