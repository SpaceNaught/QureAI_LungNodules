"""Append a slide — Clinical Radiology Workflow (Patient → RIS → Imaging →
PACS → Interpretation → Report → Results) — to lung_nodule_figure.pptx
at 16:9."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = r"D:\Documents\QureAI_LungNodules\lung_nodule_figure.pptx"

NAVY        = RGBColor(0x0F, 0x24, 0x40)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
GREEN       = RGBColor(0x4F, 0x9A, 0x43)
GRAY_TXT    = RGBColor(0x33, 0x3B, 0x45)
GRAY_SOFT   = RGBColor(0x6B, 0x72, 0x80)
GRAY_BORDER = RGBColor(0xD8, 0xDD, 0xE3)
BOX_FILL    = RGBColor(0xF6, 0xF8, 0xFB)
LINE_NAVY   = RGBColor(0x0F, 0x24, 0x40)


prs = Presentation(OUT)
slide = prs.slides.add_slide(prs.slide_layouts[6])


def add_shape(kind, x, y, w, h, *, fill=None, line=None, line_w=None, radius=None):
    shp = slide.shapes.add_shape(kind, x, y, w, h)
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        if line_w is not None: shp.line.width = Pt(line_w)
    if radius is not None and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = radius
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


# ---------- title bar (matches standardised 0.80" height) --------------
add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.80), fill=NAVY)
text_box(0, Inches(0.10), prs.slide_width, Inches(0.36),
         "Clinical Radiology Workflow",
         size=22, bold=True, color=WHITE)
text_box(0, Inches(0.46), prs.slide_width, Inches(0.30),
         "From Patient to Results",
         size=14, color=RGBColor(0xC5, 0xD8, 0xEE))


# ---------- workflow boxes ----------------------------------------------
TOP_Y    = Inches(1.20)
BOT_Y    = Inches(4.40)
BOX_W    = Inches(2.20)
BOX_H    = Inches(2.30)
ARROW_W  = Inches(0.30)
ARROW_H  = Inches(0.22)
GAP      = Inches(0.45)

TOP_X = [Inches(1.59 + i*(2.20 + 0.45)) for i in range(4)]
BOT_X = [Inches(2.92 + i*(2.20 + 0.45)) for i in range(3)]


def workflow_box(x, y, icon, icon_color, label, sublabel):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, BOX_W, BOX_H,
              fill=BOX_FILL, line=GRAY_BORDER, line_w=0.75, radius=0.06)
    # icon
    text_box(x, y + Inches(0.20), BOX_W, Inches(0.95),
             icon, size=44, bold=True, color=icon_color, font="Segoe UI Emoji")
    # label
    text_box(x, y + Inches(1.25), BOX_W, Inches(0.40),
             label, size=14, bold=True, color=NAVY)
    # sublabel
    if sublabel:
        text_box(x, y + Inches(1.65), BOX_W, Inches(0.35),
                 sublabel, size=10, color=GRAY_SOFT)


# Top row
workflow_box(TOP_X[0], TOP_Y, "\U0001F464", GREEN, "Patient", None)
workflow_box(TOP_X[1], TOP_Y, "\U0001F4C5", NAVY,  "RIS", "(Scheduling / Order)")
workflow_box(TOP_X[2], TOP_Y, "\U0001F3E5", NAVY,  "Imaging", "(Modality)")
workflow_box(TOP_X[3], TOP_Y, "\U0001F5C4", NAVY,  "PACS", "(Image Storage)")

# Bottom row
workflow_box(BOT_X[0], BOT_Y, "\U0001FAC1", NAVY, "Interpretation", "(Workstation)")
workflow_box(BOT_X[1], BOT_Y, "\U0001F4CB", NAVY, "Report", None)
workflow_box(BOT_X[2], BOT_Y, "\U00002709", NAVY, "Results", "(Delivery)")


# ---------- straight arrows between top-row boxes -----------------------
for i in range(3):
    ax = TOP_X[i] + BOX_W + Inches(0.075)
    ay = TOP_Y + (BOX_H - ARROW_H) / 2
    add_shape(MSO_SHAPE.RIGHT_ARROW, ax, ay, ARROW_W, ARROW_H, fill=NAVY)

# arrows between bottom-row boxes
for i in range(2):
    ax = BOT_X[i] + BOX_W + Inches(0.075)
    ay = BOT_Y + (BOX_H - ARROW_H) / 2
    add_shape(MSO_SHAPE.RIGHT_ARROW, ax, ay, ARROW_W, ARROW_H, fill=NAVY)


# ---------- U-shaped connector PACS → Interpretation -------------------
LINE_T = Emu(15000)              # ~0.016" thick lines

# vertical leg dropping out of PACS
pacs_cx = TOP_X[3] + BOX_W / 2
top_bottom = TOP_Y + BOX_H
mid_y = Inches(3.85)
add_shape(MSO_SHAPE.RECTANGLE,
          pacs_cx - LINE_T // 2, top_bottom,
          LINE_T, mid_y - top_bottom, fill=LINE_NAVY)

# horizontal leg crossing to above Interpretation
interp_cx = BOT_X[0] + BOX_W / 2
add_shape(MSO_SHAPE.RECTANGLE,
          interp_cx - LINE_T // 2, mid_y,
          pacs_cx - interp_cx + LINE_T, LINE_T, fill=LINE_NAVY)

# vertical leg dropping into Interpretation top, with arrow head
add_shape(MSO_SHAPE.RECTANGLE,
          interp_cx - LINE_T // 2, mid_y,
          LINE_T, BOT_Y - mid_y - Inches(0.18), fill=LINE_NAVY)
add_shape(MSO_SHAPE.DOWN_ARROW,
          interp_cx - Inches(0.10), BOT_Y - Inches(0.20),
          Inches(0.20), Inches(0.20), fill=LINE_NAVY)


prs.save(OUT)
print("Appended workflow slide to", OUT)
