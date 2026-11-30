# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2024 replay file
# Internal Version: 2023_09_21-12.55.25 RELr426 190762
# Run by farid on Sun Nov 29 14:51:27 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(0.0, 0.0), width=87.7109375, 
    height=85.7916717529297)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].maximize()
from caeModules import *
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
#: Executing "onCaeStartup()" in the home directory ...
#: =======================================================
#: Abaqus MCP Plugin v4.0.0 (File IPC)
#: =======================================================
#: Home:   C:\Users\farid\.abaqus-mcp
#: Abaqus: True
#: Start:  mcp_start()     (background, recommended)
#:         mcp_loop()      (blocking)
#: Stop:   mcp_stop()
#: Status: mcp_status()
#: =======================================================
openMdb('finale_avant_integration.cae')
#: The model database "C:\Users\farid\Desktop\PROJET SUPPORT\Amelioration_Grille_M357\Sauvegardes\finale_avant_integration.cae" has been opened.
session.viewports['Viewport: 1'].setValues(displayedObject=None)
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=ON)
p = mdb.models['01_Statique_Charges_Reparties'].parts['Support_grille']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=ON, bcs=ON, 
    predefinedFields=ON, connectors=ON, optimizationTasks=OFF, 
    geometricRestrictions=OFF, stopConditions=OFF)
session.viewports['Viewport: 1'].view.setValues(nearPlane=3608.41, 
    farPlane=5607.32, width=3572.82, height=1622.96, cameraPosition=(-688.44, 
    1683.44, 4168.9), cameraUpVector=(-0.570103, 0.494281, -0.656254))
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=OFF, bcs=OFF, 
    predefinedFields=OFF, connectors=OFF)
mdb.jobs['M357_Grille_130mm_Ordre3_Modal'].submit(consistencyChecking=OFF)
#: The job input file "M357_Grille_130mm_Ordre3_Modal.inp" has been submitted for analysis.
session.viewports['Viewport: 1'].assemblyDisplay.setValues(mesh=ON)
session.viewports['Viewport: 1'].assemblyDisplay.meshOptions.setValues(
    meshTechnique=ON)
#: Job M357_Grille_130mm_Ordre3_Modal: Analysis Input File Processor completed successfully.
p = mdb.models['01_Statique_Charges_Reparties'].parts['Support_grille']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
session.viewports['Viewport: 1'].partDisplay.setValues(mesh=ON)
session.viewports['Viewport: 1'].partDisplay.meshOptions.setValues(
    meshTechnique=ON)
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=OFF)
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(mesh=OFF)
session.viewports['Viewport: 1'].assemblyDisplay.meshOptions.setValues(
    meshTechnique=OFF)
