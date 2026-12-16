# -*- coding: utf-8 -*-
"""
Construction du modele EF 3D solide de validation V4 renforcee (CATIA STEP -> Abaqus C3D10)
Support de batterie M357 V4 renforcee (S9_Sweet_H80 : H=80, tw=3.0, tf=4.3, col=76, diag=56,
4 renforts d'angle 44, noyau R55/R50, bossages A R20 / B R26, vis B1..B6 en M12 cl. 10.9, Al 6010-T6).
Unites coherentes : mm - N - s - tonne - MPa
"""
import os
import sys
import math
from abaqus import Mdb, mdb, session
from abaqusConstants import *
import part, material, section, assembly, step, interaction, load, mesh, regionToolset, sketch

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\Optimisation_Topologique\validation_3d_v4r"
WORK_DIR = os.path.join(BASE_DIR, "modele")
LOG_PATH = os.path.join(BASE_DIR, "scripts", "build_validation_3d_v4r.log")
STEP_REL = os.path.join("..", "..", "cao", "Support_Batterie_M357_V4_Renforce.stp")
CAE_PATH = os.path.join(WORK_DIR, "Support_M357_Validation_3D_V4R.cae")

os.chdir(WORK_DIR)
STEP_PATH = os.path.abspath(STEP_REL)

class Tee(object):
    def __init__(self, logfile, orig):
        self.logfile = logfile
        self.orig = orig
    def write(self, data):
        self.logfile.write(data)
        self.logfile.flush()
        if self.orig is not None:
            try:
                self.orig.write(data)
                self.orig.flush()
            except Exception:
                pass
    def flush(self):
        self.logfile.flush()

_logf = open(LOG_PATH, "w")
sys.stdout = Tee(_logf, sys.__stdout__)
sys.stderr = Tee(_logf, sys.__stderr__)

Mdb()
m = mdb.models['Model-1']

# Coordonnees exactes des 12 points de fixation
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
R_PAD_A = 22.0   # identique V4 / pre-dimensionnement (diametre rondelle M10)
R_PAD_B = 22.0   # strictement inscrit dans r_boss_b = 26.0 mm
R_CENTRE = 30.0
R_BORE_A = 5.5   # M10 pack
R_BORE_B = 6.5   # M12 cl. 10.9 chassis
Z_TOP = 40.0
Z_BOT = -40.0
Z_RP = Z_TOP + 84.502  # 124.502 mm (bras de levier physique constant = 84.502 mm)
P_TORSION_MPA = 5000.0 / (math.pi * (R_PAD_A ** 2 - R_BORE_A ** 2))

# 1. IMPORT STEP
print("Import STEP:", STEP_PATH)
step_file = mdb.openStep(STEP_PATH, scaleFromFile=OFF)
p = m.PartFromGeometryFile(
    name='Support_3D',
    geometryFile=step_file,
    combine=False,
    dimensionality=THREE_D,
    type=DEFORMABLE_BODY
)

assert len(p.cells) == 1, "Expected 1 solid cell, got %d" % len(p.cells)
mp_init = p.getMassProperties()
vol_init = float(mp_init['volume'])
print("Volume importe : %.2f mm3 (attendu ~1.1848e7 mm3)" % vol_init)
assert 11.75e6 < vol_init < 11.98e6, "Unexpected imported volume: %.2f" % vol_init

# 2. PARTITIONNEMENT DES FACES SUPERIEURE (Z=+40.0) ET INFERIEURE (Z=-40.0)
d_y_feat = p.DatumAxisByPrincipalAxis(principalAxis=YAXIS)
d_y_axis = p.datums[d_y_feat.id]

top_faces = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_TOP) < 0.02 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
]
assert len(top_faces) == 1, "Expected 1 top face, got %d" % len(top_faces)
top_face = top_faces[0]

