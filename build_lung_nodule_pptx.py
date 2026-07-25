"""Generate an editable PowerPoint version of the 'Variability in Lung Nodule
Detection' infographic. Every element is a native PPT shape / text / chart /
picture so the user can edit, restyle, and swap images freely."""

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

# --- Palette
NAVY          = RGBColor(0x0F, 0x24, 0x40)
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)
RED_BORDER    = RGBColor(0xB9, 0x1C, 0x1C)
RED_DARK      = RGBColor(0xB1, 0x1E, 0x1E)
RED_BG        = RGBColor(0xFD, 0xEC, 0xEC)
RED_CAP       = RGBColor(0xFB, 0xDE, 0xDE)
GREEN_BORDER  = RGBColor(0x15, 0x80, 0x3D)
GREEN_DARK    = RGBColor(0x15, 0x6B, 0x33)
GREEN_BG      = RGBColor(0xE8, 0xF5, 0xE8)
GREEN_CAP     = RGBColor(0xD8, 0xED, 0xD8)
YELLOW_BG     = RGBColor(0xFE, 0xF3, 0xC7)
YELLOW_BORDER = RGBColor(0xE6, 0xC6, 0x6F)
GRAY_TXT      = RGBColor(0x33, 0x3B, 0x45)
GRAY_PLACE    = RGBColor(0xF1, 0xF3, 0xF5)
GRAY_BORDER   = RGBColor(0xD0, 0xD5, 0xDB)
BAR_RED       = RGBColor(0xB7, 0x49, 0x54)
BAR_GREEN     = RGBColor(0x64, 0x90, 0x4F)
BAR_BLUE      = RGBColor(0x3B, 0x7A, 0xD0)
BLUE_DASH     = RGBColor(0x2F, 0x6F, 0xD4)

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(8.89)          # matches 3:2 source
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
tbar = add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.78),
                 fill=NAVY)
put_text(tbar, "Variability in Lung Nodule Detection: The Clinical Training Gap",
         size=28, bold=True, color=WHITE)


# ---------- Panel A (Missed Detection) ------------------------------------
pA_x, pA_y, pA_w, pA_h = Inches(0.22), Inches(0.92), Inches(6.05), Inches(4.78)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, pA_x, pA_y, pA_w, pA_h,
          fill=RED_BG, line=RED_BORDER, line_w=2.25, radius=0.04)

text_box(pA_x, Inches(1.05), pA_w, Inches(0.45),
         "A.  Missed Detection",
         size=22, bold=True, color=RED_DARK)
text_box(pA_x, Inches(1.50), pA_w, Inches(0.35),
         "Junior Trainee Interpretation",
         size=14, italic=True, color=RED_DARK)

img_A = add_shape(MSO_SHAPE.RECTANGLE,
                  Inches(0.42), Inches(1.95), Inches(5.65), Inches(2.60),
                  fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.75)
put_text(img_A,
         "Chest X-ray placeholder\n(right-click → Change Picture)",
         size=12, italic=True, color=RGBColor(0x6B, 0x72, 0x80))

# red dashed nodule marker (lives on top of the image so it survives replacement)
add_shape(MSO_SHAPE.OVAL,
          Inches(4.55), Inches(3.70), Inches(0.55), Inches(0.55),
          line=RED_BORDER, line_w=2.25, dashed=True)

cap_A = add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  Inches(0.30), Inches(4.70), Inches(5.89), Inches(0.90),
                  fill=RED_CAP, radius=0.08)
put_text(cap_A,
         "Missed detection of a subtle pulmonary nodule\n"
         "during routine interpretation.",
         size=13, color=GRAY_TXT)


# ---------- Panel B (Correct Detection) ----------------------------------
pB_x, pB_y, pB_w, pB_h = Inches(6.50), Inches(0.92), Inches(5.55), Inches(4.78)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, pB_x, pB_y, pB_w, pB_h,
          fill=GREEN_BG, line=GREEN_BORDER, line_w=2.25, radius=0.04)

text_box(pB_x, Inches(1.05), pB_w, Inches(0.45),
         "B.  Correct Detection",
         size=22, bold=True, color=GREEN_DARK)
text_box(pB_x, Inches(1.50), pB_w, Inches(0.35),
         "Experienced Radiologist Interpretation",
         size=14, italic=True, color=GREEN_DARK)

img_B = add_shape(MSO_SHAPE.RECTANGLE,
                  Inches(6.70), Inches(1.95), Inches(5.15), Inches(2.60),
                  fill=GRAY_PLACE, line=GRAY_BORDER, line_w=0.75)
put_text(img_B,
         "CT scan placeholder\n(right-click → Change Picture)",
         size=12, italic=True, color=RGBColor(0x6B, 0x72, 0x80))

