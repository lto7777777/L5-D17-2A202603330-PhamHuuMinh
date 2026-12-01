"""Kiem lai cac nhan dinh bang cach khac: mau trang phuc nguoi, tuong phan, chong lan box."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
d = json.loads((ROOT / "labels_carla/objects.json").read_text(encoding="utf-8"))
print("%-14s %-5s %-18s %-7s %-7s %-6s" % ("file", "id", "mau ao (RGB)", "tuong", "phan", "trong box bus"))
rows = []
for name in sorted(d):
    rgb = np.array(Image.open(ROOT / "data/class_pack/road/qc/rgb" / name).convert("RGB"), float)
    inst = np.array(Image.open(ROOT / "labels_carla/instance" / name))
    bus = next(o for o in d[name] if o["class"] == "bus")
    bx, by, bw, bh = bus["bbox_xywh"]
    for o in d[name]:
        if o["class"] != "person" or not o["bbox_xywh"]:
            continue
        m = inst == o["instance_id"]
        x, y, w, h = o["bbox_xywh"]
        torso = np.zeros_like(m)
        torso[y + h // 5: y + h // 2, x:x + w] = True
        sel = m & torso
        col = rgb[sel].mean(0) if sel.any() else rgb[m].mean(0)
        # local contrast: person pixels vs a ring of background around the box
        pad = 20
        ring = np.zeros_like(m)
        ring[max(0, y - pad):y + h + pad, max(0, x - pad):x + w + pad] = True
        ring &= ~m
        lum = rgb.mean(2)
        contrast = abs(lum[m].mean() - lum[ring].mean())
        inside = (x >= bx and y >= by and x + w <= bx + bw and y + h <= by + bh)
        rows.append((name, o["instance_id"], col, contrast, inside, o["visibility"]))
        print("%-14s %-5d (%3.0f,%3.0f,%3.0f)%5s %6.1f  %-7s %s" % (
            name[:12], o["instance_id"], col[0], col[1], col[2], "", contrast,
            "trong" if inside else "ngoai", o["visibility"]))
cols = np.array([r[2] for r in rows])
main = np.array([r[2] for r in rows if r[1] == 3])
print("\nid3 (nguoi chinh) xuat hien:", len(main), "frame")
print("  mau ao trung binh:", main.mean(0).round(1), " do lech chuan:", main.std(0).round(1))
others = [(r[0], r[1], r[2].round(0)) for r in rows if r[1] != 3]
print("  nguoi khac id3:", others)
print("\nso person box nam tron trong box bus:", sum(1 for r in rows if r[4]), "/", len(rows))
print("tuong phan thap nhat:", sorted((round(r[3], 1), r[0]) for r in rows)[:4])