t_top = p.MakeSketchTransform(
    sketchPlane=top_face, sketchUpEdge=d_y_axis,
    sketchPlaneSide=SIDE1, origin=(0.0, 0.0, Z_TOP)
)
s_top = m.ConstrainedSketch(name='__part_top__', sheetSize=2500.0, transform=t_top)
for (cx, cy) in PTS_A:
    s_top.CircleByCenterPerimeter(center=(cx, cy), point1=(cx + R_PAD_A, cy))
s_top.CircleByCenterPerimeter(center=PT_CENTRE, point1=(R_CENTRE, 0.0))
p.PartitionFaceBySketch(
    sketchUpEdge=d_y_axis, faces=p.faces[top_face.index:top_face.index + 1], sketch=s_top
)
del m.sketches['__part_top__']

bot_faces = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_BOT) < 0.02 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
]
assert len(bot_faces) == 1, "Expected 1 bottom face, got %d" % len(bot_faces)
bot_face = bot_faces[0]

t_bot = p.MakeSketchTransform(
    sketchPlane=bot_face, sketchUpEdge=d_y_axis,
    sketchPlaneSide=SIDE2, origin=(0.0, 0.0, Z_BOT)
)
s_bot = m.ConstrainedSketch(name='__part_bot__', sheetSize=2500.0, transform=t_bot)
for (cx, cy) in PTS_B:
    s_bot.CircleByCenterPerimeter(center=(cx, cy), point1=(cx + R_PAD_B, cy))
p.PartitionFaceBySketch(
    sketchUpEdge=d_y_axis, faces=p.faces[bot_face.index:bot_face.index + 1], sketch=s_bot
)
del m.sketches['__part_bot__']

print("Faces apres partitionnement :", len(p.faces))

# 3. CREATION ET VERIFICATION DES SETS
def face_array_from_list(face_list):
    pts = tuple((f.pointOn[0],) for f in face_list)
    return p.faces.findAt(*pts)

def get_annular_face(cx, cy, z_val, r_bore, r_pad):
    matches = []
    for f in p.faces:
        pt = f.pointOn[0]
        if abs(pt[2] - z_val) < 0.02 and abs(f.getNormal(pt)[2]) > 0.99:
            r = math.hypot(pt[0] - cx, pt[1] - cy)
            if r_bore < r < r_pad and f.getSize() < 1600.0:
                matches.append(f)
    assert len(matches) == 1, "Expected 1 annular face at (%.2f, %.2f, %.2f), got %d" % (cx, cy, z_val, len(matches))
    return matches[0]

def get_bore_faces(cx, cy, r_bore):
    matches = []
    for f in p.faces:
        pt = f.pointOn[0]
        r = math.hypot(pt[0] - cx, pt[1] - cy)
        if r < r_bore + 0.15 and abs(pt[2]) < (Z_TOP - 0.02):
            matches.append(f)
    assert len(matches) in (1, 2), "Expected 1 or 2 bore faces at (%.2f, %.2f), got %d" % (cx, cy, len(matches))
    return matches

# Sets B1..B6 et Set_B_All (M12 : R_BORE_B = 6.5 mm)
b_all_faces = []
for idx, (cx, cy) in enumerate(PTS_B, start=1):
    f_ann = get_annular_face(cx, cy, Z_BOT, R_BORE_B, R_PAD_B)
    f_bores = get_bore_faces(cx, cy, R_BORE_B)
    f_list = [f_ann] + f_bores
    b_all_faces.extend(f_list)
    sname = 'Set_B%d' % idx
    p.Set(faces=face_array_from_list(f_list), name=sname)

p.Set(faces=face_array_from_list(b_all_faces), name='Set_B_All')

# Sets A1..A6 (M10 : R_BORE_A = 5.5 mm), A_TopAnnular, A_Diag1, A_Diag2
a_ann_faces = []
for idx, (cx, cy) in enumerate(PTS_A, start=1):
    f_ann = get_annular_face(cx, cy, Z_TOP, R_BORE_A, R_PAD_A)
    f_bores = get_bore_faces(cx, cy, R_BORE_A)
    a_ann_faces.append(f_ann)
    sname = 'Set_A%d' % idx
    p.Set(faces=face_array_from_list([f_ann] + f_bores), name=sname)

