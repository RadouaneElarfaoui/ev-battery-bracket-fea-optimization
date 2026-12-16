#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_abaqus_guide_pdf.py
Generates the publication-quality French A4 Portrait step-by-step Abaqus/CAE guide:
  c:/Users/farid/Desktop/PROJET SUPPORT/Rapports/M357_Guide_Detaille_Simulation_Abaqus_Part_a_Job.pdf
Using ReportLab 5.1.0 with exact verified parameters from Cas2_15mm_Static.inp,
Cas2_15mm_Modal.inp, build_metadata.json, and convergence_globale_summary.json.
"""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.graphics.shapes import Drawing, Rect, String, Polygon, Line
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

CAPTURES_DIR = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\Captures_Abaqus_V1_V2_V3_Convergence"
OUT_PDF = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\M357_Guide_Detaille_Simulation_Abaqus_Part_a_Job.pdf"

# Color palette
NAVY = colors.HexColor("#14365d")
BLUE = colors.HexColor("#1f4e79")
ACCENT_BLUE = colors.HexColor("#2e75b6")
LIGHT_BLUE = colors.HexColor("#edf4fb")
GREEN = colors.HexColor("#166534")
LIGHT_GREEN = colors.HexColor("#eaf7ef")
AMBER = colors.HexColor("#92400e")
LIGHT_AMBER = colors.HexColor("#fef7e0")
RED = colors.HexColor("#9b1c1c")
LIGHT_RED = colors.HexColor("#fdecec")
SLATE = colors.HexColor("#334155")
MUTED = colors.HexColor("#64748b")
BORDER = colors.HexColor("#cbd5e1")
ROW_ALT = colors.HexColor("#f8fafc")


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        w, h = A4
        page_num = self._pageNumber
        self.saveState()

        # Header on pages > 1
        if page_num > 1:
            self.setStrokeColor(BLUE)
            self.setLineWidth(0.9)
            self.line(15 * mm, h - 14.5 * mm, w - 15 * mm, h - 14.5 * mm)
            self.setFont("Helvetica-Bold", 8.0)
            self.setFillColor(NAVY)
            self.drawString(15 * mm, h - 12.2 * mm, "PROJET M357 — Guide Détaillé de Simulation Abaqus/CAE (Part → Job)")
            self.setFont("Helvetica", 7.8)
            self.setFillColor(MUTED)
            self.drawRightString(w - 15 * mm, h - 12.2 * mm, "Support Batterie V3 • Al 6010-T6 • Pack 330 kg")

        # Footer on all pages
        self.setStrokeColor(BORDER)
        self.setLineWidth(0.7)
        self.line(15 * mm, 13.5 * mm, w - 15 * mm, 13.5 * mm)
        self.setFont("Helvetica", 7.6)
        self.setFillColor(MUTED)
        self.drawString(
            15 * mm, 9.5 * mm,
            "Abaqus/Standard 2024 • Exigences ONU R100 / M357 : F1 > 50 Hz | σ_adm = 241,3 MPa (n ≥ 1,5) | u_max ≤ 3,0 mm"
        )
        self.setFont("Helvetica-Bold", 8.0)
        self.setFillColor(NAVY)
        self.drawRightString(w - 15 * mm, 9.5 * mm, f"Page {page_num} / {page_count}")
        self.restoreState()


def build_styles():
    base = getSampleStyleSheet()
    s = {}
    s["body"] = ParagraphStyle(
        "body", parent=base["Normal"],
        fontName="Helvetica", fontSize=8.7, leading=12.0,
        textColor=colors.HexColor("#1e293b"), alignment=TA_LEFT, spaceAfter=4,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", parent=s["body"],
        leftIndent=10, firstLineIndent=-7, spaceAfter=2.5,
    )
    s["menu"] = ParagraphStyle(
        "menu", parent=s["body"],
        fontName="Helvetica-Bold", fontSize=8.2, leading=11.0,
        textColor=BLUE, backColor=LIGHT_BLUE,
        borderPadding=(3, 5, 3, 5), spaceBefore=2, spaceAfter=4,
    )
    s["h2"] = ParagraphStyle(
        "h2", parent=base["Heading2"],
        fontName="Helvetica-Bold", fontSize=10.2, leading=13.0,
        textColor=NAVY, spaceBefore=6, spaceAfter=3,
    )
    s["cell"] = ParagraphStyle(
        "cell", parent=base["Normal"],
        fontName="Helvetica", fontSize=7.9, leading=10.2,
        textColor=colors.HexColor("#1e293b"), alignment=TA_LEFT,
    )
    s["cell_c"] = ParagraphStyle("cell_c", parent=s["cell"], alignment=TA_CENTER)
    s["cell_b"] = ParagraphStyle("cell_b", parent=s["cell"], fontName="Helvetica-Bold", textColor=NAVY)
    s["cell_bc"] = ParagraphStyle("cell_bc", parent=s["cell_b"], alignment=TA_CENTER)
    s["th"] = ParagraphStyle(
        "th", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=8.0, leading=10.0,
        textColor=colors.white, alignment=TA_CENTER,
    )
    s["cap"] = ParagraphStyle(
        "cap", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=7.8, leading=9.8,
        textColor=NAVY, alignment=TA_CENTER, spaceAfter=2,
    )
    return s


def module_banner(num_str, title_str, menu_hint, width):
    """Navy badge + module title bar with subtle underline."""
    data = [[
        Paragraph(f"<b>{num_str}</b>", ParagraphStyle("mb", fontName="Helvetica-Bold", fontSize=8.8, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph(f"<b>{title_str}</b>", ParagraphStyle("mt", fontName="Helvetica-Bold", fontSize=10.6, textColor=NAVY)),
        Paragraph(f"<i>{menu_hint}</i>", ParagraphStyle("mh", fontName="Helvetica-Oblique", fontSize=7.8, textColor=MUTED, alignment=TA_RIGHT)),
    ]]
    t = Table(data, colWidths=[22 * mm, width - 72 * mm, 50 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), BLUE),
        ("BACKGROUND", (1, 0), (2, 0), LIGHT_BLUE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (0, 0), 4),
        ("LEFTPADDING", (1, 0), (1, 0), 7),
        ("RIGHTPADDING", (2, 0), (2, 0), 6),
        ("LINEBELOW", (0, 0), (-1, 0), 1.1, BLUE),
    ]))
    return t


def callout_box(title, body_html, width, bg=LIGHT_BLUE, border=ACCENT_BLUE, title_color=NAVY):
    p = Paragraph(f"<font color='{title_color.hexval()}'><b>{title}</b></font><br/>{body_html}",
                  ParagraphStyle("cb", fontName="Helvetica", fontSize=8.3, leading=11.5, textColor=colors.HexColor("#1e293b")))
    t = Table([[p]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, border),
        ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def styled_table(headers, rows, col_widths, styles, highlight_row=None):
    data = [[Paragraph(h, styles["th"]) for h in headers]]
    for row in rows:
        data.append([
            Paragraph(str(c), styles["cell_c"] if isinstance(c, str) and not c.startswith("<b>") and len(c) < 26 else styles["cell"])
            for c in row
        ])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    ts = [
        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.45, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
    ]
    for r_idx in range(1, len(data)):
        if highlight_row is not None and r_idx == highlight_row:
            ts.append(("BACKGROUND", (0, r_idx), (-1, r_idx), LIGHT_GREEN))
        elif r_idx % 2 == 0:
            ts.append(("BACKGROUND", (0, r_idx), (-1, r_idx), ROW_ALT))
    t.setStyle(TableStyle(ts))
    return t


def make_workflow_drawing(width):
    """Clean vector diagram of the 9 Abaqus/CAE modules showing Static & Modal branches."""
    d = Drawing(width, 35 * mm)
    modules_top = [
        ("1. Part", "STEP V3"),
        ("2. Property", "Al 6010-T6"),
        ("3. Assembly", "SUPPORT + RPs"),
        ("4. Step", "Stat. / Mod."),
        ("5. Interaction", "Coupl. / Pack"),
    ]
    modules_bot = [
        ("6. Load", "CL + Charges"),
        ("7. Mesh", "C3D10 (12 mm)"),
        ("8. Job", "Check → Run"),
        ("9. Visual.", "IP & F1 > 50 Hz"),
    ]

    box_w = 31.5 * mm
    box_h = 12.2 * mm
    gap = 4.6 * mm
    x0 = (width - (5 * box_w + 4 * gap)) / 2.0
    y_top = 20.5 * mm

    for i, (t1, t2) in enumerate(modules_top):
        x = x0 + i * (box_w + gap)
        fill = NAVY if i < 3 else ACCENT_BLUE
        d.add(Rect(x, y_top, box_w, box_h, rx=2.5, ry=2.5, fillColor=fill, strokeColor=NAVY, strokeWidth=0.6))
        d.add(String(x + box_w / 2, y_top + 7.2 * mm, t1, fontName="Helvetica-Bold", fontSize=7.6, fillColor=colors.white, textAnchor="middle"))
        d.add(String(x + box_w / 2, y_top + 2.6 * mm, t2, fontName="Helvetica", fontSize=6.8, fillColor=colors.HexColor("#dbeafe"), textAnchor="middle"))
        if i < 4:
            ax = x + box_w + 0.6 * mm
            ay = y_top + box_h / 2
            d.add(Line(ax, ay, ax + gap - 2.2 * mm, ay, strokeColor=NAVY, strokeWidth=1.0))
            d.add(Polygon([ax + gap - 2.4 * mm, ay + 1.3 * mm, ax + gap - 0.6 * mm, ay, ax + gap - 2.4 * mm, ay - 1.3 * mm],
                          fillColor=NAVY, strokeColor=NAVY))

    # Connector from 5 down to 6
    x_bot0 = (width - (4 * box_w + 3 * gap)) / 2.0
    y_bot = 3.0 * mm
    d.add(Line(x0 + 4 * (box_w + gap) + box_w / 2, y_top, x0 + 4 * (box_w + gap) + box_w / 2, y_top - 2.6 * mm, strokeColor=NAVY, strokeWidth=0.9))
    d.add(Line(x0 + 4 * (box_w + gap) + box_w / 2, y_top - 2.6 * mm, x_bot0 + box_w / 2, y_top - 2.6 * mm, strokeColor=NAVY, strokeWidth=0.9))
    d.add(Line(x_bot0 + box_w / 2, y_top - 2.6 * mm, x_bot0 + box_w / 2, y_bot + box_h + 1.2 * mm, strokeColor=NAVY, strokeWidth=0.9))
    d.add(Polygon([x_bot0 + box_w / 2 - 1.3 * mm, y_bot + box_h + 1.8 * mm,
                   x_bot0 + box_w / 2 + 1.3 * mm, y_bot + box_h + 1.8 * mm,
                   x_bot0 + box_w / 2, y_bot + box_h + 0.2 * mm], fillColor=NAVY, strokeColor=NAVY))

    for i, (t1, t2) in enumerate(modules_bot):
        x = x_bot0 + i * (box_w + gap)
        fill = ACCENT_BLUE if i == 0 else (BLUE if i in (1, 2) else GREEN)
        d.add(Rect(x, y_bot, box_w, box_h, rx=2.5, ry=2.5, fillColor=fill, strokeColor=NAVY, strokeWidth=0.6))
        d.add(String(x + box_w / 2, y_bot + 7.2 * mm, t1, fontName="Helvetica-Bold", fontSize=7.6, fillColor=colors.white, textAnchor="middle"))
        d.add(String(x + box_w / 2, y_bot + 2.6 * mm, t2, fontName="Helvetica", fontSize=6.8, fillColor=colors.HexColor("#e2f3ea" if i == 3 else "#dbeafe"), textAnchor="middle"))
        if i < 3:
            ax = x + box_w + 0.6 * mm
            ay = y_bot + box_h / 2
            d.add(Line(ax, ay, ax + gap - 2.2 * mm, ay, strokeColor=NAVY, strokeWidth=1.0))
            d.add(Polygon([ax + gap - 2.4 * mm, ay + 1.3 * mm, ax + gap - 0.6 * mm, ay, ax + gap - 2.4 * mm, ay - 1.3 * mm],
                          fillColor=NAVY, strokeColor=NAVY))

    return d


def build_pdf():
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=18 * mm,
        bottomMargin=17 * mm,
        title="Projet M357 — Guide Détaillé Simulation Abaqus (Part à Job)",
        author="Équipe Projet M357",
    )
    W = A4[0] - 30 * mm  # 180 mm usable width
    st = build_styles()
    story = []

    # =========================================================================
    # PAGE 1 : COVER BANNER, OVERVIEW, WORKFLOW DIAGRAM, UNIT SYSTEM
    # =========================================================================
    banner_table = Table([[
        Paragraph(
            "<font size='8.5' color='#bfdbfe'><b>PROJET M357 • GUIDE MÉTHODOLOGIQUE ABAQUS/CAE 2024</b></font><br/><br/>"
            "<font size='16.5' color='#ffffff'><b>Guide Détaillé de Simulation par Éléments Finis</b></font><br/>"
            "<font size='12.0' color='#e0f2fe'><b>De Part à Job — Analyse Statique (4 cas ONU R100) &amp; Analyse Modale (Lanczos)</b></font><br/><br/>"
            "<font size='8.8' color='#dbeafe'>Modèle de référence : Support Batterie V3 (<i>Support_grille</i>, 1 600 × 1 575 × 130 mm) • Aluminium 6010-T6 • Pack 330 kg</font>",
            ParagraphStyle("bn", fontName="Helvetica", leading=15.0, alignment=TA_LEFT),
        )
    ]], colWidths=[W])
    banner_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(banner_table)
    story.append(Spacer(1, 5 * mm))

    story.append(Paragraph("<b>1. Objectif du guide &amp; exigences de dimensionnement</b>", st["h2"]))
    story.append(Paragraph(
        "Ce guide décrit pas à pas la mise en données complète sous <b>Abaqus/CAE 2024</b> (solveur <b>Abaqus/Standard</b>) "
        "du support de pack batterie <b>M357 V3</b>, depuis l'import de la géométrie CAO (<i>Part</i>) jusqu'au lancement des calculs (<i>Job</i>) "
        "et à la validation des résultats (<i>Visualization</i>). Il couvre simultanément les deux modèles du fichier consolidé "
        "<b>M357_Grille_130mm_Parois_Renforcees.cae</b> : le modèle <b>Statique</b> (<i>M357_Batterie_1450x1259</i>, 4 cas de charge) "
        "et le modèle <b>Modal</b> (<i>M357_Analyse_modale</i>, extraction Lanczos des 10 premiers modes propres).",
        st["body"],
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(callout_box(
        "Exigences du Cahier des Charges (ONU R100 / Projet M357 — Aluminium 6010-T6, Re = 362 MPa)",
        "• <b>Tenue statique (IP) :</b> n = R<sub>e</sub> / σ<sub>VM,max</sub> ≥ 1,5 &nbsp;⇔&nbsp; <b>σ<sub>VM,max</sub> ≤ σ<sub>adm</sub> = 362 / 1,5 = 241,3 MPa</b> (cas combiné Poids + 28g X + 15g Y).<br/>"
        "• <b>Tenue vibratoire :</b> première fréquence propre chargée (pack 330 kg) <b>F<sub>1</sub> &gt; 50,0 Hz</b> (hors bande ONU R100 Ann. 9A : 7–50 Hz).<br/>"
        "• <b>Rigidité &amp; convergence :</b> déplacement maximal <b>u<sub>max</sub> ≤ 3,0 mm</b> et écart de convergence maillage <b>ε &lt; 1,0 %</b>.",
        W, bg=LIGHT_GREEN, border=GREEN, title_color=GREEN,
    ))
    story.append(Spacer(1, 5 * mm))

    story.append(Paragraph("<b>2. Enchaînement complet des 9 modules Abaqus/CAE</b>", st["h2"]))
    story.append(make_workflow_drawing(W))
    story.append(Paragraph(
        "<i>Légende : bleu foncé = modules strictement identiques entre Statique et Modale ; bleu clair = modules adaptés selon le type d'analyse ; vert = validation finale.</i>",
        ParagraphStyle("leg", fontName="Helvetica-Oblique", fontSize=7.6, textColor=MUTED, alignment=TA_CENTER, spaceAfter=4),
    ))
    story.append(Spacer(1, 3 * mm))

    story.append(Paragraph("<b>3. Système d'unités cohérent (obligatoire sous Abaqus)</b>", st["h2"]))
    story.append(Paragraph(
        "Abaqus ne gère pas d'unités explicites : toutes les grandeurs saisies doivent appartenir à un système cohérent. "
        "La géométrie STEP étant exportée en <b>millimètres (mm)</b>, le projet utilise le système <b>mm – tonne – seconde – Newton – MPa</b> :",
        st["body"],
    ))
    story.append(styled_table(
        ["Grandeur physique", "Unité Abaqus", "Conversion usuelle", "Valeur utilisée dans M357 V3"],
        [
            ["<b>Longueur</b>", "mm", "1 m = 1 000 mm", "1 600 × 1 575 × 130 mm"],
            ["<b>Masse</b>", "tonne (t)", "1 kg = 10<super>-3</super> t", "Pack batterie = <b>0,33 t</b> (330 kg) ; Support = 45,50 kg"],
            ["<b>Masse volumique (ρ)</b>", "t/mm<super>3</super>", "2 700 kg/m<super>3</super> = 2,7×10<super>-9</super> t/mm<super>3</super>", "<b>2.7e-9</b> t/mm<super>3</super> (Al 6010-T6)"],
            ["<b>Inertie de rotation</b>", "t·mm<super>2</super>", "1 kg·m<super>2</super> = 1 000 t·mm<super>2</super>", "I11 = 44 375,2 ; I22 = 58 604,2 ; I33 = 101 408,0 t·mm<super>2</super>"],
            ["<b>Force / Raideur</b>", "N / N·mm<super>-1</super>", "1 kN = 1 000 N", "FZ = 3 237,3 N ; FX = 90 644,7 N ; K3 = 84 000 N/mm"],
            ["<b>Contrainte / Module E</b>", "MPa (N/mm<super>2</super>)", "1 GPa = 1 000 MPa", "E = <b>69 000 MPa</b> ; Re = <b>362 MPa</b> ; σ_adm = <b>241,3 MPa</b>"],
            ["<b>Temps / Fréquence</b>", "s / Hz (cycles/s)", "1 Hz = 1 s<super>-1</super>", "F1 = <b>58,00 Hz</b> (12 mm) / <b>58,58 Hz</b> (15 mm)"],
        ],
        [35 * mm, 27 * mm, 48 * mm, 70 * mm], st,
    ))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 2 : MODULES 1 (PART), 2 (PROPERTY), 3 (ASSEMBLY)
    # =========================================================================
    story.append(module_banner("MODULE 1", "Part — Importation et vérification de la géométrie", "File → Import → Part", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Importation STEP :</b> menu <i>File → Import → Part...</i>, sélectionner <b>V3_Renforcee_130mm_Support.step</b>, nommer la pièce <b>Support_grille</b>, type <i>3D / Deformable / Solid</i>.", st["bullet"]))
    story.append(Paragraph("• <b>Vérification topologique :</b> <i>Tools → Query → Geometry</i> — vérifier l'obtention d'un solide fermé unique (<b>1 cellule, 347 faces, 924 arêtes</b>), sans face libre ni erreur de couture.", st["bullet"]))
    story.append(Paragraph("• <b>Encombrement et masse :</b> boîte englobante exacte <b>X ∈ [-800 ; +800] mm</b> (1 600 mm), <b>Y ∈ [-787,5 ; +787,5] mm</b> (1 575 mm), <b>Z ∈ [-130 ; 0] mm</b> (130 mm). Parois G1–G5 = 3 mm, G6–G7 = 2 mm, rayons R = 12 mm sur 104 arêtes, 6 plaques internes 3,2 mm aux appuis B. Masse CAO : <b>45,50 kg</b>.", st["bullet"]))
    story.append(Paragraph("• <b>Ensembles géométriques utiles :</b> créer le set volumique <b>VOLUME</b> (toute la cellule) et les surfaces d'appui <b>PORTEE_B1..B6</b> (fixations châssis), <b>PORTEE_A1..A6</b> (attaches pack en Modale) et <b>BATTERIE_RECTANGLE_COTE</b> (empreinte supérieure 1 450 × 1 259 mm en Statique).", st["bullet"]))
    story.append(Spacer(1, 4 * mm))

    story.append(module_banner("MODULE 2", "Property — Matériau, section solide et raideurs vis M10", "Material / Section / Assign", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Création matériau :</b> <i>Material → Create...</i> → nom <b>Aluminium_6010_T6</b> (comportement linéaire élastique isotrope) :", st["bullet"]))
    story.append(styled_table(
        ["Onglet Abaqus", "Paramètre", "Valeur saisie", "Remarque d'ingénierie"],
        [
            ["<b>General → Density</b>", "Mass Density (ρ)", "<b>2.7e-9</b>", "Obligatoire pour l'analyse modale (2 700 kg/m<super>3</super>)"],
            ["<b>Mechanical → Elastic</b>", "Young's Modulus (E)", "<b>69000</b>", "MPa (69 GPa) — aluminium 6010-T6"],
            ["<b>Mechanical → Elastic</b>", "Poisson's Ratio (ν)", "<b>0.33</b>", "Sans unité"],
            ["<i>Post-traitement uniquement</i>", "Limite élastique R<sub>e</sub>", "<b>362 MPa</b>", "Donne σ_adm = 362 / 1,5 = 241,3 MPa (calcul linéaire)"],
        ],
        [42 * mm, 38 * mm, 26 * mm, 74 * mm], st,
    ))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Section solide :</b> <i>Section → Create...</i> → nom <b>Section_grille</b> (<i>Solid / Homogeneous</i>, matériau <b>Aluminium_6010_T6</b>), puis <i>Assign → Section</i> sur le set <b>VOLUME</b> de <b>Support_grille</b>.", st["bullet"]))
    story.append(Paragraph("• <b>Comportement connecteur (Modale uniquement) :</b> dans le module <i>Interaction → Connector Section → Create...</i>, créer <b>M10_elastique</b> (type <i>Translational : Cartesian</i>) avec élasticité linéaire équivalente des 12 vis M10 : <b>K1 = K2 = 32 307,7 N/mm</b> (cisaillement X/Y) et <b>K3 = 84 000 N/mm</b> (traction/compression axiale Z).", st["bullet"]))
    story.append(Spacer(1, 4 * mm))

    story.append(module_banner("MODULE 3", "Assembly — Instanciation et Reference Points (RP)", "Instance / Reference Point", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Instanciation :</b> <i>Instance → Create...</i> → sélectionner <b>Support_grille</b> en mode <b>Dependent (mesh on part)</b> et nommer l'instance <b>SUPPORT</b>. Le maillage sera ainsi défini sur la pièce et hérité directement par l'assemblage.", st["bullet"]))
    story.append(Paragraph("• <b>Création des Reference Points (<i>Tools → Reference Point</i>) :</b> les RPs diffèrent selon le modèle :", st["bullet"]))
    story.append(styled_table(
        ["Modèle", "Nom des RPs", "Coordonnées exactes (X, Y, Z) en mm", "Rôle dans la simulation"],
        [
            ["<b>Statique</b>", "<b>B1 à B6</b> (6 RPs)", "(-520, -720, -4) ; (0, -720, -4) ; (+520, -720, -4)<br/>(-520, +720, -4) ; (0, +720, -4) ; (+520, +720, -4)", "Points pilotes des 6 appuis châssis (couplages B1–B6 + blocage U1=U2=U3=0)"],
            ["<b>Modale</b>", "<b>CG_PACK</b> (1 RP)", "<b>(0,0 ; 0,0 ; +84,5025)</b>", "Centre de gravité du pack batterie 330 kg (porte masse + inerties)"],
            ["<b>Modale</b>", "<b>A1 à A6</b> (6 RPs)", "(±575 / 0 ; ±565 ; +0,1) côté pack<br/>et vis-à-vis à Z = 0,0 côté support", "Extrémités des 6 connecteurs élastiques M10 <b>VIS_A1..A6</b> (pack ↔ grille)"],
            ["<b>Modale</b>", "<b>BASE_B</b> (6 RPs)", "(±520 / 0 ; ±720 ; -4,0) côté châssis<br/>et vis-à-vis à Z = -3,9 côté support", "Base encastrée des 6 connecteurs M10 <b>VIS_B1..B6</b> (grille ↔ châssis)"],
        ],
        [20 * mm, 29 * mm, 66 * mm, 65 * mm], st,
    ))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 3 : MODULE 4 (STEP) + STATIC VS MODAL COMPARISON TABLE
    # =========================================================================
    story.append(module_banner("MODULE 4", "Step — Définition des étapes Statique & Modale", "Step → Create / Field Output", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("<b>A. Modèle Statique (M357_Batterie_1450x1259) — 4 Steps en Perturbation Linéaire</b>", st["h2"]))
    story.append(Paragraph(
        "Après le step par défaut <b>Initial</b>, créer <b>4 steps successifs</b> via <i>Step → Create... → Procedure type : Linear perturbation → Static, Linear perturbation</i> "
        "(option <b>nlgeom = NO</b>, solveur <b>Direct Sparse</b>). Le mode <i>Linear perturbation</i> permet de résoudre indépendamment les 4 cas de charge dans un seul job sans cumul involontaire d'un step à l'autre :",
        st["body"],
    ))
    story.append(styled_table(
        ["Ordre", "Nom exact du Step", "Type Abaqus", "Sollicitation ONU R100 modélisée", "Field Output (F-Output-1)"],
        [
            ["1", "<b>Poids</b>", "*Static (Perturbation)", "Poids propre du pack 330 kg (1g selon −Z)", "S (contraintes), U (déplacements), RF (réactions)"],
            ["2", "<b>Longitudinal_X_pos_28g</b>", "*Static (Perturbation)", "Choc longitudinal +28g selon +X + moment CdG", "S, U, RF (directions=YES)"],
            ["3", "<b>Transversal_Y_pos_15g</b>", "*Static (Perturbation)", "Choc transversal +15g selon +Y + moment CdG", "S, U, RF (directions=YES)"],
            ["4", "<b>Combine_Poids_X28g_Y15g</b>", "*Static (Perturbation)", "<b>Cas dimensionnant :</b> Poids + 28g X + 15g Y simultanés", "S, U, RF (History : PRESELECT)"],
        ],
        [12 * mm, 44 * mm, 33 * mm, 53 * mm, 38 * mm], st, highlight_row=4,
    ))
    story.append(Spacer(1, 3 * mm))

    story.append(Paragraph("<b>B. Modèle Modal (M357_Analyse_modale) — 1 Step Frequency (Lanczos)</b>", st["h2"]))
    story.append(Paragraph(
        "Après <b>Initial</b>, créer un unique step nommé <b>Modes</b> via <i>Step → Create... → Linear perturbation → Frequency</i> :",
        st["body"],
    ))
    story.append(Paragraph("• <b>Eigensolver :</b> <b>Lanczos</b> (<i>sim = NO</i>, <i>acoustic coupling = ON</i>), très robuste pour les grands modèles 3D C3D10.", st["bullet"]))
    story.append(Paragraph("• <b>Nombre de valeurs propres :</b> <b>10 modes</b> demandés (aucune coupure min/max de fréquence), normalisation <b>By Mass</b> (masse généralisée = 1,0).", st["bullet"]))
    story.append(Paragraph("• <b>Sorties :</b> Field Output <b>Deformees_modales</b> (<i>PRESELECT</i> sur les modes 1 à 10) ; Abaqus écrit automatiquement dans le fichier <b>.dat</b> les fréquences (Hz), facteurs de participation et <b>masses effectives modales</b> (indispensables pour vérifier l'identité du Mode 1).", st["bullet"]))
    story.append(Spacer(1, 4 * mm))

    story.append(Paragraph("<b>C. Tableau comparatif : Analyse Statique vs Analyse Modale</b>", st["h2"]))
    story.append(styled_table(
        ["Module Abaqus", "Commun aux deux analyses", "Spécifique Analyse Statique", "Spécifique Analyse Modale"],
        [
            ["<b>1. Part</b>", "Pièce <b>Support_grille</b> (STEP V3, 130 mm)", "Empreinte sup. <b>BATTERIE_RECTANGLE_COTE</b>", "Surfaces <b>PORTEE_A1..A6</b> + <b>PORTEE_B1..B6</b>"],
            ["<b>2. Property</b>", "<b>Aluminium_6010_T6</b> (E=69 000, ν=0,33, ρ=2,7e-9)", "Section solide <b>Section_grille</b> uniquement", "+ Connector section <b>M10_elastique</b> (K1,K2,K3)"],
            ["<b>3. Assembly</b>", "Instance dépendante <b>SUPPORT</b>", "6 RPs appuis <b>B1..B6</b> (Z = −4 mm)", "<b>CG_PACK</b> (+84,5 mm), <b>A1..A6</b>, <b>BASE_B</b>"],
            ["<b>4. Step</b>", "Linéaire (<i>nlgeom=NO, perturbation</i>)", "4 steps <b>*Static</b> (Poids, 28g X, 15g Y, Combiné)", "1 step <b>*Frequency</b> (Lanczos, 10 modes)"],
            ["<b>5. Interaction</b>", "Couplages distribuants UNIFORM sur B1..B6", "6 <b>Couplage_B1..B6</b> (support seul)", "<b>Pack_330kg</b> (masse+inerties), <b>Pack_rigide</b>, 12 <b>CONN3D2</b>, 12 couplages A &amp; B"],
            ["<b>6. Load / BC</b>", "Appuis définis dans <b>Initial</b>", "<b>Appui_B1..B6</b> (U1=U2=U3=0) + champs <b>Pressure / Surface traction</b> (4 cas)", "<b>Appuis_chassis_B_fixes</b> (<b>ENCASTRE</b> sur BASE_B) + <b>AUCUNE charge externe</b>"],
            ["<b>7. Mesh</b>", "Strictement identique : <b>C3D10</b> (dev=0,12, min=0,12), optimal <b>12 mm</b> (398 257 élém.)", "Même maillage C3D10", "Même maillage C3D10 (+ 12 éléments CONN3D2)"],
            ["<b>8. Job / Résultats</b>", "Direct Sparse / Lanczos, 4 CPUs, 70% RAM", "<b>σ_VM,max (IP)</b> ≤ 241,3 MPa, <b>u_max</b> ≤ 3,0 mm", "<b>F1</b> &gt; 50 Hz, direction Z &gt; 98 %, <b>M_eff,Z</b>"],
        ],
        [24 * mm, 48 * mm, 54 * mm, 54 * mm], st,
    ))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 4 : MODULES 5 (INTERACTION) & 6 (LOAD — BCs & LOADS)
    # =========================================================================
    story.append(module_banner("MODULE 5", "Interaction — Pack batterie 330 kg, couplages & vis M10", "Constraint / Special → Inertia", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("<b>1. Modèle Statique : couplages aux 6 fixations châssis</b>", st["h2"]))
    story.append(Paragraph(
        "• <i>Constraint → Create... → Coupling</i> : créer les 6 couplages <b>Couplage_B1</b> à <b>Couplage_B6</b> reliant chaque RP <b>B1..B6</b> "
        "à sa portée d'appui <b>PORTEE_B1..B6</b>. Type : <b>Continuum distributing</b>, pondération <b>UNIFORM</b>, DDL couplés : <b>U1, U2, U3</b> "
        "(évite un raidissement artificiel local autour des bossages).",
        st["bullet"],
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("<b>2. Modèle Modal : pack rigide 330 kg et liaisons boulonnées élastiques</b>", st["h2"]))
    story.append(Paragraph("• <b>Inertie du pack (<i>Special → Inertia → Create → Point mass/inertia</i>) :</b> sur le RP <b>CG_PACK (0 ; 0 ; +84,5025 mm)</b>, créer <b>Pack_330kg</b> avec <b>Mass = 0,33 t</b> (330 kg) et inerties principales <b>I11 = 44 375,2</b>, <b>I22 = 58 604,2</b>, <b>I33 = 101 408,0 t·mm<super>2</super></b> (produits d'inertie nuls).", st["bullet"]))
    story.append(Paragraph("• <b>Corps rigide (<i>Constraint → Rigid Body</i>) :</b> créer <b>Pack_rigide</b> reliant le RP <b>CG_PACK</b> aux 6 nœuds supérieurs <b>A1..A6</b> (Z = +0,1 mm) pour représenter la rigidité propre du carter batterie.", st["bullet"]))
    story.append(Paragraph("• <b>Connecteurs boulonnés M10 (<i>Wire Feature + Connector Assignment</i>) :</b> créer <b>12 éléments CONN3D2</b> avec la section <b>M10_elastique</b> (K1=K2=32 307,7 N/mm, K3=84 000 N/mm) : <b>VIS_A1..A6</b> (entre Z=0 et Z=+0,1 mm) et <b>VIS_B1..B6</b> (entre Z=-4,0 et Z=-3,9 mm).", st["bullet"]))
    story.append(Paragraph("• <b>Couplages distribuants A &amp; B :</b> créer les 12 couplages <b>Repartition_A1..A6</b> (sur <b>PORTEE_A1..A6</b>) et <b>Repartition_B1..B6</b> (sur <b>PORTEE_B1..B6</b>) en mode <i>Distributing / UNIFORM / U1, U2, U3</i>.", st["bullet"]))
    story.append(Spacer(1, 4.5 * mm))

    story.append(module_banner("MODULE 6", "Load — Conditions aux limites (CL) et chargements ONU R100", "BC → Create / Load → Create", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("<b>1. Conditions aux limites (définies dans le step Initial)</b>", st["h2"]))
    story.append(Paragraph("• <b>Statique :</b> <i>BC → Create... → Mechanical → Displacement/Rotation</i> — créer <b>Appui_B1</b> à <b>Appui_B6</b> sur les 6 RPs <b>B1..B6</b> avec <b>U1 = U2 = U3 = 0</b> (appuis rotulés en translation aux 6 fixations châssis).", st["bullet"]))
    story.append(Paragraph("• <b>Modale :</b> <i>BC → Create... → Symmetry/Antisymmetry/Encastre</i> — créer <b>Appuis_chassis_B_fixes</b> en mode <b>ENCASTRE</b> (U1=U2=U3=UR1=UR2=UR3=0) sur les 6 nœuds de base châssis <b>BASE_B</b> des connecteurs <b>VIS_B1..B6</b>.", st["bullet"]))
    story.append(Spacer(1, 2.5 * mm))

    story.append(Paragraph("<b>2. Chargements Statiques (surface d'empreinte BATTERIE_RECTANGLE_COTE)</b>", st["h2"]))
    story.append(Paragraph(
        "<i>Point méthodologique important :</i> le modèle statique n'utilise pas un simple <i>*DLOAD, GRAV</i> uniforme, mais des champs analytiques de "
        "<b>Pressure</b> et <b>Surface traction</b> appliqués sur <b>BATTERIE_RECTANGLE_COTE</b> (1 450 × 1 259 mm). Cette formulation restitue exactement "
        "les efforts d'inertie du pack de 330 kg <b>et les moments de renversement</b> dus à la hauteur du centre de gravité (Z = +84,5 mm) :",
        st["body"],
    ))
    story.append(styled_table(
        ["Step Statique", "Charge(s) Abaqus créées", "Type &amp; Amplitude / Champ analytique", "Effort résultant"],
        [
            ["<b>Poids</b><br/>(1g −Z)", "<b>Poids_pack</b>", "Pressure (champ <i>Densite_charge_batterie</i>)<br/>p = 0,004696 MPa", "F<sub>Z</sub> = −3 237,3 N"],
            ["<b>Longitudinal_<br/>X_pos_28g</b>", "<b>Effort_pack_Longitudinal_X_pos_28g</b><br/><b>Moment_pack_Longitudinal_X_pos_28g</b>", "Surface traction (+X) : 0,131486 MPa<br/>+ Pressure (<i>Champ_moment_Longitudinal_X_pos_28g</i>)", "F<sub>X</sub> = +90 644,7 N<br/>+ moment M<sub>Y</sub>"],
            ["<b>Transversal_<br/>Y_pos_15g</b>", "<b>Effort_pack_Transversal_Y_pos_15g</b><br/><b>Moment_pack_Transversal_Y_pos_15g</b>", "Surface traction (+Y) : 0,070439 MPa<br/>+ Pressure (<i>Champ_moment_Transversal_Y_pos_15g</i>)", "F<sub>Y</sub> = +48 559,6 N<br/>+ moment M<sub>X</sub>"],
            ["<b>Combine_Poids_<br/>X28g_Y15g</b>", "<b>Effort_XY_combine</b><br/><b>Pression_Z_combinee</b>", "Surface traction : 0,149165 MPa, dir (0,8815 ; 0,4722 ; 0)<br/>+ Pressure (<i>Champ_poids_et_moments_XY</i>)", "F<sub>X</sub> = +90 644 N<br/>F<sub>Y</sub> = +48 560 N<br/>F<sub>Z</sub> = −3 237 N"],
        ],
        [30 * mm, 50 * mm, 67 * mm, 33 * mm], st, highlight_row=4,
    ))
    story.append(Spacer(1, 3 * mm))
    story.append(callout_box(
        "Rappel fondamental — Analyse Modale (Vibrations Libres)",
        "Aucune charge externe (ni pression, ni traction, ni gravité) n'est appliquée dans le step <b>Modes</b> : "
        "le calcul aux valeurs propres résout <b>([K] − ω²[M]){Φ} = {0}</b> à partir de la seule raideur de la grille + vis M10 et de la masse (grille 45,5 kg + pack 330 kg).",
        W, bg=LIGHT_AMBER, border=AMBER, title_color=AMBER,
    ))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 5 : MODULES 7 (MESH) & 8 (JOB)
    # =========================================================================
    story.append(module_banner("MODULE 7", "Mesh — Choix C3D10, seeding et maillage optimal 12 mm", "Object: Part → Support_grille", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Contrôle et type d'élément :</b> passer le sélecteur sur <i>Object : Part (Support_grille)</i>. Via <i>Mesh → Controls</i>, choisir <b>Tet / Free</b>. Via <i>Mesh → Element Type...</i>, sélectionner <b>Standard / Quadratic / C3D10</b> (tétraèdre quadratique à 10 nœuds). Les éléments linéaires C3D4 sont à proscrire car ils présentent un blocage en cisaillement (<i>shear locking</i>) surestimant la rigidité et F<sub>1</sub>.", st["bullet"]))
    story.append(Paragraph("• <b>Paramètres de taille globale (<i>Seed → Part...</i>) :</b> régler <b>Approximate global size = 12,0 mm</b> (maillage optimal retenu), <b>Curvature control : deviationFactor = 0,12</b>, <b>minSizeFactor = 0,12</b>, <b>0 edge seed local</b>. Lancer <i>Mesh → Part</i> puis vérifier la qualité via <i>Mesh → Verify</i>.", st["bullet"]))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("<b>Justification par l'étude de convergence globale V3 (M357_V3_Convergence_Globale_4_Cas.cae) :</b>", st["body"]))
    story.append(styled_table(
        ["Cas", "Taille (mm)", "Nœuds SUPPORT", "Éléments C3D10", "F1 (Hz)", "ε_F1 (%)", "VM max IP (MPa)", "Verdict"],
        [
            ["Cas 1", "20", "419 317", "231 928", "59,791", "—", "148,97", "Trop grossier"],
            ["Cas 2 (réf. V3)", "15", "561 575", "303 924", "58,581", "2,02 %", "166,96", "Rapide (ε_F1 > 1 %)"],
            ["<b>Cas 3 (Optimal)</b>", "<b>12</b>", "<b>747 883</b>", "<b>398 257</b>", "<b>58,003</b>", "<b>0,99 %</b>", "<b>203,77</b>", "<b>OPTIMAL (ε_F1 &lt; 1 %)</b>"],
            ["Cas 4 (Fin)", "10", "951 297", "500 678", "57,705", "0,51 %", "218,22", "Validation (coût RAM ×4,2)"],
        ],
        [26 * mm, 16 * mm, 24 * mm, 24 * mm, 18 * mm, 16 * mm, 24 * mm, 32 * mm], st, highlight_row=3,
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph(
        "<i>Note RAM :</i> sur une station de 15,8 Go de RAM, un maillage global à 5 mm (&gt; 1,6 M C3D10, &gt; 10 M DDL) dépasse la capacité mémoire. "
        "Le maillage global <b>12 mm</b> constitue le compromis optimal : il atteint déjà le critère <b>&lt; 1 % sur F<sub>1</sub> (0,99 %)</b> et capture la zone critique au bossage B3.",
        st["body"],
    ))
    story.append(Spacer(1, 4.5 * mm))

    story.append(module_banner("MODULE 8", "Job — Création, paramétrage solveur et suivi d'exécution", "Job → Create / Manager", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Création des jobs :</b> <i>Job → Create...</i> — créer deux jobs distincts : <b>Renfort_4_Cas</b> (sur <i>M357_Batterie_1450x1259</i>) et <b>Renfort_Modes</b> (sur <i>M357_Analyse_modale</i>) ; ou <b>Cas3_12mm_Static</b> et <b>Cas3_12mm_Modal</b> dans le fichier de convergence.", st["bullet"]))
    story.append(Paragraph("• <b>Réglages mémoire &amp; parallélisation :</b> onglet <i>Parallelization</i> → cocher <b>Use multiple processors : 4 CPUs</b> (<i>Parallelization method : Domain, 4 domains</i>) ; onglet <i>Memory</i> → <b>70 %</b> de la RAM physique (sur 15,8 Go RAM, éviter de lancer deux jobs lourds en parallèle ; pour 10 mm Modal à 2,85 M DDL, basculer sur 1 CPU / mémoire virtuelle élevée si nécessaire) ; <i>Results format : ODB</i>.", st["bullet"]))
    story.append(Paragraph("• <b>Procédure recommandée (<i>Job Manager</i>) :</b>", st["bullet"]))
    story.append(Paragraph("&nbsp;&nbsp;&nbsp;1. <b>Write Input :</b> génère le fichier texte <b>.inp</b> pour archivage et contrôle.", st["bullet"]))
    story.append(Paragraph("&nbsp;&nbsp;&nbsp;2. <b>Data Check :</b> vérifie sans résoudre la syntaxe, le maillage, les couplages, les CL et la mémoire estimée.", st["bullet"]))
    story.append(Paragraph("&nbsp;&nbsp;&nbsp;3. <b>Submit → Monitor :</b> lance le calcul et suit en direct les onglets <i>Log</i>, <i>Warnings</i>, <i>Errors</i> et <i>Status</i>.", st["bullet"]))
    story.append(Spacer(1, 2 * mm))
    story.append(styled_table(
        ["Extension", "Rôle du fichier Abaqus", "Contrôles essentiels après calcul"],
        [
            ["<b>.inp</b>", "Fichier d'entrée texte complet (nœuds, C3D10, CL, steps)", "Vérifier *MATERIAL, *BOUNDARY, *FREQUENCY, *STEP"],
            ["<b>.dat</b>", "Rapport texte du préprocesseur et du solveur", "<b>0 ERROR</b>, table <i>EIGENVALUE OUTPUT</i>, <b>masses effectives</b>, temps CPU/Wall"],
            ["<b>.sta</b>", "Statut de convergence incrément par incrément", "Ligne finale <i>THE ANALYSIS HAS COMPLETED SUCCESSFULLY</i>"],
            ["<b>.msg</b>", "Messages détaillés du solveur (itérations, mémoire)", "Détecter les pivots négatifs, éléments distordus ou basculement hors-cœur"],
            ["<b>.odb</b>", "Base de résultats graphiques (Output Database)", "Ouverture dans le module <b>Visualization</b> (ou extraction Python <i>odbAccess</i>)"],
        ],
        [20 * mm, 66 * mm, 94 * mm], st,
    ))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 6 : MODULE 9 (VISUALIZATION & VALIDATION) + REAL V3 CAPTURES & CURVES
    # =========================================================================
    story.append(module_banner("MODULE 9", "Visualization & Validation — Lecture IP, marges et résultats V3", "Plot Contours / Result Options", W))
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph("• <b>Lecture statique (<i>S, Mises</i> et <i>U, Magnitude</i>) :</b> ouvrir <b>.odb</b>, sélectionner le step critique <b>Combine_Poids_X28g_Y15g</b> (dernier incrément), activer <i>Plot → Contours → On Deformed Shape</i> puis <i>Options → Contour → Limits → Show location (Max)</i>.", st["bullet"]))
    story.append(Paragraph("• <b>Distinction cruciale : Points d'Intégration (IP) vs Viewer Avg 75% :</b> Abaqus calcule les contraintes exactement aux <b>points d'intégration (IP)</b> de chaque tétraèdre C3D10. Par défaut, le Viewer extrapole aux nœuds et moyenne avec un seuil de 75 % (<i>Result → Options → Averaging</i>), ce qui peut amplifier artificiellement un pic sur une arête vive (ex. V3 à 15 mm : <b>166,96 MPa en IP</b> contre 227,82 MPa en Viewer Avg 75%). La validation ingénieur s'appuie sur la lecture <b>IP</b> (confirmée aussi à 12 mm : <b>203,77 MPa</b> et 10 mm : <b>218,22 MPa</b>).", st["bullet"]))
    story.append(Paragraph("• <b>Lecture modale (Mode 1) :</b> ouvrir l'ODB modal, sélectionner le step <b>Modes → Frame 1</b> (<i>U, Magnitude</i>), vérifier que la déformée est bien le mode global de <b>flexion Z</b> (&gt; 98 % d'énergie en Z, <b>M<sub>eff,Z</sub> = 0,3625</b> dans le <b>.dat</b>) et que <b>F<sub>1</sub> &gt; 50 Hz</b>.", st["bullet"]))
    story.append(Spacer(1, 2 * mm))

    story.append(callout_box(
        "Critères de validation V3 (Aluminium 6010-T6, Re = 362 MPa) — TOUS CONFORMES",
        "• <b>Statique :</b> n = R<sub>e</sub> / σ<sub>VM,max</sub> ≥ 1,5 &nbsp;⇔&nbsp; σ<sub>VM,max</sub> ≤ σ<sub>adm</sub> = 362 / 1,5 = <b>241,3 MPa</b> &nbsp;→&nbsp; V3 : <b>166,96 MPa</b> (15 mm, n=2,17) | <b>203,77 MPa</b> (12 mm, n=1,78) | <b>218,22 MPa</b> (10 mm, n=1,66) — <font color='#166534'><b>CONFORME</b></font><br/>"
        "• <b>Modal :</b> F<sub>1</sub> &gt; <b>50,0 Hz</b> &nbsp;→&nbsp; V3 : <b>58,58 Hz</b> (15 mm) | <b>58,00 Hz</b> (12 mm, +16,0 %) | <b>57,71 Hz</b> (10 mm, +15,4 %) — <font color='#166534'><b>CONFORME</b></font> &nbsp;|&nbsp; <b>Flèche :</b> u<sub>max</sub> = <b>1,60–1,62 mm</b> ≤ 3,0 mm (<font color='#166534'><b>CONFORME</b></font>)",
        W, bg=LIGHT_GREEN, border=GREEN, title_color=GREEN,
    ))
    story.append(Spacer(1, 3.5 * mm))

    # 2x2 grid of real V3 captures & convergence curves
    img_w = 87 * mm
    img_h_abaqus = 54.4 * mm   # 1600x1000 ratio = 1.6
    img_h_curve = 51.8 * mm    # ~10.5x6.25 ratio

    def make_img_cell(filename, caption, iw, ih):
        p = os.path.join(CAPTURES_DIR, filename)
        if not os.path.isfile(p):
            raise FileNotFoundError(f"Missing image: {p}")
        return [
            Paragraph(caption, st["cap"]),
            Image(p, width=iw, height=ih),
        ]

    grid_data = [
        [
            make_img_cell("V3_VonMises_Combine.png", "V3 — Contrainte de Von Mises (cas combiné : 167,0 MPa IP)", img_w, img_h_abaqus),
            make_img_cell("V3_Mode1_F1.png", "V3 — Mode propre 1 (flexion Z : F1 = 58,58 Hz > 50 Hz)", img_w, img_h_abaqus),
        ],
        [
            make_img_cell("Courbe_1_Convergence_F1_Hz.png", "Convergence globale V3 — Fréquence propre F1 (seuil 50 Hz)", img_w, img_h_curve),
            make_img_cell("Courbe_2_Convergence_VonMises_MPa.png", "Convergence globale V3 — Von Mises IP (σ_adm = 241,3 MPa)", img_w, img_h_curve),
        ],
    ]
    img_table = Table(grid_data, colWidths=[90 * mm, 90 * mm])
    img_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BOX", (0, 0), (0, 0), 0.5, BORDER),
        ("BOX", (1, 0), (1, 0), 0.5, BORDER),
        ("BOX", (0, 1), (0, 1), 0.5, BORDER),
        ("BOX", (1, 1), (1, 1), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 1.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1.5),
    ]))
    story.append(img_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"[OK] Generated {OUT_PDF} ({os.path.getsize(OUT_PDF):,} bytes)")


if __name__ == "__main__":
    build_pdf()
