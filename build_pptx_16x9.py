"""Build a 16:9 (13.333" x 7.5") version of the two infographic slides so they
can drop straight into RSNA_2027.pptx. Everything is native PowerPoint shapes
and charts — editable text, swappable pictures."""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree

OUT = r"D:\Documents\QureAI_LungNodules\lung_nodule_figure.pptx"

# Uniform vertical scale from 8.89" layout to 7.5"
SCALE_V = 7.5 / 8.89

def V(n):
    """Vertical inches (scaled)."""
    return Inches(n * SCALE_V)

def X(n):
    return Inches(n)


# ---------- palette -------------------------------------------------------
NAVY         = RGBColor(0x0F, 0x24, 0x40)
NAVY_DEEP    = RGBColor(0x0B, 0x1E, 0x3A)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
BLACK        = RGBColor(0x00, 0x00, 0x00)
RED_BORDER   = RGBColor(0xB9, 0x1C, 0x1C)
RED_DARK     = RGBColor(0xB1, 0x1E, 0x1E)
RED_BG       = RGBColor(0xFD, 0xEC, 0xEC)
RED_CAP      = RGBColor(0xFB, 0xDE, 0xDE)
GREEN_BORDER = RGBColor(0x15, 0x80, 0x3D)
GREEN_DARK   = RGBColor(0x15, 0x6B, 0x33)
GREEN_BG     = RGBColor(0xE8, 0xF5, 0xE8)
GREEN_CAP    = RGBColor(0xD8, 0xED, 0xD8)
YELLOW_BG    = RGBColor(0xFE, 0xF3, 0xC7)
YELLOW_BDR   = RGBColor(0xE6, 0xC6, 0x6F)
GRAY_TXT     = RGBColor(0x33, 0x3B, 0x45)
GRAY_SOFT    = RGBColor(0x6B, 0x72, 0x80)
GRAY_PLACE   = RGBColor(0xF1, 0xF3, 0xF5)
GRAY_BORDER  = RGBColor(0xD0, 0xD5, 0xDB)
BAR_RED      = RGBColor(0xB7, 0x49, 0x54)
BAR_GREEN    = RGBColor(0x64, 0x90, 0x4F)
BAR_BLUE     = RGBColor(0x3B, 0x7A, 0xD0)
BLUE_DASH    = RGBColor(0x2F, 0x6F, 0xD4)
BADGE_GREEN  = RGBColor(0x4F, 0x9A, 0x43)
BG_GREEN     = RGBColor(0xF1, 0xF6, 0xE8)
BADGE_BLUE   = RGBColor(0x53, 0x90, 0xC9)
BG_BLUE      = RGBColor(0xEA, 0xF1, 0xF7)
BADGE_PURPLE = RGBColor(0x8E, 0x7B, 0xCE)
BG_PURPLE    = RGBColor(0xEE, 0xEC, 0xF4)
BADGE_YELLOW = RGBColor(0xE9, 0xAB, 0x4E)
BG_YELLOW    = RGBColor(0xFC, 0xF4, 0xE3)
BADGE_TEAL   = RGBColor(0x5C, 0xA9, 0xC4)
BG_TEAL      = RGBColor(0xE7, 0xF1, 0xF5)
TITLE_GREEN  = RGBColor(0x15, 0x80, 0x3D)
CODE_BG      = RGBColor(0x1E, 0x29, 0x39)


# ---------- presentation --------------------------------------------------
prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)

current_slide = None

def add_shape(kind, x, y, w, h, *, fill=None, line=None, line_w=None,
              radius=None, dashed=False):
    shp = current_slide.shapes.add_shape(kind, x, y, w, h)
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        if line_w is not None:
            shp.line.width = Pt(line_w)
    if radius is not None and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = radius
    if dashed:
        ln = shp.line._get_or_add_ln()
        for child in ln.findall(qn('a:prstDash')):
            ln.remove(child)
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
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
        r.font.name = font


def text_box(x, y, w, h, text, **kw):
    tb = current_slide.shapes.add_textbox(x, y, w, h)
    put_text(tb, text, **kw)
    return tb


