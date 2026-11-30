import os
import json
import textwrap
from PIL import Image, ImageDraw, ImageFont

root = os.path.expanduser(r"~\PassiveIncomeHub")
pod_dir = os.path.join(root, "03_print_on_demand", "assets_ready")
obs_dir = os.path.join(root, "09_faceless_media", "obs_scenes")
queue_path = os.path.join(root, "09_faceless_media", "content_queue.json")

os.makedirs(pod_dir, exist_ok=True)
os.makedirs(obs_dir, exist_ok=True)

def get_font(size, bold=True):
    candidates = (
        [r"C:\Windows\Fonts\impact.ttf", r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\seguisb.ttf"]
        if bold else
        [r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\segoeui.ttf"]
    )
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def draw_centered_text(draw, y, text, font, fill, canvas_w=4500):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text(((canvas_w - w) / 2, y), text, font=font, fill=fill)
    return h

# 10 Print-on-Demand Designs: 5 Stacked Typography + 5 Badge/Emblem Styles
POD_SPECS = [
    # --- 5 TYPOGRAPHY DESIGNS ---
    {
        "file": "01_typo_create_daily.png",
        "style": "typo_stacked",
        "lines": ["CREATE", "EVERY", "SINGLE", "DAY."],
        "colors": [(255, 255, 255, 255), (0, 230, 180, 255), (255, 255, 255, 255), (0, 230, 180, 255)],
        "accent": (0, 230, 180, 255),
    },
    {
        "file": "02_typo_own_your_words.png",
        "style": "typo_stacked",
        "lines": ["100%", "ORIGINAL", "NO", "COMPROMISE"],
        "colors": [(255, 215, 0, 255), (255, 255, 255, 255), (255, 95, 86, 255), (255, 255, 255, 255)],
        "accent": (255, 215, 0, 255),
    },
    {
        "file": "03_typo_built_from_scratch.png",
        "style": "typo_stacked",
        "lines": ["BUILT", "FROM", "SCRATCH", "#dwbspringfield"],
        "colors": [(245, 245, 245, 255), (56, 189, 248, 255), (245, 245, 245, 255), (56, 189, 248, 255)],
        "accent": (56, 189, 248, 255),
    },
    {
        "file": "04_typo_quiet_grind.png",
        "style": "typo_stacked",
        "lines": ["QUIET", "GRIND", "LOUD", "RESULTS"],
        "colors": [(251, 146, 60, 255), (255, 255, 255, 255), (251, 146, 60, 255), (255, 255, 255, 255)],
        "accent": (251, 146, 60, 255),
    },
    {
        "file": "05_typo_write_the_future.png",
        "style": "typo_stacked",
        "lines": ["WRITE", "YOUR", "OWN", "STORY"],
        "colors": [(192, 132, 252, 255), (244, 114, 182, 255), (192, 132, 252, 255), (255, 255, 255, 255)],
        "accent": (244, 114, 182, 255),
    },

    # --- 5 BADGE / EMBLEM DESIGNS ---
    {
        "file": "06_badge_midnight_studio.png",
        "style": "badge_circle",
        "top": "EST. 2026",
        "main": ["MIDNIGHT", "STUDIO"],
        "sub": "ORIGINAL SOUND & INK",
        "bg": (18, 22, 33, 255),
        "border": (0, 230, 180, 255),
        "text": (255, 255, 255, 255),
    },
    {
        "file": "07_badge_ozarks_crafted.png",
        "style": "badge_shield",
        "top": "HEARTLAND",
        "main": ["CRAFTED", "LOCAL"],
        "sub": "SPRINGFIELD EDITION",
        "bg": (34, 28, 24, 255),
        "border": (245, 158, 11, 255),
        "text": (254, 243, 199, 255),
    },
    {
        "file": "08_badge_independent_creator.png",
        "style": "badge_pill",
        "top": "100% AUTHENTIC",
        "main": ["SELF MADE", "CREATOR"],
        "sub": "ZERO GATEKEEPERS",
        "bg": (24, 24, 27, 255),
        "border": (239, 68, 68, 255),
        "text": (255, 255, 255, 255),
    },
    {
        "file": "09_badge_night_shift_club.png",
        "style": "badge_circle",
        "top": "AFTER HOURS",
        "main": ["NIGHT", "SHIFT"],
        "sub": "BUILD WHILE THEY SLEEP",
        "bg": (15, 23, 42, 255),
        "border": (56, 189, 248, 255),
        "text": (224, 242, 254, 255),
    },
    {
        "file": "10_badge_dwbspringfield_seal.png",
        "style": "badge_pill",
        "top": "OFFICIAL MERCH",
        "main": ["DWB", "ORIGINAL"],
        "sub": "#dwbspringfield",
        "bg": (20, 30, 25, 255),
        "border": (74, 222, 128, 255),
        "text": (240, 253, 244, 255),
    },
]

def render_pod_design(spec):
    W, H = 4500, 5400
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    if spec["style"] == "typo_stacked":
        # Top and bottom accent rules
        draw.rounded_rectangle([900, 1080, 3600, 1125], radius=20, fill=spec["accent"])
        y = 1260
        for idx, line in enumerate(spec["lines"]):
            size = 240 if line.startswith("#") else 370
            font = get_font(size, bold=True)
            draw_centered_text(draw, y, line, font, spec["colors"][idx], W)
            y += 520
        draw.rounded_rectangle([900, y + 60, 3600, y + 105], radius=20, fill=spec["accent"])

    elif spec["style"] == "badge_circle":
        cx, cy, r = W // 2, H // 2, 1750
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=spec["bg"], outline=spec["border"], width=55)
        draw.ellipse([cx - r + 110, cy - r + 110, cx + r - 110, cy + r - 110], outline=spec["border"], width=18)
        draw_centered_text(draw, cy - 1080, spec["top"], get_font(150), spec["border"], W)
        draw_centered_text(draw, cy - 580, spec["main"][0], get_font(380), spec["text"], W)
        draw_centered_text(draw, cy - 90, spec["main"][1], get_font(380), spec["text"], W)
        draw.line([cx - 950, cy + 520, cx + 950, cy + 520], fill=spec["border"], width=16)
        draw_centered_text(draw, cy + 630, spec["sub"], get_font(140), spec["border"], W)

    elif spec["style"] == "badge_pill":
        x0, y0, x1, y1 = 480, 1150, W - 480, H - 1150
        draw.rounded_rectangle([x0, y0, x1, y1], radius=320, fill=spec["bg"], outline=spec["border"], width=55)
        draw.rounded_rectangle([x0 + 100, y0 + 100, x1 - 100, y1 - 100], radius=250, outline=spec["border"], width=18)
        draw_centered_text(draw, y0 + 280, spec["top"], get_font(155), spec["border"], W)
        draw_centered_text(draw, y0 + 720, spec["main"][0], get_font(410), spec["text"], W)
        draw_centered_text(draw, y0 + 1240, spec["main"][1], get_font(410), spec["text"], W)
        draw_centered_text(draw, y1 - 480, spec["sub"], get_font(165), spec["border"], W)

    elif spec["style"] == "badge_shield":
        pts = [(750, 1100), (3750, 1100), (3750, 3150), (2250, 4350), (750, 3150)]
        draw.polygon(pts, fill=spec["bg"], outline=spec["border"])
        draw.line(pts + [pts[0]], fill=spec["border"], width=55, joint="curve")
        draw_centered_text(draw, 1380, spec["top"], get_font(160), spec["border"], W)
        draw_centered_text(draw, 1820, spec["main"][0], get_font(380), spec["text"], W)
        draw_centered_text(draw, 2320, spec["main"][1], get_font(380), spec["text"], W)
        draw_centered_text(draw, 3020, spec["sub"], get_font(145), spec["border"], W)

    img.save(os.path.join(pod_dir, spec["file"]), "PNG")

for item in POD_SPECS:
    render_pod_design(item)

# Refresh 1080x1920 OBS vertical background card from content_queue.json
quote = "Consistency compounds over time."
author = "Passive Hub"
if os.path.exists(queue_path):
    with open(queue_path, "r", encoding="utf-8") as f:
        qdata = json.load(f)
        quote = qdata.get("quote", quote)
        author = qdata.get("author", author)

card = Image.new("RGB", (1080, 1920), (18, 20, 28))
draw = ImageDraw.Draw(card)
q_font = get_font(64)
a_font = get_font(44)

wrapped = textwrap.fill(f'"{quote}"', width=26)
draw.multiline_text((110, 620), wrapped, font=q_font, fill=(245, 245, 245), spacing=28)
draw.text((110, 1180), f"- {author}", font=a_font, fill=(0, 230, 180))
draw.text((110, 1720), "#dwbspringfield", font=a_font, fill=(140, 150, 170))
card.save(os.path.join(obs_dir, "short_card_01.png"), "PNG")

print(f"Generated {len(POD_SPECS)} POD designs and updated short_card_01.png.")
