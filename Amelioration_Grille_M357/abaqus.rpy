# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2024 replay file
# Internal Version: 2023_09_21-12.55.25 RELr426 190762
# Run by farid on Sun Nov 29 15:24:00 2026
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
openMdb('M357_Grille_130mm_Deux_Jobs.cae')
#: The model database "C:\Users\farid\Desktop\PROJET SUPPORT\Amelioration_Grille_M357\M357_Grille_130mm_Deux_Jobs.cae" has been opened.
session.viewports['Viewport: 1'].setValues(displayedObject=None)
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=ON)
p = mdb.models['01_Statique_Charges_Reparties'].parts['Support_grille']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    optimizationTasks=OFF, geometricRestrictions=OFF, stopConditions=OFF)
mdb.jobs['01_Statique_Poids_28g_15g'].submit(consistencyChecking=OFF)
#: The job input file "01_Statique_Poids_28g_15g.inp" has been submitted for analysis.
#: Job 01_Statique_Poids_28g_15g: Analysis Input File Processor completed successfully.
#: Job 01_Statique_Poids_28g_15g: Abaqus/Standard completed successfully.
#: Job 01_Statique_Poids_28g_15g completed successfully. 
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/01_Statique_Poids_28g_15g.odb')
#: Model: C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/01_Statique_Poids_28g_15g.odb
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
a = mdb.models['01_Statique_Charges_Reparties'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
mdb.jobs['02_Analyse_Modale'].submit(consistencyChecking=OFF)
#: The job input file "02_Analyse_Modale.inp" has been submitted for analysis.
#: Job 02_Analyse_Modale: Analysis Input File Processor completed successfully.
session.viewports['Viewport: 1'].setValues(
    displayedObject=session.odbs['C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/01_Statique_Poids_28g_15g.odb'])
o3 = session.openOdb(
    name='C:/Users/farid/Desktop/PROJET SUPPORT/Amelioration_Grille_M357/01_Statique_Poids_28g_15g.odb')
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=0, frame=1)
#: Job 02_Analyse_Modale: Abaqus/Standard completed successfully.
#: Job 02_Analyse_Modale completed successfully. 
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=1, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=1, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=1, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=1, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=0, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=0, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=0, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=0, frame=1)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=SCALE_FACTOR)
session.viewports['Viewport: 1'].animationController.play(duration=UNLIMITED)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=NONE)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=1, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=1, frame=1)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=SCALE_FACTOR)
session.viewports['Viewport: 1'].animationController.play(duration=UNLIMITED)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=NONE)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=2, frame=1)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=2, frame=1)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=SCALE_FACTOR)
session.viewports['Viewport: 1'].animationController.play(duration=UNLIMITED)
session.viewports['Viewport: 1'].animationController.setValues(
    animationType=NONE)
