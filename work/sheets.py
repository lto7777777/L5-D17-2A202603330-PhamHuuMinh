"""Ghep anh de xem: 1 bang danh ba 30 anh + 30 anh ghep RGB|overlay."""
import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RGB = ROOT / "data/class_pack/road/qc/rgb"
OVL = ROOT / "labels_carla/overlay"
OUT = Path(__file__).resolve().parent / "view"
OUT.mkdir(exist_ok=True)
names = sorted(json.loads((ROOT / "labels_carla/objects.json").read_text(encoding="utf-8")))

# contact sheet 6 x 5
tw, th = 320, 180
sheet = Image.new("RGB", (tw * 6, th * 5 + 5 * 14), "black")
d = ImageDraw.Draw(sheet)
for i, n in enumerate(names):
    col, row = i % 6, i // 6
    im = Image.open(RGB / n).resize((tw, th), Image.LANCZOS)
    y = row * (th + 14)
    sheet.paste(im, (col * tw, y + 14))
    d.text((col * tw + 3, y + 2), f"{i+1:02d} {n[:8]}", fill="white")
sheet.save(OUT / "contact.png")

for i, n in enumerate(names, 1):
    a, b = Image.open(RGB / n), Image.open(OVL / n)
    comp = Image.new("RGB", (a.width + b.width + 6, a.height), "white")
    comp.paste(a, (0, 0))
    comp.paste(b, (a.width + 6, 0))
    comp.save(OUT / f"{i:02d}_{n}")
print("contact.png +", len(names), "composites ->", OUT)
