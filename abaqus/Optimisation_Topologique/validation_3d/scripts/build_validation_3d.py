# -*- coding: utf-8 -*-
"""
Construction du modele EF 3D solide de validation (CATIA STEP -> Abaqus C3D10)
Support de batterie M357 (RHS 56 x 55 x 4.0 mm, Al 6010-T6).
Unites coherentes : mm - N - s - tonne - MPa
"""
import os
import sys
import math
from abaqus import Mdb, mdb, session
from abaqusConstants import *
import part, material, section, assembly, step, interaction, load, mesh, regionToolset, sketch

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique\validation_3d"
WORK_DIR = os.path.join(BASE_DIR, "modele")
LOG_PATH = os.path.join(BASE_DIR, "scripts", "build_validation_3d.log")
STEP_REL = os.path.join("..", "..", "cao", "Support_Batterie_M357_RHS56x55x4.stp")
CAE_PATH = os.path.join(WORK_DIR, "Support_M357_Validation_3D.cae")

os.chdir(WORK_DIR)
STEP_PATH = os.path.abspath(STEP_REL)

# Redirect stdout/stderr to both log and original stdout where available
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
R_PAD = 22.0
R_CENTRE = 30.0
R_BORE = 5.5
Z_TOP = 27.5
Z_BOT = -27.5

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
print("Volume importe : %.2f mm3 (attendu ~8.974e6 mm3)" % vol_init)
assert 8.90e6 < vol_init < 9.05e6, "Unexpected imported volume: %.2f" % vol_init

# 2. PARTITIONNEMENT DES FACES SUPERIEURE (Z=+27.5) ET INFERIEURE (Z=-27.5)
d_y_feat = p.DatumAxisByPrincipalAxis(principalAxis=YAXIS)
d_y_axis = p.datums[d_y_feat.id]

top_faces = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_TOP) < 0.01 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
]
bot_faces = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_BOT) < 0.01 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
]
assert len(top_faces) == 1 and len(bot_faces) == 1, "Expected 1 top and 1 bottom face"
top_face = top_faces[0]
bot_face = bot_faces[0]

# Partition top face (Z = +27.5)
t_top = p.MakeSketchTransform(
    sketchPlane=top_face, sketchUpEdge=d_y_axis,
    sketchPlaneSide=SIDE1, origin=(0.0, 0.0, Z_TOP)
)
s_top = m.ConstrainedSketch(name='__part_top__', sheetSize=2500.0, transform=t_top)
for (cx, cy) in PTS_A:
    s_top.CircleByCenterPerimeter(center=(cx, cy), point1=(cx + R_PAD, cy))
s_top.CircleByCenterPerimeter(center=PT_CENTRE, point1=(R_CENTRE, 0.0))
p.PartitionFaceBySketch(
    sketchUpEdge=d_y_axis, faces=p.faces[top_face.index:top_face.index + 1], sketch=s_top
)
del m.sketches['__part_top__']

# Re-fetch bottom face after top partition and partition bottom face (Z = -27.5)
bot_faces = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_BOT) < 0.01 and abs(f.getNormal(f.pointOn[0])[2]) > 0.99
]
assert len(bot_faces) == 1
bot_face = bot_faces[0]

t_bot = p.MakeSketchTransform(
    sketchPlane=bot_face, sketchUpEdge=d_y_axis,
    sketchPlaneSide=SIDE2, origin=(0.0, 0.0, Z_BOT)
)
s_bot = m.ConstrainedSketch(name='__part_bot__', sheetSize=2500.0, transform=t_bot)
for (cx, cy) in PTS_B:
    s_bot.CircleByCenterPerimeter(center=(cx, cy), point1=(cx + R_PAD, cy))
p.PartitionFaceBySketch(
    sketchUpEdge=d_y_axis, faces=p.faces[bot_face.index:bot_face.index + 1], sketch=s_bot
)
del m.sketches['__part_bot__']

print("Faces apres partitionnement :", len(p.faces))

