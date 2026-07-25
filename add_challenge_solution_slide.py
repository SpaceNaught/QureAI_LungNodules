"""Append slide 4 — Key Challenge and Solution / Flexible Image Storage —
to lung_nodule_figure.pptx at 16:9."""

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

# palette
NAVY         = RGBColor(0x0F, 0x24, 0x40)
NAVY_DEEP    = RGBColor(0x0B, 0x1E, 0x3A)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
GREEN_BORDER = RGBColor(0x15, 0x80, 0x3D)
GREEN_BG     = RGBColor(0xE8, 0xF5, 0xE8)
YELLOW_DARK  = RGBColor(0xC8, 0x8E, 0x2E)
YELLOW_LIGHT = RGBColor(0xFE, 0xF3, 0xC7)
PURPLE       = RGBColor(0x6A, 0x4C, 0xB5)
PURPLE_LIGHT = RGBColor(0xEE, 0xEC, 0xF4)
BLUE_MS      = RGBColor(0x00, 0x78, 0xD4)   # OneDrive blue
BLUE_LIGHT   = RGBColor(0xE5, 0xF2, 0xFB)
FOLDER_YEL   = RGBColor(0xE8, 0xB4, 0x4A)
FOLDER_BG    = RGBColor(0xFD, 0xF4, 0xDA)
GRAY_TXT     = RGBColor(0x33, 0x3B, 0x45)
GRAY_SOFT    = RGBColor(0x6B, 0x72, 0x80)
GRAY_BORDER  = RGBColor(0xD0, 0xD5, 0xDB)
GRAY_PLACE   = RGBColor(0xF3, 0xF5, 0xF8)
RED_DOT      = RGBColor(0xD4, 0x3F, 0x3F)
BADGE_GREEN  = RGBColor(0x4F, 0x9A, 0x43)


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


# ---------- title -------------------------------------------------------
tbar = add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, V(1.00),
                 fill=NAVY)
text_box(0, V(0.10), prs.slide_width, V(0.42),
         "Key Challenge and Solution:",
         size=22, bold=True, color=WHITE)
text_box(0, V(0.52), prs.slide_width, V(0.38),
         "Flexible Image Storage: Connect to OneDrive or Local Folders",
         size=14, bold=True, color=RGBColor(0xBB, 0xD8, 0xFF))


# ---------- left column helpers -----------------------------------------
LCOL_X = X(0.20)
LCOL_W = X(5.10)

def section_card(y, h, badge_color, badge_icon, badge_font,
                 label, label_color, body):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, LCOL_X, y, LCOL_W, h,
              fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.04)
    # badge
    add_shape(MSO_SHAPE.OVAL,
              LCOL_X + X(0.22), y + V(0.22),
              Inches(0.55), Inches(0.55), fill=badge_color)
    text_box(LCOL_X + X(0.22), y + V(0.22),
             Inches(0.55), Inches(0.55),
             badge_icon, size=18, bold=True, color=WHITE, font=badge_font)
    # label
    text_box(LCOL_X + X(0.92), y + V(0.22),
             LCOL_W - X(1.00), V(0.32),
             label, size=13, bold=True, color=label_color,
             align=PP_ALIGN.LEFT)
    # body
    text_box(LCOL_X + X(0.92), y + V(0.58),
             LCOL_W - X(1.00), V(h_to_n(h) - 0.72),
             body, size=10, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)


def h_to_n(h_val):
    """Recover the source n from V(n). h_val is EMU."""
    return h_val / 914400 / SCALE_V


# ---------- Challenge card ----------------------------------------------
CH_Y, CH_H = V(1.18), V(1.30)
section_card(CH_Y, CH_H, GREEN_BORDER, "!", "Calibri",
             "CHALLENGE", GREEN_BORDER,
             "Creating a training tool that can securely access images "
             "from different environments without complex setup or "
             "data transfer.")


