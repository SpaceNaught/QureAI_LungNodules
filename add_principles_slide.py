"""Append slide 5 — Key Design Principles / Speed, Simplicity, Flexibility —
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
NAVY        = RGBColor(0x0F, 0x24, 0x40)
NAVY_DEEP   = RGBColor(0x0B, 0x1E, 0x3A)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
GREEN       = RGBColor(0x15, 0x80, 0x3D)
GREEN_LT    = RGBColor(0xE8, 0xF5, 0xE8)
BLUE        = RGBColor(0x3B, 0x7A, 0xD0)
BLUE_LT     = RGBColor(0xEA, 0xF1, 0xF7)
PURPLE      = RGBColor(0x6A, 0x4C, 0xB5)
PURPLE_LT   = RGBColor(0xEE, 0xEC, 0xF4)
GRAY_TXT    = RGBColor(0x33, 0x3B, 0x45)
GRAY_SOFT   = RGBColor(0x6B, 0x72, 0x80)
GRAY_BORDER = RGBColor(0xD0, 0xD5, 0xDB)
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
add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, V(1.05), fill=NAVY)
text_box(0, V(0.10), prs.slide_width, V(0.44),
         "Key Design Principles:",
         size=24, bold=True, color=WHITE)
text_box(0, V(0.55), prs.slide_width, V(0.40),
         "Designing for Speed, Simplicity, and Flexibility "
         "in Educational Tool Development",
         size=14, color=RGBColor(0xC5, 0xD8, 0xEE))


# ---------- principle cards ---------------------------------------------
CARDS_Y, CARDS_H = V(1.15), V(4.55)
CARD_W = X(4.18)
GAP    = X(0.20)
START  = X(0.20)


def principle_card(idx, title, body, benefit, badge_icon, pill_icon,
                   main_color, light_color):
    cx = START + idx * (CARD_W + GAP)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, CARDS_Y, CARD_W, CARDS_H,
              fill=WHITE, line=GRAY_BORDER, line_w=0.75, radius=0.04)

    # badge circle + emoji icon
    bx = cx + X(0.28)
    by = CARDS_Y + V(0.30)
    add_shape(MSO_SHAPE.OVAL, bx, by, Inches(0.72), Inches(0.72),
              fill=main_color)
    text_box(bx, by, Inches(0.72), Inches(0.72),
             badge_icon, size=22, color=WHITE, font="Segoe UI Emoji")

    # title
    text_box(cx + X(1.15), CARDS_Y + V(0.35),
             CARD_W - X(1.25), V(0.60),
             title, size=20, bold=True, color=main_color,
             align=PP_ALIGN.LEFT)

    # accent line with end dot (under title)
    add_shape(MSO_SHAPE.RECTANGLE,
              cx + X(1.15), CARDS_Y + V(1.05),
              X(1.80), Emu(11000), fill=main_color)
    add_shape(MSO_SHAPE.OVAL,
              cx + X(2.95), CARDS_Y + V(1.00),
              Inches(0.12), Inches(0.12), fill=main_color)

    # body paragraph
    text_box(cx + X(0.30), CARDS_Y + V(1.40),
             CARD_W - X(0.60), V(1.70),
             body, size=11, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)

    # benefit pill
    pill_y = CARDS_Y + V(3.30)
    pill_h = V(1.05)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              cx + X(0.25), pill_y, CARD_W - X(0.50), pill_h,
              fill=light_color, line=main_color, line_w=0.75, radius=0.08)
    # small circular icon inside pill
    add_shape(MSO_SHAPE.OVAL,
              cx + X(0.45), pill_y + V(0.20),
              Inches(0.55), Inches(0.55), fill=WHITE)
    text_box(cx + X(0.45), pill_y + V(0.20),
             Inches(0.55), Inches(0.55),
             pill_icon, size=15, bold=True, color=main_color,
             font="Segoe UI Emoji")
    # benefit text
    text_box(cx + X(1.15), pill_y + V(0.10),
             CARD_W - X(1.40), pill_h - V(0.20),
             benefit, size=10, bold=True, color=main_color,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


principle_card(
    0,
    "SIMPLICITY",
    "Focused on minimizing setup requirements and reducing technical "
    "complexity for users.",
    "Enabled rapid adoption by clinicians and educators with "
    "minimal technical support.",
    "⚡",           # lightning bolt
    "✓",           # check
    GREEN, GREEN_LT,
)

principle_card(
    1,
    "FLEXIBILITY",
    "Designed the platform to support multiple educational scenarios "
    "and clinical use cases.",
    "Allowed rapid expansion to new educational use cases and "
    "institutional workflows.",
    "\U0001F9E9",       # puzzle piece
    "\U0001F4CA",       # bar chart
    BLUE, BLUE_LT,
)

principle_card(
    2,
    "PRIVACY & SECURITY",
    "Built to operate securely within institutional environments and "
    "comply with data protection requirements.",
    "Enabled safe use within hospital systems and protected "
    "sensitive patient data.",
    "\U0001F6E1",       # shield
    "\U0001F3E5",       # hospital
    PURPLE, PURPLE_LT,
)


# ---------- middle connector band --------------------------------------
MB_Y = V(5.85)
MB_H = V(0.70)
# left line
add_shape(MSO_SHAPE.RECTANGLE,
          X(1.20), MB_Y + V(0.32),
          X(1.60), Emu(12000), fill=NAVY)
# shield pill
add_shape(MSO_SHAPE.OVAL,
          X(3.05), MB_Y + V(0.10),
          Inches(0.50), Inches(0.50), fill=PURPLE_LT)
text_box(X(3.05), MB_Y + V(0.10), Inches(0.50), Inches(0.50),
         "\U0001F6E1", size=14, bold=True, color=PURPLE,
         font="Segoe UI Emoji")
# text
text_box(X(3.75), MB_Y, X(8.50), MB_H,
         "This framework can be applied to rapidly develop additional\n"
         "radiology educational tools across clinical domains.",
         size=11, color=NAVY, align=PP_ALIGN.LEFT)
# right line with end dot
add_shape(MSO_SHAPE.RECTANGLE,
          X(10.50), MB_Y + V(0.32),
          X(1.60), Emu(12000), fill=NAVY)
add_shape(MSO_SHAPE.OVAL,
          X(12.08), MB_Y + V(0.28),
          Inches(0.12), Inches(0.12), fill=NAVY)


# ---------- bottom banner ----------------------------------------------
BN_Y = V(6.80)
BN_H = prs.slide_height - BN_Y     # fill to bottom
add_shape(MSO_SHAPE.RECTANGLE, 0, BN_Y, prs.slide_width, BN_H, fill=NAVY)

# decorative purple dot-matrix on the right (faint)
for r in range(5):
    for c in range(7):
        add_shape(MSO_SHAPE.OVAL,
                  X(11.30) + c * Inches(0.28),
                  BN_Y + V(0.10) + r * Inches(0.18),
                  Inches(0.08), Inches(0.08),
                  fill=RGBColor(0x2F, 0x2A, 0x66))

# target icon
tx0 = X(0.70)
ty0 = BN_Y + (BN_H - Inches(0.85)) / 2
add_shape(MSO_SHAPE.OVAL, tx0, ty0, Inches(0.85), Inches(0.85), fill=WHITE)
add_shape(MSO_SHAPE.OVAL,
          tx0 + Inches(0.10), ty0 + Inches(0.10),
          Inches(0.65), Inches(0.65), fill=NAVY)
add_shape(MSO_SHAPE.OVAL,
          tx0 + Inches(0.20), ty0 + Inches(0.20),
          Inches(0.45), Inches(0.45), fill=WHITE)
add_shape(MSO_SHAPE.OVAL,
          tx0 + Inches(0.30), ty0 + Inches(0.30),
          Inches(0.25), Inches(0.25), fill=NAVY)
add_shape(MSO_SHAPE.OVAL,
          tx0 + Inches(0.36), ty0 + Inches(0.36),
          Inches(0.13), Inches(0.13), fill=RED_DOT)

text_box(X(1.80), BN_Y, X(9.40), BN_H,
         "These principles enabled the rapid development of a functional,\n"
         "scalable radiology educational platform.",
         size=15, bold=True, color=WHITE, align=PP_ALIGN.LEFT)


prs.save(OUT)
print("Appended slide 5 to", OUT)
