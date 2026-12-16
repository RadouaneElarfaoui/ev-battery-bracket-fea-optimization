#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_g1_g7_comparison_pdf.py
Generates the 2-page A4 Landscape French PDF summarizing key parameters,
V1->V2->V3->V4 evolutions, and the complete G1-G7 + performance comparison table:
  c:/Users/farid/Desktop/PROJET SUPPORT/Rapports/M357_Synthese_Parametres_et_Groupes_G1_G7_V1_V2_V3_V4.pdf
"""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUT_PDF = r"c:\Users\farid\Desktop\PROJET SUPPORT\Rapports\M357_Synthese_Parametres_et_Groupes_G1_G7_V1_V2_V3_V4.pdf"

NAVY = colors.HexColor("#14365d")
BLUE = colors.HexColor("#1f4e79")
SOFT_BLUE = colors.HexColor("#edf4fb")
TEAL = colors.HexColor("#0f5c5c")
SOFT_TEAL = colors.HexColor("#e9f7f5")
GREEN = colors.HexColor("#166534")
LIGHT_GREEN = colors.HexColor("#e6f6ec")
AMBER = colors.HexColor("#92400e")
LIGHT_AMBER = colors.HexColor("#fef3c7")
RED = colors.HexColor("#9b1c1c")
LIGHT_RED = colors.HexColor("#fde8e8")
SLATE = colors.HexColor("#1e293b")
MUTED = colors.HexColor("#64748b")
BORDER = colors.HexColor("#cbd5e1")
ROW_ALT = colors.HexColor("#f8fafc")


class LandscapeCanvas(canvas.Canvas):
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
        w, _ = landscape(A4)
        self.saveState()
        self.setStrokeColor(BORDER)
        self.setLineWidth(0.7)
        self.line(12 * mm, 11.0 * mm, w - 12 * mm, 11.0 * mm)
        self.setFont("Helvetica", 7.6)
        self.setFillColor(MUTED)
        self.drawString(
            12 * mm, 7.5 * mm,
            "Projet M357 — Support Batterie EV (Al 6010-T6, pack 330 kg) • Sections b × h × e en mm • Contraintes IP (cas combiné ONU R100)"
        )
        self.setFont("Helvetica-Bold", 8.0)
        self.setFillColor(NAVY)
        self.drawRightString(w - 12 * mm, 7.5 * mm, f"Page {self._pageNumber} / {total}")
        self.restoreState()


def build_pdf():
    page_size = landscape(A4)
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=page_size,
        leftMargin=12 * mm,
        rightMargin=12 * mm,
        topMargin=10 * mm,
        bottomMargin=13.5 * mm,
        title="Projet M357 — Synthèse Paramètres et Groupes G1-G7 (V1 à V4)",
        author="Équipe Projet M357",
    )
    W = page_size[0] - 24 * mm  # 273 mm usable width
    base = getSampleStyleSheet()

    p_h2 = ParagraphStyle(
        "h2", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=10.5, leading=13.0,
        textColor=NAVY, spaceBefore=3, spaceAfter=4,
    )
    p_th = ParagraphStyle(
        "th", parent=base["Normal"],
        fontName="Helvetica-Bold", fontSize=7.8, leading=9.6,
        textColor=colors.white, alignment=TA_CENTER,
    )
    p_td = ParagraphStyle(
        "td", parent=base["Normal"],
        fontName="Helvetica", fontSize=7.4, leading=9.5,
        textColor=SLATE, alignment=TA_CENTER,
    )
    p_td_l = ParagraphStyle("tdl", parent=p_td, alignment=TA_LEFT)
    p_td_b = ParagraphStyle("tdb", parent=p_td_l, fontName="Helvetica-Bold", textColor=NAVY)

    story = []

    # =========================================================================
    # PAGE 1 : KEY INVARIANT PARAMETERS & 3 EVOLUTION CARDS (V1->V2->V3->V4)
    # =========================================================================
    banner1 = Table([[
        Paragraph(
            "<font size='13.8' color='#ffffff'><b>Support Batterie EV (M357) — Paramètres Clés, Évolutions &amp; Dimensions des Groupes G1–G7 (V1 à V4)</b></font><br/>"
            "<font size='8.8' color='#dbeafe'>Synthèse exécutive des hypothèses invariantes, des 3 étapes d'amélioration géométrique et du comparatif complet V1 / V2 / V3 / V4</font>",
            ParagraphStyle("b1", fontName="Helvetica", leading=13.8),
        )
    ]], colWidths=[W])
    banner1.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(banner1)
    story.append(Spacer(1, 4.5 * mm))

    # 4 invariant parameter cards
    story.append(Paragraph("1. Paramètres invariants du projet (identiques sur V1, V2, V3 et V4)", p_h2))
    p_inv = ParagraphStyle("inv", fontName="Helvetica", fontSize=8.0, leading=11.0, textColor=SLATE, alignment=TA_LEFT)
    inv_cw = (W - 9 * mm) / 4.0
    inv_tbl = Table([[
        Paragraph("<font color='#1f4e79'><b>1. Matériau — Al 6010-T6</b></font><br/>• Module d'Young : <b>E = 69 000 MPa</b><br/>• Poisson : <b>ν = 0,33</b> | ρ = <b>2 700 kg/m³</b><br/>• Limite élastique : <b>R<sub>e</sub> = 362 MPa</b>", p_inv),
        "",
        Paragraph("<font color='#1f4e79'><b>2. Pack &amp; Fixations</b></font><br/>• Pack batterie : <b>330 kg</b> (CdG Z = +84,5 mm)<br/>• <b>6 attaches pack A</b> (Ø 11 mm)<br/>• <b>6 appuis châssis B</b> (Ø 11 / Ø 44 mm, M10)", p_inv),
        "",
        Paragraph("<font color='#1f4e79'><b>3. Chargements ONU R100</b></font><br/>• <b>1g Z</b> (poids : −3,24 kN)<br/>• <b>+28g X</b> (+90,6 kN) &amp; <b>+15g Y</b> (+48,6 kN)<br/>• <b>Cas Combiné</b> + moments de renversement", p_inv),
        "",
        Paragraph("<font color='#166534'><b>4. Critères d'acceptation</b></font><br/>• Fréquence propre : <b>F<sub>1</sub> &gt; 50,0 Hz</b><br/>• Contrainte IP : <b>σ<sub>VM</sub> ≤ 241,3 MPa</b> (n ≥ 1,5)<br/>• Déform. <b>ε ≤ 0,350 %</b> | Flèche <b>u ≤ 3,0 mm</b>", p_inv),
    ]], colWidths=[inv_cw, 3 * mm, inv_cw, 3 * mm, inv_cw, 3 * mm, inv_cw])
    inv_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), SOFT_BLUE),
        ("BOX", (0, 0), (0, 0), 0.7, BLUE),
        ("BACKGROUND", (2, 0), (2, 0), SOFT_BLUE),
        ("BOX", (2, 0), (2, 0), 0.7, BLUE),
        ("BACKGROUND", (4, 0), (4, 0), SOFT_BLUE),
        ("BOX", (4, 0), (4, 0), 0.7, BLUE),
        ("BACKGROUND", (6, 0), (6, 0), LIGHT_GREEN),
        ("BOX", (6, 0), (6, 0), 0.7, GREEN),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(inv_tbl)
    story.append(Spacer(1, 5.5 * mm))

    # 3 crisp evolution cards side by side
    story.append(Paragraph("2. Les trois étapes d'évolution de la conception (V1 → V2 → V3 → V4)", p_h2))
    card_w = (W - 8 * mm) / 3.0
    p_card_h = ParagraphStyle("ch", fontName="Helvetica-Bold", fontSize=9.3, leading=11.5, textColor=colors.white, alignment=TA_LEFT)
    p_card_b = ParagraphStyle("cb", fontName="Helvetica", fontSize=8.2, leading=11.8, textColor=SLATE, alignment=TA_LEFT)

    def make_evo_card(header_txt, body_html, hdr_bg, body_bg, border_c):
        t = Table([
            [Paragraph(header_txt, p_card_h)],
            [Paragraph(body_html, p_card_b)],
        ], colWidths=[card_w])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, 0), hdr_bg),
            ("BACKGROUND", (0, 1), (0, 1), body_bg),
            ("BOX", (0, 0), (-1, -1), 1.0, border_c),
            ("TOPPADDING", (0, 0), (0, 0), 6),
            ("BOTTOMPADDING", (0, 0), (0, 0), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 1), (0, 1), 7),
            ("BOTTOMPADDING", (0, 1), (0, 1), 7),
        ]))
        return t

    c1 = make_evo_card(
        "ÉTAPE 1 : V1 (55 mm) → V2 (130 mm allégée)",
        "<b>Objectif :</b> dépasser 50 Hz et alléger la grille.<br/><br/>"
        "• <b>Hauteur doublée :</b> hors tout 55 → <b>130 mm</b> (+75 mm) ; profilés 48 → <b>84 à 120 mm</b>.<br/>"
        "• <b>Parois affinées :</b> 3–4 mm → <b>1,89 à 2,20 mm</b> ; largeurs G3/G4/G7 réduites de 4–8 mm.<br/>"
        "• <b>Ajouts :</b> 6 plaques internes <b>3,2 mm</b> (appuis B) + congés locaux <b>R = 4,5 / 6 mm</b> (24 arêtes).<br/><br/>"
        "<b>Impact mécanique :</b><br/>"
        "• Masse <b>−15,2 %</b> (40,41 → <b>34,25 kg</b>), flèche <b>−45 %</b> (3,36 → 1,85 mm), F<sub>1</sub> <b>39,05 → 51,84 Hz</b>.<br/>"
        "• <font color='#92400e'><b>Limite :</b></font> contrainte IP très proche du seuil (<b>238,4 MPa</b>, n = 1,52).",
        BLUE, SOFT_BLUE, BLUE,
    )
    c2 = make_evo_card(
        "ÉTAPE 2 : V2 (130 mm) → V3 (130 mm renforcée)",
        "<b>Objectif :</b> supprimer les surcontraintes et sécuriser F<sub>1</sub>.<br/><br/>"
        "• <b>Enveloppe conservée :</b> 1 600 × 1 575 × 130 mm, 6 A / 6 B et 6 plaques internes B (3,2 mm).<br/>"
        "• <b>Parois renforcées :</b> G1–G5 portées à <b>3,0 mm</b> (+0,8 à +1,0 mm) ; G6–G7 portées à <b>2,0 mm</b>.<br/>"
        "• <b>Congés généralisés :</b> rayons <b>R = 12 mm</b> sur <b>104 arêtes</b> (vs 24 en V2, incl. G1/G3).<br/><br/>"
        "<b>Impact mécanique :</b><br/>"
        "• Contrainte IP <b>−30 %</b> à 15 mm (<b>167,0 MPa</b>, n = 2,17 ; <b>203,8 MPa</b> à 12 mm, n = 1,78).<br/>"
        "• F<sub>1</sub> portée à <b>58,00–58,58 Hz</b> (+16 à +17 % vs 50 Hz) | Masse : <b>45,50 kg</b> (<b>MEILLEUR COMPROMIS</b>).",
        GREEN, LIGHT_GREEN, GREEN,
    )
    c3 = make_evo_card(
        "ÉTAPE 3 : V3 (130 mm) → V4 (130 mm massive)",
        "<b>Objectif :</b> maximiser la rigidité globale de la grille.<br/><br/>"
        "• <b>Diagonales G7 :</b> 4 arches courbes creuses remplacées par <b>4 poutres droites massives en X</b>.<br/>"
        "• <b>Traverses G5 (attaches A) :</b> élargies 66 → <b>90 mm</b>, parois latérales <b>×5</b> (3 → <b>15 mm</b>).<br/>"
        "• <b>Zones B (G1) &amp; G6 :</b> remplissage/renforts internes et colonnes/bossages pleins (R=22 mm ×3,5).<br/><br/>"
        "<b>Impact mécanique (à 15 mm) :</b><br/>"
        "• Flèche <b>−37 %</b> (1,52 → <b>0,96 mm</b>), F<sub>1</sub> <b>+8 %</b> (<b>63,26 Hz</b>, +26,5 %), P<sub>99,5</sub> <b>−17 %</b>.<br/>"
        "• <font color='#92400e'><b>Compromis :</b></font> masse <b>×1,98</b> (<b>90,01 kg</b>, +44,5 kg vs V3), pic local stable (~167 MPa).",
        TEAL, SOFT_TEAL, TEAL,
    )

    cards_row = Table([[c1, "", c2, "", c3]], colWidths=[card_w, 4 * mm, card_w, 4 * mm, card_w])
    cards_row.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(cards_row)

    story.append(PageBreak())

    # =========================================================================
    # PAGE 2 : COMPLETE G1-G7 & PERFORMANCE COMPARISON TABLE (V1, V2, V3, V4)
    # =========================================================================
    banner2 = Table([[
        Paragraph(
            "<font size='13.2' color='#ffffff'><b>Tableau Comparatif Complet des Groupes G1–G7 &amp; Performances (V1, V2, V3, V4)</b></font><br/>"
            "<font size='8.6' color='#dbeafe'>Sections des profilés en <b>largeur b × hauteur h × épaisseur e (mm)</b> et résultats mécaniques / modaux vérifiés (Al 6010-T6, pack 330 kg)</font>",
            ParagraphStyle("b2", fontName="Helvetica", leading=13.0),
        )
    ]], colWidths=[W])
    banner2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 6.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(banner2)
    story.append(Spacer(1, 3.5 * mm))

    headers = [
        "Groupe /\nParamètre",
        "Rôle structural",
        "V1\n(Origine 55 mm)",
        "V2\n(130 mm allégée)",
        "V3\n(130 mm renforcée)",
        "V4\n(130 mm massive)",
    ]
    rows_raw = [
        ["<b>G1</b>", "Traverses d'extrémité (2×, Y=±737,5, zones B1–B6)", "100 × 48 × 4,0", "100 × 120 × 2,10", "100 × 120 × 3,00", "100 × 120 × 3,00 + renforts/bossages pleins aux appuis B"],
        ["<b>G2</b>", "Longerons extérieurs (2×, X=±765)", "70 × 48 × 3,0", "70 × 94 × 2,00", "70 × 94 × 3,00", "70 × 94 × 3,00 <i>(identique V3)</i>"],
        ["<b>G3</b>", "Longerons intermédiaires (2×, X=±547,5)", "112 × 48 × 4,0", "104 × 120 × 2,20", "104 × 120 × 3,00", "104 × 120 × 3,00 <i>(identique V3)</i>"],
        ["<b>G4</b>", "Longeron central (1×, X=0)", "90 × 48 × 4,0", "82 × 120 × 2,20", "82 × 120 × 3,00", "82 × 120 × 3,00 <i>(identique V3)</i>"],
        ["<b>G5</b>", "Traverses intermédiaires (2×, Y=±565, attaches A)", "66 × 48 × 4,0", "66 × 94 × 2,20", "66 × 94 × 3,00", "<b>90 × 94 × 15,0</b> <i>(+24 mm, parois ×5, cavité 60 mm)</i>"],
        ["<b>G6</b>", "Traverse centrale (1×, Y=0)", "58 × 48 × 3,0", "58 × 94 × 1,90", "58 × 94 × 2,00", "58 × 94 × 2,00 <i>(fond inférieur z=−84 comblé/épaissi)</i>"],
        ["<b>G7</b>", "Diagonales internes (4×)", "44 × 48 × 3,0 <i>(droites)</i>", "40 × 84 × 1,89 <i>(arches)</i>", "40 × 84 × 2,00 <i>(arches)</i>", "<b>4 poutres droites massives en X</b> <i>(remplacent arches)</i>"],
        ["<b>Hors tout</b>", "Encombrement L × l × H (mm)", "1 600 × 1 575 × 55", "1 600 × 1 575 × 130", "1 600 × 1 575 × 130", "1 600 × 1 575 × 130 <i>(repère +7 mm en Z)</i>"],
        ["<b>Congés &amp; B</b>", "Rayons &amp; renforts aux appuis B (6 A / 6 B)", "Arêtes vives (R=0), sans plaques B", "R = 4,5 &amp; 6 mm (24 ar.) + 6 plaques 3,2 mm", "<b>R = 12 mm (104 ar.)</b> + 6 plaques 3,2 mm", "R = 12 mm (80 ar.), bossages R=22 (×3,5), sans plaques"],
        ["<b>Masse</b>", "Support seul (Aluminium 6010-T6)", "<b>40,41 kg</b>", "<font color='#166534'><b>34,25 kg (−15,2 %)</b></font>", "<b>45,50 kg (+12,6 %)</b>", "<font color='#92400e'><b>90,01 kg (+97,8 % vs V3)</b></font>"],
        ["<b>σ_VM (IP) &amp; n</b>", "Contrainte combinée (σ_adm = 241,3 MPa)", "160,0 MPa (n = 2,26)", "<font color='#92400e'><b>238,4 MPa (n = 1,52)</b></font>", "<font color='#166534'><b>167,0 (15mm) / 203,8 (12mm)</b></font><br/>n = 1,78 à 2,17", "<font color='#166534'><b>167,1 MPa (15 mm)</b></font><br/>n = 2,17 (P99,5 −16,9 %)"],
        ["<b>F1 (Hz)</b>", "1<sup>re</sup> fréquence propre (exigence &gt; 50 Hz)", "<font color='#9b1c1c'><b>39,05 Hz (−21,9 %)</b></font>", "51,84 Hz (+3,7 %)", "<font color='#166534'><b>58,58 (15mm) / 58,00 (12mm)</b></font><br/>(+16,0 à +17,2 %)", "<font color='#166534'><b>63,26 Hz (+26,5 %)</b></font>"],
        ["<b>u_max (mm)</b>", "Déplacement combiné (exigence ≤ 3,0 mm)", "<font color='#9b1c1c'><b>3,364 mm (&gt; 3,0)</b></font>", "1,851 mm (−45 %)", "<b>1,524 (15mm) / 1,595 (12mm)</b>", "<font color='#166534'><b>0,960 mm (−37 % vs V3)</b></font>"],
        ["<b>Statut</b>", "Conformité globale ONU R100 / M357", "<font color='#9b1c1c'><b>NON CONFORME</b></font><br/>(F1 &lt; 50 Hz, u &gt; 3 mm)", "<font color='#92400e'><b>CONFORME (LIMITE)</b></font><br/>(σ_VM ≈ 241,3 MPa)", "<font color='#166534'><b>CONFORME — OPTIMAL</b></font><br/>(Meilleur compromis)", "<font color='#1f4e79'><b>CONFORME (LOURD)</b></font><br/>(Rigidité max, +44,5 kg)"],
    ]

    tbl_data = [[Paragraph(h, p_th) for h in headers]]
    for row in rows_raw:
        tbl_data.append([
            Paragraph(row[0], p_td_b),
            Paragraph(row[1], p_td_l),
            Paragraph(row[2], p_td),
            Paragraph(row[3], p_td),
            Paragraph(row[4], p_td),
            Paragraph(row[5], p_td),
        ])

    col_w = [24 * mm, 56 * mm, 37 * mm, 41 * mm, 51 * mm, 64 * mm]
    t = Table(tbl_data, colWidths=col_w, repeatRows=1)
    ts = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("BACKGROUND", (4, 0), (4, 0), GREEN),
        ("GRID", (0, 0), (-1, -1), 0.45, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
    ]
    for r in range(1, len(tbl_data) - 1):
        if r % 2 == 0:
            ts.append(("BACKGROUND", (0, r), (-1, r), ROW_ALT))
        # subtle tint on V3 column
        ts.append(("BACKGROUND", (4, r), (4, r), colors.HexColor("#f3fbf6")))

    # Color-coded status row (last row)
    last_r = len(tbl_data) - 1
    ts.extend([
        ("BACKGROUND", (0, last_r), (1, last_r), ROW_ALT),
        ("BACKGROUND", (2, last_r), (2, last_r), LIGHT_RED),
        ("BACKGROUND", (3, last_r), (3, last_r), LIGHT_AMBER),
        ("BACKGROUND", (4, last_r), (4, last_r), LIGHT_GREEN),
        ("BACKGROUND", (5, last_r), (5, last_r), SOFT_BLUE),
        ("LINEABOVE", (0, 10), (-1, 10), 1.0, NAVY),  # separator between geometry & performance
    ])
    t.setStyle(TableStyle(ts))
    story.append(t)
    story.append(Spacer(1, 3.5 * mm))

    # 1-line engineering takeaway box
    takeaway = Table([[
        Paragraph(
            "<font color='#166534'><b>Conclusion d'ingénierie :</b></font> La version <b>V3 (45,50 kg, parois 3/2 mm, congés R = 12 mm, maillage optimal 12 mm)</b> "
            "représente le <b>meilleur compromis global</b> : 100 % conforme en fréquence (<b>58,00 Hz &gt; 50 Hz</b>), en contrainte (<b>203,8 MPa &lt; 241,3 MPa, n = 1,78</b>) "
            "et en flèche (<b>1,60 mm ≤ 3,0 mm</b>), tout en évitant le surpoids de <b>+44,5 kg</b> de la variante massive <b>V4 (90,01 kg)</b>.",
            ParagraphStyle("tk", fontName="Helvetica", fontSize=8.0, leading=11.0, textColor=SLATE, alignment=TA_CENTER),
        )
    ]], colWidths=[W])
    takeaway.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREEN),
        ("BOX", (0, 0), (-1, -1), 0.9, GREEN),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(takeaway)

    doc.build(story, canvasmaker=LandscapeCanvas)
    print(f"[OK] Generated {OUT_PDF} ({os.path.getsize(OUT_PDF):,} bytes)")


if __name__ == "__main__":
    build_pdf()
