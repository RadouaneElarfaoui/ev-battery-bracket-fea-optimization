# -*- coding: utf-8 -*-
"""
Etude de convergence de maillage (C3D10) du support V3.1 (S9_Sweet_H80 : 1520 x 1496 x 80 mm).
Execute M1..M4 dans scratch/convergence_v31/ en supprimant
immediatement les fichiers binaires apres extraction, et integre le point M5_Val
deja valide dans validation_3d_v31_results.json.
Executer via : abaqus cae noGUI=run_convergence_v31.py
"""
import glob
import json
import math
import os
import time
import traceback
import numpy as np
from abaqus import Mdb, mdb
from abaqusConstants import *
import part, material, section, assembly, step, interaction, load, mesh, regionToolset, sketch
from odbAccess import openOdb

REPO_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev"
BASE_DIR = os.path.join(REPO_DIR, "abaqus", "Optimisation_Topologique", "validation_3d_v31")
STEP_PATH = os.path.join(REPO_DIR, "abaqus", "Optimisation_Topologique", "cao", "Support_Batterie_M357_V3_1_Renforce.stp")
VAL31_JSON = os.path.join(BASE_DIR, "resultats", "validation_3d_v31_results.json")
OUT_JSON = os.path.join(BASE_DIR, "resultats", "convergence_v31_results.json")
SCRATCH_DIR = r"C:\Users\ELARFAOUI\.gemini\antigravity\brain\3944955a-64f4-4ae9-95e0-c4b7159c34f8\scratch\convergence_v31"

if not os.path.exists(SCRATCH_DIR):
    os.makedirs(SCRATCH_DIR)
os.chdir(SCRATCH_DIR)

PTS_A = [
    (-575.0, -565.0), (0.0, -565.0), (575.0, -565.0),
    (-575.0,  565.0), (0.0,  565.0), (575.0,  565.0)
]
XB_RAD = 732.74
PTS_B = [
    (-XB_RAD, -720.0), (0.0, -720.0), (XB_RAD, -720.0),
    (-XB_RAD,  720.0), (0.0,  720.0), (XB_RAD,  720.0)
]
PT_CENTRE = (0.0, 0.0)
R_PAD_A = 22.0
R_PAD_B = 22.0
R_CENTRE = 30.0
R_BORE_A = 5.5
R_BORE_B = 6.5
Z_TOP = 40.0
Z_BOT = -40.0
Z_RP = Z_TOP + 84.502

M_BAT_KG = 330.0
M12_FV_RD_N = 33720.0
M12_FT_RD_N = 60700.0

# Construction unique du modele geometrique + conditions aux limites
Mdb()
m = mdb.models['Model-1']
step_file = mdb.openStep(STEP_PATH, scaleFromFile=OFF)
p = m.PartFromGeometryFile(
    name='Support_3D', geometryFile=step_file, combine=False,
    dimensionality=THREE_D, type=DEFORMABLE_BODY
)
vol_mm3 = float(p.getMassProperties()['volume'])
print("STEP importe : volume = %.2f mm3" % vol_mm3)

d_y_axis = p.datums[p.DatumAxisByPrincipalAxis(principalAxis=YAXIS).id]
top_face = [f for f in p.faces if abs(f.pointOn[0][2] - Z_TOP) < 0.02 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99][0]
t_top = p.MakeSketchTransform(sketchPlane=top_face, sketchUpEdge=d_y_axis, sketchPlaneSide=SIDE1, origin=(0.0, 0.0, Z_TOP))
s_top = m.ConstrainedSketch(name='__pt_top__', sheetSize=2500.0, transform=t_top)
for (cx, cy) in PTS_A:
    s_top.CircleByCenterPerimeter(center=(cx, cy), point1=(cx + R_PAD_A, cy))
s_top.CircleByCenterPerimeter(center=PT_CENTRE, point1=(R_CENTRE, 0.0))
p.PartitionFaceBySketch(sketchUpEdge=d_y_axis, faces=p.faces[top_face.index:top_face.index + 1], sketch=s_top)
del m.sketches['__pt_top__']

