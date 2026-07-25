"""Append a second slide ('Vibe Coding Workflow for Rapid Development of
Radiology Educational Tools') to the existing lung_nodule_figure.pptx."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

OUT = r"D:\Documents\QureAI_LungNodules\lung_nodule_figure.pptx"

# ---------- palette -------------------------------------------------------
NAVY         = RGBColor(0x0F, 0x24, 0x40)
NAVY_DEEP    = RGBColor(0x0B, 0x1E, 0x3A)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
BLACK        = RGBColor(0x00, 0x00, 0x00)
GRAY_TXT     = RGBColor(0x33, 0x3B, 0x45)
GRAY_SOFT    = RGBColor(0x6B, 0x72, 0x80)
GRAY_BORDER  = RGBColor(0xD0, 0xD5, 0xDB)
GRAY_PLACE   = RGBColor(0xF2, 0xF4, 0xF7)
YELLOW_BG    = RGBColor(0xFD, 0xF3, 0xD7)
YELLOW_BDR   = RGBColor(0xE6, 0xC6, 0x6F)

# step badges + card fills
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


# ---------- open existing deck + add slide -------------------------------
prs = Presentation(OUT)
slide = prs.slides.add_slide(prs.slide_layouts[6])   # blank


# ---------- helpers -------------------------------------------------------
def add_shape(kind, x, y, w, h, *, fill=None, line=None, line_w=None,
              radius=None, dashed=False):
    shp = slide.shapes.add_shape(kind, x, y, w, h)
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
    lines = text.split("\n")
    for i, line in enumerate(lines):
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
    tb = slide.shapes.add_textbox(x, y, w, h)
    put_text(tb, text, **kw)
    return tb


# ---------- title bar -----------------------------------------------------
TITLE_H = Inches(1.20)
tbar = add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, TITLE_H, fill=NAVY)
put_text(tbar,
         "Vibe Coding Workflow for Rapid Development\n"
         "of Radiology Educational Tools",
         size=26, bold=True, color=WHITE)


# ---------- six-step workflow row ----------------------------------------
ROW_Y  = Inches(1.35)
ROW_H  = Inches(3.30)
CARD_W = Inches(1.88)
GAP    = Inches(0.36)
START  = Inches(0.15)


def placeholder(x, y, w, h, label):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.5, radius=0.08)
    text_box(x, y, w, h, label,
             size=8, italic=True, color=GRAY_SOFT, align=PP_ALIGN.CENTER)


def illus_prompt_bubble(x, y, w, h):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.08)
    text_box(x + Inches(0.06), y + Inches(0.05),
             w - Inches(0.12), h - Inches(0.30),
             "Create an interactive\nCT viewer that allows\n"
             "nodule annotation,\nAI overlay comparison,\n"
             "scoring, and dashboard.",
             size=6, color=GRAY_TXT, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP)
    # small blue send button lower-right
    add_shape(MSO_SHAPE.OVAL,
              x + w - Inches(0.24), y + h - Inches(0.22),
              Inches(0.16), Inches(0.16),
              fill=BADGE_BLUE)


def illus_ai_robot(x, y, w, h):
    # head
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + w/2 - Inches(0.35), y + Inches(0.15),
              Inches(0.70), Inches(0.55),
              fill=WHITE, line=BADGE_PURPLE, line_w=1.25, radius=0.25)
    # eyes
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 - Inches(0.22), y + Inches(0.32),
              Inches(0.10), Inches(0.10), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 + Inches(0.12), y + Inches(0.32),
              Inches(0.10), Inches(0.10), fill=BADGE_PURPLE)
    # antenna
    add_shape(MSO_SHAPE.RECTANGLE,
              x + w/2 - Inches(0.01), y + Inches(0.05),
              Inches(0.02), Inches(0.12), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 - Inches(0.05), y - Inches(0.01),
              Inches(0.10), Inches(0.10), fill=BADGE_PURPLE)
    # headphones
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 - Inches(0.45), y + Inches(0.35),
              Inches(0.12), Inches(0.20), fill=BADGE_PURPLE)
    add_shape(MSO_SHAPE.OVAL,
              x + w/2 + Inches(0.33), y + Inches(0.35),
              Inches(0.12), Inches(0.20), fill=BADGE_PURPLE)
    # body
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + w/2 - Inches(0.45), y + Inches(0.80),
              Inches(0.90), Inches(0.45),
              fill=WHITE, line=BADGE_PURPLE, line_w=1.25, radius=0.3)


def illus_code_window(x, y, w, h):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.08)
    # title dots
    for i, c in enumerate((RGBColor(0xF2, 0x6C, 0x6B),
                           RGBColor(0xF3, 0xC0, 0x5A),
                           RGBColor(0x5E, 0xC6, 0x7D))):
        add_shape(MSO_SHAPE.OVAL,
                  x + Inches(0.08 + i*0.14), y + Inches(0.08),
                  Inches(0.10), Inches(0.10), fill=c)
    # </> glyph centered
    text_box(x, y + Inches(0.25), w, h - Inches(0.25),
             "</>", size=28, bold=True, color=BADGE_BLUE,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def illus_app_screen(x, y, w, h):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
              fill=NAVY_DEEP, line=GRAY_BORDER, line_w=0.5, radius=0.06)
    # title dots
    for i, c in enumerate((RGBColor(0xF2, 0x6C, 0x6B),
                           RGBColor(0xF3, 0xC0, 0x5A),
                           RGBColor(0x5E, 0xC6, 0x7D))):
        add_shape(MSO_SHAPE.OVAL,
                  x + Inches(0.06 + i*0.12), y + Inches(0.06),
                  Inches(0.08), Inches(0.08), fill=c)
    # CT panel (dark) on left
    add_shape(MSO_SHAPE.RECTANGLE,
              x + Inches(0.08), y + Inches(0.25),
              w*0.55, h - Inches(0.35),
              fill=BLACK)
    # dashboard panel on right
    add_shape(MSO_SHAPE.RECTANGLE,
              x + w*0.58 + Inches(0.08), y + Inches(0.25),
              w*0.38, h - Inches(0.35),
              fill=RGBColor(0x2A, 0x3A, 0x54))


def illus_cloud_checks(x, y, w, h, items):
    # cloud
    add_shape(MSO_SHAPE.CLOUD,
              x + w/2 - Inches(0.42), y + Inches(0.02),
              Inches(0.85), Inches(0.55), fill=NAVY)
    # upward arrow inside cloud
    add_shape(MSO_SHAPE.UP_ARROW,
              x + w/2 - Inches(0.09), y + Inches(0.15),
              Inches(0.18), Inches(0.30), fill=WHITE)
    # checklist
    for i, item in enumerate(items):
        yy = y + Inches(0.70 + i*0.27)
        add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  x + Inches(0.04), yy,
                  Inches(0.20), Inches(0.20),
                  fill=BADGE_GREEN, radius=0.25)
        text_box(x + Inches(0.04), yy,
                 Inches(0.20), Inches(0.20),
                 "✓", size=10, bold=True, color=WHITE,
                 anchor=MSO_ANCHOR.MIDDLE)
        text_box(x + Inches(0.28), yy - Inches(0.02),
                 w - Inches(0.30), Inches(0.24),
                 item, size=9, color=GRAY_TXT,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


def step_card(idx, step_x, badge_fill, bg_fill, title, body, illus_fn):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, step_x, ROW_Y, CARD_W, ROW_H,
              fill=bg_fill, line=GRAY_BORDER, line_w=0.5, radius=0.04)

    # badge
    bx = step_x + Inches(0.13)
    by = ROW_Y + Inches(0.15)
    add_shape(MSO_SHAPE.OVAL, bx, by, Inches(0.45), Inches(0.45),
              fill=badge_fill)
    text_box(bx, by, Inches(0.45), Inches(0.45), str(idx),
             size=14, bold=True, color=WHITE)

    # title to right of badge
    text_box(step_x + Inches(0.62), ROW_Y + Inches(0.12),
             CARD_W - Inches(0.68), Inches(0.55),
             title, size=12, bold=True, color=NAVY,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

    # illustration
    ill_x = step_x + Inches(0.12)
    ill_y = ROW_Y + Inches(0.82)
    ill_w = CARD_W - Inches(0.24)
    ill_h = Inches(1.40)
    illus_fn(ill_x, ill_y, ill_w, ill_h)

    # body text
    text_box(step_x + Inches(0.08), ROW_Y + Inches(2.38),
             CARD_W - Inches(0.16), Inches(0.85),
             body, size=9, color=GRAY_TXT,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP)


def arrow_between(step_x_right_edge):
    ax = step_x_right_edge + Inches(0.03)
    ay = ROW_Y + Inches(1.40)
    add_shape(MSO_SHAPE.RIGHT_ARROW, ax, ay, Inches(0.30), Inches(0.24),
              fill=NAVY_DEEP)


# step positions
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


# ---------- bottom-left panel: Real Example ------------------------------
RE_X, RE_Y, RE_W, RE_H = Inches(0.15), Inches(4.88), Inches(7.85), Inches(3.42)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RE_X, RE_Y, RE_W, RE_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.03)
# title bar
add_shape(MSO_SHAPE.RECTANGLE, RE_X, RE_Y, RE_W, Inches(0.38),
          fill=NAVY_DEEP)
text_box(RE_X, RE_Y, RE_W, Inches(0.38),
         "Real Example: Prompt to Code",
         size=13, bold=True, color=WHITE)

# Prompt interface sub-card
PI_X, PI_Y, PI_W, PI_H = RE_X + Inches(0.15), RE_Y + Inches(0.50), Inches(3.60), Inches(2.80)
text_box(PI_X, PI_Y, PI_W, Inches(0.28),
         "Prompt Interface (Example)",
         size=11, bold=True, color=TITLE_GREEN, align=PP_ALIGN.LEFT)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          PI_X, PI_Y + Inches(0.32), PI_W, PI_H - Inches(0.32),
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.5, radius=0.05)
text_box(PI_X + Inches(0.18), PI_Y + Inches(0.42),
         PI_W - Inches(0.36), PI_H - Inches(0.70),
         "Build a web application for lung nodule detection\n"
         "training with the following:\n"
         "  • DICOM viewer\n"
         "  • Nodule annotation (point & circle)\n"
         "  • AI prediction overlay\n"
         "  • Immediate feedback and scoring\n"
         "  • Performance dashboard\n"
         "  • User authentication and case management",
         size=10, color=GRAY_TXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
# send button
add_shape(MSO_SHAPE.OVAL,
          PI_X + PI_W - Inches(0.34), PI_Y + PI_H - Inches(0.34),
          Inches(0.22), Inches(0.22), fill=BADGE_BLUE)

# Arrow between
add_shape(MSO_SHAPE.RIGHT_ARROW,
          PI_X + PI_W + Inches(0.05), PI_Y + Inches(1.10),
          Inches(0.30), Inches(0.22), fill=BADGE_PURPLE)

# Code sub-card
CD_X = PI_X + PI_W + Inches(0.42)
CD_W = RE_X + RE_W - CD_X - Inches(0.15)
text_box(CD_X, PI_Y, CD_W, Inches(0.28),
         "AI-Generated Code (Example)",
         size=11, bold=True, color=TITLE_GREEN, align=PP_ALIGN.LEFT)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          CD_X, PI_Y + Inches(0.32), CD_W, PI_H - Inches(0.32),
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
tb = slide.shapes.add_textbox(CD_X + Inches(0.10), PI_Y + Inches(0.40),
                               CD_W - Inches(0.20), PI_H - Inches(0.50))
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
    r.font.size = Pt(7)
    r.font.name = "Consolas"
    r.font.color.rgb = RGBColor(0xE8, 0xEC, 0xF1)


# ---------- bottom-right panel: Result ----------------------------------
RR_X, RR_Y, RR_W, RR_H = Inches(8.15), Inches(4.88), Inches(5.05), Inches(3.42)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RR_X, RR_Y, RR_W, RR_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.03)
# green title bar
add_shape(MSO_SHAPE.RECTANGLE, RR_X, RR_Y, RR_W, Inches(0.38),
          fill=TITLE_GREEN)
text_box(RR_X, RR_Y, RR_W, Inches(0.38),
         "Result: Functional Educational Tool",
         size=13, bold=True, color=WHITE)

# subheader
text_box(RR_X + Inches(0.15), RR_Y + Inches(0.42),
         RR_W - Inches(0.30), Inches(0.25),
         "Case 12  •  Level 3",
         size=9, bold=True, color=GRAY_TXT, align=PP_ALIGN.LEFT)

# left tools sidebar
TS_X = RR_X + Inches(0.15)
TS_Y = RR_Y + Inches(0.72)
TS_W = Inches(1.00)
TS_H = Inches(2.50)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, TS_X, TS_Y, TS_W, TS_H,
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.4, radius=0.06)
text_box(TS_X, TS_Y + Inches(0.04), TS_W, Inches(0.22),
         "Tools", size=9, bold=True, color=GRAY_TXT)
tools = ["Point", "Circle", "AI Overlay", "Clear",
         "Zoom", "Pan", "Window/Level"]
for i, t in enumerate(tools):
    text_box(TS_X + Inches(0.08), TS_Y + Inches(0.30 + i*0.30),
             TS_W - Inches(0.12), Inches(0.25),
             "• " + t,
             size=7, color=GRAY_TXT, align=PP_ALIGN.LEFT)

# CT image placeholder
CT_X = TS_X + TS_W + Inches(0.10)
CT_W = Inches(2.10)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, CT_X, TS_Y, CT_W, TS_H,
          fill=BLACK, line=GRAY_BORDER, line_w=0.4, radius=0.04)
text_box(CT_X, TS_Y, CT_W, TS_H,
         "[CT viewer\nscreenshot]",
         size=9, italic=True, color=RGBColor(0x88, 0x8F, 0x9A))

# right cards (Feedback / Performance)
RC_X = CT_X + CT_W + Inches(0.10)
RC_W = RR_X + RR_W - RC_X - Inches(0.15)

# Feedback card
FC_H = Inches(1.20)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RC_X, TS_Y, RC_W, FC_H,
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.4, radius=0.08)
text_box(RC_X + Inches(0.08), TS_Y + Inches(0.04),
         RC_W - Inches(0.16), Inches(0.20),
         "Feedback", size=9, bold=True, color=GRAY_TXT,
         align=PP_ALIGN.LEFT)
fb_rows = [("Nodule Detected", "✓"),
           ("AI Match", "0.92"),
           ("Score", "85 / 100"),
           ("Time", "14 sec")]
for i, (k, v) in enumerate(fb_rows):
    yy = TS_Y + Inches(0.26 + i*0.17)
    text_box(RC_X + Inches(0.08), yy, RC_W*0.60, Inches(0.17),
             k, size=6, color=GRAY_TXT, align=PP_ALIGN.LEFT)
    text_box(RC_X + RC_W - Inches(0.45), yy, Inches(0.37), Inches(0.17),
             v, size=6, bold=True, color=NAVY, align=PP_ALIGN.RIGHT)

# Next Case button
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          RC_X + Inches(0.08), TS_Y + FC_H - Inches(0.24),
          RC_W - Inches(0.16), Inches(0.18),
          fill=BADGE_BLUE, radius=0.3)
text_box(RC_X + Inches(0.08), TS_Y + FC_H - Inches(0.24),
         RC_W - Inches(0.16), Inches(0.18),
         "Next Case", size=7, bold=True, color=WHITE)

# Performance card
PC_Y = TS_Y + FC_H + Inches(0.10)
PC_H = TS_H - FC_H - Inches(0.10)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RC_X, PC_Y, RC_W, PC_H,
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.4, radius=0.08)
text_box(RC_X + Inches(0.08), PC_Y + Inches(0.04),
         RC_W - Inches(0.16), Inches(0.20),
         "Performance", size=9, bold=True, color=GRAY_TXT,
         align=PP_ALIGN.LEFT)
# mini trend (freeform not reliable — use a placeholder rectangle)
add_shape(MSO_SHAPE.RECTANGLE,
          RC_X + Inches(0.08), PC_Y + Inches(0.25),
          RC_W - Inches(0.16), Inches(0.38),
          fill=WHITE, line=GRAY_BORDER, line_w=0.4)
text_box(RC_X + Inches(0.08), PC_Y + Inches(0.25),
         RC_W - Inches(0.16), Inches(0.38),
         "[trend chart]",
         size=6, italic=True, color=GRAY_SOFT)
perf = [("Sensitivity",       "88%"),
        ("FP / case",         "0.6"),
        ("Cases Completed",   "24 / 50")]
for i, (k, v) in enumerate(perf):
    yy = PC_Y + Inches(0.70 + i*0.16)
    text_box(RC_X + Inches(0.08), yy, RC_W*0.65, Inches(0.15),
             k, size=6, color=GRAY_TXT, align=PP_ALIGN.LEFT)
    text_box(RC_X + RC_W - Inches(0.50), yy, Inches(0.42), Inches(0.15),
             v, size=6, bold=True, color=NAVY, align=PP_ALIGN.RIGHT)


# ---------- bottom banner -------------------------------------------------
BN_X, BN_Y, BN_W, BN_H = Inches(0.15), Inches(8.40), Inches(13.05), Inches(0.40)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, BN_X, BN_Y, BN_W, BN_H,
          fill=YELLOW_BG, line=YELLOW_BDR, line_w=0.75, radius=0.25)

# simple "people" glyph — two overlapping circles
px, py = BN_X + Inches(0.20), BN_Y + Inches(0.05)
add_shape(MSO_SHAPE.OVAL, px + Inches(0.00), py, Inches(0.14), Inches(0.14),
          fill=NAVY)
add_shape(MSO_SHAPE.OVAL, px + Inches(0.13), py, Inches(0.14), Inches(0.14),
          fill=NAVY)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          px - Inches(0.02), py + Inches(0.15), Inches(0.32), Inches(0.15),
          fill=NAVY, radius=0.4)

text_box(BN_X + Inches(0.65), BN_Y,
         BN_W - Inches(0.80), BN_H,
         "Empowering radiologists to build AI-powered educational tools"
         "—no formal programming experience required.",
         size=13, bold=True, color=NAVY, align=PP_ALIGN.CENTER)


# ---------- save ----------------------------------------------------------
prs.save(OUT)
print("Appended slide 2 to", OUT)
