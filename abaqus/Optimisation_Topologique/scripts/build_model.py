# -*- coding: utf-8 -*-
"""
Construction du modele de base Abaqus/CAE (coque 3D 2.5D, epaisseur 30 mm)
pour l'optimisation topologique du support de batterie M357 avec appui central.
Unites coherentes : mm - N - s - tonne - MPa
"""
import os
from abaqus import Mdb, mdb, session
from abaqusConstants import *
import part, material, section, assembly, step, interaction, load, mesh, regionToolset

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
WORK_DIR = os.path.join(BASE_DIR, "modele")
IMG_DIR = os.path.join(BASE_DIR, "images")
CAE_PATH = os.path.join(WORK_DIR, "Support_Batterie_TopoOpt.cae")

os.chdir(WORK_DIR)
Mdb()
m = mdb.models['Model-1']

# Coordonnees des 12 zones de fixation (R = 22 mm) + appui central (R = 60 mm)
PTS_A = [(-575.0, -565.0), (0.0, -565.0), (575.0, -565.0),
         (-575.0,  565.0), (0.0,  565.0), (575.0,  565.0)]
XB_RAD = 732.74  # 720 * 575 / 565 : aligne radialement avec Centre et A
PTS_B = [(-XB_RAD, -720.0), (0.0, -720.0), (XB_RAD, -720.0),
         (-XB_RAD,  720.0), (0.0,  720.0), (XB_RAD,  720.0)]
PT_CENTRE = (0.0, 0.0)
R_PAD = 22.0
R_CENTRE = 30.0

# 1. PART : Support_Plein (1600 x 1575 mm)
s = m.ConstrainedSketch(name='__profile__', sheetSize=2500.0)
s.rectangle(point1=(-800.0, -787.5), point2=(800.0, 787.5))
p = m.Part(name='Support_Plein', dimensionality=THREE_D, type=DEFORMABLE_BODY)
p.BaseShell(sketch=s)
del m.sketches['__profile__']

up_edge = p.edges.findAt(((800.0, 0.0, 0.0),))[0]
t = p.MakeSketchTransform(sketchPlane=p.faces[0], sketchUpEdge=up_edge,
                          sketchPlaneSide=SIDE1, origin=(0.0, 0.0, 0.0))
s_part = m.ConstrainedSketch(name='__partition__', sheetSize=2500.0, transform=t)
p.projectReferencesOntoSketch(sketch=s_part, filter=COPLANAR_EDGES)
s_part.rectangle(point1=(-760.0, -748.0), point2=(760.0, 748.0))
s_part.rectangle(point1=(-704.0, -692.0), point2=(704.0, 692.0))
for (cx, cy) in PTS_A + PTS_B:
    s_part.CircleByCenterPerimeter(center=(cx, cy), point1=(cx + R_PAD, cy))
s_part.CircleByCenterPerimeter(center=PT_CENTRE, point1=(R_CENTRE, 0.0))
p.PartitionFaceBySketch(sketchUpEdge=up_edge, faces=p.faces[:], sketch=s_part)
del m.sketches['__partition__']

assert len(p.faces) == 16, "Expected 16 faces after partitioning, got %d" % len(p.faces)

faces_A = p.faces.findAt(*[((cx, cy, 0.0),) for (cx, cy) in PTS_A])
faces_B = p.faces.findAt(*[((cx, cy, 0.0),) for (cx, cy) in PTS_B])
face_C = p.faces.findAt(((0.0, 0.0, 0.0),))
face_cadre = p.faces.findAt(((732.0, 0.0, 0.0),))
design_faces = p.faces.findAt(((300.0, 0.0, 0.0),), ((780.0, 0.0, 0.0),))
faces_A_diag1 = p.faces.findAt(((-575.0, -565.0, 0.0),), ((575.0, 565.0, 0.0),))
faces_A_diag2 = p.faces.findAt(((575.0, -565.0, 0.0),), ((-575.0, 565.0, 0.0),))