# ---------- Solution card (with Data Source Options) -------------------
SO_Y, SO_H = V(2.55), V(2.40)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, LCOL_X, SO_Y, LCOL_W, SO_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.04)
add_shape(MSO_SHAPE.OVAL,
          LCOL_X + X(0.22), SO_Y + V(0.22),
          Inches(0.55), Inches(0.55), fill=YELLOW_DARK)
text_box(LCOL_X + X(0.22), SO_Y + V(0.22), Inches(0.55), Inches(0.55),
         "\U0001F4A1", size=18, color=WHITE, font="Segoe UI Emoji")
text_box(LCOL_X + X(0.92), SO_Y + V(0.22),
         LCOL_W - X(1.00), V(0.32),
         "SOLUTION", size=13, bold=True, color=YELLOW_DARK,
         align=PP_ALIGN.LEFT)
text_box(LCOL_X + X(0.92), SO_Y + V(0.58),
         LCOL_W - X(1.00), V(0.80),
         "Implemented flexible data input options that allow users to "
         "connect to OneDrive or select a local folder on their computer "
         "to load DICOM images.",
         size=10, color=GRAY_TXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)

# Data Source Options divider + label
add_shape(MSO_SHAPE.RECTANGLE,
          LCOL_X + X(0.25), SO_Y + V(1.55),
          X(0.80), Emu(6350), fill=GRAY_BORDER)
add_shape(MSO_SHAPE.RECTANGLE,
          LCOL_X + LCOL_W - X(1.05), SO_Y + V(1.55),
          X(0.80), Emu(6350), fill=GRAY_BORDER)
text_box(LCOL_X, SO_Y + V(1.42), LCOL_W, V(0.28),
         "Data Source Options",
         size=10, bold=True, color=GRAY_TXT)

# Two sub-cards side by side
SUB_Y = SO_Y + V(1.75)
SUB_H = V(0.60)
SUB_W = (LCOL_W - X(0.45)) / 2     # two halves with gap

# OneDrive sub-card
SUB1_X = LCOL_X + X(0.15)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, SUB1_X, SUB_Y, SUB_W, SUB_H,
          fill=BLUE_LIGHT, line=GRAY_BORDER, line_w=0.4, radius=0.12)
# cloud icon
add_shape(MSO_SHAPE.CLOUD,
          SUB1_X + X(0.12), SUB_Y + V(0.13),
          Inches(0.45), Inches(0.30), fill=BLUE_MS)
text_box(SUB1_X + X(0.68), SUB_Y + V(0.05),
         SUB_W - X(0.75), V(0.25),
         "OneDrive", size=10, bold=True, color=NAVY,
         align=PP_ALIGN.LEFT)
text_box(SUB1_X + X(0.68), SUB_Y + V(0.30),
         SUB_W - X(0.75), V(0.25),
         "Connect via OneDrive link",
         size=8, color=GRAY_TXT, align=PP_ALIGN.LEFT)

# Local Folder sub-card
SUB2_X = SUB1_X + SUB_W + X(0.15)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, SUB2_X, SUB_Y, SUB_W, SUB_H,
          fill=FOLDER_BG, line=GRAY_BORDER, line_w=0.4, radius=0.12)
# folder icon (rounded rect with tab)
add_shape(MSO_SHAPE.RECTANGLE,
          SUB2_X + X(0.15), SUB_Y + V(0.14),
          Inches(0.22), Inches(0.08), fill=FOLDER_YEL)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          SUB2_X + X(0.12), SUB_Y + V(0.20),
          Inches(0.38), Inches(0.24),
          fill=FOLDER_YEL, radius=0.12)
text_box(SUB2_X + X(0.62), SUB_Y + V(0.05),
         SUB_W - X(0.70), V(0.25),
         "Local Folder", size=10, bold=True, color=NAVY,
         align=PP_ALIGN.LEFT)
text_box(SUB2_X + X(0.62), SUB_Y + V(0.30),
         SUB_W - X(0.70), V(0.25),
         "Browse and select a folder",
         size=8, color=GRAY_TXT, align=PP_ALIGN.LEFT)