# 3. CREATION ET VERIFICATION DES SETS
def face_array_from_list(face_list):
    pts = tuple((f.pointOn[0],) for f in face_list)
    return p.faces.findAt(*pts)

def get_annular_face(cx, cy, z_val):
    matches = []
    for f in p.faces:
        pt = f.pointOn[0]
        if abs(pt[2] - z_val) < 0.01 and abs(f.getNormal(pt)[2]) > 0.99:
            r = math.hypot(pt[0] - cx, pt[1] - cy)
            if R_BORE < r < R_PAD and f.getSize() < 1600.0:
                matches.append(f)
    assert len(matches) == 1, "Expected 1 annular face at (%.2f, %.2f, %.2f), got %d" % (cx, cy, z_val, len(matches))
    return matches[0]

def get_bore_faces(cx, cy):
    matches = []
    for f in p.faces:
        pt = f.pointOn[0]
        r = math.hypot(pt[0] - cx, pt[1] - cy)
        if r < R_BORE + 0.15 and abs(pt[2]) < (Z_TOP - 0.01):
            matches.append(f)
    assert len(matches) == 2, "Expected 2 half-cylinder bore faces at (%.2f, %.2f), got %d" % (cx, cy, len(matches))
    return matches

# Sets B1..B6 et Set_B_All
b_all_faces = []
for idx, (cx, cy) in enumerate(PTS_B, start=1):
    f_ann = get_annular_face(cx, cy, Z_BOT)
    f_bores = get_bore_faces(cx, cy)
    f_list = [f_ann] + f_bores
    b_all_faces.extend(f_list)
    sname = 'Set_B%d' % idx
    p.Set(faces=face_array_from_list(f_list), name=sname)
    assert len(p.sets[sname].faces) == 3

p.Set(faces=face_array_from_list(b_all_faces), name='Set_B_All')
assert len(p.sets['Set_B_All'].faces) == 18

# Sets A1..A6 (annular top + bore), A_TopAnnular, A_Diag1, A_Diag2
a_ann_faces = []
for idx, (cx, cy) in enumerate(PTS_A, start=1):
    f_ann = get_annular_face(cx, cy, Z_TOP)
    f_bores = get_bore_faces(cx, cy)
    a_ann_faces.append(f_ann)
    sname = 'Set_A%d' % idx
    p.Set(faces=face_array_from_list([f_ann] + f_bores), name=sname)
    assert len(p.sets[sname].faces) == 3

p.Set(faces=face_array_from_list(a_ann_faces), name='Set_A_TopAnnular')
assert len(p.sets['Set_A_TopAnnular'].faces) == 6

# Diag1 = A1 (idx 0) & A6 (idx 5); Diag2 = A3 (idx 2) & A4 (idx 3)
p.Set(faces=face_array_from_list([a_ann_faces[0], a_ann_faces[5]]), name='Set_A_Diag1')
p.Set(faces=face_array_from_list([a_ann_faces[2], a_ann_faces[3]]), name='Set_A_Diag2')
assert len(p.sets['Set_A_Diag1'].faces) == 2
assert len(p.sets['Set_A_Diag2'].faces) == 2