p.Set(faces=faces_A, name='Set_A')
p.Set(faces=faces_B, name='Set_B')
p.Set(faces=face_C, name='Set_Centre')
p.Set(faces=face_cadre, name='Set_Cadre')
p.Set(faces=faces_A_diag1, name='Set_A_Diag1')
p.Set(faces=faces_A_diag2, name='Set_A_Diag2')
p.Set(faces=faces_A + faces_B + face_C + face_cadre, name='Set_Frozen_AB')
p.Set(faces=design_faces, name='Set_Design')
p.Set(faces=p.faces[:], name='Set_All')

# 2. PROPERTY : Al_6010_T6 + coque 30 mm
mat = m.Material(name='Al_6010_T6')
mat.Elastic(table=((69000.0, 0.33),))
mat.Density(table=((2.70e-9,),))

m.HomogeneousShellSection(
    name='Sec_Support_Shell', preIntegrate=OFF, material='Al_6010_T6',
    thicknessType=UNIFORM, thickness=45.0, thicknessField='',
    nodalThicknessField='', idealization=NO_IDEALIZATION,
    poissonDefinition=DEFAULT, thicknessModulus=None, temperature=GRADIENT,
    useDensity=OFF, integrationRule=SIMPSON, numIntPts=5
)
p.SectionAssignment(
    region=p.sets['Set_All'], sectionName='Sec_Support_Shell', offset=0.0,
    offsetType=MIDDLE_SURFACE, offsetField='', thicknessAssignment=FROM_SECTION
)

# 3. ASSEMBLY & INTERACTION
a = m.rootAssembly
a.DatumCsysByDefault(CARTESIAN)
inst = a.Instance(name='Support_Plein-1', part=p, dependent=ON)

rp_feat = a.ReferencePoint(point=(0.0, 0.0, 84.502))
rp = a.referencePoints[rp_feat.id]
a.Set(referencePoints=(rp,), name='Set_RP_Batterie')

a.engineeringFeatures.PointMassInertia(
    name='Mass_Batterie', region=a.sets['Set_RP_Batterie'],
    mass=0.330, i11=44380.0, i22=58600.0, i33=101400.0, alpha=0.0, composite=0.0
)

# Couplage batterie vers les 6 attaches A + l'appui central (Set_Centre)
a.Surface(side1Faces=inst.sets['Set_A'].faces + inst.sets['Set_Centre'].faces, name='Surf_A')
a.Surface(side1Faces=inst.sets['Set_A_Diag1'].faces, name='Surf_A_Diag1')
a.Surface(side1Faces=inst.sets['Set_A_Diag2'].faces, name='Surf_A_Diag2')
m.Coupling(
    name='Coupling_Batterie_A', controlPoint=a.sets['Set_RP_Batterie'],
    surface=a.surfaces['Surf_A'], influenceRadius=WHOLE_SURFACE,
    couplingType=DISTRIBUTING, weightingMethod=UNIFORM, localCsys=None,
    u1=ON, u2=ON, u3=ON, ur1=ON, ur2=ON, ur3=ON
)

# 4. STEP & LOAD
m.FrequencyStep(name='Step_Modal', previous='Initial', eigensolver=LANCZOS,
                numEigen=10, vectors=20, maxIterations=30)
m.StaticStep(name='Step_Poids', previous='Step_Modal')
m.StaticStep(name='Step_ChocX', previous='Step_Poids')
m.StaticStep(name='Step_ChocY', previous='Step_ChocX')
m.StaticStep(name='Step_Torsion', previous='Step_ChocY')

for k in list(m.fieldOutputRequests.keys()):
    del m.fieldOutputRequests[k]
m.FieldOutputRequest(name='F-Output-Modal', createStepName='Step_Modal', variables=('U',))
m.FieldOutputRequest(name='F-Output-Static', createStepName='Step_Poids',
                     variables=('S', 'E', 'U', 'RF', 'ENER'))

m.EncastreBC(name='BC_Encastrement_B', createStepName='Initial',
             region=inst.sets['Set_B'], localCsys=None)

m.Gravity(name='Grav_Poids', createStepName='Step_Poids',
          region=inst.sets['Set_All'], comp3=-9810.0, distributionType=UNIFORM, field='')