# =========================================================================
# SLIDE 1 — Variability in Lung Nodule Detection
# =========================================================================
current_slide = prs.slides.add_slide(prs.slide_layouts[6])

# title bar
tbar = add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, V(0.78),
                 fill=NAVY)
put_text(tbar, "Variability in Lung Nodule Detection: The Clinical Training Gap",
         size=24, bold=True, color=WHITE)

# --- Panel A (Missed Detection)
pA = add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
               X(0.22), V(0.92), X(6.05), V(4.78),
               fill=RED_BG, line=RED_BORDER, line_w=2.25, radius=0.04)

text_box(X(0.22), V(1.05), X(6.05), V(0.45),
         "A.  Missed Detection",
         size=20, bold=True, color=RED_DARK)
text_box(X(0.22), V(1.50), X(6.05), V(0.35),
         "Junior Trainee Interpretation",
         size=12, italic=True, color=RED_DARK)

img_A = add_shape(MSO_SHAPE.RECTANGLE,
                  X(0.42), V(1.95), X(5.65), V(2.60),
                  fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.75)
put_text(img_A,
         "Chest X-ray placeholder\n(right-click → Change Picture)",
         size=11, italic=True, color=GRAY_SOFT)

# red dashed nodule marker — circle kept square in absolute inches
add_shape(MSO_SHAPE.OVAL,
          X(4.55), V(3.70), Inches(0.50), Inches(0.50),
          line=RED_BORDER, line_w=2.25, dashed=True)

cap_A = add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  X(0.30), V(4.70), X(5.89), V(0.90),
                  fill=RED_CAP, radius=0.08)
put_text(cap_A,
         "Missed detection of a subtle pulmonary nodule\n"
         "during routine interpretation.",
         size=12, color=GRAY_TXT)


# --- Panel B (Correct Detection)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          X(6.50), V(0.92), X(5.55), V(4.78),
          fill=GREEN_BG, line=GREEN_BORDER, line_w=2.25, radius=0.04)

text_box(X(6.50), V(1.05), X(5.55), V(0.45),
         "B.  Correct Detection",
         size=20, bold=True, color=GREEN_DARK)
text_box(X(6.50), V(1.50), X(5.55), V(0.35),
         "Experienced Radiologist Interpretation",
         size=12, italic=True, color=GREEN_DARK)

img_B = add_shape(MSO_SHAPE.RECTANGLE,
                  X(6.70), V(1.95), X(5.15), V(2.60),
                  fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.75)
put_text(img_B,
         "CT scan placeholder\n(right-click → Change Picture)",
         size=11, italic=True, color=GRAY_SOFT)

add_shape(MSO_SHAPE.OVAL,
          X(10.55), V(3.70), Inches(0.50), Inches(0.50),
          line=GREEN_BORDER, line_w=3.0)

cap_B = add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  X(6.58), V(4.70), X(5.39), V(0.90),
                  fill=GREEN_CAP, radius=0.08)
put_text(cap_B,
         "Accurate identification of the same pulmonary nodule\n"
         "following structured training and feedback.",
         size=12, color=GRAY_TXT)


# --- Legend
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          X(12.20), V(2.10), X(1.10), V(2.10),
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.08)

def legend_row(top_in, ring_color, dashed, label):
    add_shape(MSO_SHAPE.OVAL,
              X(12.30), V(top_in), Inches(0.24), Inches(0.24),
              line=ring_color, line_w=2.0, dashed=dashed)
    text_box(X(12.58), V(top_in - 0.03),
             X(0.72), V(0.45),
             label, size=7, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

legend_row(2.28, GREEN_BORDER, False, "Radiologist\nDetection")
legend_row(2.90, BLUE_DASH,    True,  "AI Detection")
legend_row(3.52, RED_BORDER,   True,  "Missed\nDetection")


# --- Chart card
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          X(0.22), V(5.85), X(7.90), V(2.88),
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.04)
text_box(X(0.22), V(5.95), X(7.90), V(0.40),
         "Detection Sensitivity by Experience Level",
         size=14, bold=True, color=NAVY)

