"""Append slide 6 — Vibe Coding for Radiologists (Plan, Prompt, Build,
Iterate) — to lung_nodule_figure.pptx at 16:9."""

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
YELLOW      = RGBColor(0xE9, 0xAB, 0x4E)
YELLOW_LT   = RGBColor(0xFC, 0xF4, 0xE3)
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
add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, V(0.82), fill=NAVY)
text_box(0, V(0.06), prs.slide_width, V(0.38),
         "Vibe Coding for Radiologists:",
         size=22, bold=True, color=WHITE)
text_box(0, V(0.44), prs.slide_width, V(0.34),
         "Plan, Prompt, Build, and Iterate with AI — "
         "No Formal Programming Experience Required",
         size=12, color=RGBColor(0xC5, 0xD8, 0xEE))

# Sub-header
text_box(X(4.50), V(0.90), X(4.30), V(0.40),
         "A Simple Workflow: From Idea to Impact",
         size=13, bold=True, color=NAVY)


# ---------- 6 workflow cards ---------------------------------------------
CARDS_Y = V(1.35)
CARDS_H = V(2.55)
CARD_W  = X(2.05)
GAP     = X(0.16)
START   = X(0.15)


def arrow_between(right_edge_x):
    add_shape(MSO_SHAPE.RIGHT_ARROW,
              right_edge_x + X(0.00), CARDS_Y + V(1.10),
              X(0.16), V(0.18), fill=NAVY_DEEP)