m.loads['Grav_Poids'].deactivate('Step_ChocX')
m.ConcentratedForce(name='CF_Bat_Poids', createStepName='Step_Poids',
                    region=a.sets['Set_RP_Batterie'], cf3=-3237.3)
m.loads['CF_Bat_Poids'].deactivate('Step_ChocX')

m.Gravity(name='Grav_ChocX', createStepName='Step_ChocX',
          region=inst.sets['Set_All'], comp1=274680.0, comp3=-9810.0, distributionType=UNIFORM, field='')
m.loads['Grav_ChocX'].deactivate('Step_ChocY')
m.ConcentratedForce(name='CF_Bat_ChocX', createStepName='Step_ChocX',
                    region=a.sets['Set_RP_Batterie'], cf1=90644.4, cf3=-3237.3)
m.loads['CF_Bat_ChocX'].deactivate('Step_ChocY')

m.Gravity(name='Grav_ChocY', createStepName='Step_ChocY',
          region=inst.sets['Set_All'], comp2=147150.0, comp3=-9810.0, distributionType=UNIFORM, field='')
m.loads['Grav_ChocY'].deactivate('Step_Torsion')
m.ConcentratedForce(name='CF_Bat_ChocY', createStepName='Step_ChocY',
                    region=a.sets['Set_RP_Batterie'], cf2=48559.5, cf3=-3237.3)
m.loads['CF_Bat_ChocY'].deactivate('Step_Torsion')

m.Pressure(name='Press_Tors_Pos', createStepName='Step_Torsion',
           region=a.surfaces['Surf_A_Diag1'], magnitude=3.288325, distributionType=UNIFORM)
m.Pressure(name='Press_Tors_Neg', createStepName='Step_Torsion',
           region=a.surfaces['Surf_A_Diag2'], magnitude=-3.288325, distributionType=UNIFORM)

# 5. MESH
p.seedPart(size=25.0, deviationFactor=0.1, minSizeFactor=0.1)
circle_edges = p.edges.findAt(
    *[((cx + R_PAD, cy, 0.0),) for (cx, cy) in PTS_A + PTS_B] + [((R_CENTRE, 0.0, 0.0),)]
)
p.seedEdgeBySize(edges=circle_edges, size=10.0, deviationFactor=0.1,
                 minSizeFactor=0.1, constraint=FINER)
frame_edges = p.edges.findAt(
    ((-760.0, 0.0, 0.0),), ((760.0, 0.0, 0.0),),
    ((0.0, -748.0, 0.0),), ((0.0, 748.0, 0.0),),
    ((-704.0, 0.0, 0.0),), ((704.0, 0.0, 0.0),),
    ((0.0, -692.0, 0.0),), ((0.0, 692.0, 0.0),)
)
p.seedEdgeBySize(edges=frame_edges, size=15.0, deviationFactor=0.1,
                 minSizeFactor=0.1, constraint=FINER)
p.setMeshControls(regions=p.faces[:], elemShape=QUAD_DOMINATED, technique=FREE)
elemType1 = mesh.ElemType(elemCode=S4R, elemLibrary=STANDARD,
                          secondOrderAccuracy=OFF, hourglassControl=DEFAULT)
elemType2 = mesh.ElemType(elemCode=S3, elemLibrary=STANDARD)
p.setElementType(regions=(p.faces[:],), elemTypes=(elemType1, elemType2))
p.generateMesh()

mdb.Job(
    name='Job_Baseline', model='Model-1',
    description='Calcul de reference plaque pleine 45mm Method C monobloc radial',
    type=ANALYSIS, memory=90, memoryUnits=PERCENTAGE, getMemoryFromAnalysis=True,
    resultsFormat=ODB, numThreadsPerMpiProcess=1, multiprocessingMode=DEFAULT,
    numCpus=2, numDomains=2, numGPUs=0
)
mdb.jobs['Job_Baseline'].writeInput(consistencyChecking=OFF)

mdb.saveAs(pathName=CAE_PATH)
print("Modele avec appui central construit :", CAE_PATH,
      "Faces:", len(p.faces), "Nodes:", len(p.nodes), "Elems:", len(p.elements))
