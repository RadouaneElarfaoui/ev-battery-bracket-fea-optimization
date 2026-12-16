#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_procedures_p1_p2_pdf.py
Generates the structured 7-page A4 Portrait French PDF with TWO completely separate parts:
  - Page 1: Cover, Table of Contents & Common Prerequisites
  - Pages 2-4: PARTIE 1 — SIMULATION STATIQUE (Part -> Visualization, Blue theme)
  - Pages 5-7: PARTIE 2 — SIMULATION MODALE (Part -> Visualization, Teal/Green theme)
Output:
  c:/Users/farid/Desktop/PROJET SUPPORT/Rapports/M357_Procedures_Completes_Partie1_Statique_Partie2_Modale.pdf
"""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

CAPTURES_DIR = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\Captures_Abaqus_V1_V2_V3_Convergence"
OUT_PDF = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\M357_Procedures_Completes_Partie1_Statique_Partie2_Modale.pdf"

NAVY = colors.HexColor("#14365d")
BLUE = colors.HexColor("#1f4e79")
SOFT_BLUE = colors.HexColor("#edf4fb")
TEAL = colors.HexColor("#0f5c5c")
TEAL_ACCENT = colors.HexColor("#0f766e")
SOFT_TEAL = colors.HexColor("#e9f7f5")
GREEN = colors.HexColor("#166534")
LIGHT_GREEN = colors.HexColor("#eaf7ef")
RED = colors.HexColor("#9b1c1c")
LIGHT_RED = colors.HexColor("#fdecec")
AMBER = colors.HexColor("#92400e")
LIGHT_AMBER = colors.HexColor("#fef7e0")
SLATE = colors.HexColor("#1e293b")
MUTED = colors.HexColor("#64748b")
BORDER = colors.HexColor("#cbd5e1")
ROW_ALT = colors.HexColor("#f8fafc")


class TwoPartCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._pages = []

    def showPage(self):
        self._pages.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._pages)
        for st in self._pages:
            self.__dict__.update(st)
            self._draw_hf(total)
            super().showPage()
        super().save()

    def _draw_hf(self, total):
        w, h = A4
        p = self._pageNumber
        self.saveState()
        if p > 1:
            is_part1 = (2 <= p <= 4)
            bar_color = BLUE if is_part1 else TEAL
            part_label = "PARTIE 1 — SIMULATION STATIQUE (4 CAS ONU R100)" if is_part1 else "PARTIE 2 — SIMULATION MODALE (LANCZOS)"
            self.setStrokeColor(bar_color)
            self.setLineWidth(1.0)
            self.line(15 * mm, h - 14.2 * mm, w - 15 * mm, h - 14.2 * mm)
            self.setFont("Helvetica-Bold", 8.0)
            self.setFillColor(bar_color)
            self.drawString(15 * mm, h - 12.0 * mm, part_label)
            self.setFont("Helvetica", 7.8)
            self.setFillColor(MUTED)
            self.drawRightString(w - 15 * mm, h - 12.0 * mm, "Projet M357 • Support Batterie EV • Al 6010-T6")

        self.setStrokeColor(BORDER)
        self.setLineWidth(0.7)
        self.line(15 * mm, 13.2 * mm, w - 15 * mm, 13.2 * mm)
        self.setFont("Helvetica", 7.6)
        self.setFillColor(MUTED)
        self.drawString(
            15 * mm, 9.2 * mm,
            "Abaqus/CAE 2024 • ONU R100 / M357 : F1 > 50 Hz | σ_adm = 241,3 MPa (n ≥ 1,5) | ε_adm = 0,350 % | u_max ≤ 3,0 mm"
        )
        self.setFont("Helvetica-Bold", 8.0)
        self.setFillColor(NAVY)
        self.drawRightString(w - 15 * mm, 9.2 * mm, f"Page {p} / {total}")
        self.restoreState()


def make_styles():
    base = getSampleStyleSheet()
    s = {}
    s["body"] = ParagraphStyle(
        "body", parent=base["Normal"],
        fontName="Helvetica", fontSize=8.5, leading=11.6,
        textColor=SLATE, spaceAfter=3.5,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", parent=s["body"],
        leftIndent=9, firstLineIndent=-6.5, spaceAfter=2.2,
    )
    s["h2"] = ParagraphStyle(
        "h2", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=10.0, leading=13.0,
        textColor=NAVY, spaceBefore=4, spaceAfter=3,
    )
    s["th"] = ParagraphStyle(
        "th", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=7.9, leading=9.8,
        textColor=colors.white, alignment=TA_CENTER,
    )
    s["td"] = ParagraphStyle(
        "td", parent=base["Normal"],
        fontName="Helvetica", fontSize=7.8, leading=10.0,
        textColor=SLATE, alignment=TA_LEFT,
    )
    s["td_c"] = ParagraphStyle("tdc", parent=s["td"], alignment=TA_CENTER)
    s["cap"] = ParagraphStyle(
        "cap", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=7.9, leading=10.0,
        textColor=NAVY, alignment=TA_CENTER, spaceAfter=2,
    )
    return s


def part_banner(part_tag, title, subtitle, width, bg):
    t = Table([[
        Paragraph(
            f"<font size='8.5' color='#dbeafe'><b>{part_tag}</b></font><br/>"
            f"<font size='13.5' color='#ffffff'><b>{title}</b></font><br/>"
            f"<font size='8.6' color='#e2f2fe'>{subtitle}</font>",
            ParagraphStyle("pb", fontName="Helvetica", leading=13.5),
        )
    ]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t


def step_bar(num_label, title, menu_path, width, accent=BLUE, soft_bg=SOFT_BLUE):
    t = Table([[
        Paragraph(f"<b>{num_label}</b>", ParagraphStyle("sn", fontName="Helvetica-Bold", fontSize=8.4, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph(f"<b>{title}</b>", ParagraphStyle("st", fontName="Helvetica-Bold", fontSize=9.8, textColor=NAVY)),
        Paragraph(f"<i>{menu_path}</i>", ParagraphStyle("sm", fontName="Helvetica-Oblique", fontSize=7.6, textColor=MUTED, alignment=TA_RIGHT)),
    ]], colWidths=[20 * mm, width - 70 * mm, 50 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), accent),
        ("BACKGROUND", (1, 0), (2, 0), soft_bg),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LEFTPADDING", (1, 0), (1, 0), 6),
        ("RIGHTPADDING", (2, 0), (2, 0), 5),
        ("LINEBELOW", (0, 0), (-1, 0), 1.0, accent),
    ]))
    return t


def callout(title, html_body, width, bg=SOFT_BLUE, border=BLUE, tcolor=NAVY):
    t = Table([[
        Paragraph(
            f"<font color='{tcolor.hexval()}'><b>{title}</b></font><br/>{html_body}",
            ParagraphStyle("co", fontName="Helvetica", fontSize=8.1, leading=11.2, textColor=SLATE),
        )
    ]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, border),
        ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def make_table(headers, rows, widths, styles, header_bg=BLUE, highlight_row=None):
    data = [[Paragraph(h, styles["th"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), styles["td"]) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    ts = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("GRID", (0, 0), (-1, -1), 0.45, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]
    for r in range(1, len(data)):
        if highlight_row is not None and r == highlight_row:
            ts.append(("BACKGROUND", (0, r), (-1, r), LIGHT_GREEN))
        elif r % 2 == 0:
            ts.append(("BACKGROUND", (0, r), (-1, r), ROW_ALT))
    t.setStyle(TableStyle(ts))
    return t


def build_pdf():
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=17.5 * mm,
        bottomMargin=16.5 * mm,
        title="Projet M357 — Procédures Complètes Partie 1 Statique & Partie 2 Modale",
        author="Équipe Projet M357",
    )
    W = A4[0] - 30 * mm  # 180 mm
    st = make_styles()
    story = []

    # =========================================================================
    # PAGE 1 : COVER, TABLE OF CONTENTS & COMMON PREREQUISITES
    # =========================================================================
    cover = Table([[
        Paragraph(
            "<font size='8.5' color='#bfdbfe'><b>PROJET M357 — SUPPORT DE BATTERIE EV • ABAQUS/CAE 2024</b></font><br/><br/>"
            "<font size='16.0' color='#ffffff'><b>Procédure Complète Abaqus/CAE</b></font><br/>"
            "<font size='11.5' color='#e0f2fe'><b>Partie 1 : Simulation Statique &nbsp;|&nbsp; Partie 2 : Simulation Modale</b></font><br/><br/>"
            "<font size='8.6' color='#dbeafe'>Guide structuré en deux procédures indépendantes, de <i>Part</i> jusqu'à <i>Visualization</i> (Modèles V3 &amp; V4 • Al 6010-T6 • Pack 330 kg)</font>",
            ParagraphStyle("cv", fontName="Helvetica", leading=14.5),
        )
    ]], colWidths=[W])
    cover.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 11),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
    ]))
    story.append(cover)
    story.append(Spacer(1, 5 * mm))

    # 2-column Table of Contents
    story.append(Paragraph("Sommaire — Deux procédures complètes et séparées", st["h2"]))
    toc_p1 = Paragraph(
        "<font color='#1f4e79' size='9.5'><b>PARTIE 1 — SIMULATION STATIQUE</b></font><br/>"
        "<font size='7.8' color='#64748b'><i>Pages 2 à 4 • 4 cas de charge ONU R100</i></font><br/><br/>"
        "• <b>Étape 1 — Part :</b> Import STEP, surfaces B1..B6 &amp; empreinte batterie<br/>"
        "• <b>Étape 2 — Property :</b> Aluminium 6010-T6 &amp; section solide<br/>"
        "• <b>Étape 3 — Assembly :</b> Instance SUPPORT &amp; 6 RPs B1..B6<br/>"
        "• <b>Étape 4 — Step :</b> 4 steps *Static (Linear Perturbation)<br/>"
        "• <b>Étape 5 — Interaction :</b> 6 couplages distribuants Couplage_B1..B6<br/>"
        "• <b>Étape 6 — Load :</b> Appuis B1..B6 + champs Pressure / Surface traction<br/>"
        "• <b>Étape 7 — Mesh :</b> C3D10 (12 mm optimal / 15 mm)<br/>"
        "• <b>Étape 8 — Job :</b> Paramétrage solveur, Data Check → Submit<br/>"
        "• <b>Étape 9 — Visualization :</b> Lecture IP, n ≥ 1,5, ε_adm, captures V3/V4",
        ParagraphStyle("tp1", fontName="Helvetica", fontSize=8.0, leading=11.3, textColor=SLATE),
    )
    toc_p2 = Paragraph(
        "<font color='#0f5c5c' size='9.5'><b>PARTIE 2 — SIMULATION MODALE</b></font><br/>"
        "<font size='7.8' color='#64748b'><i>Pages 5 à 7 • Fréquences propres (Lanczos)</i></font><br/><br/>"
        "• <b>Étape 1 — Part :</b> Même géométrie + portées A1..A6 &amp; B1..B6<br/>"
        "• <b>Étape 2 — Property :</b> Al 6010-T6 + raideurs vis <b>M10_elastique</b><br/>"
        "• <b>Étape 3 — Assembly :</b> CG_PACK, PACK_A1..A6, BASE_B1..B6<br/>"
        "• <b>Étape 4 — Step :</b> 1 step Frequency (Lanczos, 10 modes, By Mass)<br/>"
        "• <b>Étape 5 — Interaction :</b> Pack 330 kg + inerties, Rigid Body, 12 CONN3D2<br/>"
        "• <b>Étape 6 — Load :</b> ENCASTRE sur BASE_B + <b>aucune charge externe</b><br/>"
        "• <b>Étape 7 — Mesh :</b> Même maillage C3D10 (12 mm / 15 mm)<br/>"
        "• <b>Étape 8 — Job :</b> Exécution Lanczos &amp; gestion RAM<br/>"
        "• <b>Étape 9 — Visualization :</b> 0 mode rigide, F1 &gt; 50 Hz, flexion Z, M_eff,Z",
        ParagraphStyle("tp2", fontName="Helvetica", fontSize=8.0, leading=11.3, textColor=SLATE),
    )
    toc_tbl = Table([[toc_p1, "", toc_p2]], colWidths=[88 * mm, 4 * mm, 88 * mm])
    toc_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), SOFT_BLUE),
        ("BOX", (0, 0), (0, 0), 0.9, BLUE),
        ("LINEABOVE", (0, 0), (0, 0), 2.5, BLUE),
        ("BACKGROUND", (2, 0), (2, 0), SOFT_TEAL),
        ("BOX", (2, 0), (2, 0), 0.9, TEAL),
        ("LINEABOVE", (2, 0), (2, 0), 2.5, TEAL),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (0, 0), 7),
        ("RIGHTPADDING", (0, 0), (0, 0), 6),
        ("LEFTPADDING", (2, 0), (2, 0), 7),
        ("RIGHTPADDING", (2, 0), (2, 0), 6),
    ]))
    story.append(toc_tbl)
    story.append(Spacer(1, 5 * mm))

    # Common Unit System & Material
    story.append(Paragraph("Prérequis communs — Système d'unités cohérent &amp; Matériau Aluminium 6010-T6", st["h2"]))
    story.append(make_table(
        ["Grandeur", "Unité Abaqus", "Conversion", "Valeur exacte M357 (Al 6010-T6)"],
        [
            ["<b>Longueur</b>", "mm", "1 m = 1 000 mm", "Encombrement : <b>1 600 × 1 575 × 130 mm</b>"],
            ["<b>Masse / Densité ρ</b>", "t  |  t/mm<super>3</super>", "1 kg = 10<super>-3</super> t ; 2 700 kg/m<super>3</super> = 2,7×10<super>-9</super>", "Pack = <b>0,33 t</b> (330 kg) | ρ = <b>2.7e-9 t/mm<super>3</super></b>"],
            ["<b>Inertie rotationnelle</b>", "t·mm<super>2</super>", "1 kg·m<super>2</super> = 1 000 t·mm<super>2</super>", "I11 = 44 375,2 ; I22 = 58 604,2 ; I33 = 101 408,0"],
            ["<b>Force / Raideur</b>", "N  |  N/mm", "1 kN = 1 000 N", "FX = 90 644,7 N | K1,K2 = 32 307,7 | K3 = 84 000 N/mm"],
            ["<b>Contrainte / Module E</b>", "MPa (N/mm<super>2</super>)", "1 GPa = 1 000 MPa", "<b>E = 69 000 MPa</b>, <b>ν = 0,33</b>, <b>Re = 362 MPa</b>"],
            ["<b>Temps / Fréquence</b>", "s  |  Hz", "1 Hz = 1 cycle/s", "Seuil modal : <b>F1 &gt; 50,0 Hz</b>"],
        ],
        [34 * mm, 26 * mm, 46 * mm, 74 * mm], st, header_bg=NAVY,
    ))
    story.append(Spacer(1, 4 * mm))

    story.append(callout(
        "Critères de conformité ONU R100 / Projet M357 (communs V3 & V4)",
        "• <b>Statique (Contrainte IP) :</b> n = R<sub>e</sub> / σ<sub>VM,max</sub> ≥ 1,5 &nbsp;⇔&nbsp; <b>σ<sub>VM,max</sub> ≤ σ<sub>adm</sub> = 362 / 1,5 = 241,3 MPa</b>.<br/>"
        "• <b>Statique (Déformation &amp; Flèche) :</b> <b>ε<sub>adm</sub> = σ<sub>adm</sub> / E = 0,350 % (3 498 µε)</b> &nbsp;|&nbsp; <b>u<sub>max</sub> ≤ 3,0 mm</b>.<br/>"
        "• <b>Modal (Vibrations) :</b> <b>F<sub>1</sub> &gt; 50,0 Hz</b> (pack 330 kg monté) &nbsp;|&nbsp; <b>Convergence maillage :</b> écart relatif <b>ε &lt; 1,0 %</b>.",
        W, bg=LIGHT_GREEN, border=GREEN, tcolor=GREEN,
    ))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 2 : PARTIE 1 — SIMULATION STATIQUE (STEPS 1 TO 4)
    # =========================================================================
    story.append(part_banner(
        "PARTIE 1 • ANALYSE DE RÉSISTANCE MÉCANIQUE",
        "SIMULATION STATIQUE (4 CAS DE CHARGE ONU R100)",
        "Modèle Abaqus : M357_Batterie_1450x1259 (V3) / V4_15mm_Statique (V4) — Toutes les étapes de Part à Visualization",
        W, BLUE,
    ))
    story.append(Spacer(1, 4 * mm))

    story.append(step_bar("ÉTAPE 1", "Part — Importation CAO et surfaces statiques", "File → Import → Part", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Importer la géométrie :</b> <i>File → Import → Part...</i> → sélectionner <b>V3_Renforcee_130mm_Support.step</b>, créer la pièce <b>Support_grille</b> (<i>3D / Deformable / Solid</i>). Vérifier l'intégrité du solide (<i>Tools → Query → Geometry</i> : 1 cellule fermée, 347 faces, 924 arêtes en V3 ; 495 faces, 1 338 arêtes en V4).", st["bullet"]))
    story.append(Paragraph("• <b>Encombrement &amp; masse :</b> <b>1 600 × 1 575 × 130 mm</b> (masse support seul : <b>45,50 kg</b> en V3 ; <b>90,01 kg</b> en V4).", st["bullet"]))
    story.append(Paragraph("• <b>Ensembles et surfaces à créer (<i>Tools → Set / Surface</i>) :</b> set volumique <b>VOLUME</b> (toute la pièce), 6 surfaces d'appui châssis <b>PORTEE_B1</b> à <b>PORTEE_B6</b> (autour des perçages Ø 11 mm) et surface supérieure d'empreinte batterie <b>BATTERIE_RECTANGLE_COTE</b> (<b>1 450 × 1 259 mm</b>).", st["bullet"]))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 2", "Property — Matériau Aluminium_6010_T6 et section solide", "Material / Section / Assign", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Créer le matériau :</b> <i>Material → Create...</i> → nom <b>Aluminium_6010_T6</b> : <i>General → Density</i> = <b>2.7e-9</b> t/mm³ ; <i>Mechanical → Elasticity → Elastic</i> : <b>E = 69 000 MPa</b>, <b>ν = 0,33</b>.", st["bullet"]))
    story.append(Paragraph("• <b>Créer et affecter la section :</b> <i>Section → Create...</i> → <b>Section_grille</b> (<i>Solid / Homogeneous</i>, matériau <b>Aluminium_6010_T6</b>), puis <i>Assign → Section</i> sur le set <b>VOLUME</b> de <b>Support_grille</b>.", st["bullet"]))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 3", "Assembly — Instance SUPPORT et 6 Reference Points B1..B6", "Instance / Reference Point", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Instancier la pièce :</b> <i>Instance → Create...</i> → <b>Support_grille</b> en mode <b>Dependent (mesh on part)</b>, nommée <b>SUPPORT</b>.", st["bullet"]))
    story.append(Paragraph("• <b>Créer les 6 points de référence d'appui châssis (<i>Tools → Reference Point</i>) :</b> situés à <b>Z = −4,0 mm</b> dans l'axe des 6 fixations châssis : <b>B1 (-520 ; -720 ; -4)</b>, <b>B2 (0 ; -720 ; -4)</b>, <b>B3 (+520 ; -720 ; -4)</b>, <b>B4 (-520 ; +720 ; -4)</b>, <b>B5 (0 ; +720 ; -4)</b>, <b>B6 (+520 ; +720 ; -4)</b> mm.", st["bullet"]))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 4", "Step — 4 cas de charge en Perturbation Linéaire (*Static)", "Step → Create / Field Output", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph(
        "Après le step <b>Initial</b>, créer <b>4 steps indépendants</b> via <i>Step → Create... → Linear perturbation → Static, Linear perturbation</i> "
        "(<b>nlgeom = NO</b>, solveur <b>Direct Sparse</b>). Le mode perturbation résout chaque cas séparément dans le même job sans cumul involontaire :",
        st["body"],
    ))
    story.append(make_table(
        ["N°", "Nom exact du Step", "Procédure Abaqus", "Cas ONU R100 modélisé", "Field Output (F-Output-1)"],
        [
            ["1", "<b>Poids</b>", "*Static (Perturbation)", "Poids propre du pack 330 kg (1g selon −Z)", "S (contraintes), U (déplacements), RF (réactions)"],
            ["2", "<b>Longitudinal_X_pos_28g</b>", "*Static (Perturbation)", "Choc longitudinal +28g selon +X + moment CdG", "S, U, RF (directions=YES)"],
            ["3", "<b>Transversal_Y_pos_15g</b>", "*Static (Perturbation)", "Choc transversal +15g selon +Y + moment CdG", "S, U, RF (directions=YES)"],
            ["4", "<b>Combine_Poids_X28g_Y15g</b>", "*Static (Perturbation)", "<b>Cas critique :</b> Poids + 28g X + 15g Y simultanés", "S, U, RF (History : PRESELECT)"],
        ],
        [10 * mm, 44 * mm, 33 * mm, 55 * mm, 38 * mm], st, header_bg=BLUE, highlight_row=4,
    ))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 3 : PARTIE 1 — SIMULATION STATIQUE (STEPS 5 TO 8)
    # =========================================================================
    story.append(step_bar("ÉTAPE 5", "Interaction — 6 couplages distribuants aux appuis B1..B6", "Constraint → Create → Coupling", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph(
        "• Créer 6 contraintes <b>Couplage_B1</b> à <b>Couplage_B6</b> (<i>Constraint → Create... → Coupling</i>) reliant chaque point pilote <b>B1..B6</b> "
        "(<i>Control point</i>) à sa surface d'appui <b>PORTEE_B1..B6</b> (<i>Surface</i>). Régler : <b>Coupling type = Continuum distributing</b>, "
        "<b>Weighting method = Uniform</b>, DDL couplés = <b>U1, U2, U3</b>. Ce couplage répartit les réactions sans rigidifier artificiellement le bossage.",
        st["bullet"],
    ))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 6", "Load — Conditions aux limites et chargements ONU R100", "BC → Create / Load → Create", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Conditions aux limites (dans le step Initial) :</b> <i>BC → Create... → Mechanical → Displacement/Rotation</i> — créer <b>Appui_B1</b> à <b>Appui_B6</b> sur les 6 RPs <b>B1..B6</b> en bloquant les 3 translations <b>U1 = U2 = U3 = 0</b>.", st["bullet"]))
    story.append(Paragraph("• <b>Chargements sur l'empreinte batterie BATTERIE_RECTANGLE_COTE (1 450 × 1 259 mm) :</b> les efforts du pack 330 kg et les <b>moments de renversement</b> dus à la hauteur du centre de gravité (Z = +84,5 mm) sont appliqués par champs analytiques de <b>Pressure</b> et <b>Surface traction</b> :", st["bullet"]))
    story.append(make_table(
        ["Step Statique", "Charge(s) créées", "Type &amp; Amplitude / Champ analytique", "Effort résultant exact"],
        [
            ["<b>Poids</b> (1g)", "Poids_pack", "Pressure (<i>Densite_charge_batterie</i>) : p = 0,004696 MPa", "F<sub>Z</sub> = −3 237,3 N"],
            ["<b>Longitudinal_<br/>X_pos_28g</b>", "Effort_pack_Longitudinal_X_pos_28g<br/>Moment_pack_Longitudinal_X_pos_28g", "Surface traction (+X) : 0,131486 MPa<br/>+ Pressure (<i>Champ_moment_Longitudinal_X_pos_28g</i>)", "F<sub>X</sub> = +90 644,7 N<br/>+ moment M<sub>Y</sub>"],
            ["<b>Transversal_<br/>Y_pos_15g</b>", "Effort_pack_Transversal_Y_pos_15g<br/>Moment_pack_Transversal_Y_pos_15g", "Surface traction (+Y) : 0,070439 MPa<br/>+ Pressure (<i>Champ_moment_Transversal_Y_pos_15g</i>)", "F<sub>Y</sub> = +48 559,6 N<br/>+ moment M<sub>X</sub>"],
            ["<b>Combine_Poids_<br/>X28g_Y15g</b>", "Effort_XY_combine<br/>Pression_Z_combinee", "Surface traction : 0,149165 MPa, dir (0,8815 ; 0,4722 ; 0)<br/>+ Pressure (<i>Champ_poids_et_moments_XY</i>)", "F<sub>X</sub> = +90 644 N<br/>F<sub>Y</sub> = +48 560 N | F<sub>Z</sub> = −3 237 N"],
        ],
        [30 * mm, 50 * mm, 64 * mm, 36 * mm], st, header_bg=BLUE, highlight_row=4,
    ))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 7", "Mesh — Maillage tétraédrique quadratique C3D10", "Object: Part → Support_grille", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Type d'élément :</b> <i>Mesh → Controls</i> → <b>Tet / Free</b> ; <i>Mesh → Element Type...</i> → <b>Standard / Quadratic / C3D10</b> (10 nœuds, indispensable pour éviter le blocage en cisaillement des éléments linéaires C3D4).", st["bullet"]))
    story.append(Paragraph("• <b>Taille globale (<i>Seed → Part...</i>) :</b> régler <b>deviationFactor = 0,12</b>, <b>minSizeFactor = 0,12</b>, 0 edge seed local. Maillage global optimal validé par l'étude de convergence (20 / 15 / 12 / 10 mm) : <b>12 mm</b> (<b>398 257 éléments C3D10</b>, 747 883 nœuds) ; ou <b>15 mm</b> en référence rapide (<b>303 924</b> élém. V3 / <b>193 036</b> élém. V4).", st["bullet"]))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 8", "Job — Lancement et contrôle du calcul Statique", "Job → Create / Manager", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Création &amp; ressources :</b> <i>Job → Create...</i> → nommer <b>Renfort_4_Cas</b> (ou <b>V4_15mm_Statique_Combine</b>). Onglet <i>Parallelization</i> : <b>4 CPUs</b> (<i>Domain, 4 domains</i>) ; onglet <i>Memory</i> : <b>70 %</b> de la RAM ; <i>Results format</i> : <b>ODB</b>.", st["bullet"]))
    story.append(Paragraph("• <b>Séquence obligatoire (<i>Job Manager</i>) :</b> <b>1. Write Input</b> (génère le <b>.inp</b>) → <b>2. Data Check</b> (vérifie maillage, couplages et CL sans résoudre) → <b>3. Submit → Monitor</b> (suivre <i>Log / Warnings / Errors</i>). Vérifier dans <b>.sta</b> la ligne <i>THE ANALYSIS HAS COMPLETED SUCCESSFULLY</i> et <b>0 ERROR</b> dans <b>.dat</b>.", st["bullet"]))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 4 : PARTIE 1 — STEP 9 (VISUALIZATION & STATIC VALIDATION + IMAGES)
    # =========================================================================
    story.append(step_bar("ÉTAPE 9", "Visualization & Validation Statique — Lecture IP, marges et captures", "Plot Contours / Result Options", W, BLUE, SOFT_BLUE))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Ouverture et sélection du cas critique :</b> ouvrir l'ODB statique dans le module <i>Visualization</i>, sélectionner le step <b>Combine_Poids_X28g_Y15g</b> (dernier incrément), afficher <b>S, Mises</b> (puis <b>U, Magnitude</b>) via <i>Plot → Contours → On Deformed Shape</i> et activer <i>Options → Contour → Limits → Show location (Max)</i>.", st["bullet"]))
    story.append(Paragraph("• <b>Lecture Points d'Intégration (IP) vs Viewer Avg 75 % :</b> Abaqus calcule les contraintes exactement aux <b>points d'intégration (IP)</b>. Le Viewer extrapole par défaut aux nœuds avec moyennage à 75 % (<i>Result → Options → Averaging</i>), ce qui peut surestimer localement un pic sur arête vive (ex. V3 15 mm : <b>166,96 MPa IP</b> vs 227,82 MPa Viewer 75 %). La validation s'appuie sur la lecture <b>IP</b> (confirmée via <i>odbAccess</i>).", st["bullet"]))
    story.append(Spacer(1, 2 * mm))

    story.append(callout(
        "Formules de validation statique (Aluminium 6010-T6 : E = 69 000 MPa, Re = 362 MPa, n_min = 1,5)",
        "• <b>Contrainte admissible :</b> n = R<sub>e</sub> / σ<sub>VM,max</sub> ≥ 1,5 &nbsp;⇔&nbsp; <b>σ<sub>VM,max</sub> ≤ σ<sub>adm</sub> = 362 / 1,5 = 241,33 MPa</b>.<br/>"
        "• <b>Déformation élastique admissible (Hooke) :</b> <b>ε<sub>adm</sub> = σ<sub>adm</sub> / E = 241,33 / 69 000 = 0,350 % (3 498 µε)</b>.<br/>"
        "• <b>Déplacement maximal admissible :</b> <b>u<sub>max</sub> ≤ 3,0 mm</b>.",
        W, bg=SOFT_BLUE, border=BLUE, tcolor=NAVY,
    ))
    story.append(Spacer(1, 3 * mm))

    story.append(make_table(
        ["Modèle / Maillage", "σ_VM,max IP (MPa)", "Coeff. sécurité n", "ε_max = σ / E", "Déplacement u_max", "Statut Statique"],
        [
            ["<b>V3 — 15 mm</b> (303 924 élém.)", "<b>166,96 MPa</b>", "<b>2,17</b> (≥ 1,5)", "0,242 % (2 420 µε)", "1,524 mm (≤ 3,0)", "<font color='#166534'><b>CONFORME</b></font>"],
            ["<b>V3 — 12 mm (Optimal)</b> (398 257 él.)", "<b>203,77 MPa</b>", "<b>1,78</b> (≥ 1,5)", "0,295 % (2 953 µε)", "1,595 mm (≤ 3,0)", "<font color='#166534'><b>CONFORME</b></font>"],
            ["<b>V3 — 10 mm</b> (500 678 élém.)", "<b>218,22 MPa</b>", "<b>1,66</b> (≥ 1,5)", "0,316 % (3 163 µε)", "1,621 mm (≤ 3,0)", "<font color='#166534'><b>CONFORME</b></font>"],
            ["<b>V4 — 15 mm</b> (193 036 élém.)", "<b>167,06 MPa</b>", "<b>2,17</b> (≥ 1,5)", "0,242 % (2 421 µε)", "<b>0,960 mm</b> (−37 %)", "<font color='#166534'><b>CONFORME</b></font>"],
        ],
        [46 * mm, 27 * mm, 25 * mm, 30 * mm, 28 * mm, 24 * mm], st, header_bg=BLUE, highlight_row=2,
    ))
    story.append(Spacer(1, 4 * mm))

    img_w = 87 * mm
    img_h1 = 54.4 * mm
    img_h2 = 52.0 * mm
    p4_imgs = Table([[
        [
            Paragraph("Capture Abaqus V3 — Von Mises (cas combiné : 167,0 MPa IP)", st["cap"]),
            Image(os.path.join(CAPTURES_DIR, "V3_VonMises_Combine.png"), width=img_w, height=img_h1),
        ],
        [
            Paragraph("Convergence globale V3 — Von Mises IP (seuil σ_adm = 241,3 MPa)", st["cap"]),
            Image(os.path.join(CAPTURES_DIR, "Courbe_2_Convergence_VonMises_MPa.png"), width=img_w, height=img_h2),
        ],
    ]], colWidths=[90 * mm, 90 * mm])
    p4_imgs.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BOX", (0, 0), (0, 0), 0.5, BORDER),
        ("BOX", (1, 0), (1, 0), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(p4_imgs)

    story.append(PageBreak())

    # =========================================================================
    # PAGE 5 : PARTIE 2 — SIMULATION MODALE (STEPS 1 TO 4)
    # =========================================================================
    story.append(part_banner(
        "PARTIE 2 • ANALYSE VIBRATOIRE & FRÉQUENCES PROPRES",
        "SIMULATION MODALE (SOLVEUR LANCZOS — PACK 330 kg)",
        "Modèle Abaqus : M357_Analyse_modale (V3) / V4_15mm_Modal (V4) — Tous les détails de Part à Visualization",
        W, TEAL,
    ))
    story.append(Spacer(1, 4 * mm))

    story.append(step_bar("ÉTAPE 1", "Part — Géométrie identique et portées A1..A6 / B1..B6", "Part / Surfaces", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Pièce :</b> conserver exactement la même pièce <b>Support_grille</b> (copie du modèle ou import du même STEP V3/V4, 1 600 × 1 575 × 130 mm). Définir le set <b>VOLUME</b> et les <b>12 surfaces de portée boulonnées</b> : <b>PORTEE_A1..A6</b> (6 attaches côté pack batterie, face supérieure) et <b>PORTEE_B1..B6</b> (6 fixations côté châssis).", st["bullet"]))
    story.append(Spacer(1, 3 * mm))

    story.append(step_bar("ÉTAPE 2", "Property — Aluminium 6010-T6 + raideurs vis M10_elastique", "Material / Connector Section", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Matériau et section solide :</b> identiques à la Partie 1 (<b>Aluminium_6010_T6</b> : <b>E = 69 000 MPa</b>, <b>ν = 0,33</b>, <b>ρ = 2.7e-9 t/mm³</b> — la densité est <b>indispensable</b> pour construire la matrice de masse [M] ; section <b>Section_grille</b> affectée à <b>VOLUME</b>).", st["bullet"]))
    story.append(Paragraph("• <b>Comportement élastique des 12 vis M10 (<i>Interaction → Connector Section → Create...</i>) :</b> créer la section <b>M10_elastique</b> de type <i>Connection Category : Basic → Translational type : Cartesian</i>, puis ajouter <i>Behavior Options → Elasticity</i> (linéaire, non couplé) : <b>K1 = K2 = 32 307,7 N/mm</b> (cisaillement X/Y) et <b>K3 = 84 000 N/mm</b> (raideur axiale Z).", st["bullet"]))
    story.append(Spacer(1, 3 * mm))

    story.append(step_bar("ÉTAPE 3", "Assembly — Instance SUPPORT et création des 25 Reference Points", "Instance / Reference Point", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• Instancier <b>Support_grille</b> en <b>SUPPORT</b> (<i>Dependent</i>), puis créer les points de référence suivants (<i>Tools → Reference Point</i>) :", st["bullet"]))
    story.append(make_table(
        ["Groupe de RPs", "Nb", "Coordonnées exactes (X, Y, Z) en mm", "Rôle dans le modèle modal"],
        [
            ["<b>CG_PACK</b>", "1", "<b>(0,0 ; 0,0 ; +84,5025)</b>", "Centre de gravité du pack batterie (porte masse 330 kg + inerties)"],
            ["<b>PACK_A1..A6</b>", "6", "<b>(±575 / 0 ; ±565 ; +0,1)</b>", "Extrémité haute (Nœud 1) des 6 connecteurs <b>VIS_A1..A6</b>, liée au pack rigide"],
            ["<b>SUPPORT_A1..A6</b>", "6", "<b>(±575 / 0 ; ±565 ; 0,0)</b>", "Extrémité basse (Nœud 2) des <b>VIS_A1..A6</b>, couplée à <b>PORTEE_A1..A6</b>"],
            ["<b>BASE_B1..B6</b>", "6", "<b>(±520 / 0 ; ±720 ; −4,0)</b>", "Base châssis (Nœud 1) des 6 connecteurs <b>VIS_B1..B6</b> (<b>ENCASTRE</b>)"],
            ["<b>SUPPORT_B1..B6</b>", "6", "<b>(±520 / 0 ; ±720 ; −3,9)</b>", "Extrémité support (Nœud 2) des <b>VIS_B1..B6</b>, couplée à <b>PORTEE_B1..B6</b>"],
        ],
        [30 * mm, 10 * mm, 52 * mm, 88 * mm], st, header_bg=TEAL,
    ))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 4", "Step — Création du step Frequency (Solveur Lanczos)", "Step → Create → Frequency", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• Après <b>Initial</b>, créer un unique step nommé <b>Modes</b> via <i>Step → Create... → Linear perturbation → Frequency</i> :", st["bullet"]))
    story.append(Paragraph("&nbsp;&nbsp;– <b>Eigensolver :</b> <b>Lanczos</b> (<i>sim = NO</i>, <i>acoustic coupling = ON</i>) — recommandé pour les grands maillages C3D10.", st["bullet"]))
    story.append(Paragraph("&nbsp;&nbsp;– <b>Nombre de valeurs propres :</b> <b>10 modes</b> demandés (aucune borne min/max), <b>Normalize eigenvectors : By Mass</b> (masse généralisée = 1,0).", st["bullet"]))
    story.append(Paragraph("&nbsp;&nbsp;– <b>Field Output :</b> créer <b>Deformees_modales</b> (<i>PRESELECT</i>, liste des modes <b>1..10</b>). Abaqus écrit automatiquement dans le <b>.dat</b> les fréquences propres, facteurs de participation et <b>masses effectives modales</b>.", st["bullet"]))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 6 : PARTIE 2 — SIMULATION MODALE (STEPS 5 TO 8)
    # =========================================================================
    story.append(step_bar("ÉTAPE 5", "Interaction — Pack 330 kg, Rigid Body, 12 CONN3D2 & Couplages", "Special → Inertia / Constraint", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>1. Masse et inertie du pack (<i>Special → Inertia → Create → Point mass/inertia</i>) :</b> sur <b>CG_PACK</b>, créer <b>Pack_330kg</b> avec <b>Mass = 0,33 t</b> (330 kg) et inerties rotationnelles principales : <b>I11 = 44 375,2</b>, <b>I22 = 58 604,2</b>, <b>I33 = 101 408,0 t·mm<super>2</super></b> (I12 = I13 = I23 = 0).", st["bullet"]))
    story.append(Paragraph("• <b>2. Corps rigide du carter batterie (<i>Constraint → Create → Rigid Body</i>) :</b> créer <b>Pack_rigide</b> avec <i>Reference Point = CG_PACK</i> et <i>Pin (nodes) = PACK_A1..A6</i> (transfère la masse et l'inertie du pack aux 6 points d'attache supérieurs).", st["bullet"]))
    story.append(Paragraph("• <b>3. Les 12 connecteurs boulonnés CONN3D2 (<i>Assembly → Wire Feature + Interaction → Connector Assignment</i>) :</b> relier par des segments filaires <b>VIS_A1..A6</b> (<b>PACK_A → SUPPORT_A</b>) et <b>VIS_B1..B6</b> (<b>BASE_B → SUPPORT_B</b>), puis leur affecter la section <b>M10_elastique</b>.", st["bullet"]))
    story.append(Paragraph("• <b>4. Les 12 couplages distribuants (<i>Constraint → Create → Coupling</i>) :</b> créer <b>Repartition_A1..A6</b> (<b>SUPPORT_A → PORTEE_A</b>) et <b>Repartition_B1..B6</b> (<b>SUPPORT_B → PORTEE_B</b>) en mode <i>Continuum distributing / UNIFORM / U1, U2, U3</i>.", st["bullet"]))
    story.append(Spacer(1, 2 * mm))

    story.append(callout(
        "ALERTE TECHNIQUE CRITIQUE — Orientation des connecteurs CONN3D2 (évite 6 modes rigides à 0 Hz !)",
        "Un connecteur <b>Cartesian (CONN3D2)</b> fait tourner son repère local avec son <b>Nœud 1</b>. Les couplages distribuants sur C3D10 ne bloquant que les translations U1–U3, "
        "si le Nœud 1 est placé côté <b>SUPPORT</b> (rotations libres), la raideur latérale s'annule et le calcul produit <b>6 modes rigides parasites à 0 Hz</b> ! "
        "<b>Règle impérative :</b> toujours définir <b>Nœud 1 = PACK_A / BASE_B</b> (rotations liées au corps rigide ou encastrées) et <b>Nœud 2 = SUPPORT_A / SUPPORT_B</b>.",
        W, bg=LIGHT_RED, border=RED, tcolor=RED,
    ))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 6", "Load — Encastrement BASE_B et absence totale de charge externe", "BC → Create (Initial)", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Condition aux limites (dans le step Initial) :</b> <i>BC → Create... → Symmetry/Antisymmetry/Encastre</i> → créer <b>Appuis_chassis_B_fixes</b> sur le set <b>BASE_B</b> (les 6 nœuds châssis des connecteurs VIS_B) en mode <b>ENCASTRE</b> (<b>U1 = U2 = U3 = UR1 = UR2 = UR3 = 0</b>). <i>Ne jamais utiliser PINNED</i> (rotations libres → modes rigides à 0 Hz).", st["bullet"]))
    story.append(Paragraph("• <b>Chargements externes :</b> <b>AUCUNE CHARGE</b> n'est créée ! L'analyse modale résout les vibrations libres <b>([K] − ω²[M]){Φ} = {0}</b> uniquement à partir de la raideur de la structure + vis M10 et des masses (grille + pack 330 kg).", st["bullet"]))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 7", "Mesh — Maillage C3D10 identique au modèle Statique", "Object: Part → Support_grille", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• Appliquer strictement le même maillage <b>C3D10</b> (<i>Tet / Free</i>, <b>dev = 0,12</b>, <b>min = 0,12</b>) que dans la Partie 1 : <b>12 mm optimal</b> (<b>398 257 éléments</b>, 747 883 nœuds, ε_F1 = 0,99 % &lt; 1 %) ou <b>15 mm</b> (303 924 élém. V3 / 193 036 élém. V4). Les 12 fils <b>VIS_A/B</b> sont maillés automatiquement en <b>CONN3D2</b>.", st["bullet"]))
    story.append(Spacer(1, 3.5 * mm))

    story.append(step_bar("ÉTAPE 8", "Job — Lancement du calcul Modal (Lanczos) et gestion RAM", "Job → Create / Manager", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("• <b>Création &amp; exécution :</b> créer <b>Renfort_Modes</b> (V3) ou <b>V4_15mm_Modal</b> (V4), configurer <b>4 CPUs / 70 % RAM</b>, puis suivre <b>Write Input → Data Check → Submit → Monitor</b>.", st["bullet"]))
    story.append(Paragraph("• <b>Conseil RAM Lanczos :</b> l'extracteur Lanczos consomme davantage de mémoire lors des factorisations que le statique. Sur 15,8 Go de RAM, les maillages <b>15 mm</b> et <b>12 mm</b> passent aisément à 4 CPUs ; pour un maillage très fin (<b>10 mm</b>, 2,85 M DDL), basculer sur <b>1 CPU</b> avec mémoire virtuelle étendue évite toute saturation RAM.", st["bullet"]))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 7 : PARTIE 2 — STEP 9 (VISUALIZATION & MODAL VALIDATION + IMAGES)
    # =========================================================================
    story.append(step_bar("ÉTAPE 9", "Visualization & Validation Modale — Modes, masses effectives & F1", "ODB / .dat Verification", W, TEAL, SOFT_TEAL))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>1. Contrôle d'absence de modes rigides :</b> ouvrir le fichier <b>.dat</b> (table <i>EIGENVALUE OUTPUT</i>) et vérifier qu'<b>aucune fréquence n'est proche de 0 Hz</b> (F<sub>1</sub> doit être franchement positive, autour de 58–63 Hz).", st["bullet"]))
    story.append(Paragraph("• <b>2. Identification physique du Mode 1 :</b> dans <i>Visualization</i>, ouvrir l'ODB modal, afficher <b>Step : Modes → Frame 1</b> en <b>U, Magnitude</b> (déformée amplifiée). Vérifier que le Mode 1 correspond bien à la <b>flexion globale verticale selon Z</b> (part d'énergie Z &gt; <b>98 %</b>) et contrôler dans le <b>.dat</b> la masse effective modale <b>M<sub>eff,Z</sub> ≈ 0,362–0,395 t</b> (quasi-invariante entre les maillages).", st["bullet"]))
    story.append(Paragraph("• <b>3. Vérification de l'exigence vibratoire :</b> la première fréquence propre chargée (avec pack 330 kg) doit respecter <b>F<sub>1</sub> &gt; 50,0 Hz</b> pour sortir de la bande de sollicitation vibratoire ONU R100 Annexe 9A (7–50 Hz).", st["bullet"]))
    story.append(Spacer(1, 2.5 * mm))

    story.append(make_table(
        ["Modèle / Maillage", "Mode 1 : F1 (Hz)", "Modes 2 à 5 (Hz)", "Direction &amp; M_eff,Z", "Marge vs 50 Hz", "Statut Modal"],
        [
            ["<b>V3 — 15 mm</b> (304k él.)", "<b>58,581 Hz</b>", "64,45 / 75,47 / 75,70 / 105,41", "Z (98,5 %) | 0,3624", "+8,58 Hz (+17,2 %)", "<font color='#166534'><b>CONFORME</b></font>"],
            ["<b>V3 — 12 mm (Opt.)</b> (398k)", "<b>58,003 Hz</b>", "64,06 / 74,96 / 75,57 / 105,19", "Z (98,7 %) | 0,3625", "+8,00 Hz (+16,0 %)", "<font color='#166534'><b>CONFORME</b></font>"],
            ["<b>V3 — 10 mm</b> (501k él.)", "<b>57,705 Hz</b>", "63,85 / 74,73 / 75,49 / 105,09", "Z (98,8 %) | 0,3625", "+7,71 Hz (+15,4 %)", "<font color='#166534'><b>CONFORME</b></font>"],
            ["<b>V4 — 15 mm</b> (193k él.)", "<b>63,261 Hz</b>", "68,43 / 76,03 / 81,69 / 106,11", "Z (99,0 %) | 0,3949", "<b>+13,26 Hz (+26,5 %)</b>", "<font color='#166534'><b>CONFORME</b></font>"],
        ],
        [37 * mm, 24 * mm, 42 * mm, 29 * mm, 27 * mm, 21 * mm], st, header_bg=TEAL, highlight_row=2,
    ))
    story.append(Spacer(1, 4 * mm))

    p7_imgs = Table([[
        [
            Paragraph("Capture Abaqus V3 — Mode propre 1 (flexion Z : F1 = 58,58 Hz)", st["cap"]),
            Image(os.path.join(CAPTURES_DIR, "V3_Mode1_F1.png"), width=img_w, height=img_h1),
        ],
        [
            Paragraph("Convergence globale V3 — Fréquence F1 (seuil 50 Hz)", st["cap"]),
            Image(os.path.join(CAPTURES_DIR, "Courbe_1_Convergence_F1_Hz.png"), width=img_w, height=img_h2),
        ],
    ]], colWidths=[90 * mm, 90 * mm])
    p7_imgs.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BOX", (0, 0), (0, 0), 0.5, BORDER),
        ("BOX", (1, 0), (1, 0), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(p7_imgs)
    story.append(Spacer(1, 4 * mm))

    story.append(callout(
        "Conclusion Générale — Validation complète Statique (Partie 1) & Modale (Partie 2)",
        "Les deux procédures indépendantes confirment la <b>conformité totale</b> du support batterie <b>V3</b> (au maillage optimal <b>12 mm</b> : "
        "<b>F<sub>1</sub> = 58,00 Hz &gt; 50 Hz</b>, <b>σ<sub>VM,max</sub> = 203,77 MPa &lt; 241,3 MPa</b>, <b>n = 1,78 ≥ 1,5</b>, <b>u<sub>max</sub> = 1,60 mm ≤ 3,0 mm</b>) "
        "ainsi que de la variante renforcée <b>V4</b> (<b>F<sub>1</sub> = 63,26 Hz</b>, <b>σ<sub>VM,max</sub> = 167,06 MPa</b>, <b>n = 2,17</b>, <b>u<sub>max</sub> = 0,960 mm</b>).",
        W, bg=LIGHT_GREEN, border=GREEN, tcolor=GREEN,
    ))

    doc.build(story, canvasmaker=TwoPartCanvas)
    print(f"[OK] Generated {OUT_PDF} ({os.path.getsize(OUT_PDF):,} bytes)")


if __name__ == "__main__":
    build_pdf()