bot_face = [f for f in p.faces if abs(f.pointOn[0][2] - Z_BOT) < 0.02 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99][0]
t_bot = p.MakeSketchTransform(sketchPlane=bot_face, sketchUpEdge=d_y_axis, sketchPlaneSide=SIDE2, origin=(0.0, 0.0, Z_BOT))
s_bot = m.ConstrainedSketch(name='__pt_bot__', sheetSize=2500.0, transform=t_bot)
for (cx, cy) in PTS_B:
    s_bot.CircleByCenterPerimeter(center=(cx, cy), point1=(cx + R_PAD_B, cy))
p.PartitionFaceBySketch(sketchUpEdge=d_y_axis, faces=p.faces[bot_face.index:bot_face.index + 1], sketch=s_bot)
del m.sketches['__pt_bot__']

def farr(fl):
    return p.faces.findAt(*tuple((f.pointOn[0],) for f in fl))

def get_ann(cx, cy, z_val, r_bore, r_pad):
    matches = [
        f for f in p.faces
        if abs(f.pointOn[0][2] - z_val) < 0.02 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
        and r_bore < math.hypot(f.pointOn[0][0] - cx, f.pointOn[0][1] - cy) < r_pad
        and f.getSize() < 1600.0
    ]
    assert len(matches) == 1
    return matches[0]

def get_bores(cx, cy, r_bore):
    matches = [
        f for f in p.faces
        if math.hypot(f.pointOn[0][0] - cx, f.pointOn[0][1] - cy) < (r_bore + 0.15)
        and abs(f.pointOn[0][2]) < (Z_TOP - 0.02)
    ]
    assert len(matches) in (1, 2)
    return matches

b_all = []
for idx, (cx, cy) in enumerate(PTS_B, start=1):
    fl = [get_ann(cx, cy, Z_BOT, R_BORE_B, R_PAD_B)] + get_bores(cx, cy, R_BORE_B)
    b_all.extend(fl)
    p.Set(faces=farr(fl), name='Set_B%d' % idx)
p.Set(faces=farr(b_all), name='Set_B_All')

a_ann = []
for idx, (cx, cy) in enumerate(PTS_A, start=1):
    fa = get_ann(cx, cy, Z_TOP, R_BORE_A, R_PAD_A)
    a_ann.append(fa)
    p.Set(faces=farr([fa] + get_bores(cx, cy, R_BORE_A)), name='Set_A%d' % idx)
p.Set(faces=farr(a_ann), name='Set_A_TopAnnular')

cf = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_TOP) < 0.02 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
    and math.hypot(f.pointOn[0][0], f.pointOn[0][1]) < R_CENTRE
    and f.getSize() < 3000.0
]
assert len(cf) == 1
p.Set(faces=farr(cf), name='Set_Centre')
p.Set(cells=p.cells[:], name='Set_All')

mat = m.Material(name='Al_6010_T6')
mat.Elastic(table=((69000.0, 0.33),))
mat.Density(table=((2.70e-9,),))
m.HomogeneousSolidSection(name='Sec_Support_3D', material='Al_6010_T6', thickness=None)
p.SectionAssignment(region=p.sets['Set_All'], sectionName='Sec_Support_3D', offset=0.0, offsetType=MIDDLE_SURFACE, offsetField='', thicknessAssignment=FROM_SECTION)
mass_supp_kg = float(p.getMassProperties()['mass']) * 1000.0

a = m.rootAssembly
a.DatumCsysByDefault(CARTESIAN)
inst = a.Instance(name='Support_3D-1', part=p, dependent=ON)
rp_feat = a.ReferencePoint(point=(0.0, 0.0, Z_RP))
a.Set(referencePoints=(a.referencePoints[rp_feat.id],), name='Set_RP_Batterie')
a.engineeringFeatures.PointMassInertia(
    name='Mass_Batterie', region=a.sets['Set_RP_Batterie'],
    mass=0.330, i11=44380.0, i22=58600.0, i33=101400.0, alpha=0.0, composite=0.0
)
a.Surface(side1Faces=inst.sets['Set_A_TopAnnular'].faces + inst.sets['Set_Centre'].faces, name='Surf_Pack_Contact')
m.Coupling(
    name='Coupling_Batterie_A', controlPoint=a.sets['Set_RP_Batterie'],
    surface=a.surfaces['Surf_Pack_Contact'], influenceRadius=WHOLE_SURFACE,
    couplingType=DISTRIBUTING, weightingMethod=UNIFORM, localCsys=None,
    u1=ON, u2=ON, u3=ON, ur1=ON, ur2=ON, ur3=ON
)