chart_data = CategoryChartData()
chart_data.categories = [
    "Junior Trainee (n=25)",
    "Senior Resident (n=25)",
    "AI-Assisted Detection (CAD System) (n=25)",
]
chart_data.add_series("Sensitivity", (72, 88, 94))

gframe = current_slide.shapes.add_chart(
    XL_CHART_TYPE.COLUMN_CLUSTERED,
    X(0.35), V(6.30), X(7.65), V(2.40),
    chart_data,
)
chart = gframe.chart
chart.has_title = False
chart.has_legend = False

series = chart.plots[0].series[0]
for i, color in enumerate((BAR_RED, BAR_GREEN, BAR_BLUE)):
    pt = series.points[i]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = color
    pt.format.line.fill.background()

plot = chart.plots[0]
plot.has_data_labels = True
dl = plot.data_labels
dl.show_value = True
dl.number_format = '0"%"'
dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.bold = True
dl.font.size = Pt(12)
dl.font.color.rgb = NAVY

ya = chart.value_axis
ya.minimum_scale = 60
ya.maximum_scale = 100
ya.major_unit = 10
ya.has_title = True
ya.axis_title.text_frame.text = "Sensitivity (%)"
for p in ya.axis_title.text_frame.paragraphs:
    for r in p.runs:
        r.font.size = Pt(10); r.font.bold = True; r.font.color.rgb = NAVY
ya.tick_labels.number_format = '0"%"'
ya.tick_labels.font.size = Pt(9)
chart.category_axis.tick_labels.font.size = Pt(9)


# --- Insight card
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          X(8.25), V(5.85), X(4.90), V(2.88),
          fill=YELLOW_BG, line=YELLOW_BDR, line_w=1.25, radius=0.05)

# target icon (concentric ovals) — kept square
add_shape(MSO_SHAPE.OVAL, X(8.55), V(6.70), Inches(0.85), Inches(0.85), fill=NAVY)
add_shape(MSO_SHAPE.OVAL, X(8.65), V(6.82), Inches(0.65), Inches(0.65), fill=WHITE)
add_shape(MSO_SHAPE.OVAL, X(8.75), V(6.94), Inches(0.45), Inches(0.45), fill=NAVY)
add_shape(MSO_SHAPE.OVAL, X(8.85), V(7.08), Inches(0.25), Inches(0.25),
          fill=RGBColor(0xD4, 0x3F, 0x3F))

text_box(X(9.60), V(5.95), X(3.45), V(2.70),
         "Subtle lung nodules are frequently missed, "
         "particularly by less experienced readers, "
         "highlighting the need for structured, "
         "feedback-driven training.",
         size=12, color=NAVY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


# =========================================================================
# SLIDE 2 — Vibe Coding Workflow
# =========================================================================
current_slide = prs.slides.add_slide(prs.slide_layouts[6])

# title
tbar2 = add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, V(1.20),
                  fill=NAVY)
put_text(tbar2,
         "Vibe Coding Workflow for Rapid Development\n"
         "of Radiology Educational Tools",
         size=22, bold=True, color=WHITE)


ROW_Y  = V(1.35)
ROW_H  = V(3.30)
CARD_W = X(1.88)
GAP    = X(0.36)
START  = X(0.15)


def placeholder(x, y, w, h, label):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.5, radius=0.08)
    text_box(x, y, w, h, label,
             size=8, italic=True, color=GRAY_SOFT)


def illus_prompt_bubble(x, y, w, h):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.08)
    text_box(x + X(0.06), y + V(0.05),
             w - X(0.12), h - V(0.30),
             "Create an interactive\nCT viewer that allows\n"
             "nodule annotation,\nAI overlay comparison,\n"
             "scoring, and dashboard.",
             size=6, color=GRAY_TXT, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP)
    add_shape(MSO_SHAPE.OVAL,
              x + w - X(0.24), y + h - V(0.22),
              Inches(0.16), Inches(0.16), fill=BADGE_BLUE)