def workflow_card(idx, x, title, bullets, callout, main_color, light_color, icon):
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, CARDS_Y, CARD_W, CARDS_H,
              fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.04)

    # number badge
    bx = x + X(0.12)
    by = CARDS_Y + V(0.12)
    add_shape(MSO_SHAPE.OVAL, bx, by, Inches(0.35), Inches(0.35),
              fill=main_color)
    text_box(bx, by, Inches(0.35), Inches(0.35),
             str(idx), size=11, bold=True, color=WHITE)

    # title with small icon
    text_box(x + X(0.52), CARDS_Y + V(0.10),
             CARD_W - X(0.58), V(0.38),
             title, size=10, bold=True, color=NAVY,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)

    # small icon below title, centered
    add_shape(MSO_SHAPE.OVAL,
              x + CARD_W/2 - Inches(0.15), CARDS_Y + V(0.52),
              Inches(0.30), Inches(0.30), fill=light_color)
    text_box(x + CARD_W/2 - Inches(0.15), CARDS_Y + V(0.52),
             Inches(0.30), Inches(0.30), icon,
             size=11, color=main_color, font="Segoe UI Emoji")

    # bullets
    bullet_text = "\n".join("• " + b for b in bullets)
    text_box(x + X(0.12), CARDS_Y + V(0.92),
             CARD_W - X(0.20), V(1.20),
             bullet_text, size=7, color=GRAY_TXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)

    # bottom callout
    pill_y = CARDS_Y + CARDS_H - V(0.52)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              x + X(0.08), pill_y,
              CARD_W - X(0.16), V(0.42),
              fill=light_color, radius=0.15)
    # tiny icon
    add_shape(MSO_SHAPE.OVAL,
              x + X(0.15), pill_y + V(0.07),
              Inches(0.22), Inches(0.22), fill=WHITE)
    text_box(x + X(0.15), pill_y + V(0.07),
             Inches(0.22), Inches(0.22),
             icon, size=7, color=main_color, font="Segoe UI Emoji")
    text_box(x + X(0.45), pill_y,
             CARD_W - X(0.55), V(0.42),
             callout, size=6, bold=True, color=main_color,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


sx = [START + i*(CARD_W + GAP) for i in range(6)]

workflow_card(1, sx[0], "Plan Your Solution",
              ["Clarify the problem and define the goal.",
               "Map the workflow and key features.",
               "Plan inputs, outputs, and success criteria."],
              "Good planning saves time and leads to better results.",
              GREEN, GREEN_LT, "\U0001F4CB")     # clipboard

workflow_card(2, sx[1], "Describe Your Idea",
              ["Write a clear prompt in plain language.",
               "Explain what the tool should do and the inputs/outputs.",
               "Include constraints and preferences."],
              "Clear instructions lead to better code.",
              BLUE, BLUE_LT, "\U0001F4AC")       # speech bubble

workflow_card(3, sx[2], "Vibe Code with AI",
              ["Use an AI coding assistant to generate code, UI, and functionality.",
               "Ask for explanations of the code.",
               "Iterate by asking for refinements."],
              "Think with AI. Collaborate, don't just ask for code.",
              PURPLE, PURPLE_LT, "✨")       # sparkles

workflow_card(4, sx[3], "Test & Refine",
              ["Run the tool with your data.",
               "Check results carefully.",
               "Refine prompts and features until it works reliably.",
               "Add error handling and edge cases."],
              "Testing and iteration turn ideas into reliable tools.",
              YELLOW, YELLOW_LT, "\U0001F9EA")   # test tube

workflow_card(5, sx[4], "Use in Your Workflow",
              ["Integrate the tool into your routine.",
               "Document how to use it.",
               "Save time and improve consistency."],
              "Make it easy to use so you'll actually use it.",
              BLUE, BLUE_LT, "\U0001F4C8")       # chart increasing

workflow_card(6, sx[5], "Improve & Share",
              ["Continue improving as needs evolve.",
               "Document your tool.",
               "Share with colleagues or your institution."],
              "Share knowledge. Help others. Build together.",
              GREEN, GREEN_LT, "\U0001F504")     # upload/refresh

for i in range(5):
    arrow_between(sx[i] + CARD_W)


# =========================================================================
# Three bottom panels
# =========================================================================
PAN_Y = V(4.10)
PAN_H = V(3.55)
PAN_W = X(4.30)
PAN_GAP = X(0.12)
PAN_START = X(0.15)


def bottom_panel(idx, title, header_color, header_light, rows, footer_text=None):
    px = PAN_START + idx * (PAN_W + PAN_GAP)
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px, PAN_Y, PAN_W, PAN_H,
              fill=WHITE, line=GRAY_BORDER, line_w=0.5, radius=0.04)

    # header bar
    add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
              px + X(0.10), PAN_Y + V(0.10),
              PAN_W - X(0.20), V(0.40),
              fill=header_color, radius=0.10)
    text_box(px + X(0.10), PAN_Y + V(0.10),
             PAN_W - X(0.20), V(0.40),
             title, size=12, bold=True, color=WHITE)

    row_y = PAN_Y + V(0.60)
    row_h = V(0.55)
    for i, (icon, title_t, desc) in enumerate(rows):
        yy = row_y + i * row_h
        # small colored icon badge
        add_shape(MSO_SHAPE.OVAL,
                  px + X(0.15), yy + V(0.08),
                  Inches(0.30), Inches(0.30), fill=header_light)
        text_box(px + X(0.15), yy + V(0.08),
                 Inches(0.30), Inches(0.30),
                 icon, size=11, color=header_color,
                 font="Segoe UI Emoji")
        # title
        text_box(px + X(0.55), yy,
                 PAN_W - X(0.65), V(0.22),
                 title_t, size=10, bold=True, color=NAVY,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
        # desc
        text_box(px + X(0.55), yy + V(0.22),
                 PAN_W - X(0.65), V(0.30),
                 desc, size=8, color=GRAY_TXT,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)

    if footer_text:
        fy = PAN_Y + PAN_H - V(0.40)
        add_shape(MSO_SHAPE.OVAL,
                  px + X(0.15), fy + V(0.05),
                  Inches(0.22), Inches(0.22), fill=header_color)
        text_box(px + X(0.15), fy + V(0.05),
                 Inches(0.22), Inches(0.22),
                 "⭐", size=8, color=WHITE, font="Segoe UI Emoji")
        text_box(px + X(0.45), fy,
                 PAN_W - X(0.55), V(0.32),
                 footer_text, size=8, italic=True, color=GRAY_TXT,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)


bottom_panel(
    0, "Start with Good Planning", GREEN, GREEN_LT,
    [
        ("?",          "Define the Problem",
         "What is the pain point? Who is the user?"),
        ("\U0001F517", "Outline the Workflow",
         "List the steps the tool should follow."),
        ("\U0001F4BE", "Identify Data & Resources",
         "What data, files, or systems will be used?"),
        ("\U00002705", "Set Success Criteria",
         "How will you know it's working?"),
    ],
    footer_text="A clear plan makes AI coding faster and more effective.",
)

bottom_panel(
    1, "Tips for Success", BLUE, BLUE_LT,
    [
        ("1", "Start Small",
         "Begin with a simple feature or single workflow."),
        ("\U0001F3AF", "Be Specific",
         "Detailed prompts get better results. Include examples."),
        ("\U0001F504", "Iterate",
         "Refine your prompts and ask the AI to improve, explain, or fix issues."),
        ("✔",     "Validate Carefully",
         "Always verify outputs, especially with clinical data."),
        ("\U0001F4D6", "Learn as You Go",
         "Ask the AI to explain unfamiliar code. You'll learn naturally."),
    ],
)

bottom_panel(
    2, "Recommended AI Coding Assistants", PURPLE, PURPLE_LT,
    [
        ("\U0001F916", "Claude Code",
         "Excellent for complex reasoning, large codebases, and in-depth refactoring."),
        ("●",     "Codex",
         "Great for generating code, automations, and integrations quickly."),
        ("→",     "Cursor",
         "For developers — provides powerful code editing and project context."),
        ("K",          "Kimi K2.6  (newest model released in April 2026)",
         "Strong performance for coding, agentic workflows, and long-context tasks."),
    ],
)


# =========================================================================
# Bottom banner
# =========================================================================
BN_Y = V(7.75)
BN_H = prs.slide_height - BN_Y
add_shape(MSO_SHAPE.RECTANGLE, 0, BN_Y, prs.slide_width, BN_H, fill=NAVY)

# target icon
tx0 = X(0.30)
ty0 = BN_Y + (BN_H - Inches(0.75)) / 2
add_shape(MSO_SHAPE.OVAL, tx0, ty0, Inches(0.75), Inches(0.75), fill=WHITE)
add_shape(MSO_SHAPE.OVAL, tx0 + Inches(0.10), ty0 + Inches(0.10),
          Inches(0.55), Inches(0.55), fill=NAVY)
add_shape(MSO_SHAPE.OVAL, tx0 + Inches(0.18), ty0 + Inches(0.18),
          Inches(0.39), Inches(0.39), fill=WHITE)
add_shape(MSO_SHAPE.OVAL, tx0 + Inches(0.26), ty0 + Inches(0.26),
          Inches(0.23), Inches(0.23), fill=NAVY)
add_shape(MSO_SHAPE.OVAL, tx0 + Inches(0.32), ty0 + Inches(0.32),
          Inches(0.11), Inches(0.11), fill=RED_DOT)

# main text
text_box(X(1.20), BN_Y, X(7.60), BN_H,
         "You don't need to be a programmer — just curious and willing to experiment.\n"
         "With planning, clear prompts, and iterative collaboration, AI can help you "
         "build tools\nthat solve real clinical problems and save valuable time.",
         size=10, bold=True, color=WHITE, align=PP_ALIGN.LEFT)

# mini summary flow on the right: icon - label, separated by arrows
summary = [
    ("\U0001F4A1", "Plan"),
    ("\U0001F4AC", "Prompt"),
    ("</>",        "Build"),
    ("\U0001F4C8", "Impact"),
]
SUM_X = X(8.95)
ITEM_W = X(0.92)
ARROW_W = X(0.20)
for i, (icon, label) in enumerate(summary):
    ix = SUM_X + i*(ITEM_W + ARROW_W)
    text_box(ix, BN_Y + V(0.12), ITEM_W, V(0.42),
             icon, size=16, color=WHITE, font="Segoe UI Emoji")
    text_box(ix, BN_Y + V(0.52), ITEM_W, V(0.32),
             label, size=9, bold=True, color=WHITE)
    if i < len(summary) - 1:
        add_shape(MSO_SHAPE.RIGHT_ARROW,
                  ix + ITEM_W, BN_Y + V(0.30),
                  ARROW_W, V(0.18), fill=WHITE)


prs.save(OUT)
print("Appended slide 6 to", OUT)