m.FrequencyStep(name='Step_Modal', previous='Initial', eigensolver=LANCZOS, numEigen=5, vectors=12, maxIterations=30)
m.StaticStep(name='Step_Poids', previous='Step_Modal')
m.StaticStep(name='Step_ChocX', previous='Step_Poids')
m.StaticStep(name='Step_Combine', previous='Step_ChocX')

for k in list(m.fieldOutputRequests.keys()):
    del m.fieldOutputRequests[k]
m.FieldOutputRequest(name='F-Output-Modal', createStepName='Step_Modal', variables=('U',))
m.FieldOutputRequest(name='F-Output-Static', createStepName='Step_Poids', variables=('S', 'U', 'RF'), frequency=LAST_INCREMENT)

m.EncastreBC(name='BC_Encastrement_B', createStepName='Initial', region=inst.sets['Set_B_All'], localCsys=None)

m.Gravity(name='Grav_Poids', createStepName='Step_Poids', region=inst.sets['Set_All'], comp3=-9810.0, distributionType=UNIFORM, field='')
m.loads['Grav_Poids'].deactivate('Step_ChocX')
m.ConcentratedForce(name='CF_Bat_Poids', createStepName='Step_Poids', region=a.sets['Set_RP_Batterie'], cf3=-3237.3)
m.loads['CF_Bat_Poids'].deactivate('Step_ChocX')

m.Gravity(name='Grav_ChocX', createStepName='Step_ChocX', region=inst.sets['Set_All'], comp1=274680.0, comp3=-9810.0, distributionType=UNIFORM, field='')
m.loads['Grav_ChocX'].deactivate('Step_Combine')
m.ConcentratedForce(name='CF_Bat_ChocX', createStepName='Step_ChocX', region=a.sets['Set_RP_Batterie'], cf1=90644.4, cf3=-3237.3)
m.loads['CF_Bat_ChocX'].deactivate('Step_Combine')

m.Gravity(name='Grav_Combine', createStepName='Step_Combine', region=inst.sets['Set_All'], comp1=274680.0, comp2=147150.0, comp3=-9810.0, distributionType=UNIFORM, field='')
m.ConcentratedForce(name='CF_Bat_Combine', createStepName='Step_Combine', region=a.sets['Set_RP_Batterie'], cf1=90644.4, cf2=48559.5, cf3=-3237.3)

bore_circle_pts = []
for (cx, cy), rb in [(pt, R_BORE_A) for pt in PTS_A] + [(pt, R_BORE_B) for pt in PTS_B]:
    for e in p.edges:
        pt = e.pointOn[0]
        if math.hypot(pt[0] - cx, pt[1] - cy) < (rb + 0.15) and abs(abs(pt[2]) - Z_TOP) < 0.02:
            bore_circle_pts.append((pt,))
bore_edges = p.edges.findAt(*bore_circle_pts)

p.setMeshControls(regions=p.cells[:], elemShape=TET, technique=FREE, allowMapped=False)
p.setElementType(regions=(p.cells[:],), elemTypes=(mesh.ElemType(elemCode=C3D10, elemLibrary=STANDARD),))

m_tot_t = (M_BAT_KG + mass_supp_kg) / 1000.0
EXPECTED_APPLIED_N = {
    "Step_Poids":   (0.0, 0.0, -m_tot_t * 9810.0),
    "Step_ChocX":   (m_tot_t * 274680.0, 0.0, -m_tot_t * 9810.0),
    "Step_Combine": (m_tot_t * 274680.0, m_tot_t * 147150.0, -m_tot_t * 9810.0),
}

def sum_rf_blocks(field_obj):
    s = np.zeros(3, dtype=float)
    for b in field_obj.bulkDataBlocks:
        if b.data is not None and len(b.data) > 0:
            s += np.sum(b.data[:, :3], axis=0)
    return s