def illus_ai_robot(x, y, w, h):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + w/2 - X(0.35), y + V(0.15),
              X(0.70), V(0.55),
              fill=WHITE, line=BADGE_PURPLE, line_w=1.25, radius=0.25)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 - X(0.22), y + V(0.30),
              Inches(0.09), Inches(0.09), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 + X(0.13), y + V(0.30),
              Inches(0.09), Inches(0.09), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.RECTANGLE,
              x + w/2 - Inches(0.01), y + V(0.02),
              Inches(0.02), V(0.13), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 - Inches(0.05), y - Inches(0.03),
              Inches(0.10), Inches(0.10), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 - X(0.44), y + V(0.33),
              Inches(0.10), Inches(0.17), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 + X(0.34), y + V(0.33),
              Inches(0.10), Inches(0.17), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + w/2 - X(0.45), y + V(0.80),
              X(0.90), V(0.42),
              fill=WHITE, line=BADGE_PURPLE, line_w=1.25, radius=0.3)


def illus_code_window(x, y, w, h):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.08)
    for i, c in enumerate((RGBColor(0xF2, 0x6C, 0x6B),
                           RGBColor(0xF3, 0xC0, 0x5A),
                           RGBColor(0x5E, 0xC6, 0x7D))):
        add_shape(MSO_SHAPE.OVAL,
                  x + X(0.08 + i*0.14), y + V(0.08),
                  Inches(0.09), Inches(0.09), fill=c)
    text_box(x, y + V(0.25), w, h - V(0.25),
             "</>", size=26, bold=True, color=BADGE_BLUE)


def illus_app_screen(x, y, w, h):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=NAVY_DEEP, line=GRAY_BORDER, line_w=0.5, radius=0.06)
    for i, c in enumerate((RGBColor(0xF2, 0x6C, 0x6B),
                           RGBColor(0xF3, 0xC0, 0x5A),
                           RGBColor(0x5E, 0xC6, 0x7D))):
        add_shape(MSO_SHAPE.OVAL,
                  x + X(0.06 + i*0.12), y + V(0.06),
                  Inches(0.07), Inches(0.07), fill=c)
    add_shape(MSO_SHAPE.RECTANGLE,
              x + X(0.08), y + V(0.25),
              w*0.55, h - V(0.35),
              fill=BLACK)
    add_shape(MSO_SHAPE.RECTANGLE,
              x + w*0.58 + X(0.08), y + V(0.25),
              w*0.38, h - V(0.35),
              fill=RGBColor(0x2A, 0x3A, 0x54))