p.Set(faces=face_array_from_list(a_ann_faces), name='Set_A_TopAnnular')
assert len(p.sets['Set_A_TopAnnular'].faces) == 6

p.Set(faces=face_array_from_list([a_ann_faces[0], a_ann_faces[5]]), name='Set_A_Diag1')
p.Set(faces=face_array_from_list([a_ann_faces[2], a_ann_faces[3]]), name='Set_A_Diag2')
assert len(p.sets['Set_A_Diag1'].faces) == 2
assert len(p.sets['Set_A_Diag2'].faces) == 2

centre_matches = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_TOP) < 0.02
    and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
    and math.hypot(f.pointOn[0][0], f.pointOn[0][1]) < R_CENTRE
    and f.getSize() < 3000.0
]
assert len(centre_matches) == 1, "Expected 1 Set_Centre face, got %d" % len(centre_matches)
p.Set(faces=face_array_from_list(centre_matches), name='Set_Centre')
assert len(p.sets['Set_Centre'].faces) == 1

p.Set(cells=p.cells[:], name='Set_All')
assert len(p.sets['Set_All'].cells) == 1

for sname in list(p.sets.keys()):
    s_obj = p.sets[sname]
    assert (len(s_obj.faces) > 0 or len(s_obj.cells) > 0), "Empty set: %s" % sname
print("Tous les sets Part verifies non vides :", sorted(list(p.sets.keys())))

# 4. MATERIAU & SECTION SOLIDE
mat = m.Material(name='Al_6010_T6')
mat.Elastic(table=((69000.0, 0.33),))
mat.Density(table=((2.70e-9,),))

m.HomogeneousSolidSection(name='Sec_Support_3D', material='Al_6010_T6', thickness=None)
p.SectionAssignment(
    region=p.sets['Set_All'], sectionName='Sec_Support_3D',
    offset=0.0, offsetType=MIDDLE_SURFACE, offsetField='',
    thicknessAssignment=FROM_SECTION
)

mp_mat = p.getMassProperties()
mass_kg = float(mp_mat['mass']) * 1000.0
print("Masse Abaqus Support_3D V4 renforcee : %.4f kg (volume %.2f mm3)" % (mass_kg, float(mp_mat['volume'])))

# 5. ASSEMBLY, RP-1, INERTIE, COUPLING
a = m.rootAssembly
a.DatumCsysByDefault(CARTESIAN)
inst = a.Instance(name='Support_3D-1', part=p, dependent=ON)

rp_feat = a.ReferencePoint(point=(0.0, 0.0, Z_RP))
rp = a.referencePoints[rp_feat.id]
a.Set(referencePoints=(rp,), name='Set_RP_Batterie')

a.engineeringFeatures.PointMassInertia(
    name='Mass_Batterie', region=a.sets['Set_RP_Batterie'],
    mass=0.330, i11=44380.0, i22=58600.0, i33=101400.0,
    alpha=0.0, composite=0.0
)

a.Surface(
    side1Faces=inst.sets['Set_A_TopAnnular'].faces + inst.sets['Set_Centre'].faces,
    name='Surf_Pack_Contact'
)
a.Surface(side1Faces=inst.sets['Set_A_Diag1'].faces, name='Surf_A_Diag1')
a.Surface(side1Faces=inst.sets['Set_A_Diag2'].faces, name='Surf_A_Diag2')

m.Coupling(
    name='Coupling_Batterie_A',
    controlPoint=a.sets['Set_RP_Batterie'],
    surface=a.surfaces['Surf_Pack_Contact'],
    influenceRadius=WHOLE_SURFACE,
    couplingType=DISTRIBUTING,
    weightingMethod=UNIFORM,
    localCsys=None,
    u1=ON, u2=ON, u3=ON, ur1=ON, ur2=ON, ur3=ON
)