# ---------- Impact card -------------------------------------------------
IM_Y, IM_H = V(5.05), V(2.60)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, LCOL_X, IM_Y, LCOL_W, IM_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.04)
add_shape(MSO_SHAPE.OVAL,
          LCOL_X + X(0.22), IM_Y + V(0.22),
          Inches(0.55), Inches(0.55), fill=PURPLE)
text_box(LCOL_X + X(0.22), IM_Y + V(0.22), Inches(0.55), Inches(0.55),
         "\U0001F4CA", size=18, color=WHITE, font="Segoe UI Emoji")
text_box(LCOL_X + X(0.92), IM_Y + V(0.22),
         LCOL_W - X(1.00), V(0.32),
         "IMPACT", size=13, bold=True, color=PURPLE,
         align=PP_ALIGN.LEFT)

impact_items = [
    "Works locally with your own data OR online",
    "Add new cases or new use cases very easily",
    "Can be customized for different scenarios",
    "Can be used privately within institutions",
]
for i, item in enumerate(impact_items):
    yy = IM_Y + V(0.80 + i*0.42)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              LCOL_X + X(0.30), yy,
              Inches(0.22), Inches(0.22),
              fill=BADGE_GREEN, radius=0.25)
    text_box(LCOL_X + X(0.30), yy,
             Inches(0.22), Inches(0.22),
             "✓", size=11, bold=True, color=WHITE)
    text_box(LCOL_X + X(0.60), yy - V(0.03),
             LCOL_W - X(0.70), V(0.30),
             item, size=10, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


# ============= RIGHT COLUMN =============================================
RCOL_X = X(5.45)
RCOL_W = X(7.70)

# Header band
HB_Y, HB_H = V(1.18), V(0.45)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RCOL_X, HB_Y, RCOL_W, HB_H,
          fill=GREEN_BORDER, radius=0.20)
text_box(RCOL_X, HB_Y, RCOL_W, HB_H,
         "Flexible and Secure Access to Your Data",
         size=13, bold=True, color=WHITE)

# Screenshot mockup area (big placeholder w/ internal structure)
SM_Y, SM_H = V(1.75), V(4.05)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, RCOL_X, SM_Y, RCOL_W, SM_H,
          fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.5, radius=0.03)

# Two option columns inside
OPT_H = SM_H - V(0.55)
OPT_Y = SM_Y + V(0.45)
OPT_W = (RCOL_W - X(0.60)) / 2

# Option 1 label
add_shape(MSO_SHAPE.CLOUD,
          RCOL_X + X(0.20), SM_Y + V(0.10),
          Inches(0.28), Inches(0.22), fill=BLUE_MS)
text_box(RCOL_X + X(0.55), SM_Y + V(0.08),
         OPT_W, V(0.28),
         "Option 1: Connect via OneDrive",
         size=11, bold=True, color=NAVY, align=PP_ALIGN.LEFT)

# Option 1 screenshot placeholder
OPT1_X = RCOL_X + X(0.15)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          OPT1_X, OPT_Y, OPT_W, OPT_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.04)
# fake window chrome
add_shape(MSO_SHAPE.RECTANGLE,
          OPT1_X, OPT_Y, OPT_W, V(0.25), fill=RGBColor(0xEE, 0xF0, 0xF3))
for i, c in enumerate((RGBColor(0xF2, 0x6C, 0x6B),
                       RGBColor(0xF3, 0xC0, 0x5A),
                       RGBColor(0x5E, 0xC6, 0x7D))):
    add_shape(MSO_SHAPE.OVAL,
              OPT1_X + X(0.05 + i*0.14), OPT_Y + V(0.07),
              Inches(0.10), Inches(0.10), fill=c)
text_box(OPT1_X, OPT_Y, OPT_W, V(0.25),
         "NodulePro  •  OneDrive Connection",
         size=8, bold=True, color=GRAY_TXT)