# Set_Centre (R=30 mm at (0,0, Z=+27.5))
centre_matches = [
    f for f in p.faces
    if abs(f.pointOn[0][2] - Z_TOP) < 0.01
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
print("Masse Abaqus Support_3D : %.4f kg (volume %.2f mm3)" % (mass_kg, float(mp_mat['volume'])))

# 5. ASSEMBLY, RP-1, INERTIE, COUPLING
a = m.rootAssembly
a.DatumCsysByDefault(CARTESIAN)
inst = a.Instance(name='Support_3D-1', part=p, dependent=ON)

rp_feat = a.ReferencePoint(point=(0.0, 0.0, 112.002))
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
    numEigen=10, vectors=20, maxIterations=30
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

# Encastrement sur B1..B6 (Set_B_All)
m.EncastreBC(
    name='BC_Encastrement_B', createStepName='Initial',
    region=inst.sets['Set_B_All'], localCsys=None
)

# Step_Poids : 1g -Z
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

# Step_ChocX : 28g +X + 1g -Z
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

# Step_ChocY : 15g +Y + 1g -Z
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

# Step_Torsion : +-5000 N par plot (A1/A6 vs A3/A4) -> +-3.507547 MPa
m.Pressure(
    name='Press_Tors_Pos', createStepName='Step_Torsion',
    region=a.surfaces['Surf_A_Diag1'], magnitude=3.507547,
    distributionType=UNIFORM
)
m.loads['Press_Tors_Pos'].deactivate('Step_Combine')
m.Pressure(
    name='Press_Tors_Neg', createStepName='Step_Torsion',
    region=a.surfaces['Surf_A_Diag2'], magnitude=-3.507547,
    distributionType=UNIFORM
)
m.loads['Press_Tors_Neg'].deactivate('Step_Combine')

# Step_Combine : 1g -Z + 28g +X + 15g +Y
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
for (cx, cy) in PTS_A + PTS_B:
    for e in p.edges:
        pt = e.pointOn[0]
        r = math.hypot(pt[0] - cx, pt[1] - cy)
        if r < R_BORE + 0.15 and abs(abs(pt[2]) - Z_TOP) < 0.01:
            bore_circle_pts.append((pt,))

assert len(bore_circle_pts) == 48, "Expected 48 semi-circular bore edges, got %d" % len(bore_circle_pts)
bore_edges = p.edges.findAt(*bore_circle_pts)

p.setMeshControls(regions=p.cells[:], elemShape=TET, technique=FREE)
elemType1 = mesh.ElemType(elemCode=C3D10, elemLibrary=STANDARD)
p.setElementType(regions=(p.cells[:],), elemTypes=(elemType1,))

def try_mesh(global_seed):
    p.deleteMesh(regions=p.cells[:])
    p.seedPart(size=global_seed, deviationFactor=0.1, minSizeFactor=0.1)
    p.seedEdgeBySize(
        edges=bore_edges, size=4.0, deviationFactor=0.1,
        minSizeFactor=0.1, constraint=FINER
    )
    p.generateMesh()
    return len(p.elements), len(p.nodes)

n_elems, n_nodes = try_mesh(10.0)
print("Maillage seed=10.0 mm -> Elems:", n_elems, "Nodes:", n_nodes)

if n_elems > 220000:
    print("Elems > 220k, essai seed=12.0 mm...")
    n_elems, n_nodes = try_mesh(12.0)
    print("Maillage seed=12.0 mm -> Elems:", n_elems, "Nodes:", n_nodes)
elif n_elems == 0:
    print("Maillage seed=10.0 mm echoue, essai seed=8.0 mm...")
    n_elems, n_nodes = try_mesh(8.0)
    print("Maillage seed=8.0 mm -> Elems:", n_elems, "Nodes:", n_nodes)

assert n_elems > 0, "Mesh generation failed!"
a.regenerate()

# 8. JOB & SAUVEGARDE CAE
mdb.Job(
    name='Job_Validation_3D', model='Model-1',
    description='Validation EF 3D solide C3D10 du support M357 RHS 56x55x4',
    type=ANALYSIS, memory=90, memoryUnits=PERCENTAGE, getMemoryFromAnalysis=True,
    resultsFormat=ODB, numThreadsPerMpiProcess=1, multiprocessingMode=DEFAULT,
    numCpus=2, numDomains=2, numGPUs=0
)
mdb.jobs['Job_Validation_3D'].writeInput(consistencyChecking=OFF)
mdb.saveAs(pathName=CAE_PATH)

print("CAE sauvegarde :", CAE_PATH)
print("Elements :", n_elems, "| Nodes :", n_nodes, "| Masse (kg) :", round(mass_kg, 4))
sys.stdout = sys.__stdout__
sys.stderr = sys.__stderr__
_logf.close()
