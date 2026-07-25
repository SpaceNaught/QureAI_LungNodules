"""Append slide 3 — Variability in Lung Nodule Detection (dataset-overview
variant) to lung_nodule_figure.pptx at 16:9."""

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

# palette (same as other slides)
NAVY        = RGBColor(0x0F, 0x24, 0x40)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
RED_BORDER  = RGBColor(0xB9, 0x1C, 0x1C)
RED_DARK    = RGBColor(0xB1, 0x1E, 0x1E)
RED_BG      = RGBColor(0xFD, 0xEC, 0xEC)
RED_CAP     = RGBColor(0xFB, 0xDE, 0xDE)
GREEN_BORDER= RGBColor(0x15, 0x80, 0x3D)
GREEN_DARK  = RGBColor(0x15, 0x6B, 0x33)
GREEN_BG    = RGBColor(0xE8, 0xF5, 0xE8)
GREEN_CAP   = RGBColor(0xD8, 0xED, 0xD8)
YELLOW_BG   = RGBColor(0xFE, 0xF3, 0xC7)
YELLOW_BDR  = RGBColor(0xE6, 0xC6, 0x6F)
GRAY_TXT    = RGBColor(0x33, 0x3B, 0x45)
GRAY_SOFT   = RGBColor(0x6B, 0x72, 0x80)
GRAY_PLACE  = RGBColor(0xF1, 0xF3, 0xF5)
GRAY_BORDER = RGBColor(0xD0, 0xD5, 0xDB)
BLUE_DASH   = RGBColor(0x2F, 0x6F, 0xD4)
STAT_BG     = RGBColor(0xE8, 0xEE, 0xF6)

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


# ---------- title --------------------------------------------------------
tbar = add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, V(0.78), fill=NAVY)
put_text(tbar,
         "Variability in Lung Nodule Detection: The Clinical Training Gap",
         size=24, bold=True, color=WHITE)


# ---------- Panel A ------------------------------------------------------
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          X(0.22), V(0.92), X(6.05), V(4.78),
          fill=RED_BG, line=RED_BORDER, line_w=2.25, radius=0.04)

text_box(X(0.22), V(1.05), X(6.05), V(0.45),
         "A. Missed Detection", size=20, bold=True, color=RED_DARK)
text_box(X(0.22), V(1.50), X(6.05), V(0.35),
         "Originally missed by interpreting radiologist",
         size=12, italic=True, color=RED_DARK)

img_A = add_shape(MSO_SHAPE.RECTANGLE,
                  X(1.62), V(1.95), X(3.25), V(2.60),
                  fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.75)
put_text(img_A, "Chest X-ray placeholder\n(right-click → Change Picture)",
         size=10, italic=True, color=GRAY_SOFT)

# red dashed marker overlay
add_shape(MSO_SHAPE.OVAL,
          X(2.88), V(2.65), Inches(0.40), Inches(0.40),
          line=RED_BORDER, line_w=2.25, dashed=True)

cap_A = add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  X(0.30), V(4.70), X(5.89), V(0.90),
                  fill=RED_CAP, radius=0.08)
put_text(cap_A,
         "Missed detection of a subtle pulmonary nodule\n"
         "during routine interpretation.",
         size=12, color=GRAY_TXT)


# ---------- Panel B ------------------------------------------------------
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          X(6.50), V(0.92), X(5.55), V(4.78),
          fill=GREEN_BG, line=GREEN_BORDER, line_w=2.25, radius=0.04)

text_box(X(6.50), V(1.05), X(5.55), V(0.45),
         "B. Confirmed Detection", size=20, bold=True, color=GREEN_DARK)
text_box(X(6.50), V(1.50), X(5.55), V(0.35),
         "Confirmed by experienced radiologist and AI",
         size=12, italic=True, color=GREEN_DARK)

# two sub-image labels
text_box(X(6.70), V(1.90), X(2.45), V(0.25),
         "CT Image (Follow-up)", size=10, bold=True, color=GREEN_DARK)
text_box(X(9.35), V(1.90), X(2.45), V(0.25),
         "AI Output", size=10, bold=True, color=GREEN_DARK)

# two image placeholders
img_B1 = add_shape(MSO_SHAPE.RECTANGLE,
                   X(6.70), V(2.22), X(2.45), V(2.33),
                   fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.75)
put_text(img_B1, "CT image\nplaceholder",
         size=9, italic=True, color=GRAY_SOFT)

img_B2 = add_shape(MSO_SHAPE.RECTANGLE,
                   X(9.35), V(2.22), X(2.45), V(2.33),
                   fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.75)
put_text(img_B2, "AI output\nplaceholder",
         size=9, italic=True, color=GRAY_SOFT)

# green markers on each image (solid circles)
add_shape(MSO_SHAPE.OVAL,
          X(7.45), V(2.75), Inches(0.35), Inches(0.35),
          line=GREEN_BORDER, line_w=2.5)
add_shape(MSO_SHAPE.OVAL,
          X(10.00), V(2.95), Inches(0.35), Inches(0.35),
          line=GREEN_BORDER, line_w=2.5)