# Connect-to-OneDrive visual
add_shape(MSO_SHAPE.CLOUD,
          OPT1_X + OPT_W/2 - Inches(0.45), OPT_Y + V(0.55),
          Inches(0.90), Inches(0.60), fill=BLUE_MS)
text_box(OPT1_X, OPT_Y + V(1.25), OPT_W, V(0.30),
         "Connect to OneDrive",
         size=10, bold=True, color=NAVY)
# link input row
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          OPT1_X + X(0.20), OPT_Y + V(1.70),
          OPT_W - X(0.40), V(0.30),
          fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.15)
text_box(OPT1_X + X(0.28), OPT_Y + V(1.70),
         OPT_W - X(0.56), V(0.30),
         "OneDrive link...", size=8, italic=True, color=GRAY_SOFT,
         align=PP_ALIGN.LEFT)
# Big blue Connect button
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          OPT1_X + X(0.20), OPT_Y + V(2.15),
          OPT_W - X(0.40), V(0.34),
          fill=BLUE_MS, radius=0.25)
text_box(OPT1_X + X(0.20), OPT_Y + V(2.15),
         OPT_W - X(0.40), V(0.34),
         "Connect to OneDrive", size=9, bold=True, color=WHITE)

# "OR" circle between options
OR_X = OPT1_X + OPT_W + X(0.12)
OR_Y = OPT_Y + OPT_H/2 - Inches(0.20)
add_shape(MSO_SHAPE.OVAL, OR_X, OR_Y, Inches(0.40), Inches(0.40),
          fill=NAVY)
text_box(OR_X, OR_Y, Inches(0.40), Inches(0.40),
         "OR", size=10, bold=True, color=WHITE)

# Option 2 label
OPT2_X = OPT1_X + OPT_W + X(0.60)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          OPT2_X - X(0.37), SM_Y + V(0.13),
          Inches(0.28), Inches(0.22), fill=FOLDER_YEL, radius=0.1)
text_box(OPT2_X, SM_Y + V(0.08),
         OPT_W, V(0.28),
         "Option 2: Select a Local Folder",
         size=11, bold=True, color=NAVY, align=PP_ALIGN.LEFT)

# Option 2 screenshot placeholder - two mini windows stacked
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          OPT2_X - X(0.05), OPT_Y, OPT_W, OPT_H,
          fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.04)
# NodulePro folder selector mock
NP_X = OPT2_X
NP_W = OPT_W - X(0.20)
add_shape(MSO_SHAPE.RECTANGLE, NP_X, OPT_Y + V(0.10),
          NP_W, V(0.25), fill=NAVY_DEEP)
text_box(NP_X, OPT_Y + V(0.10), NP_W, V(0.25),
         "NodulePro  •  Select Dataset Folder",
         size=7, bold=True, color=WHITE)
add_shape(MSO_SHAPE.RECTANGLE,
          NP_X, OPT_Y + V(0.35), NP_W, V(1.35),
          fill=NAVY_DEEP)
text_box(NP_X, OPT_Y + V(0.45), NP_W, V(0.25),
         "Select Folder", size=9, bold=True, color=WHITE)
# folder glyph
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          NP_X + NP_W/2 - Inches(0.30),
          OPT_Y + V(0.80),
          Inches(0.60), Inches(0.38),
          fill=FOLDER_YEL, radius=0.12)
text_box(NP_X, OPT_Y + V(1.25), NP_W, V(0.25),
         "Choose Your Scan Directory", size=7, color=WHITE)
# Windows Explorer mock
EX_Y = OPT_Y + V(1.80)
add_shape(MSO_SHAPE.RECTANGLE, NP_X, EX_Y,
          NP_W, V(0.22), fill=RGBColor(0xF0, 0xF0, 0xF0))
text_box(NP_X, EX_Y, NP_W, V(0.22),
         "Select Dataset Folder",
         size=7, bold=True, color=GRAY_TXT)
