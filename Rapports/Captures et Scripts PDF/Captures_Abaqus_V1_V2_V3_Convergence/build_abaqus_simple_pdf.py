#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_abaqus_simple_pdf.py
Generates the ultra-clear, airy, jargon-free 2-page A4 Portrait French PDF:
  c:/Users/farid/Desktop/PROJET SUPPORT/Rapports/M357_Guide_Simple_Abaqus_Part_a_Job.pdf
"""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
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
OUT_PDF = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\M357_Guide_Simple_Abaqus_Part_a_Job.pdf"

NAVY = colors.HexColor("#14365d")
BLUE = colors.HexColor("#1f4e79")
SOFT_BLUE = colors.HexColor("#eff6ff")
TEAL = colors.HexColor("#0f766e")
GREEN = colors.HexColor("#166534")
LIGHT_GREEN = colors.HexColor("#eaf7ef")
BORDER = colors.HexColor("#cbd5e1")
SLATE = colors.HexColor("#1e293b")
MUTED = colors.HexColor("#64748b")
ROW_ALT = colors.HexColor("#f8fafc")


class SimpleCanvas(canvas.Canvas):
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
            self._draw_footer(total)
            super().showPage()
        super().save()

    def _draw_footer(self, total):
        w, _ = A4
        self.saveState()
        self.setStrokeColor(BORDER)
        self.setLineWidth(0.7)
        self.line(16 * mm, 13 * mm, w - 16 * mm, 13 * mm)
        self.setFont("Helvetica", 8.0)
        self.setFillColor(MUTED)
        self.drawString(16 * mm, 9.0 * mm, "Projet M357 — Support Batterie V3 (Al 6010-T6, pack 330 kg) • Guide simplifié Abaqus")
        self.setFont("Helvetica-Bold", 8.2)
        self.setFillColor(NAVY)
        self.drawRightString(w - 16 * mm, 9.0 * mm, f"Page {self._pageNumber} / {total}")
        self.restoreState()


def build_pdf():
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=15 * mm,
        bottomMargin=16 * mm,
        title="Projet M357 — Guide Simple Abaqus (Part à Job)",
        author="Équipe Projet M357",
    )
    W = A4[0] - 32 * mm  # 178 mm usable width
    base = getSampleStyleSheet()

    p_h2 = ParagraphStyle(
        "h2", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=11.0, leading=14.0,
        textColor=NAVY, spaceBefore=5, spaceAfter=4,
    )
    p_step_num = ParagraphStyle(
        "snum", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=11.5, leading=13.0,
        textColor=colors.white, alignment=TA_CENTER,
    )
    p_step_title = ParagraphStyle(
        "stitle", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=9.6, leading=12.0,
        textColor=NAVY,
    )
    p_step_body = ParagraphStyle(
        "sbody", parent=base["Normal"],
        fontName="Helvetica", fontSize=8.8, leading=12.2,
        textColor=SLATE,
    )
    p_th = ParagraphStyle(
        "th", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=8.8, leading=11.0,
        textColor=colors.white, alignment=TA_CENTER,
    )
    p_td = ParagraphStyle(
        "td", parent=base["Normal"],
        fontName="Helvetica", fontSize=8.6, leading=11.5,
        textColor=SLATE, alignment=TA_LEFT,
    )
    p_td_b = ParagraphStyle("tdb", parent=p_td, fontName="Helvetica-Bold", textColor=NAVY)
    p_cap = ParagraphStyle(
        "cap", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=8.3, leading=10.5,
        textColor=NAVY, alignment=TA_CENTER, spaceAfter=2,
    )

    story = []

    # =========================================================================
    # PAGE 1 : 9 SIMPLE STEPS (PART -> JOB -> VISUALIZATION)
    # =========================================================================
    banner1 = Table([[
        Paragraph(
            "<font size='8.5' color='#bfdbfe'><b>PROJET M357 • GUIDE SIMPLIFIÉ POUR SOUTENANCE</b></font><br/><br/>"
            "<font size='15.0' color='#ffffff'><b>Comment faire la simulation Abaqus (de Part à Job)</b></font><br/>"
            "<font size='10.5' color='#e0f2fe'><b>Les 9 étapes essentielles — Support Batterie V3 (Statique &amp; Modale)</b></font>",
            ParagraphStyle("b1", fontName="Helvetica", leading=14.5),
        )
    ]], colWidths=[W])
    banner1.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
    ]))
    story.append(banner1)
    story.append(Spacer(1, 3.5 * mm))

    story.append(Paragraph(
        "Dans Abaqus, on avance toujours dans l'ordre des <b>9 modules</b>. Les étapes communes préparent la pièce ; "
        "les étapes en <font color='#1f4e79'><b>bleu (Statique)</b></font> et en <font color='#0f766e'><b>vert (Modale)</b></font> "
        "indiquent simplement ce qui change entre le calcul de résistance et le calcul de vibration.",
        ParagraphStyle("intro", fontName="Helvetica", fontSize=8.9, leading=12.4, textColor=SLATE, spaceAfter=4),
    ))

    steps = [
        ("1", "Part — Importer la pièce 3D",
         "Importer le modèle 3D du support V3 (<b>1 600 × 1 575 × 130 mm</b>, masse <b>45,5 kg</b>) et vérifier que le volume solide est bien fermé."),
        ("2", "Property — Choisir le matériau",
         "Définir l'<b>Aluminium 6010-T6</b> (E = <b>69 000 MPa</b>, ν = <b>0,33</b>, ρ = <b>2 700 kg/m³</b>, limite élastique R<sub>e</sub> = <b>362 MPa</b>) et l'affecter à toute la grille."),
        ("3", "Assembly — Placer la pièce et les points d'attache",
         "Positionner le support et créer les points de référence des fixations : <b>B1 à B6</b> (vers le châssis) ; en modal, ajouter <b>A1 à A6</b> et le <b>centre de gravité</b> de la batterie."),
        ("4", "Step — Choisir le type de calcul",
         "<font color='#1f4e79'><b>• Statique :</b></font> 4 cas de charge (poids <b>1g</b>, choc avant <b>28g</b>, choc latéral <b>15g</b>, cas combiné).<br/>"
         "<font color='#0f766e'><b>• Modale :</b></font> recherche des <b>10 premières fréquences propres</b> (méthode Lanczos)."),
        ("5", "Interaction — Relier le support, les vis et la batterie",
         "<font color='#1f4e79'><b>• Statique :</b></font> répartir les appuis sur les 6 zones de fixation <b>B1 à B6</b>.<br/>"
         "<font color='#0f766e'><b>• Modale :</b></font> ajouter la masse de la batterie (<b>330 kg</b>) au centre de gravité, reliée par les vis M10 sur <b>A1–A6</b> et <b>B1–B6</b>."),
        ("6", "Load — Appliquer les blocages et les forces",
         "<font color='#1f4e79'><b>• Statique :</b></font> bloquer le support sur <b>B1–B6</b> et appliquer les efforts de la batterie (<b>1g / 28g / 15g</b>).<br/>"
         "<font color='#0f766e'><b>• Modale :</b></font> encastrer <b>B1–B6</b> et <b>n'appliquer aucune force externe</b> (vibrations libres)."),
        ("7", "Mesh — Découper la pièce en petits éléments",
         "Mailler la grille en tétraèdres quadratiques <b>C3D10</b> avec la taille optimale de <b>12 mm</b> (<b>398 257 éléments</b>, précision validée à <b>&lt; 1 %</b> par l'étude de convergence)."),
        ("8", "Job — Vérifier et lancer le calcul",
         "Créer les deux jobs (<b>Statique</b> et <b>Modal</b>), contrôler le modèle (<i>Data Check</i>), lancer la résolution (<i>Submit</i>) et suivre l'avancement (<i>Monitor</i>)."),
        ("9", "Visualization — Lire et valider les résultats",
         "<font color='#1f4e79'><b>• Statique :</b></font> lire la contrainte maximale <b>Von Mises (IP)</b> et la flèche maximale.<br/>"
         "<font color='#0f766e'><b>• Modale :</b></font> lire la <b>1<sup>re</sup> fréquence propre F<sub>1</sub></b> et vérifier le mouvement de flexion verticale (Z)."),
    ]

    for num, title, desc in steps:
        badge_bg = BLUE if num in ("4", "5", "6", "9") else NAVY
        card_bg = SOFT_BLUE if num in ("4", "5", "6", "9") else colors.white
        row = [[
            Paragraph(num, p_step_num),
            Paragraph(f"<b>{title}</b><br/>{desc}", p_step_body),
        ]]
        t = Table(row, colWidths=[11 * mm, W - 11 * mm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, 0), badge_bg),
            ("BACKGROUND", (1, 0), (1, 0), card_bg),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
            ("TOPPADDING", (0, 0), (-1, -1), 4.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
            ("LEFTPADDING", (0, 0), (0, 0), 2),
            ("RIGHTPADDING", (0, 0), (0, 0), 2),
            ("LEFTPADDING", (1, 0), (1, 0), 8),
            ("RIGHTPADDING", (1, 0), (1, 0), 8),
        ]))
        story.append(t)
        story.append(Spacer(1, 2.6 * mm))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 2 : STATIQUE VS MODALE AT A GLANCE & V3 VALIDATION
    # =========================================================================
    banner2 = Table([[
        Paragraph(
            "<font size='13.5' color='#ffffff'><b>Statique vs Modale en un coup d'œil &amp; Validation de la V3</b></font><br/>"
            "<font size='9.2' color='#dbeafe'>Comparaison directe des deux simulations, formule de sécurité et résultats finaux sur la grille V3</font>",
            ParagraphStyle("b2", fontName="Helvetica", leading=13.5),
        )
    ]], colWidths=[W])
    banner2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
    ]))
    story.append(banner2)
    story.append(Spacer(1, 4.5 * mm))

    # 1. Simple 5-row comparison table
    story.append(Paragraph("1. Comparaison simple : Statique vs Modale", p_h2))
    comp_data = [
        [Paragraph("Question", p_th), Paragraph("Analyse Statique (Résistance)", p_th), Paragraph("Analyse Modale (Vibrations)", p_th)],
        [Paragraph("<b>But du calcul</b>", p_td_b), Paragraph("Vérifier que le support ne se déforme pas trop et ne casse pas sous choc.", p_td), Paragraph("Vérifier que le support ne rentre pas en résonance sous les vibrations route.", p_td)],
        [Paragraph("<b>Batterie 330 kg</b>", p_td_b), Paragraph("Remplacée par ses efforts (poids + chocs) sur la face supérieure.", p_td), Paragraph("Modélisée par une masse de <b>330 kg</b> au centre de gravité reliée aux vis M10.", p_td)],
        [Paragraph("<b>Forces appliquées</b>", p_td_b), Paragraph("<b>1g</b> (poids), <b>28g</b> (avant), <b>15g</b> (latéral) et cas combiné.", p_td), Paragraph("<b>Aucune force externe</b> (calcul en vibrations libres uniquement).", p_td)],
        [Paragraph("<b>Résultat principal</b>", p_td_b), Paragraph("Contrainte max <b>Von Mises (IP)</b> et déplacement max <b>u<sub>max</sub></b>.", p_td), Paragraph("<b>1<sup>re</sup> fréquence propre F<sub>1</sub></b> (mode de flexion verticale Z).", p_td)],
        [Paragraph("<b>Critère à respecter</b>", p_td_b), Paragraph("<b>σ<sub>VM,max</sub> ≤ 241,3 MPa</b> (n ≥ 1,5) et <b>u<sub>max</sub> ≤ 3,0 mm</b>.", p_td), Paragraph("<b>F<sub>1</sub> &gt; 50,0 Hz</b> (hors bande de vibration ONU R100).", p_td)],
    ]
    comp_tbl = Table(comp_data, colWidths=[34 * mm, 72 * mm, 72 * mm])
    comp_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), NAVY),
        ("BACKGROUND", (1, 0), (1, 0), BLUE),
        ("BACKGROUND", (2, 0), (2, 0), TEAL),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("BACKGROUND", (0, 2), (-1, 2), ROW_ALT),
        ("BACKGROUND", (0, 4), (-1, 4), ROW_ALT),
    ]))
    story.append(comp_tbl)
    story.append(Spacer(1, 5 * mm))

    # 2. Clean formula box + IP note
    story.append(Paragraph("2. Formule de sécurité statique (Aluminium 6010-T6)", p_h2))
    formula_box = Table([[
        Paragraph(
            "<font size='10.2' color='#14365d'><b>n = R<sub>e</sub> / σ<sub>VM,max</sub> ≥ 1,5 &nbsp;&nbsp;⇔&nbsp;&nbsp; σ<sub>adm</sub> = 362 / 1,5 = 241,3 MPa</b></font><br/><br/>"
            "<font size='8.6' color='#334155'><b>Pourquoi lire la valeur IP (points d'intégration) ?</b> C'est la vraie contrainte calculée par Abaqus "
            "au cœur de chaque élément, sans amplification artificielle liée à l'extrapolation visuelle sur les arêtes vives.</font>",
            ParagraphStyle("fbox", fontName="Helvetica", leading=12.5, alignment=TA_CENTER),
        )
    ]], colWidths=[W])
    formula_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SOFT_BLUE),
        ("BOX", (0, 0), (-1, -1), 1.0, BLUE),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(formula_box)
    story.append(Spacer(1, 5 * mm))

    # 3. Side-by-side V3 captures
    story.append(Paragraph("3. Aperçu visuel des résultats sur la version finale V3", p_h2))
    img_w = 85 * mm
    img_h = 53.1 * mm
    img_grid = Table([[
        [
            Paragraph("Statique (cas combiné) : σ<sub>VM,max</sub> = 167,0 MPa (15 mm) / 203,8 MPa (12 mm)", p_cap),
            Image(os.path.join(CAPTURES_DIR, "V3_VonMises_Combine.png"), width=img_w, height=img_h),
        ],
        [
            Paragraph("Modale (Mode 1 — flexion Z) : F<sub>1</sub> = 58,58 Hz (15 mm) / 58,00 Hz (12 mm)", p_cap),
            Image(os.path.join(CAPTURES_DIR, "V3_Mode1_F1.png"), width=img_w, height=img_h),
        ],
    ]], colWidths=[W / 2.0, W / 2.0])
    img_grid.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BOX", (0, 0), (0, 0), 0.6, BORDER),
        ("BOX", (1, 0), (1, 0), 0.6, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
    ]))
    story.append(img_grid)
    story.append(Spacer(1, 6 * mm))

    # 4. Big green summary verdict box
    verdict_header = Paragraph(
        "<font size='11.5' color='#ffffff'><b>VERDICT FINAL — V3 (maillage optimal 12 mm) : 100 % CONFORME</b></font>",
        ParagraphStyle("vh", fontName="Helvetica-Bold", alignment=TA_CENTER, leading=14),
    )
    kpi_style = ParagraphStyle("kpi", fontName="Helvetica", fontSize=8.8, leading=12.0, textColor=GREEN, alignment=TA_CENTER)
    verdict_tbl = Table([
        [verdict_header, "", "", ""],
        [
            Paragraph("<b>Fréquence F<sub>1</sub></b><br/><b>58,00 Hz</b><br/>(&gt; 50 Hz : +16 %)", kpi_style),
            Paragraph("<b>Contrainte (IP)</b><br/><b>203,8 MPa</b><br/>(&lt; 241,3 MPa)", kpi_style),
            Paragraph("<b>Sécurité n</b><br/><b>n = 1,78</b><br/>(≥ 1,50 requis)", kpi_style),
            Paragraph("<b>Déplacement</b><br/><b>1,60 mm</b><br/>(≤ 3,0 mm)", kpi_style),
        ],
    ], colWidths=[W / 4.0] * 4)
    verdict_tbl.setStyle(TableStyle([
        ("SPAN", (0, 0), (3, 0)),
        ("BACKGROUND", (0, 0), (3, 0), GREEN),
        ("BACKGROUND", (0, 1), (3, 1), LIGHT_GREEN),
        ("BOX", (0, 0), (-1, -1), 1.2, GREEN),
        ("LINEBEFORE", (1, 1), (3, 1), 0.6, colors.HexColor("#86efac")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (3, 0), 7),
        ("BOTTOMPADDING", (0, 0), (3, 0), 7),
        ("TOPPADDING", (0, 1), (3, 1), 7),
        ("BOTTOMPADDING", (0, 1), (3, 1), 7),
    ]))
    story.append(verdict_tbl)

    doc.build(story, canvasmaker=SimpleCanvas)
    print(f"[OK] Generated {OUT_PDF} ({os.path.getsize(OUT_PDF):,} bytes)")


if __name__ == "__main__":
    build_pdf()
