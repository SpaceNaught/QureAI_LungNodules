"""Standardize the navy title-bar height to 0.80" on slides 1-5,
adjusting text sizes / positions. For slide 2 (which has a step-header
just below the banner), proportionally rescale the middle zone so nothing
overlaps the new banner or the bottom banner. Images / figures kept intact."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE, MSO_SHAPE

OUT = r"D:\Documents\QureAI_LungNodules\lung_nodule_figure.pptx"
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TARGET_H = Inches(0.80)

prs = Presentation(OUT)


def find_top_bar(slide):
    for shp in slide.shapes:
        if shp.top is None or shp.top > Inches(0.10): continue
        if shp.width is None or shp.width < Inches(10): continue
        if shp.shape_type != MSO_SHAPE_TYPE.AUTO_SHAPE: continue
        try:
            if shp.auto_shape_type == MSO_SHAPE.RECTANGLE:
                return shp
        except Exception:
            pass
    return None


def find_bottom_bar(slide):
    sh = prs.slide_height
    for shp in slide.shapes:
        if shp.top is None or shp.height is None: continue
        bottom = shp.top + shp.height
        if bottom < sh - Inches(0.30): continue
        if shp.width < Inches(10): continue
        if shp.shape_type != MSO_SHAPE_TYPE.AUTO_SHAPE: continue
        try:
            if shp.auto_shape_type == MSO_SHAPE.RECTANGLE:
                return shp
        except Exception:
            pass
    return None


def overlapping_textboxes(slide, top, bot):
    boxes = []
    for shp in slide.shapes:
        if shp.shape_type != MSO_SHAPE_TYPE.TEXT_BOX: continue
        if not shp.has_text_frame: continue
        if not shp.text_frame.text.strip(): continue
        center = shp.top + shp.height // 2
        if top <= center <= bot:
            boxes.append(shp)
    boxes.sort(key=lambda b: b.top)
    return boxes


def set_runs(tf, size_pt, bold=True, color=None):
    for p in tf.paragraphs:
        for r in p.runs:
            r.font.size = Pt(size_pt)
            if bold is not None: r.font.bold = bold
            if color is not None: r.font.color.rgb = color


# ----- Slide 1 — 2-line continuous title inside the bar -----
s = prs.slides[0]
bar = find_top_bar(s)
if bar:
    bar.height = TARGET_H
    set_runs(bar.text_frame, 22, bold=True, color=WHITE)

# ----- Slide 2 — 2-line title in TextBoxes; step header below -----
s = prs.slides[1]
bar = find_top_bar(s)
banner = find_bottom_bar(s)
if bar:
    old_top, old_bot = bar.top, bar.top + bar.height
    title_boxes = overlapping_textboxes(s, old_top, old_bot)
    bar.height = TARGET_H

    # Reposition title boxes within new bar
    if len(title_boxes) >= 2:
        title_boxes[0].top = Inches(0.10)
        title_boxes[0].height = Inches(0.32)
        set_runs(title_boxes[0].text_frame, 18, bold=True, color=WHITE)
        title_boxes[1].top = Inches(0.42)
        title_boxes[1].height = Inches(0.32)
        set_runs(title_boxes[1].text_frame, 18, bold=True, color=WHITE)

    # Proportionally compress everything between old_bot and the bottom banner
    if banner is not None:
        zone_top_old = old_bot
        zone_bot_old = banner.top
        zone_top_new = TARGET_H
        zone_bot_new = banner.top
        old_span = zone_bot_old - zone_top_old
        new_span = zone_bot_new - zone_top_new
        factor = new_span / old_span if old_span > 0 else 1.0

        for shp in s.shapes:
            if shp is bar or shp is banner: continue
            if shp in title_boxes: continue
            if shp.top is None: continue
            if shp.top < zone_top_old: continue
            if shp.top >= zone_bot_old: continue
            old_y = shp.top
            old_h = shp.height or 0
            shp.top = zone_top_new + int((old_y - zone_top_old) * factor)
            if old_h > 0:
                shp.height = int(old_h * factor)

# ----- Slide 3 — 1-line title inside bar -----
s = prs.slides[2]
bar = find_top_bar(s)
if bar:
    bar.height = TARGET_H
    set_runs(bar.text_frame, 24, bold=True, color=WHITE)

# ----- Slide 4 — title + subtitle in TextBoxes -----
s = prs.slides[3]
bar = find_top_bar(s)
if bar:
    old_top, old_bot = bar.top, bar.top + bar.height
    boxes = overlapping_textboxes(s, old_top, old_bot)
    bar.height = TARGET_H
    if len(boxes) >= 2:
        boxes[0].top = Inches(0.10)
        boxes[0].height = Inches(0.36)
        set_runs(boxes[0].text_frame, 22, bold=True, color=WHITE)
        boxes[1].top = Inches(0.46)
        boxes[1].height = Inches(0.30)
        # subtitle: just resize/weight, preserve existing color
        for p in boxes[1].text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(14)
                r.font.bold = True

# ----- Slide 5 — title + subtitle in TextBoxes -----
s = prs.slides[4]
bar = find_top_bar(s)
if bar:
    old_top, old_bot = bar.top, bar.top + bar.height
    boxes = overlapping_textboxes(s, old_top, old_bot)
    bar.height = TARGET_H
    if len(boxes) >= 2:
        boxes[0].top = Inches(0.10)
        boxes[0].height = Inches(0.36)
        set_runs(boxes[0].text_frame, 22, bold=True, color=WHITE)
        boxes[1].top = Inches(0.46)
        boxes[1].height = Inches(0.30)
        for p in boxes[1].text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(13)
                r.font.bold = False

prs.save(OUT)
print("Standardized banners on slides 1-5 to 0.80\" height.")
