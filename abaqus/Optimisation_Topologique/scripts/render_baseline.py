# -*- coding: utf-8 -*-
import os, sys
from abaqus import session
from abaqusConstants import *
import visualization

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
ODB_PATH = os.path.join(BASE_DIR, "modele", "Job_Baseline.odb")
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

vp.odbDisplay.commonOptions.setValues(visibleEdges=FEATURE, deformationScaling=AUTO)

# 1. Von Mises in Step_ChocX (top XY view)
vp.odbDisplay.setPrimaryVariable(
    variableLabel='S', outputPosition=INTEGRATION_POINT,
    refinement=(INVARIANT, 'Mises')
)
vp.odbDisplay.display.setValues(plotState=(CONTOURS_ON_DEF,))
vp.odbDisplay.setFrame(step='Step_ChocX', frame=1)
vp.view.setValues(session.views['Front'])
vp.view.fitView()
vp.view.zoom(0.88)
session.printToFile(
    fileName=os.path.join(IMG_DIR, 'etape6_baseline_vonmises_chocX'),
    format=PNG, canvasObjects=(vp,)
)

# 2. Mode 1 deformed shape (Iso view)
vp.odbDisplay.setPrimaryVariable(
    variableLabel='U', outputPosition=NODAL,
    refinement=(INVARIANT, 'Magnitude')
)
vp.odbDisplay.display.setValues(plotState=(CONTOURS_ON_DEF,))
vp.odbDisplay.setFrame(step='Step_Modal', frame=1)
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.88)
session.printToFile(
    fileName=os.path.join(IMG_DIR, 'etape6b_baseline_mode1'),
    format=PNG, canvasObjects=(vp,)
)

odb.close()
sys.exit(0)
