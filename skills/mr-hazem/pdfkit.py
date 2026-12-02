"""Reusable pieces for the mr-hazem explainer PDFs (A4, embedded font, simple text, hand-drawn diagrams).

Usage: from pdfkit import *; build a `story` list with P(), bullets(), table(), callout(), the drawing
helpers (box, arrow, label, diamond, cross) inside a reportlab Drawing, then
build_doc(out, story, footer, title). Needs reportlab (a scratch venv is fine) and one font family
found by the list below (Arial on macOS and Windows, Liberation Sans or DejaVu Sans on Linux).
"""

import math
import os

from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String  # noqa: F401  (re-exported for callers)
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (  # noqa: F401
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

# Each candidate is (regular, bold, italic, bold italic). The first family whose four files exist is
# embedded, so bold and italic look the same in every viewer. Add a row for another system if needed.
_FONT_FAMILIES = [
    tuple(f"/System/Library/Fonts/Supplemental/{n}.ttf" for n in ("Arial", "Arial Bold", "Arial Italic", "Arial Bold Italic")),
    tuple(f"C:/Windows/Fonts/{n}.ttf" for n in ("arial", "arialbd", "ariali", "arialbi")),
    tuple(f"/usr/share/fonts/truetype/liberation/LiberationSans-{n}.ttf" for n in ("Regular", "Bold", "Italic", "BoldItalic")),
    tuple(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{n}.ttf" for n in ("", "-Bold", "-Oblique", "-BoldOblique")),
]
_files = next((f for f in _FONT_FAMILIES if all(os.path.exists(p) for p in f)), None)
if _files is None:
    raise SystemExit("pdfkit: no embeddable font family found; add its four .ttf paths to _FONT_FAMILIES")
FONT, BOLD = "Explainer", "Explainer-Bold"
for _name, _path in zip((FONT, BOLD, "Explainer-Italic", "Explainer-BoldItalic"), _files):
    pdfmetrics.registerFont(TTFont(_name, _path))
pdfmetrics.registerFontFamily(FONT, normal=FONT, bold=BOLD, italic="Explainer-Italic", boldItalic="Explainer-BoldItalic")

NAVY = colors.HexColor("#1f3a5f")
TEAL = colors.HexColor("#0f766e")
RED = colors.HexColor("#b91c1c")
GREY = colors.HexColor("#6b7280")
LIGHT = colors.HexColor("#f3f4f6")
BLUE_BG = colors.HexColor("#e0f2fe")
GREEN_BG = colors.HexColor("#dcfce7")
RED_BG = colors.HexColor("#fee2e2")
YELLOW_BG = colors.HexColor("#fef9c3")
AMBER = colors.HexColor("#ca8a04")
LINE = colors.HexColor("#9ca3af")

body = ParagraphStyle("body", fontName=FONT, fontSize=11, leading=16, textColor=colors.HexColor("#111827"), spaceAfter=7, alignment=TA_LEFT)
small = ParagraphStyle("small", parent=body, fontSize=9.5, leading=13, textColor=GREY, spaceAfter=4)
h1 = ParagraphStyle("h1", parent=body, fontName=BOLD, fontSize=19, leading=23, textColor=NAVY, spaceBefore=4, spaceAfter=8)
h2 = ParagraphStyle("h2", parent=body, fontName=BOLD, fontSize=13, leading=17, textColor=TEAL, spaceBefore=8, spaceAfter=4)
title = ParagraphStyle("title", parent=body, fontName=BOLD, fontSize=27, leading=32, textColor=NAVY, spaceAfter=6)
subtitle = ParagraphStyle("subtitle", parent=body, fontSize=14, leading=19, textColor=TEAL, spaceAfter=14)
cell = ParagraphStyle("cell", parent=body, fontSize=9.8, leading=13, spaceAfter=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName=BOLD)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=16, bulletIndent=4, spaceAfter=4)

PAGE_W = 16.6 * cm  # usable width


def P(text, style=body):
    return Paragraph(text, style)


def code(text):
    return f'<font face="Courier" size="10">{text}</font>'


def bullets(items):
    return [Paragraph(t, bullet, bulletText="•") for t in items]


def callout(text, bg=BLUE_BG, edge=TEAL):
    t = Table([[Paragraph(text, ParagraphStyle("c", parent=body, spaceAfter=0))]], colWidths=[PAGE_W])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("LINEBEFORE", (0, 0), (0, -1), 3, edge),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return t


def table(rows, widths, header=True):
    """header=True: first row is a header. header=False: even columns (0, 2, ...) are bold labels."""
    data = []
    for i, row in enumerate(rows):
        data.append([Paragraph(c, cellb if ((header and i == 0) or (not header and j % 2 == 0)) else cell) for j, c in enumerate(row)])
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), BLUE_BG)]
    t.setStyle(TableStyle(style))
    return t


