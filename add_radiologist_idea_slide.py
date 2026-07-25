"""Append slide 7 — Vibe Coding Workflow for Rapid Development of Radiology
Educational Tools / Step 1: Radiologist Idea — to lung_nodule_figure.pptx
at 16:9."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

OUT = r"D:\Documents\QureAI_LungNodules\lung_nodule_figure.pptx"
SCALE_V = 7.5 / 8.89
def V(n): return Inches(n * SCALE_V)
def X(n): return Inches(n)

NAVY        = RGBColor(0x0F, 0x24, 0x40)
NAVY_DEEP   = RGBColor(0x0B, 0x1E, 0x3A)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
GREEN       = RGBColor(0x15, 0x80, 0x3D)
GREEN_LT    = RGBColor(0xE8, 0xF5, 0xE8)
GREEN_BORDER= RGBColor(0xB0, 0xCD, 0xA8)
ORANGE      = RGBColor(0xDD, 0x6B, 0x20)
ORANGE_LT   = RGBColor(0xFD, 0xEC, 0xD7)
ORANGE_BDR  = RGBColor(0xE5, 0xC2, 0x8B)
BLUE        = RGBColor(0x3B, 0x7A, 0xD0)
BLUE_LT     = RGBColor(0xEA, 0xF1, 0xF7)
BLUE_BDR    = RGBColor(0xB3, 0xCC, 0xE6)
YELLOW_LT   = RGBColor(0xFD, 0xF3, 0xC7)
YELLOW_BDR  = RGBColor(0xE6, 0xC6, 0x6F)
GRAY_TXT    = RGBColor(0x33, 0x3B, 0x45)
GRAY_SOFT   = RGBColor(0x6B, 0x72, 0x80)
GRAY_BORDER = RGBColor(0xD0, 0xD5, 0xDB)
GRAY_PLACE  = RGBColor(0xF1, 0xF3, 0xF5)
RED_DOT     = RGBColor(0xD4, 0x3F, 0x3F)


prs = Presentation(OUT)
slide = prs.slides.add_slide(prs.slide_layouts[6])


def add_shape(kind, x, y, w, h, *, fill=None, line=None, line_w=None,
              radius=None, dashed=False):
    shp = slide.shapes.add_shape(kind, x, y, w, h)
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        if line_w is not None: shp.line.width = Pt(line_w)
    if radius is not None and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = radius
    if dashed:
        ln = shp.line._get_or_add_ln()
        for c in ln.findall(qn('a:prstDash')): ln.remove(c)
        etree.SubElement(ln, qn('a:prstDash'), {'val': 'dash'})
    return shp


def put_text(shape, text, *, size=12, bold=False, italic=False,
             color=RGBColor(0, 0, 0), align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, font="Calibri"):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    tf.vertical_anchor = anchor
    tf.clear()
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
        r.font.color.rgb = color; r.font.name = font


def text_box(x, y, w, h, text, **kw):
    tb = slide.shapes.add_textbox(x, y, w, h)
    put_text(tb, text, **kw)
    return tb


# ---------- title bar ---------------------------------------------------
add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, V(0.55), fill=NAVY)
text_box(0, V(0.04), prs.slide_width, V(0.24),
         "Vibe Coding Workflow for Rapid Development",
         size=15, bold=True, color=WHITE)
text_box(0, V(0.27), prs.slide_width, V(0.24),
         "of Radiology Educational Tools",
         size=15, bold=True, color=WHITE)


# ---------- step header (green) -----------------------------------------
SH_Y, SH_H = V(0.65), V(0.65)
# step badge
add_shape(MSO_SHAPE.OVAL, X(0.25), SH_Y + V(0.05),
          Inches(0.55), Inches(0.55), fill=GREEN)
text_box(X(0.25), SH_Y + V(0.05),
         Inches(0.55), Inches(0.55),
         "1", size=18, bold=True, color=WHITE)
# title
text_box(X(0.95), SH_Y, X(12.20), V(0.40),
         "Radiologist Idea: Start With a Real Workflow Problem",
         size=18, bold=True, color=GREEN, align=PP_ALIGN.LEFT)
# subtitle
text_box(X(0.95), SH_Y + V(0.40), X(12.20), V(0.28),
         "The best tools begin with a real need. You know the workflow, "
         "the pain points, and what would make a difference.",
         size=10, color=GRAY_TXT, align=PP_ALIGN.LEFT)


# ---------- three columns ----------------------------------------------
COL_Y = V(1.40)
COL_H = V(6.30)
COL_W = X(4.18)
COL_GAP = X(0.20)
COL_X = [X(0.20),
         X(0.20) + COL_W + COL_GAP,
         X(0.20) + 2*(COL_W + COL_GAP)]


def column_card(x, color, light, border):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, COL_Y, COL_W, COL_H,
              fill=WHITE, line=border, line_w=0.75, radius=0.03)
    # left accent stripe
    add_shape(MSO_SHAPE.RECTANGLE, x, COL_Y, X(0.06), COL_H, fill=color)


# =============================================================
# Column 1: Identify the Problem
# =============================================================
c1x = COL_X[0]
column_card(c1x, GREEN, GREEN_LT, GREEN_BORDER)

# header: icon + title
add_shape(MSO_SHAPE.OVAL,
          c1x + X(0.20), COL_Y + V(0.18),
          Inches(0.45), Inches(0.45), fill=GREEN)
text_box(c1x + X(0.20), COL_Y + V(0.18),
         Inches(0.45), Inches(0.45),
         "\U0001F50D", size=14, color=WHITE, font="Segoe UI Emoji")
text_box(c1x + X(0.75), COL_Y + V(0.20),
         COL_W - X(0.85), V(0.40),
         "1. Identify the Problem",
         size=13, bold=True, color=GREEN,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

# description
text_box(c1x + X(0.20), COL_Y + V(0.70),
         COL_W - X(0.30), V(0.50),
         "Recognize a gap or frustration in your clinical or educational "
         "workflow.",
         size=10, color=GRAY_TXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)

# image placeholder
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          c1x + X(0.20), COL_Y + V(1.30),
          COL_W - X(0.30), V(1.65),
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.5, radius=0.04)
text_box(c1x + X(0.20), COL_Y + V(1.30),
         COL_W - X(0.30), V(1.65),
         "[Radiologist photo /\nworkflow illustration]",
         size=10, italic=True, color=GRAY_SOFT)

# common pain points header
text_box(c1x + X(0.20), COL_Y + V(3.10),
         COL_W - X(0.30), V(0.30),
         "Common Pain Points",
         size=11, bold=True, color=NAVY)

pain_points = [
    "Repetitive tasks that waste time",
    "Missed learning opportunities",
    "Workflow bottlenecks",
    "Inconsistent feedback or evaluation",
    "Manual tracking and organization burden",
]
for i, item in enumerate(pain_points):
    yy = COL_Y + V(3.50 + i*0.42)
    add_shape(MSO_SHAPE.OVAL,
              c1x + X(0.25), yy + V(0.02),
              Inches(0.22), Inches(0.22), fill=GREEN)
    text_box(c1x + X(0.25), yy + V(0.02),
             Inches(0.22), Inches(0.22),
             "✓", size=10, bold=True, color=WHITE)
    text_box(c1x + X(0.55), yy,
             COL_W - X(0.65), V(0.32),
             item, size=9, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


# =============================================================
# Column 2: Turn the Problem Into an Idea
# =============================================================
c2x = COL_X[1]
column_card(c2x, ORANGE, ORANGE_LT, ORANGE_BDR)

add_shape(MSO_SHAPE.OVAL,
          c2x + X(0.20), COL_Y + V(0.18),
          Inches(0.45), Inches(0.45), fill=ORANGE)
text_box(c2x + X(0.20), COL_Y + V(0.18),
         Inches(0.45), Inches(0.45),
         "\U0001F3AF", size=14, color=WHITE, font="Segoe UI Emoji")
text_box(c2x + X(0.75), COL_Y + V(0.20),
         COL_W - X(0.85), V(0.40),
         "2. Turn the Problem Into an Idea",
         size=13, bold=True, color=ORANGE,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

text_box(c2x + X(0.20), COL_Y + V(0.70),
         COL_W - X(0.30), V(0.50),
         "Translate the pain point into a tool concept with a clear "
         "purpose.",
         size=10, color=GRAY_TXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)


def sub_card(x, y, w, h, icon, badge_color, title, body):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.5, radius=0.06)
    # icon badge
    add_shape(MSO_SHAPE.OVAL,
              x + X(0.15), y + V(0.15),
              Inches(0.35), Inches(0.35), fill=badge_color)
    text_box(x + X(0.15), y + V(0.15),
             Inches(0.35), Inches(0.35),
             icon, size=11, color=WHITE, font="Segoe UI Emoji")
    # title
    text_box(x + X(0.60), y + V(0.13),
             w - X(0.70), V(0.30),
             title, size=10, bold=True, color=NAVY,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
    # body
    text_box(x + X(0.20), y + V(0.50),
             w - X(0.30), h - V(0.55),
             body, size=8, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)


# Problem Example
sub_card(c2x + X(0.20), COL_Y + V(1.30), COL_W - X(0.30), V(1.50),
         "!", RED_DOT, "Problem Example",
         "Trainees need structured, repeated exposure to subtle lung "
         "nodules, but traditional teaching files often lack scoring, "
         "feedback, and progress tracking.")

# Tool Idea
sub_card(c2x + X(0.20), COL_Y + V(2.90), COL_W - X(0.30), V(1.55),
         "\U0001F680", BLUE, "Tool Idea",
         "Build a gamified lung nodule detection trainer where learners "
         "review cases, mark suspected nodules, compare performance, "
         "and track improvement.")

# Goal
sub_card(c2x + X(0.20), COL_Y + V(4.55), COL_W - X(0.30), V(1.20),
         "\U0001F465", GREEN, "Goal",
         "Improve learning outcomes through engaging practice, feedback, "
         "and progress tracking.")


# =============================================================
# Column 3: Define the Minimum Useful Tool
# =============================================================
c3x = COL_X[2]
column_card(c3x, BLUE, BLUE_LT, BLUE_BDR)

add_shape(MSO_SHAPE.OVAL,
          c3x + X(0.20), COL_Y + V(0.18),
          Inches(0.45), Inches(0.45), fill=BLUE)
text_box(c3x + X(0.20), COL_Y + V(0.18),
         Inches(0.45), Inches(0.45),
         "\U0001F4CA", size=14, color=WHITE, font="Segoe UI Emoji")
text_box(c3x + X(0.75), COL_Y + V(0.20),
         COL_W - X(0.85), V(0.40),
         "3. Define the Minimum Useful Tool",
         size=13, bold=True, color=BLUE,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

text_box(c3x + X(0.20), COL_Y + V(0.70),
         COL_W - X(0.30), V(0.50),
         "Focus on the smallest version that delivers real value to the "
         "user.",
         size=10, color=GRAY_TXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)

qa_rows = [
    ("\U0001F3AF", "What is the user trying to do?",
     "Practice detecting lung nodules and get feedback."),
    ("\U0001F4C2", "What input data is needed?",
     "CT cases with nodule annotations (training/validation sets)."),
    ("\U0001F4C8", "What output should the tool produce?",
     "Scores, feedback, missed/extra marks, and performance summary."),
    ("\U0001F4A1", "What would make version 1 useful?",
     "Load cases, annotate, submit answers, see feedback, and track progress."),
]
for i, (icon, q, a) in enumerate(qa_rows):
    yy = COL_Y + V(1.30 + i*0.85)
    add_shape(MSO_SHAPE.OVAL,
              c3x + X(0.20), yy + V(0.05),
              Inches(0.32), Inches(0.32), fill=BLUE_LT)
    text_box(c3x + X(0.20), yy + V(0.05),
             Inches(0.32), Inches(0.32),
             icon, size=10, color=BLUE, font="Segoe UI Emoji")
    text_box(c3x + X(0.60), yy,
             COL_W - X(0.70), V(0.30),
             q, size=9, bold=True, color=NAVY,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
    text_box(c3x + X(0.60), yy + V(0.30),
             COL_W - X(0.70), V(0.45),
             a, size=8, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)

# MVP yellow callout
mvp_y = COL_Y + V(4.85)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          c3x + X(0.20), mvp_y, COL_W - X(0.30), V(1.30),
          fill=YELLOW_LT, line=YELLOW_BDR, line_w=0.75, radius=0.06)
add_shape(MSO_SHAPE.OVAL,
          c3x + X(0.30), mvp_y + V(0.15),
          Inches(0.32), Inches(0.32), fill=YELLOW_BDR)
text_box(c3x + X(0.30), mvp_y + V(0.15),
         Inches(0.32), Inches(0.32),
         "\U0001F4DD", size=11, color=WHITE, font="Segoe UI Emoji")
text_box(c3x + X(0.70), mvp_y + V(0.13),
         COL_W - X(0.80), V(0.30),
         "Minimum Useful Version (MVP)",
         size=10, bold=True, color=NAVY,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
text_box(c3x + X(0.30), mvp_y + V(0.50),
         COL_W - X(0.40), V(0.75),
         "A simple viewer that loads cases, allows annotations, records "
         "answers, and shows basic feedback and progress.",
         size=8, color=GRAY_TXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)


# ---------- arrows between columns -------------------------------------
ARR_Y = COL_Y + V(3.00)
add_shape(MSO_SHAPE.RIGHT_ARROW,
          COL_X[0] + COL_W + X(0.02), ARR_Y,
          X(0.16), V(0.20), fill=NAVY_DEEP)
add_shape(MSO_SHAPE.RIGHT_ARROW,
          COL_X[1] + COL_W + X(0.02), ARR_Y,
          X(0.16), V(0.20), fill=NAVY_DEEP)


# ---------- bottom banner ----------------------------------------------
BN_Y = V(7.85)
BN_H = prs.slide_height - BN_Y
add_shape(MSO_SHAPE.RECTANGLE, 0, BN_Y, prs.slide_width, BN_H, fill=NAVY)

# lightbulb badge
add_shape(MSO_SHAPE.OVAL, X(0.40),
          BN_Y + (BN_H - Inches(0.55))/2,
          Inches(0.55), Inches(0.55), fill=RGBColor(0xF1, 0xC4, 0x3A))
text_box(X(0.40), BN_Y + (BN_H - Inches(0.55))/2,
         Inches(0.55), Inches(0.55),
         "\U0001F4A1", size=18, color=WHITE, font="Segoe UI Emoji")

text_box(X(1.10), BN_Y, X(11.50), BN_H,
         "Good AI-built tools start with good clinical problem definition"
         " — not with code.",
         size=14, bold=True, color=WHITE, align=PP_ALIGN.LEFT)


prs.save(OUT)
print("Appended slide 7 to", OUT)