def max_u_blocks(field_obj):
    mx = 0.0
    for b in field_obj.bulkDataBlocks:
        if b.data is not None and len(b.data) > 0:
            mags = np.sqrt(np.sum(b.data[:, :3] ** 2, axis=1))
            bm = float(np.max(mags))
            if bm > mx:
                mx = bm
    return mx

def get_elem_centroid(o_inst, el_label):
    el = o_inst.getElementFromLabel(int(el_label))
    coords = [o_inst.getNodeFromLabel(int(nid)).coordinates for nid in el.connectivity]
    c = np.array(coords, dtype=float).mean(axis=0)
    return [round(float(c[0]), 2), round(float(c[1]), 2), round(float(c[2]), 2)]

def cleanup_job(jname):
    for f in glob.glob(os.path.join(SCRATCH_DIR, jname + ".*")):
        try:
            os.remove(f)
        except Exception:
            pass

def build_and_run_level(lvl_name, seed_mm, bore_mm, dev_f, min_f):
    t0 = time.time()
    print("\n=== CONVERGENCE %s (seed=%.1f, bore=%.1f, dev=%.2f) ===" % (lvl_name, seed_mm, bore_mm, dev_f))
    actual_seed = seed_mm
    n_el, n_nd = 0, 0
    for shift in (0.0, 0.5, 1.0, 1.5):
        s_try = seed_mm + shift
        p.deleteMesh(regions=p.cells[:])
        p.seedPart(size=s_try, deviationFactor=dev_f, minSizeFactor=min_f)
        p.seedEdgeBySize(edges=bore_edges, size=bore_mm, deviationFactor=dev_f, minSizeFactor=min_f, constraint=FINER)
        p.generateMesh()
        q = p.verifyMeshQuality(ANALYSIS_CHECKS)
        failed = q.get('failedElements', 0)
        nf = len(failed) if hasattr(failed, '__len__') else int(failed)
        print("Mesh try seed=%.1f -> Elems=%d Nodes=%d Failed=%d" % (s_try, len(p.elements), len(p.nodes), nf))
        if len(p.elements) > 0 and nf == 0:
            actual_seed = s_try
            n_el, n_nd = len(p.elements), len(p.nodes)
            break
    assert n_el > 0, "Zero elements or failed mesh at %s" % lvl_name
    a.regenerate()

    jname = "Job_Conv_" + lvl_name
    cleanup_job(jname)
    try:
        mdb.Job(
            name=jname, model='Model-1', type=ANALYSIS,
            memory=70, memoryUnits=PERCENTAGE, getMemoryFromAnalysis=True,
            resultsFormat=ODB, numThreadsPerMpiProcess=1, multiprocessingMode=DEFAULT,
            numCpus=2, numDomains=2, numGPUs=0
        )
        mdb.jobs[jname].submit(consistencyChecking=OFF)
        mdb.jobs[jname].waitForCompletion()

        sta_path = os.path.join(SCRATCH_DIR, jname + ".sta")
        assert os.path.exists(sta_path), "Missing .sta for %s" % jname
        with open(sta_path, "r", errors="replace") as fs:
            assert "THE ANALYSIS HAS COMPLETED SUCCESSFULLY" in fs.read(), "Analysis failed for %s" % jname

        odb_path = os.path.join(SCRATCH_DIR, jname + ".odb")
        odb = openOdb(path=odb_path, readOnly=True)
        try:
            o_inst = odb.rootAssembly.instances['SUPPORT_3D-1']
            rp_reg = odb.rootAssembly.nodeSets['SET_RP_BATTERIE']
            supp_reg = o_inst.nodeSets['SET_ALL']
            bolt_sets = {("B%d" % k): o_inst.nodeSets["SET_B%d" % k] for k in range(1, 7)}

            freqs = [round(float(fr.frequency), 4) for i, fr in enumerate(odb.steps['Step_Modal'].frames) if i > 0]

            steps_out = {}
            for sname in ('Step_Poids', 'Step_ChocX', 'Step_Combine'):
                st = odb.steps[sname]
                fr = st.frames[-1]
                rf_field = fr.fieldOutputs['RF']
                rf_sum = sum_rf_blocks(rf_field)
                f_app = np.array(EXPECTED_APPLIED_N[sname], dtype=float)
                unbal = float(np.linalg.norm(rf_sum + f_app))
                f_norm = float(np.linalg.norm(f_app))
                eq_err_pct = 100.0 * unbal / f_norm

                u_field = fr.fieldOutputs['U']
                u_max_supp = max_u_blocks(u_field.getSubset(region=supp_reg))
                u_rp_vals = u_field.getSubset(region=rp_reg).values
                u_rp = np.array([float(u_rp_vals[0].data[i]) for i in range(3)], dtype=float)
                u_rp_mag = float(np.linalg.norm(u_rp))

                s_field = fr.fieldOutputs['S']
                vm_arrs, el_arrs = [], []
                for b in s_field.bulkDataBlocks:
                    if b.mises is not None and len(b.mises) > 0:
                        vm_arrs.append(b.mises)
                        el_arrs.append(b.elementLabels)
                all_vm = np.concatenate(vm_arrs)
                all_el = np.concatenate(el_arrs)
                idx_max = int(np.argmax(all_vm))
                vm_max = float(all_vm[idx_max])
                vm_max_coords = get_elem_centroid(o_inst, int(all_el[idx_max]))
                vm_p995, vm_p999 = [float(x) for x in np.percentile(all_vm, [99.5, 99.9])]

                max_ec3 = 0.0
                crit_bolt = None
                for bname, breg in sorted(bolt_sets.items()):
                    rf_b = sum_rf_blocks(rf_field.getSubset(region=breg))
                    v_s = math.hypot(float(rf_b[0]), float(rf_b[1]))
                    n_t = max(0.0, -float(rf_b[2]))
                    util = (v_s / M12_FV_RD_N) + (n_t / (1.4 * M12_FT_RD_N))
                    if util > max_ec3:
                        max_ec3 = util
                        crit_bolt = bname

                allse = None
                for hr in st.historyRegions.values():
                    if 'ALLSE' in hr.historyOutputs:
                        allse = float(hr.historyOutputs['ALLSE'].data[-1][1])
                        break

                steps_out[sname] = {
                    'eq_err_pct': round(eq_err_pct, 6),
                    'U_max_mm': round(u_max_supp, 4),
                    'U_RP_z_mm': round(float(u_rp[2]), 4),
                    'U_RP_mag_mm': round(u_rp_mag, 4),
                    'ALLSE_Nmm': round(allse, 3) if allse is not None else None,
                    'S_VM_p995_MPa': round(vm_p995, 3),
                    'S_VM_p999_MPa': round(vm_p999, 3),
                    'S_VM_max_MPa': round(vm_max, 3),
                    'S_VM_max_coords_mm': vm_max_coords,
                    'ec3_m12_max': round(max_ec3, 4),
                    'crit_bolt': crit_bolt,
                }
        finally:
            odb.close()

        h_eff = (vol_mm3 / float(n_el)) ** (1.0 / 3.0)
        res = {
            'level': lvl_name,
            'source': 'convergence_sweep',
            'seed_mm': actual_seed,
            'bore_seed_mm': bore_mm,
            'deviation_factor': dev_f,
            'elements': n_el,
            'nodes': n_nd,
            'dof': 3 * n_nd,
            'h_eff_mm': round(h_eff, 3),
            'f1_Hz': freqs[0],
            'f2_Hz': freqs[1],
            'f3_Hz': freqs[2],
            'Step_Poids': steps_out['Step_Poids'],
            'Step_ChocX': steps_out['Step_ChocX'],
            'Step_Combine': steps_out['Step_Combine'],
            'elapsed_s': round(time.time() - t0, 1),
        }
        print("CONVERGENCE %s OK -> %d elems | f1=%.3f Hz | ChocX(u=%.3f, ALLSE=%.1f, p999=%.2f, max=%.2f, EC3=%.4f)" % (
            lvl_name, n_el, res['f1_Hz'],
            res['Step_ChocX']['U_max_mm'], res['Step_ChocX']['ALLSE_Nmm'],
            res['Step_ChocX']['S_VM_p999_MPa'], res['Step_ChocX']['S_VM_max_MPa'],
            res['Step_ChocX']['ec3_m12_max']
        ))
        return res
    finally:
        if jname in mdb.jobs:
            del mdb.jobs[jname]
        cleanup_job(jname)