# 6. STEPS, FIELD OUTPUTS, BC & LOADS
m.FrequencyStep(
    name='Step_Modal', previous='Initial', eigensolver=LANCZOS,
    numEigen=6, vectors=12, maxIterations=30
)
m.StaticStep(name='Step_Poids', previous='Step_Modal')
m.StaticStep(name='Step_ChocX', previous='Step_Poids')
m.StaticStep(name='Step_ChocY', previous='Step_ChocX')
m.StaticStep(name='Step_Torsion', previous='Step_ChocY')
m.StaticStep(name='Step_Combine', previous='Step_Torsion')

for k in list(m.fieldOutputRequests.keys()):
    del m.fieldOutputRequests[k]
m.FieldOutputRequest(
    name='F-Output-Modal', createStepName='Step_Modal',
    variables=('U',)
)
m.FieldOutputRequest(
    name='F-Output-Static', createStepName='Step_Poids',
    variables=('S', 'U', 'RF'), frequency=LAST_INCREMENT
)

m.EncastreBC(
    name='BC_Encastrement_B', createStepName='Initial',
    region=inst.sets['Set_B_All'], localCsys=None
)

m.Gravity(
    name='Grav_Poids', createStepName='Step_Poids',
    region=inst.sets['Set_All'], comp3=-9810.0,
    distributionType=UNIFORM, field=''
)
m.loads['Grav_Poids'].deactivate('Step_ChocX')
m.ConcentratedForce(
    name='CF_Bat_Poids', createStepName='Step_Poids',
    region=a.sets['Set_RP_Batterie'], cf3=-3237.3
)
m.loads['CF_Bat_Poids'].deactivate('Step_ChocX')

m.Gravity(
    name='Grav_ChocX', createStepName='Step_ChocX',
    region=inst.sets['Set_All'], comp1=274680.0, comp3=-9810.0,
    distributionType=UNIFORM, field=''
)
m.loads['Grav_ChocX'].deactivate('Step_ChocY')
m.ConcentratedForce(
    name='CF_Bat_ChocX', createStepName='Step_ChocX',
    region=a.sets['Set_RP_Batterie'], cf1=90644.4, cf3=-3237.3
)
m.loads['CF_Bat_ChocX'].deactivate('Step_ChocY')

m.Gravity(
    name='Grav_ChocY', createStepName='Step_ChocY',
    region=inst.sets['Set_All'], comp2=147150.0, comp3=-9810.0,
    distributionType=UNIFORM, field=''
)
m.loads['Grav_ChocY'].deactivate('Step_Torsion')
m.ConcentratedForce(
    name='CF_Bat_ChocY', createStepName='Step_ChocY',
    region=a.sets['Set_RP_Batterie'], cf2=48559.5, cf3=-3237.3
)
m.loads['CF_Bat_ChocY'].deactivate('Step_Torsion')

m.Pressure(
    name='Press_Tors_Pos', createStepName='Step_Torsion',
    region=a.surfaces['Surf_A_Diag1'], magnitude=P_TORSION_MPA,
    distributionType=UNIFORM
)
m.loads['Press_Tors_Pos'].deactivate('Step_Combine')
m.Pressure(
    name='Press_Tors_Neg', createStepName='Step_Torsion',
    region=a.surfaces['Surf_A_Diag2'], magnitude=-P_TORSION_MPA,
    distributionType=UNIFORM
)
m.loads['Press_Tors_Neg'].deactivate('Step_Combine')

m.Gravity(
    name='Grav_Combine', createStepName='Step_Combine',
    region=inst.sets['Set_All'], comp1=274680.0, comp2=147150.0, comp3=-9810.0,
    distributionType=UNIFORM, field=''
)
m.ConcentratedForce(
    name='CF_Bat_Combine', createStepName='Step_Combine',
    region=a.sets['Set_RP_Batterie'], cf1=90644.4, cf2=48559.5, cf3=-3237.3
)