def illus_cloud_checks(x, y, w, h, items):
    add_shape(MSO_SHAPE.CLOUD,
              x + w/2 - X(0.42), y + V(0.02),
              X(0.85), V(0.50), fill=NAVY)
    add_shape(MSO_SHAPE.UP_ARROW,
              x + w/2 - Inches(0.09), y + V(0.12),
              Inches(0.18), V(0.28), fill=WHITE)
    for i, item in enumerate(items):
        yy = y + V(0.65 + i*0.25)
        add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  x + X(0.04), yy,
                  Inches(0.18), Inches(0.18),
                  fill=BADGE_GREEN, radius=0.25)
        text_box(x + X(0.04), yy,
                 Inches(0.18), Inches(0.18),
                 "✓", size=9, bold=True, color=WHITE)
        text_box(x + X(0.26), yy - V(0.02),
                 w - X(0.28), V(0.24),
                 item, size=8, color=GRAY_TXT,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


def step_card(idx, step_x, badge_fill, bg_fill, title, body, illus_fn):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, step_x, ROW_Y, CARD_W, ROW_H,
              fill=bg_fill, line=GRAY_BORDER, line_w=0.5, radius=0.04)

    bx = step_x + X(0.13)
    by = ROW_Y + V(0.15)
    add_shape(MSO_SHAPE.OVAL, bx, by, Inches(0.42), Inches(0.42),
              fill=badge_fill)
    text_box(bx, by, Inches(0.42), Inches(0.42), str(idx),
             size=13, bold=True, color=WHITE)

    text_box(step_x + X(0.60), ROW_Y + V(0.12),
             CARD_W - X(0.66), V(0.55),
             title, size=11, bold=True, color=NAVY,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

    illus_fn(step_x + X(0.12), ROW_Y + V(0.82),
             CARD_W - X(0.24), V(1.40))

    text_box(step_x + X(0.08), ROW_Y + V(2.38),
             CARD_W - X(0.16), V(0.85),
             body, size=8, color=GRAY_TXT, anchor=MSO_ANCHOR.TOP)


def arrow_between(step_x_right_edge):
    add_shape(MSO_SHAPE.RIGHT_ARROW,
              step_x_right_edge + X(0.03), ROW_Y + V(1.40),
              X(0.30), V(0.24), fill=NAVY_DEEP)


sx = [START + i * (CARD_W + GAP) for i in range(6)]

step_card(1, sx[0], BADGE_GREEN,  BG_GREEN,  "Radiologist\nIdea",
          "Identify an educational\nneed or workflow gap.",
          lambda x, y, w, h: placeholder(x, y, w, h,
                                         "[Radiologist\nillustration]"))
step_card(2, sx[1], BADGE_BLUE,   BG_BLUE,   "Prompt\nEngineering",
          "Describe the desired\nfeatures and behavior\nin natural language.",
          illus_prompt_bubble)
step_card(3, sx[2], BADGE_PURPLE, BG_PURPLE, "AI Agent\n(Assistant)",
          "AI agent interprets the\nprompt and creates a\nplan and components.",
          illus_ai_robot)
step_card(4, sx[3], BADGE_YELLOW, BG_YELLOW, "Code\nGeneration",
          "AI generates frontend,\nbackend, and database\ncode automatically.",
          illus_code_window)
step_card(5, sx[4], BADGE_TEAL,   BG_TEAL,   "Application\nBuilt",
          "Functional educational\ntool is created and\nready for use.",
          illus_app_screen)
step_card(6, sx[5], BADGE_GREEN,  BG_GREEN,  "Testing &\nDeployment",
          "Iterate, validate, and\ndeploy for learners.",
          lambda x, y, w, h: illus_cloud_checks(
              x, y, w, h,
              ["Test functionality", "Validate content", "Deploy securely"]))

for i in range(5):
    arrow_between(sx[i] + CARD_W)


# --- Real Example panel
RE_X, RE_Y, RE_W, RE_H = X(0.15), V(4.88), X(7.85), V(3.42)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RE_X, RE_Y, RE_W, RE_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.03)
add_shape(MSO_SHAPE.RECTANGLE, RE_X, RE_Y, RE_W, V(0.38), fill=NAVY_DEEP)
text_box(RE_X, RE_Y, RE_W, V(0.38),
         "Real Example: Prompt to Code",
         size=12, bold=True, color=WHITE)

PI_X, PI_Y, PI_W, PI_H = RE_X + X(0.15), RE_Y + V(0.50), X(3.60), V(2.80)
text_box(PI_X, PI_Y, PI_W, V(0.28),
         "Prompt Interface (Example)",
         size=10, bold=True, color=TITLE_GREEN, align=PP_ALIGN.LEFT)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          PI_X, PI_Y + V(0.32), PI_W, PI_H - V(0.32),
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.5, radius=0.05)
text_box(PI_X + X(0.18), PI_Y + V(0.42),
         PI_W - X(0.36), PI_H - V(0.70),
         "Build a web application for lung nodule detection\n"
         "training with the following:\n"
         "  • DICOM viewer\n"
         "  • Nodule annotation (point & circle)\n"
         "  • AI prediction overlay\n"
         "  • Immediate feedback and scoring\n"
         "  • Performance dashboard\n"
         "  • User authentication and case management",
         size=9, color=GRAY_TXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
add_shape(MSO_SHAPE.OVAL,
          PI_X + PI_W - X(0.34), PI_Y + PI_H - V(0.34),
          Inches(0.20), Inches(0.20), fill=BADGE_BLUE)

add_shape(MSO_SHAPE.RIGHT_ARROW,
          PI_X + PI_W + X(0.05), PI_Y + V(1.10),
          X(0.30), V(0.22), fill=BADGE_PURPLE)

CD_X = PI_X + PI_W + X(0.42)
CD_W = RE_X + RE_W - CD_X - X(0.15)
text_box(CD_X, PI_Y, CD_W, V(0.28),
         "AI-Generated Code (Example)",
         size=10, bold=True, color=TITLE_GREEN, align=PP_ALIGN.LEFT)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          CD_X, PI_Y + V(0.32), CD_W, PI_H - V(0.32),
          fill=CODE_BG, line=NAVY_DEEP, line_w=0.5, radius=0.04)
