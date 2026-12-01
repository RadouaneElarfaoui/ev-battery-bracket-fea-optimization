# -*- coding: utf-8 -*-
import os, sys
from abaqus import mdb, openMdb, session
from abaqusConstants import *

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
CAE_PATH = os.path.join(BASE_DIR, "modele", "Support_Batterie_TopoOpt.cae")
IMG_DIR = os.path.join(BASE_DIR, "images")

openMdb(pathName=CAE_PATH)
m = mdb.models['Model-1']
a = m.rootAssembly
vp = session.viewports['Viewport: 1']
vp.setValues(origin=(0.0, 0.0), width=320, height=200)
vp.setValues(displayedObject=a)

session.graphicsOptions.setValues(backgroundStyle=SOLID, backgroundColor='#FFFFFF')
vp.viewportAnnotationOptions.setValues(
    triad=ON, compass=OFF, title=OFF, state=OFF, legend=OFF,
    triadColor='#000000', triadPosition=(92, 12)
)
vp.assemblyDisplay.setValues(
    renderStyle=SHADED, optimizationTasks=ON,
    loads=OFF, bcs=OFF, predefinedFields=OFF,
    interactions=OFF, constraints=OFF, engineeringFeatures=ON
)
vp.view.setValues(session.views['Iso'])
vp.view.fitView()
vp.view.zoom(0.9)

session.printOptions.setValues(vpDecorations=OFF, reduceColors=False)
session.pngOptions.setValues(imageSize=(1600, 1000))
session.printToFile(
    fileName=os.path.join(IMG_DIR, 'etape7_optimisation_config'),
    format=PNG, canvasObjects=(vp,)
)
sys.exit(0)