# 7. MAILLAGE C3D10
bore_circle_pts = []
for (cx, cy), rb in [(pt, R_BORE_A) for pt in PTS_A] + [(pt, R_BORE_B) for pt in PTS_B]:
    for e in p.edges:
        pt = e.pointOn[0]
        r = math.hypot(pt[0] - cx, pt[1] - cy)
        if r < rb + 0.15 and abs(abs(pt[2]) - Z_TOP) < 0.02:
            bore_circle_pts.append((pt,))

assert len(bore_circle_pts) in (24, 48), "Expected 24 or 48 bore edges, got %d" % len(bore_circle_pts)
bore_edges = p.edges.findAt(*bore_circle_pts)

p.setMeshControls(regions=p.cells[:], elemShape=TET, technique=FREE, allowMapped=False)
elemType1 = mesh.ElemType(elemCode=C3D10, elemLibrary=STANDARD)
p.setElementType(regions=(p.cells[:],), elemTypes=(elemType1,))

def try_mesh(global_seed, dev_factor=0.05, min_factor=0.05):
    p.deleteMesh(regions=p.cells[:])
    p.seedPart(size=global_seed, deviationFactor=dev_factor, minSizeFactor=min_factor)
    p.seedEdgeBySize(
        edges=bore_edges, size=4.5, deviationFactor=dev_factor,
        minSizeFactor=min_factor, constraint=FINER
    )
    p.generateMesh()
    q = p.verifyMeshQuality(ANALYSIS_CHECKS)
    failed = q.get('failedElements', 0)
    if hasattr(failed, '__len__'):
        n_fail = len(failed)
    else:
        n_fail = int(failed)
    print("Check seed=%.1f dev=%.2f min=%.2f -> Elems=%d Nodes=%d Failed=%d keys=%s" % (
        global_seed, dev_factor, min_factor, len(p.elements), len(p.nodes), n_fail, str(q)
    ))
    return len(p.elements), len(p.nodes), n_fail

mesh_ok = False
n_elems, n_nodes, chosen_seed = 0, 0, 19.0
for g_seed, df, mf in [(18.5, 0.05, 0.05), (19.0, 0.05, 0.05), (19.5, 0.05, 0.05)]:
    ne, nn, nf = try_mesh(g_seed, df, mf)
    if ne > 0 and ne <= 106000 and nf == 0:
        n_elems, n_nodes, chosen_seed = ne, nn, g_seed
        mesh_ok = True
        break

if not mesh_ok:
    n_elems, n_nodes, nf = try_mesh(19.5, 0.05, 0.05)
    chosen_seed = 19.5
    print("Fallback seed=19.5 -> Elems:", n_elems, "Nodes:", n_nodes, "Failed:", nf)

assert n_elems > 0, "Mesh generation failed!"
a.regenerate()

# 8. JOB & SAUVEGARDE CAE
mdb.Job(
    name='Job_Validation_3D_V4R', model='Model-1',
    description='Validation EF 3D solide C3D10 du support M357 V4 renforcee S9_Sweet_H80 (H=80, 4 renforts, M12)',
    type=ANALYSIS, memory=70, memoryUnits=PERCENTAGE, getMemoryFromAnalysis=True,
    resultsFormat=ODB, numThreadsPerMpiProcess=1, multiprocessingMode=DEFAULT,
    numCpus=2, numDomains=2, numGPUs=0
)
mdb.jobs['Job_Validation_3D_V4R'].writeInput(consistencyChecking=OFF)
mdb.saveAs(pathName=CAE_PATH)

print("CAE sauvegarde :", CAE_PATH)
print("Elements :", n_elems, "| Nodes :", n_nodes, "| Seed :", chosen_seed, "| Masse (kg) :", round(mass_kg, 4))
sys.stdout = sys.__stdout__
sys.stderr = sys.__stderr__
_logf.close()