code_sample = (
    "import React from 'react';\n"
    "import { Viewer } from '@cornerstonejs/core';\n"
    "import { CircleRoi } from '@cornerstonejs/tools';\n"
    "\n"
    "function NoduleViewer({ imageIds }) {\n"
    "  const viewerRef = React.useRef(null);\n"
    "\n"
    "  React.useEffect(() => {\n"
    "    const element = viewerRef.current;\n"
    "    const viewer = new Viewer(element);\n"
    "    viewer.setImageIds(imageIds);\n"
    "    viewer.render();\n"
    "  }, [imageIds]);\n"
    "\n"
    "  return (\n"
    "    <div className=\"viewer-container\">\n"
    "      <div ref={viewerRef} className=\"viewer\" />\n"
    "    </div>\n"
    "  );\n"
    "}\n"
    "\n"
    "export default NoduleViewer;"
)
tb = current_slide.shapes.add_textbox(CD_X + X(0.10), PI_Y + V(0.40),
                                      CD_W - X(0.20), PI_H - V(0.50))
tf = tb.text_frame
tf.word_wrap = True
tf.margin_left = tf.margin_right = Emu(0)
tf.margin_top = tf.margin_bottom = Emu(0)
tf.clear()
for i, line in enumerate(code_sample.split("\n")):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = line if line else " "
    r.font.size = Pt(6)
    r.font.name = "Consolas"
    r.font.color.rgb = RGBColor(0xE8, 0xEC, 0xF1)


# --- Result panel
RR_X, RR_Y, RR_W, RR_H = X(8.15), V(4.88), X(5.05), V(3.42)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RR_X, RR_Y, RR_W, RR_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.03)
add_shape(MSO_SHAPE.RECTANGLE, RR_X, RR_Y, RR_W, V(0.38), fill=TITLE_GREEN)
text_box(RR_X, RR_Y, RR_W, V(0.38),
         "Result: Functional Educational Tool",
         size=12, bold=True, color=WHITE)

text_box(RR_X + X(0.15), RR_Y + V(0.42),
         RR_W - X(0.30), V(0.25),
         "Case 12  •  Level 3",
         size=8, bold=True, color=GRAY_TXT, align=PP_ALIGN.LEFT)

TS_X = RR_X + X(0.15)
TS_Y = RR_Y + V(0.72)
TS_W = X(1.00)
TS_H = V(2.50)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, TS_X, TS_Y, TS_W, TS_H,
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.4, radius=0.06)
text_box(TS_X, TS_Y + V(0.04), TS_W, V(0.22),
         "Tools", size=9, bold=True, color=GRAY_TXT)
for i, t in enumerate(["Point", "Circle", "AI Overlay", "Clear",
                       "Zoom", "Pan", "Window/Level"]):
    text_box(TS_X + X(0.08), TS_Y + V(0.28 + i*0.28),
             TS_W - X(0.12), V(0.25),
             "• " + t, size=7, color=GRAY_TXT, align=PP_ALIGN.LEFT)

CT_X = TS_X + TS_W + X(0.10)
CT_W = X(2.10)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, CT_X, TS_Y, CT_W, TS_H,
          fill=BLACK, line=GRAY_BORDER, line_w=0.4, radius=0.04)
text_box(CT_X, TS_Y, CT_W, TS_H,
         "[CT viewer\nscreenshot]",
         size=9, italic=True, color=RGBColor(0x88, 0x8F, 0x9A))