# ---------- drawing helpers (call inside a Drawing) ----------


def box(d, x, y, w, h, text="", fill=LIGHT, stroke=LINE, size=9, bold=False, color=colors.black, dash=None):
    r = Rect(x, y, w, h, fillColor=fill, strokeColor=stroke, strokeWidth=1, rx=5, ry=5)
    if dash:
        r.strokeDashArray = dash
    d.add(r)
    lines = text.split("\n")
    lead = size + 2.5
    top = y + h / 2 + (len(lines) - 1) * lead / 2 - size * 0.35
    for i, ln in enumerate(lines):
        d.add(String(x + w / 2, top - i * lead, ln, fontName=BOLD if bold else FONT, fontSize=size, fillColor=color, textAnchor="middle"))


def label(d, x, y, text, size=9, color=GREY, bold=False, anchor="start"):
    d.add(String(x, y, text, fontName=BOLD if bold else FONT, fontSize=size, fillColor=color, textAnchor=anchor))


def arrow(d, x1, y1, x2, y2, color=NAVY, width=1.4):
    d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=width))
    ang = math.atan2(y2 - y1, x2 - x1)
    s = 6
    p1 = (x2 - s * math.cos(ang - 0.45), y2 - s * math.sin(ang - 0.45))
    p2 = (x2 - s * math.cos(ang + 0.45), y2 - s * math.sin(ang + 0.45))
    d.add(Polygon([x2, y2, p1[0], p1[1], p2[0], p2[1]], fillColor=color, strokeColor=color))


def diamond(d, cx, cy, w, h, text, fill=YELLOW_BG, size=8.5):
    d.add(Polygon([cx, cy + h / 2, cx + w / 2, cy, cx, cy - h / 2, cx - w / 2, cy], fillColor=fill, strokeColor=LINE, strokeWidth=1))
    lines = text.split("\n")
    lead = size + 2
    top = cy + (len(lines) - 1) * lead / 2 - size * 0.35
    for i, ln in enumerate(lines):
        d.add(String(cx, top - i * lead, ln, fontName=FONT, fontSize=size, textAnchor="middle"))


def cross(d, cx, cy, r=7, color=RED):
    d.add(Line(cx - r, cy - r, cx + r, cy + r, strokeColor=color, strokeWidth=2.4))
    d.add(Line(cx - r, cy + r, cx + r, cy - r, strokeColor=color, strokeWidth=2.4))


def build_doc(out, story, footer, doc_title, author=""):
    def on_page(canvas, doc):
        canvas.saveState()
        canvas.setFont(FONT, 8.5)
        canvas.setFillColor(GREY)
        canvas.drawString(2 * cm, 1.2 * cm, footer)
        canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
        canvas.restoreState()

    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm, bottomMargin=2 * cm, title=doc_title, author=author)
    doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(2 * cm, 2 * cm, A4[0] - 4 * cm, A4[1] - 3.8 * cm, id="f")], onPage=on_page)])
    doc.build(story)