#: Job M357_Grille_130mm_Ordre3_Modal: Abaqus/Standard completed successfully.
#: Job M357_Grille_130mm_Ordre3_Modal completed successfully. 
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb')
#: Model: C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       20
#: Number of Node Sets:          56
#: Number of Steps:              1
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=SCALE_FACTOR)
session.viewports['Viewport: 1'].animationController.play(duration=UNLIMITED)
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
mdb.jobs['M357_Grille_130mm_Statique'].submit(consistencyChecking=OFF)
#: The job input file "M357_Grille_130mm_Statique.inp" has been submitted for analysis.
#: Job M357_Grille_130mm_Statique: Analysis Input File Processor completed successfully.
#: Job M357_Grille_130mm_Statique: Abaqus/Standard completed successfully.
#: Job M357_Grille_130mm_Statique completed successfully. 
session.viewports['Viewport: 1'].setValues(
    displayedObject=session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb'])
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb')
#: Model: C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       6
#: Number of Node Sets:          16
#: Number of Steps:              3
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
session.viewports['Viewport: 1'].enableMultipleColors()
session.viewports['Viewport: 1'].setColor(initialColor='#BDBDBD')
cmap=session.viewports['Viewport: 1'].colorMappings['Material']
session.viewports['Viewport: 1'].setColor(colorMapping=cmap)
session.viewports['Viewport: 1'].disableMultipleColors()
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=NONE)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=SCALE_FACTOR)
session.viewports['Viewport: 1'].animationController.play(duration=UNLIMITED)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=NONE)
odb = session.mdbData['02_Modale_Pack_330kg']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
odb = session.mdbData['01_Statique_Charges_Reparties']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
odb = session.mdbData['01_Statique_Charges_Reparties']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
odb = session.mdbData['02_Modale_Pack_330kg']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
#: Warning: The selected Primary Variable is not available in the current step/frame.
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
odb = session.mdbData['01_Statique_Charges_Reparties']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3319.3, 
    farPlane=5915.72, width=3286.56, height=1492.92, cameraPosition=(2549.95, 
    1147.36, 3638.73), cameraUpVector=(-0.288152, 0.831702, -0.474594), 
    cameraTarget=(44.693, 4.55149, -109.573))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3542.53, 
    farPlane=5667.64, width=3507.59, height=1593.32, cameraPosition=(606.783, 
    -1716.9, 4164.04), cameraUpVector=(0.0523393, 0.997932, 0.0373171), 
    cameraTarget=(58.7997, 25.345, -113.387))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3161.53, 
    farPlane=6020.55, width=3130.35, height=1421.96, cameraPosition=(1625.04, 
    2785.41, 3254.13), cameraUpVector=(-0.0288123, 0.499888, -0.86561), 
    cameraTarget=(48.6404, -19.575, -104.309))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3080.62, 
    farPlane=6095.94, width=3050.24, height=1385.57, cameraPosition=(1471.14, 
    4387.57, 17.881), cameraUpVector=(-0.0726852, -0.309692, -0.948055), 
    cameraTarget=(50.6515, -40.5102, -62.0213))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3250.26, 
    farPlane=6059.39, width=3218.21, height=1461.87, cameraPosition=(4544.01, 
    722.625, -795.231), cameraUpVector=(-0.433191, -0.30446, -0.848321), 
    cameraTarget=(8.62783, 9.61049, -50.9014))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3409.61, 
    farPlane=5906.99, width=3375.99, height=1533.54, cameraPosition=(3802.94, 
    10.3139, 2640.89), cameraUpVector=(0.272953, -0.0230102, -0.961752), 
    cameraTarget=(8.02404, 9.03014, -48.1019))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3874.08, 
    farPlane=5441.23, width=3835.88, height=1742.44, cameraPosition=(258.499, 
    -305.94, 4588.26), cameraUpVector=(0.922162, 0.0664814, -0.381047), 
    cameraTarget=(2.491, 8.53647, -45.0616))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3704.59, 
    farPlane=5598.47, width=3668.06, height=1666.21, cameraPosition=(535.938, 
    595.791, 4537.94), cameraUpVector=(0.896463, 0.00435363, -0.443098), 
    cameraTarget=(2.88549, 9.81866, -45.1331))
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
odb = session.mdbData['01_Statique_Charges_Reparties']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
odb = session.mdbData['02_Modale_Pack_330kg']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
#: Warning: The selected Primary Variable is not available in the current step/frame.
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3469.83, 
    farPlane=5841.61, width=3435.61, height=1560.63, cameraPosition=(-2376.51, 
    -352.759, 3934.83), cameraUpVector=(0.979614, 0.0294369, 0.19872), 
    cameraTarget=(2.57387, 9.71717, -45.1977))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3208.41, 
    farPlane=6102.58, width=3176.76, height=1443.05, cameraPosition=(-4594.85, 
    -687.811, 124.787), cameraUpVector=(0.33289, 0.255898, 0.907579), 
    cameraTarget=(0.337963, 9.37943, -49.0381))
session.viewports['Viewport: 1'].view.setValues(nearPlane=3246.95, 
    farPlane=6063.26, width=3214.92, height=1460.39, cameraPosition=(-4578.04, 
    -626.387, 467.073), cameraUpVector=(0.404618, 0.240495, 0.882296), 
    cameraTarget=(0.354096, 9.43839, -48.7095))
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].setValues(
    displayedObject=session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb'])
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Statique.odb')
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
odb = session.mdbData['01_Statique_Charges_Reparties']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    adaptiveMeshConstraints=ON)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=ON, bcs=ON, 
    predefinedFields=ON, connectors=ON, adaptiveMeshConstraints=OFF)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Poids')
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Longitudinal_X_pos_28g')
session.viewports['Viewport: 1'].setValues(
    displayedObject=session.mdbData['01_Statique_Charges_Reparties'])
odb = session.mdbData['01_Statique_Charges_Reparties']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=OFF, bcs=OFF, 
    predefinedFields=OFF, connectors=OFF)
session.viewports['Viewport: 1'].setValues(
    displayedObject=session.mdbData['01_Statique_Charges_Reparties'])
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb')
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
odb = session.mdbData['02_Modale_Pack_330kg']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
odb = session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/Sauvegardes/M357_Grille_130mm_Ordre3_Modal.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