cap_B = add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  X(6.58), V(4.70), X(5.39), V(0.90),
                  fill=GREEN_CAP, radius=0.08)
put_text(cap_B,
         "Accurate identification of the same pulmonary nodule\n"
         "confirmed on follow-up CT and AI output.",
         size=12, color=GRAY_TXT)


# ---------- Legend -------------------------------------------------------
# same footprint as slide 1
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


# ---------- Dataset Overview card ---------------------------------------
DX, DY, DW, DH = X(0.22), V(5.85), X(7.90), V(2.88)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, DX, DY, DW, DH,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.04)

# title with flanking accent lines
text_box(DX, DY + V(0.12), DW, V(0.40),
         "Clinical Dataset Overview", size=14, bold=True, color=NAVY)
# left line
add_shape(MSO_SHAPE.RECTANGLE,
          DX + X(0.40), DY + V(0.31), X(2.10), Emu(9525),
          fill=NAVY)
# right line
add_shape(MSO_SHAPE.RECTANGLE,
          DX + DW - X(2.50), DY + V(0.31), X(2.10), Emu(9525),
          fill=NAVY)


def stat_card(cx, cw, icon_draw, label, number, number_color=NAVY, sub=None):
    sy = DY + V(0.60)
    sh = DH - V(0.75)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, sy, cw, sh,
              fill=STAT_BG, line=GRAY_BORDER, line_w=0.5, radius=0.08)
    # icon area (top of card)
    icon_draw(cx + cw/2 - Inches(0.25), sy + V(0.15), Inches(0.50), Inches(0.50))
    # label
    text_box(cx + X(0.10), sy + V(0.80), cw - X(0.20), V(0.55),
             label, size=11, bold=True, color=GRAY_TXT)
    # divider
    add_shape(MSO_SHAPE.RECTANGLE,
              cx + X(0.30), sy + V(1.35),
              cw - X(0.60), Emu(6350),
              fill=GRAY_BORDER)
    # number
    text_box(cx + X(0.10), sy + V(1.42), cw - X(0.20), V(0.60),
             number, size=30, bold=True, color=number_color)
    if sub:
        text_box(cx + X(0.10), sy + V(2.00), cw - X(0.20), V(0.22),
                 sub, size=8, italic=True, color=GRAY_SOFT)


# Simple shape-based icons (kept minimal so they render consistently)

def icon_document(x, y, w, h):
    # page with folded corner
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x, y + Inches(0.02), Inches(0.38), Inches(0.48),
              fill=NAVY, radius=0.08)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + Inches(0.06), y - Inches(0.02), Inches(0.38), Inches(0.48),
              fill=WHITE, line=NAVY, line_w=1.25, radius=0.08)
    for i in range(3):
        add_shape(MSO_SHAPE.RECTANGLE,
                  x + Inches(0.12), y + Inches(0.08 + i*0.10),
                  Inches(0.26), Emu(9525), fill=NAVY)


def icon_lungs(x, y, w, h):
    # crude lungs: two rounded blobs with trachea between
    # trachea
    add_shape(MSO_SHAPE.RECTANGLE,
              x + Inches(0.23), y,
              Inches(0.04), Inches(0.18), fill=NAVY)
    add_shape(MSO_SHAPE.OVAL,
              x + Inches(0.20), y - Inches(0.02),
              Inches(0.10), Inches(0.08), fill=NAVY)
    # left lung
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + Inches(0.02), y + Inches(0.12),
              Inches(0.22), Inches(0.38),
              fill=NAVY, radius=0.45)
    # right lung
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + Inches(0.26), y + Inches(0.12),
              Inches(0.22), Inches(0.38),
              fill=NAVY, radius=0.45)


def icon_warning(x, y, w, h):
    # red triangle with exclamation
    add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
              x, y, Inches(0.50), Inches(0.50),
              fill=WHITE, line=RED_BORDER, line_w=2.0)
    text_box(x, y + Inches(0.07), Inches(0.50), Inches(0.40),
             "!", size=22, bold=True, color=RED_BORDER)


# three stat cards
INNER_X = DX + X(0.20)
INNER_W = DW - X(0.40)           # ~7.50
GAP     = X(0.15)
SC_W    = (INNER_W - GAP * 2) / 3

stat_card(INNER_X,                      SC_W, icon_document,
          "Total Scans\nReviewed", "1,248")
stat_card(INNER_X + SC_W + GAP,         SC_W, icon_lungs,
          "Nodules\nIdentified", "312")
stat_card(INNER_X + 2*(SC_W + GAP),     SC_W, icon_warning,
          "Missed\nNodules", "87",
          number_color=RED_BORDER,
          sub="(27.9% of total nodules)")


# ---------- Insight card (mirror of slide 1) ----------------------------
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
          X(8.25), V(5.85), X(4.90), V(2.88),
          fill=YELLOW_BG, line=YELLOW_BDR, line_w=1.25, radius=0.05)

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
         size=12, color=NAVY, align=PP_ALIGN.LEFT)


# ---------- save ---------------------------------------------------------
prs.save(OUT)
print("Appended slide 3 to", OUT)