def load_m5_reference():
    with open(VAL31_JSON, "r") as f:
        d = json.load(f)
    n_el = int(d['mesh']['elements'])
    n_nd = int(d['mesh']['nodes'])
    def map_step(sdict):
        return {
            'eq_err_pct': sdict['equilibrium_error_pct'],
            'U_max_mm': sdict['U_max_support_mm'],
            'U_RP_z_mm': sdict['U_RP_mm'][2],
            'U_RP_mag_mm': sdict['U_RP_mag_mm'],
            'ALLSE_Nmm': sdict['ALLSE_Nmm'],
            'S_VM_p995_MPa': sdict['S_VM_p995_MPa'],
            'S_VM_p999_MPa': sdict['S_VM_p999_MPa'],
            'S_VM_max_MPa': sdict['S_VM_max_MPa'],
            'S_VM_max_coords_mm': sdict['S_VM_max_coords_mm'],
            'ec3_m12_max': sdict['max_bolt_EC3_interaction'],
            'crit_bolt': sdict['critical_bolt'],
        }
    return {
        'level': 'M5_Val',
        'source': 'validation_3d_v31_results.json',
        'seed_mm': 19.0,
        'bore_seed_mm': 4.5,
        'deviation_factor': 0.05,
        'elements': n_el,
        'nodes': n_nd,
        'dof': 3 * n_nd,
        'h_eff_mm': round((vol_mm3 / float(n_el)) ** (1.0 / 3.0), 3),
        'f1_Hz': d['modal_frequencies_Hz'][0]['frequency_Hz'],
        'f2_Hz': d['modal_frequencies_Hz'][1]['frequency_Hz'],
        'f3_Hz': d['modal_frequencies_Hz'][2]['frequency_Hz'],
        'Step_Poids': map_step(d['steps']['Step_Poids']),
        'Step_ChocX': map_step(d['steps']['Step_ChocX']),
        'Step_Combine': map_step(d['steps']['Step_Combine']),
        'elapsed_s': 0.0,
    }