add_shape(MSO_SHAPE.RECTANGLE, NP_X, EX_Y + V(0.22),
          NP_W, V(0.80), fill=WHITE, line=GRAY_BORDER, line_w=0.4)
for i, (name, date) in enumerate([
    (".claude",   "12/14/2025"),
    (".vs",       "12/10/2025"),
    ("build",     "12/14/2025"),
    ("data",      "12/14/2025"),
]):
    row_y = EX_Y + V(0.28 + i*0.17)
    text_box(NP_X + X(0.08), row_y, NP_W*0.55, V(0.17),
             "\U0001F4C1  " + name, size=6, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, font="Segoe UI Emoji")
    text_box(NP_X + NP_W*0.58, row_y, NP_W*0.40, V(0.17),
             date, size=6, color=GRAY_TXT, align=PP_ALIGN.LEFT)


# ---------- feature tiles at bottom of right column ---------------------
FT_Y, FT_H = V(5.95), V(1.55)
FT_START = RCOL_X
features = [
    ("Secure & Private",
     "Keep data within\nyour institution\nor device.",
     GREEN_BORDER, "\U0001F6E1"),        # shield
    ("Flexible Access",
     "Work offline with local\ndata or online via\nOneDrive.",
     BLUE_MS, "☁"),                 # cloud
    ("Easy to Expand",
     "Add new cases or\nuse cases with\nminimal effort.",
     PURPLE, "+"),
    ("Customizable",
     "Adapt the tool to your\ntraining scenarios and\ninstitutional needs.",
     PURPLE, "\U0001F465"),              # people
]
FT_GAP = X(0.10)
FT_W = (RCOL_W - FT_GAP * 3) / 4
for i, (title, desc, color, icon) in enumerate(features):
    tx = FT_START + i * (FT_W + FT_GAP)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, tx, FT_Y, FT_W, FT_H,
              fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.05)
    # icon circle
    add_shape(MSO_SHAPE.OVAL,
              tx + X(0.12), FT_Y + V(0.18),
              Inches(0.38), Inches(0.38), fill=color)
    text_box(tx + X(0.12), FT_Y + V(0.18),
             Inches(0.38), Inches(0.38),
             icon, size=12, color=WHITE, font="Segoe UI Emoji")
    text_box(tx + X(0.55), FT_Y + V(0.20),
             FT_W - X(0.60), V(0.30),
             title, size=10, bold=True, color=NAVY,
             align=PP_ALIGN.LEFT)
    text_box(tx + X(0.12), FT_Y + V(0.65),
             FT_W - X(0.24), V(0.85),
             desc, size=8, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)


# ---------- bottom banner ----------------------------------------------
BN_Y, BN_H = V(8.00), V(0.85)
add_shape(MSO_SHAPE.RECTANGLE, 0, BN_Y, prs.slide_width, BN_H, fill=NAVY)

# target icon
tx0 = X(3.30)
ty0 = BN_Y + V(0.18)
add_shape(MSO_SHAPE.OVAL, tx0, ty0, Inches(0.48), Inches(0.48), fill=WHITE)
add_shape(MSO_SHAPE.OVAL,
          tx0 + Inches(0.06), ty0 + Inches(0.06),
          Inches(0.36), Inches(0.36), fill=NAVY)
add_shape(MSO_SHAPE.OVAL,
          tx0 + Inches(0.12), ty0 + Inches(0.12),
          Inches(0.24), Inches(0.24), fill=WHITE)
add_shape(MSO_SHAPE.OVAL,
          tx0 + Inches(0.18), ty0 + Inches(0.18),
          Inches(0.12), Inches(0.12), fill=RED_DOT)

text_box(X(3.90), BN_Y, X(9.30), BN_H,
         "Focused problem-solving enabled rapid development of a functional\n"
         "AI-powered educational tool using vibe coding.",
         size=14, bold=True, color=WHITE, align=PP_ALIGN.LEFT)


# ---------- save -------------------------------------------------------
prs.save(OUT)
print("Appended slide 4 to", OUT)
