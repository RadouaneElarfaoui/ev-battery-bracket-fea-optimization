# -*- coding: utf-8 -*-
"""
Generation des 6 captures PNG haute resolution depuis Job_Validation_3D_V31.odb.
Executer via : abaqus viewer noGUI=../scripts/render_validation_3d_v31.py
"""
import os
import sys
from abaqus import session
from abaqusConstants import *
import visualization

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique\validation_3d_v31"
ODB_PATH = os.path.join(BASE_DIR, "modele", "Job_Validation_3D_V31.odb")
IMG_DIR = os.path.join(BASE_DIR, "images")

vp = session.viewports['Viewport: 1']
vp.setValues(origin=(0.0, 0.0), width=320, height=200)
odb = session.openOdb(name=ODB_PATH)
vp.setValues(displayedObject=odb)

session.graphicsOptions.setValues(backgroundStyle=SOLID, backgroundColor='#FFFFFF')
small_font = '-*-arial-medium-r-normal-*-*-90-*-*-p-*-*-*'
vp.viewportAnnotationOptions.setValues(
    triad=ON, compass=OFF, title=OFF, state=OFF, legend=ON,
    legendBox=OFF, legendBackgroundStyle=TRANSPARENT,
    triadColor='#000000', legendTextColor='#000000',
    legendFont=small_font, legendPosition=(1, 95), triadPosition=(92, 12)
)
session.printOptions.setValues(vpDecorations=OFF, reduceColors=False)
session.pngOptions.setValues(imageSize=(1600, 1000))

def save_png(fname):
    session.printToFile(
        fileName=os.path.join(IMG_DIR, fname),
        format=PNG, canvasObjects=(vp,)
    )

# 1. Maillage C3D10 (vue Iso, sans legende)
vp.viewportAnnotationOptions.setValues(legend=OFF)
vp.odbDisplay.commonOptions.setValues(visibleEdges=EXTERIOR)
vp.odbDisplay.display.setValues(plotState=(UNDEFORMED,))
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.90)
save_png('val3d_v31_maillage')

# Activer legende & aretes caracteristiques pour les resultats
vp.viewportAnnotationOptions.setValues(legend=ON)
vp.odbDisplay.commonOptions.setValues(visibleEdges=FEATURE, deformationScaling=AUTO)

# 2. Mode 1 (Step_Modal, frame 1)
vp.odbDisplay.setFrame(step='Step_Modal', frame=1)
vp.odbDisplay.setPrimaryVariable(
    variableLabel='U', outputPosition=NODAL,
    refinement=(INVARIANT, 'Magnitude')
)
vp.odbDisplay.display.setValues(plotState=(CONTOURS_ON_DEF,))
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.88)
save_png('val3d_v31_mode1')

# 3. Von Mises Step_ChocX (changer le frame AVANT setPrimaryVariable 'S')
vp.odbDisplay.setFrame(step='Step_ChocX', frame=len(odb.steps['Step_ChocX'].frames) - 1)
vp.odbDisplay.setPrimaryVariable(
    variableLabel='S', outputPosition=INTEGRATION_POINT,
    refinement=(INVARIANT, 'Mises')
)
vp.odbDisplay.display.setValues(plotState=(CONTOURS_ON_DEF,))
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.88)
save_png('val3d_v31_vonmises_chocX')

# 4. Von Mises Step_ChocY
vp.odbDisplay.setFrame(step='Step_ChocY', frame=len(odb.steps['Step_ChocY'].frames) - 1)
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.88)
save_png('val3d_v31_vonmises_chocY')

# 5. Von Mises Step_Torsion
vp.odbDisplay.setFrame(step='Step_Torsion', frame=len(odb.steps['Step_Torsion'].frames) - 1)
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.88)
save_png('val3d_v31_vonmises_torsion')

# 6. Deplacement U Magnitude Step_ChocX
vp.odbDisplay.setFrame(step='Step_ChocX', frame=len(odb.steps['Step_ChocX'].frames) - 1)
vp.odbDisplay.setPrimaryVariable(
    variableLabel='U', outputPosition=NODAL,
    refinement=(INVARIANT, 'Magnitude')
)
vp.odbDisplay.display.setValues(plotState=(CONTOURS_ON_DEF,))
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.88)
save_png('val3d_v31_deplacement_chocX')

odb.close()
sys.exit(0)