LEVELS = [
    ('M1',  42.0, 10.0, 0.10, 0.10),
    ('M2',  33.0,  8.0, 0.08, 0.08),
    ('M2b', 28.5,  7.0, 0.07, 0.07),
    ('M3',  24.5,  6.0, 0.06, 0.06),
    ('M4',  21.5,  5.0, 0.05, 0.05),
]

results_list = [load_m5_reference()]
errors_list = []

def save_out():
    sorted_pts = sorted(results_list, key=lambda x: x['elements'])
    payload = {
        'model': 'Support_Batterie_M357_V3_1_Renforce (S9_Sweet_H80 : H=80, tw=3.0, tf=4.3, col=76, diag=56, 4 braces=44, boss A R20/B R26, M12)',
        'volume_mm3': round(vol_mm3, 2),
        'mass_support_kg': round(mass_supp_kg, 4),
        'hybrid_continuum_reference': {
            'source': 'scratch/presize_v31_sketch/presize_sketch_results.json (S9_Sweet_H80)',
            'f1_hyb_raw_Hz': 50.095,
            'f1_hyb_calibrated_Hz': 51.243,
            'shell_elems': 13641,
            'core_c3d4_elems': 9897,
            'mass_hyb_kg': 32.671,
        },
        'levels': sorted_pts,
        'errors': errors_list,
    }
    with open(OUT_JSON, 'w') as fj:
        json.dump(payload, fj, indent=2)

save_out()
for lvl_name, s_mm, b_mm, df, mf in LEVELS:
    try:
        r = build_and_run_level(lvl_name, s_mm, b_mm, df, mf)
        results_list.append(r)
    except Exception as exc:
        traceback.print_exc()
        errors_list.append({'level': lvl_name, 'error': str(exc)})
    save_out()

print("\n=== CONVERGENCE SWEEP COMPLETED ===")
