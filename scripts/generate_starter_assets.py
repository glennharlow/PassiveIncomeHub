import os
import json
import textwrap
from PIL import Image, ImageDraw, ImageFont

root = os.path.expanduser(r"~\PassiveIncomeHub")
pod_dir = os.path.join(root, "03_print_on_demand", "assets_ready")
obs_dir = os.path.join(root, "09_faceless_media", "obs_scenes")
queue_path = os.path.join(root, "09_faceless_media", "content_queue.json")

def get_font(size):
    for path in [r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\seguisb.ttf"]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

# Create 3 Print-on-Demand transparent PNGs (4500x5400 standard apparel size)
designs = [
    ("01_create_daily.png", ["CREATE", "EVERY", "SINGLE", "DAY."], (255, 255, 255, 255)),
    ("02_own_your_words.png", ["100%", "ORIGINAL", "NO COMPROMISE"], (255, 215, 0, 255)),
    ("03_dwbspringfield_edition.png", ["BUILT", "FROM", "SCRATCH", "#dwbspringfield"], (0, 230, 180, 255)),
]

for filename, lines, color in designs:
    img = Image.new("RGBA", (4500, 5400), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = get_font(340)
    y = 1400
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        w = bbox[2] - bbox[0]
        draw.text(((4500 - w) / 2, y), line, font=font, fill=color)
        y += 480
    img.save(os.path.join(pod_dir, filename), "PNG")

# Create 1080x1920 vertical background card for OBS Studio from content_queue.json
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
print("Generated 3 POD merch PNGs and 1 OBS vertical video card.")