RC_X = CT_X + CT_W + X(0.10)
RC_W = RR_X + RR_W - RC_X - X(0.15)

FC_H = V(1.20)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RC_X, TS_Y, RC_W, FC_H,
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.4, radius=0.08)
text_box(RC_X + X(0.08), TS_Y + V(0.04),
         RC_W - X(0.16), V(0.20),
         "Feedback", size=8, bold=True, color=GRAY_TXT, align=PP_ALIGN.LEFT)
for i, (k, v) in enumerate([("Nodule Detected", "✓"),
                            ("AI Match", "0.92"),
                            ("Score", "85 / 100"),
                            ("Time", "14 sec")]):
    yy = TS_Y + V(0.26 + i*0.17)
    text_box(RC_X + X(0.08), yy, RC_W*0.60, V(0.17),
             k, size=6, color=GRAY_TXT, align=PP_ALIGN.LEFT)
    text_box(RC_X + RC_W - X(0.45), yy, X(0.37), V(0.17),
             v, size=6, bold=True, color=NAVY, align=PP_ALIGN.RIGHT)

add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          RC_X + X(0.08), TS_Y + FC_H - V(0.24),
          RC_W - X(0.16), V(0.18),
          fill=BADGE_BLUE, radius=0.3)
text_box(RC_X + X(0.08), TS_Y + FC_H - V(0.24),
         RC_W - X(0.16), V(0.18),
         "Next Case", size=7, bold=True, color=WHITE)

PC_Y = TS_Y + FC_H + V(0.10)
PC_H = TS_H - FC_H - V(0.10)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RC_X, PC_Y, RC_W, PC_H,
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.4, radius=0.08)
text_box(RC_X + X(0.08), PC_Y + V(0.04),
         RC_W - X(0.16), V(0.20),
         "Performance", size=8, bold=True, color=GRAY_TXT, align=PP_ALIGN.LEFT)
add_shape(MSO_SHAPE.RECTANGLE,
          RC_X + X(0.08), PC_Y + V(0.25),
          RC_W - X(0.16), V(0.38),
          fill=WHITE, line=GRAY_BORDER, line_w=0.4)
text_box(RC_X + X(0.08), PC_Y + V(0.25),
         RC_W - X(0.16), V(0.38),
         "[trend chart]",
         size=6, italic=True, color=GRAY_SOFT)
for i, (k, v) in enumerate([("Sensitivity", "88%"),
                            ("FP / case", "0.6"),
                            ("Cases Completed", "24 / 50")]):
    yy = PC_Y + V(0.70 + i*0.16)
    text_box(RC_X + X(0.08), yy, RC_W*0.65, V(0.15),
             k, size=6, color=GRAY_TXT, align=PP_ALIGN.LEFT)
    text_box(RC_X + RC_W - X(0.50), yy, X(0.42), V(0.15),
             v, size=6, bold=True, color=NAVY, align=PP_ALIGN.RIGHT)


# --- Bottom banner
BN_X, BN_Y, BN_W, BN_H = X(0.15), V(8.40), X(13.05), V(0.40)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, BN_X, BN_Y, BN_W, BN_H,
          fill=YELLOW_BG, line=YELLOW_BDR, line_w=0.75, radius=0.25)

px, py = BN_X + X(0.20), BN_Y + V(0.05)
add_shape(MSO_SHAPE.OVAL, px, py, Inches(0.12), Inches(0.12), fill=NAVY)
add_shape(MSO_SHAPE.OVAL, px + X(0.11), py, Inches(0.12), Inches(0.12), fill=NAVY)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          px - X(0.02), py + V(0.13), X(0.29), V(0.13),
          fill=NAVY, radius=0.4)

text_box(BN_X + X(0.65), BN_Y,
         BN_W - X(0.80), BN_H,
         "Empowering radiologists to build AI-powered educational tools"
         "—no formal programming experience required.",
         size=12, bold=True, color=NAVY)


# ---------- save ----------------------------------------------------------
prs.save(OUT)
print("Wrote 16:9 version to", OUT)
