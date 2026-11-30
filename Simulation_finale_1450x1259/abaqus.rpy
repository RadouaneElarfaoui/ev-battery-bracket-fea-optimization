# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2024 replay file
# Internal Version: 2023_09_21-12.55.25 RELr426 190762
# Run by farid on Mon Nov 30 09:16:55 2026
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
openMdb('M357_Batterie_1450x1259_Avec_Cas_Combine.cae')
#: The model database "C:\Users\farid\Desktop\PROJET SUPPORT\Simulation_finale_1450x1259\M357_Batterie_1450x1259_Avec_Cas_Combine.cae" has been opened.
session.viewports['Viewport: 1'].setValues(displayedObject=None)
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=ON)
p = mdb.models['03_Origine_Cas_Combine'].parts['Support_grille']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
a = mdb.models['03_Origine_Cas_Combine'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    optimizationTasks=OFF, geometricRestrictions=OFF, stopConditions=OFF)
mdb.jobs['03_Origine_Poids_28g_15g'].submit(consistencyChecking=OFF)
#: The job input file "03_Origine_Poids_28g_15g.inp" has been submitted for analysis.
session.viewports['Viewport: 1'].view.setValues(nearPlane=3775.19, 
    farPlane=5414.37, width=3697.69, height=1679.68, cameraPosition=(477.748, 
    1143.66, 4397.2), cameraUpVector=(-0.235378, 0.813527, -0.531762), 
    cameraTarget=(42.4311, -3.26291, -66.6685))
#: Job 03_Origine_Poids_28g_15g: Analysis Input File Processor completed successfully.
#: Job 03_Origine_Poids_28g_15g: Abaqus/Standard completed successfully.
#: Job 03_Origine_Poids_28g_15g completed successfully. 
mdb.jobs['M357_Batterie_1450x1259'].submit(consistencyChecking=OFF)
#: The job input file "M357_Batterie_1450x1259.inp" has been submitted for analysis.
#: Job M357_Batterie_1450x1259: Analysis Input File Processor completed successfully.
#: Job M357_Batterie_1450x1259: Abaqus/Standard completed successfully.
#: Job M357_Batterie_1450x1259 completed successfully. 
mdb.jobs['M357_Ordre3_Modal'].submit(consistencyChecking=OFF)
#: The job input file "M357_Ordre3_Modal.inp" has been submitted for analysis.
#: Job M357_Ordre3_Modal: Analysis Input File Processor completed successfully.
#: Job M357_Ordre3_Modal: Abaqus/Standard completed successfully.
#: Job M357_Ordre3_Modal completed successfully. 
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/M357_Batterie_1450x1259.odb')
#: Model: C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/M357_Batterie_1450x1259.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       3
#: Number of Node Sets:          14
#: Number of Steps:              3
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=0, frame=1)
a = mdb.models['03_Origine_Cas_Combine'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].view.setValues(nearPlane=2978.92, 
    farPlane=6290.52, width=2917.76, height=1325.4, cameraPosition=(3756.21, 
    2714.49, 32.6008), cameraUpVector=(-0.568536, 0.232537, -0.789109), 
    cameraTarget=(17.7526, -15.0874, -33.8142))
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/03_Origine_Poids_28g_15g.odb')
#: Model: C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/03_Origine_Poids_28g_15g.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       3
#: Number of Node Sets:          14
#: Number of Steps:              1
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
a = mdb.models['03_Origine_Cas_Combine'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].setValues(
    displayedObject=session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/03_Origine_Poids_28g_15g.odb'])
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/M357_Ordre3_Modal.odb')
#: Model: C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/M357_Ordre3_Modal.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       17
#: Number of Node Sets:          54
#: Number of Steps:              1
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
a = mdb.models['03_Origine_Cas_Combine'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].setValues(
    displayedObject=session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/M357_Ordre3_Modal.odb'])
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Simulation_finale_1450x1259/03_Origine_Poids_28g_15g.odb')
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
