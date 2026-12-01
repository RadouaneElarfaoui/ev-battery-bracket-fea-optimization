# -*- coding: utf-8 -*-
import os, sys, traceback
from abaqus import mdb, openMdb, session
from abaqusConstants import *
import visualization

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
CAE_PATH = os.path.join(BASE_DIR, "modele", "Support_Batterie_TopoOpt.cae")
ODB_PATH = os.path.join(BASE_DIR, "modele", "Job_Baseline.odb")
IMG_DIR = os.path.join(BASE_DIR, "images")
LOG_FILE = os.path.join(BASE_DIR, "resultats", "render_baseline_log.txt")

logs = []
try:
    openMdb(pathName=CAE_PATH)
    m = mdb.models['Model-1']
    p = m.parts['Support_Plein']
    a = m.rootAssembly
    vp = session.viewports['Viewport: 1']
    vp.setValues(origin=(0.0, 0.0), width=320, height=200)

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

    # 1. Part geometry
    vp.setValues(displayedObject=p)
    vp.partDisplay.setValues(mesh=OFF, renderStyle=SHADED)
    vp.view.setValues(session.views['Front'])
    vp.view.fitView()
    vp.view.zoom(0.92)
    session.printToFile(fileName=os.path.join(IMG_DIR, 'etape1_geometrie_partitions'), format=PNG, canvasObjects=(vp,))

    # 3. Assembly RP + Coupling
    vp.setValues(displayedObject=a)
    vp.assemblyDisplay.setValues(renderStyle=SHADED, interactions=ON, constraints=ON,
                                 connectors=ON, engineeringFeatures=ON, loads=OFF, bcs=OFF)
    vp.view.setValues(session.views['Iso'])
    vp.view.fitView()
    vp.view.zoom(0.92)
    session.printToFile(fileName=os.path.join(IMG_DIR, 'etape3_assemblage_rp_coupling'), format=PNG, canvasObjects=(vp,))

    # 5. Mesh
    vp.setValues(displayedObject=p)
    vp.partDisplay.setValues(mesh=ON, renderStyle=SHADED)
    vp.partDisplay.meshOptions.setValues(meshTechnique=ON)
    vp.view.setValues(session.views['Front'])
    vp.view.fitView()
    vp.view.zoom(0.92)
    session.printToFile(fileName=os.path.join(IMG_DIR, 'etape5_maillage'), format=PNG, canvasObjects=(vp,))

    # 6. Baseline ODB
    odb = session.openOdb(name=ODB_PATH)
    vp.setValues(displayedObject=odb)
    vp.odbDisplay.commonOptions.setValues(visibleEdges=FEATURE, deformationScaling=AUTO)
    vp.odbDisplay.setPrimaryVariable(variableLabel='S', outputPosition=INTEGRATION_POINT, refinement=(INVARIANT, 'Mises'))
    vp.odbDisplay.display.setValues(plotState=(CONTOURS_ON_DEF,))
    vp.odbDisplay.setFrame(step='Step_ChocX', frame=1)
    vp.view.setValues(session.views['Front'])
    vp.view.fitView()
    vp.view.zoom(0.88)
    session.printToFile(fileName=os.path.join(IMG_DIR, 'etape6_baseline_vonmises_chocX'), format=PNG, canvasObjects=(vp,))

    vp.odbDisplay.setPrimaryVariable(variableLabel='U', outputPosition=NODAL, refinement=(INVARIANT, 'Magnitude'))
    vp.odbDisplay.setFrame(step='Step_Modal', frame=1)
    vp.view.setValues(session.views['Iso'])
    vp.view.fitView()
    vp.view.zoom(0.88)
    session.printToFile(fileName=os.path.join(IMG_DIR, 'etape6b_baseline_mode1'), format=PNG, canvasObjects=(vp,))
    odb.close()
    logs.append("All updated model/baseline PNGs rendered.")
except Exception:
    logs.append(traceback.format_exc())
finally:
    with open(LOG_FILE, 'w') as f:
        f.write("\n".join(logs))
    sys.exit(0)
