# -*- coding: utf-8 -*-
"""
Generation des captures finales d'optimisation topologique depuis le dernier ODB :
- etape8_resultat_topologie_densite.png : carte MAT_PROP_NORMALIZED complete
- etape8b_resultat_treillis_filtre.png  : treillis extrait (densite >= 0.35, vue XY)
- etape8c_resultat_treillis_iso.png     : treillis extrait (densite >= 0.35, vue Iso)
"""
import glob, os, sys, traceback
from abaqus import session
from abaqusConstants import *
import visualization
import displayGroupOdbToolset as dgo

BASE_DIR = r"c:\Users\ELARFAOUI\Desktop\abaqus-projects\projet-support-batterie-ev\abaqus\Optimisation_Topologique"
SAVE_DIR = os.path.join(BASE_DIR, "modele", "OptProcess_Support", "SAVE.odb")
IMG_DIR = os.path.join(BASE_DIR, "images")
LOG_FILE = os.path.join(BASE_DIR, "resultats", "render_opt_log.txt")

def to_ranges(int_labels):
    """Compresse des labels tries en plages string Abaqus ('1:10', '15', ...)."""
    s = sorted(set(int_labels))
    if not s:
        return ()
    ranges = []
    start = prev = s[0]
    for x in s[1:]:
        if x == prev + 1:
            prev = x
        else:
            ranges.append(str(start) if start == prev else "%d:%d" % (start, prev))
            start = prev = x
    ranges.append(str(start) if start == prev else "%d:%d" % (start, prev))
    return tuple(ranges)

logs = []
odb = None
try:
    odb_files = sorted(glob.glob(os.path.join(SAVE_DIR, "Job_Baseline_*.odb")))
    odb_path = odb_files[-1]
    logs.append("Opening ODB: " + odb_path)

    vp = session.viewports['Viewport: 1']
    vp.setValues(origin=(0.0, 0.0), width=320, height=200)
    odb = session.openOdb(name=odb_path)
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

    vp.odbDisplay.commonOptions.setValues(visibleEdges=FEATURE, deformationScaling=UNIFORM, uniformScaleFactor=1.0)
    last_modal_idx = len(odb.steps['Step_Modal'].frames) - 1
    vp.odbDisplay.setFrame(step='Step_Modal', frame=last_modal_idx)
    vp.odbDisplay.setPrimaryVariable(
        variableLabel='MAT_PROP_NORMALIZED',
        outputPosition=ELEMENT_CENTROID
    )
    vp.odbDisplay.display.setValues(plotState=(CONTOURS_ON_UNDEF,))

    # 1. Full density contour (Front = XY plane)
    vp.view.setValues(session.views['Front'])
    vp.view.fitView()
    vp.view.zoom(0.88)
    session.printToFile(
        fileName=os.path.join(IMG_DIR, 'etape8_resultat_topologie_densite'),
        format=PNG, canvasObjects=(vp,)
    )
    logs.append("Saved etape8_resultat_topologie_densite.png")

    # 2. Filter elements with MAT_PROP_NORMALIZED >= 0.35 per instance
    inst_labels = {}
    fvals = odb.steps['Step_Modal'].frames[-1].fieldOutputs['MAT_PROP_NORMALIZED'].values
    for v in fvals:
        if float(v.data) >= 0.35:
            iname = v.instance.name
            if iname not in inst_labels:
                inst_labels[iname] = []
            inst_labels[iname].append(int(v.elementLabel))

    leaves = []
    for iname, lbls in inst_labels.items():
        rng = to_ranges(lbls)
        logs.append("Instance %s dense elems=%d ranges=%d" % (iname, len(lbls), len(rng)))
        leaves.append(dgo.LeafFromElementLabels(partInstanceName=iname, elementLabels=rng))

    if len(leaves) > 0:
        vp.odbDisplay.displayGroup.replace(leaf=leaves[0])
        for lf in leaves[1:]:
            vp.odbDisplay.displayGroup.add(leaf=lf)

    vp.odbDisplay.commonOptions.setValues(visibleEdges=EXTERIOR)
    vp.view.setValues(session.views['Front'])
    vp.view.fitView()
    vp.view.zoom(0.88)
    session.printToFile(
        fileName=os.path.join(IMG_DIR, 'etape8b_resultat_treillis_filtre'),
        format=PNG, canvasObjects=(vp,)
    )
    logs.append("Saved etape8b_resultat_treillis_filtre.png")

    vp.view.setValues(session.views['Iso'])
    vp.view.fitView()
    vp.view.zoom(0.88)
    session.printToFile(
        fileName=os.path.join(IMG_DIR, 'etape8c_resultat_treillis_iso'),
        format=PNG, canvasObjects=(vp,)
    )
    logs.append("Saved etape8c_resultat_treillis_iso.png")
except Exception:
    logs.append("ERROR:\n" + traceback.format_exc())
finally:
    if odb is not None:
        try:
            odb.close()
        except Exception:
            pass
    with open(LOG_FILE, 'w') as f:
        f.write("\n".join(logs))
    sys.exit(0)