# green solid nodule marker
add_shape(MSO_SHAPE.OVAL,
          Inches(10.55), Inches(3.70), Inches(0.55), Inches(0.55),
          line=GREEN_BORDER, line_w=3.0)

cap_B = add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                  Inches(6.58), Inches(4.70), Inches(5.39), Inches(0.90),
                  fill=GREEN_CAP, radius=0.08)
put_text(cap_B,
         "Accurate identification of the same pulmonary nodule\n"
         "following structured training and feedback.",
         size=13, color=GRAY_TXT)


# ---------- Legend card ---------------------------------------------------
lx, ly, lw, lh = Inches(12.20), Inches(2.10), Inches(1.10), Inches(2.10)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, lx, ly, lw, lh,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.08)

def legend_row(top_in, ring_color, dashed, label):
    cx = Inches(12.30)
    cy = Inches(top_in)
    add_shape(MSO_SHAPE.OVAL, cx, cy, Inches(0.28), Inches(0.28),
              line=ring_color, line_w=2.0, dashed=dashed)
    text_box(Inches(12.62), Inches(top_in - 0.03),
             Inches(0.70), Inches(0.45),
             label, size=8, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

legend_row(2.28, GREEN_BORDER, False, "Radiologist\nDetection")
legend_row(2.90, BLUE_DASH,    True,  "AI Detection")
legend_row(3.52, RED_BORDER,   True,  "Missed\nDetection")


# ---------- Chart card ----------------------------------------------------
cx, cy, cw, ch = Inches(0.22), Inches(5.85), Inches(7.90), Inches(2.88)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, cw, ch,
          fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.04)
text_box(cx, Inches(5.95), cw, Inches(0.40),
         "Detection Sensitivity by Experience Level",
         size=15, bold=True, color=NAVY)

chart_data = CategoryChartData()
chart_data.categories = [
    "Junior Trainee (n=25)",
    "Senior Resident (n=25)",
    "AI-Assisted Detection (CAD System) (n=25)",
]
chart_data.add_series("Sensitivity", (72, 88, 94))

gframe = slide.shapes.add_chart(
    XL_CHART_TYPE.COLUMN_CLUSTERED,
    Inches(0.35), Inches(6.30), Inches(7.65), Inches(2.40),
    chart_data,
)
chart = gframe.chart
chart.has_title = False
chart.has_legend = False

# per-point colors
series = chart.plots[0].series[0]
for i, color in enumerate((BAR_RED, BAR_GREEN, BAR_BLUE)):
    pt = series.points[i]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = color
    pt.format.line.fill.background()

# data labels "72%", etc.
plot = chart.plots[0]
plot.has_data_labels = True
dl = plot.data_labels
dl.show_value = True
dl.number_format = '0"%"'
dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.bold = True
dl.font.size = Pt(13)
dl.font.color.rgb = NAVY

# y-axis 60–100
ya = chart.value_axis
ya.minimum_scale = 60
ya.maximum_scale = 100
ya.major_unit = 10
ya.has_title = True
ya.axis_title.text_frame.text = "Sensitivity (%)"
for p in ya.axis_title.text_frame.paragraphs:
    for r in p.runs:
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = NAVY
ya.tick_labels.number_format = '0"%"'
ya.tick_labels.font.size = Pt(10)

xa = chart.category_axis
xa.tick_labels.font.size = Pt(10)


# ---------- Insight card --------------------------------------------------
ix, iy, iw, ih = Inches(8.25), Inches(5.85), Inches(4.90), Inches(2.88)
add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, ix, iy, iw, ih,
          fill=YELLOW_BG, line=YELLOW_BORDER, line_w=1.25, radius=0.05)

# simple target icon — three concentric ovals + an "arrow" triangle
tx, ty = Inches(8.55), Inches(6.80)
add_shape(MSO_SHAPE.OVAL, tx, ty, Inches(1.00), Inches(1.00),
          fill=NAVY)
add_shape(MSO_SHAPE.OVAL, Inches(8.67), Inches(6.92), Inches(0.76), Inches(0.76),
          fill=WHITE)
add_shape(MSO_SHAPE.OVAL, Inches(8.79), Inches(7.04), Inches(0.52), Inches(0.52),
          fill=NAVY)
add_shape(MSO_SHAPE.OVAL, Inches(8.93), Inches(7.18), Inches(0.24), Inches(0.24),
          fill=RGBColor(0xD4, 0x3F, 0x3F))

text_box(Inches(9.75), Inches(5.95), Inches(3.35), Inches(2.70),
         "Subtle lung nodules are frequently missed, "
         "particularly by less experienced readers, "
         "highlighting the need for structured, "
         "feedback-driven training.",
         size=13, color=NAVY, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.MIDDLE)


# ---------- save ----------------------------------------------------------
prs.save(OUT)
print("Wrote", OUT)
