# -*- coding: utf-8 -*-
"""
Configuration de l'optimisation topologique monobloc (Methode C : reequilibrage + torsion + cadre fige)
pour le support batterie M357 et generation de OptProcess_Support.par.
"""
import json
import os
from abaqus import mdb, openMdb
from abaqusConstants import *
import optimization

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
WORK_DIR = os.path.join(BASE_DIR, "modele")
CAE_PATH = os.path.join(WORK_DIR, "Support_Batterie_TopoOpt.cae")
BASE_JSON = os.path.join(BASE_DIR, "resultats", "baseline_results.json")
LOG_OUT = os.path.join(BASE_DIR, "resultats", "setup_opt_log.txt")

os.chdir(WORK_DIR)
openMdb(pathName=CAE_PATH)
m = mdb.models['Model-1']
a = m.rootAssembly
inst = a.instances['Support_Plein-1']

for k in list(m.optimizationTasks.keys()):
    del m.optimizationTasks[k]
for k in list(mdb.optimizationProcesses.keys()):
    del mdb.optimizationProcesses[k]

# 1. Tache topologique (General Optimization : statique + modal)
task = m.TopologyTask(
    name='Opt_Support_Treillis',
    region=MODEL,
    algorithm=GENERAL_OPTIMIZATION,
    freezeBoundaryConditionRegions=ON,
    freezeLoadRegions=ON
)

# 2. Design Responses
task.SingleTermDesignResponse(
    name='DR_SE_X', identifier='STRAIN_ENERGY', operation=SUM,
    stepOptions=(('Step_ChocX', '', 1, 1),)
)
task.SingleTermDesignResponse(
    name='DR_SE_Y', identifier='STRAIN_ENERGY', operation=SUM,
    stepOptions=(('Step_ChocY', '', 1, 1),)
)
task.SingleTermDesignResponse(
    name='DR_SE_Z', identifier='STRAIN_ENERGY', operation=SUM,
    stepOptions=(('Step_Poids', '', 1, 1),)
)
task.SingleTermDesignResponse(
    name='DR_SE_Tors', identifier='STRAIN_ENERGY', operation=SUM,
    stepOptions=(('Step_Torsion', '', 1, 1),)
)
task.SingleTermDesignResponse(
    name='DR_Volume', identifier='VOLUME', operation=SUM
)
task.SingleTermDesignResponse(
    name='DR_Freq1', identifier='DYN_FREQ', operation=NONE,
    stepOptions=(('Step_Modal', '', 1, 1),)
)

# 3. Objective Function : 30% Choc X (28g), 30% Choc Y (15g), 20% Poids/Flexion Z, 20% Torsion
# Normalises par ALLSE de baseline_results.json
with open(BASE_JSON, 'r') as f:
    _base = json.load(f)
se_x0 = float(_base['steps']['Step_ChocX']['ALLSE_Nmm'])
se_y0 = float(_base['steps']['Step_ChocY']['ALLSE_Nmm'])
se_z0 = float(_base['steps']['Step_Poids']['ALLSE_Nmm'])
se_t0 = float(_base['steps']['Step_Torsion']['ALLSE_Nmm'])

w_x = 0.30 / se_x0
w_y = 0.30 / se_y0
w_z = 0.20 / se_z0
w_t = 0.20 / se_t0

task.ObjectiveFunction(
    name='Obj_Rigidite_MultiCas',
    objectives=(
        (OFF, 'DR_SE_X', w_x, 0.0, ''),
        (OFF, 'DR_SE_Y', w_y, 0.0, ''),
        (OFF, 'DR_SE_Z', w_z, 0.0, ''),
        (OFF, 'DR_SE_Tors', w_t, 0.0, ''),
    ),
    target=MINIMIZE
)

# 4. Contraintes : Volume <= 32% du plein ET f1 >= 50 Hz
task.OptimizationConstraint(
    name='Const_Volume',
    designResponse='DR_Volume',
    restrictionValue=0.32,
    restrictionMethod=RELATIVE_LESS_THAN_EQUAL
)
task.OptimizationConstraint(
    name='Const_Freq1',
    designResponse='DR_Freq1',
    restrictionValue=50.0,
    restrictionMethod=ABSOLUTE_GREATER_THAN_EQUAL
)

# 5. Restrictions geometriques : zones figees (A + B + Centre) + symetries XZ/YZ
task.FrozenArea(name='GR_Frozen_AB', region=inst.sets['Set_Frozen_AB'])
task.TopologyPlanarSymmetry(name='GR_Sym_XZ', region=MODEL, axis=AXIS_2, csys=None)
task.TopologyPlanarSymmetry(name='GR_Sym_YZ', region=MODEL, axis=AXIS_1, csys=None)

# Tester MemberSize sur coques S4R ; fallback propre si non supporte
member_size_ok = False
try:
    task.TopologyMemberSize(
        name='GR_MemberSize',
        region=MODEL,
        minThickness=45.0,
        maxThickness=110.0,
        sizeRestriction=MIN_AND_MAX
    )
    member_size_ok = True
except Exception:
    member_size_ok = False

mdb.jobs['Job_Baseline'].setValues(numCpus=2, numDomains=2)
optProc = mdb.OptimizationProcess(
    name='OptProcess_Support',
    model='Model-1',
    task='Opt_Support_Treillis',
    prototypeJob='Job_Baseline',
    maxDesignCycle=35,
    description='Optimisation topologique 2.5D treillis monobloc Methode C (32% vol, f1 >= 50 Hz)'
)
optProc.Job(name='Job_Baseline', model='Model-1', numCpus=2, numDomains=2)

try:
    optProc.writeParAndInputFiles()
except Exception:
    if 'GR_MemberSize' in task.geometricRestrictions:
        del task.geometricRestrictions['GR_MemberSize']
        member_size_ok = False
        optProc.writeParAndInputFiles()
    else:
        raise

mdb.saveAs(pathName=CAE_PATH)
with open(LOG_OUT, 'w') as f:
    f.write("OK: OptProcess_Support configured. member_size_ok=%s\n" % member_size_ok)
