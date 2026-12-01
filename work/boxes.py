# -*- coding: utf-8 -*-
"""Hai buoc gan box cho anh trong ai_images/.

  auto : chay mo hinh phan vung panoptic Cityscapes de de xuat box person/car/bus
  xml  : gop de xuat voi sua tay trong work/boxes_fix.json roi ghi ai_images/boxes.xml
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
WORK = Path(__file__).resolve().parent
IMG = ROOT / "ai_images"
AUTO = WORK / "boxes_auto.json"
FIX = WORK / "boxes_fix.json"
sys.path.insert(0, str(ROOT))

TITLE = "Day17-ai-images"
MIN_SIDE = 20
# Cityscapes -> ba lop cua bai. rider di xe hai banh van tinh la person theo GUIDE.
MAP = {"person": "person", "rider": "person",
       "car": "car", "truck": "car", "caravan": "car", "trailer": "car",
       "bus": "bus"}


SRC = IMG


def images():
    return sorted(p for p in SRC.iterdir() if p.suffix.lower() == ".png")


def run_auto():
    import torch
    from transformers import Mask2FormerForUniversalSegmentation, AutoImageProcessor
    name = "facebook/mask2former-swin-large-cityscapes-panoptic"
    proc = AutoImageProcessor.from_pretrained(name)
    model = Mask2FormerForUniversalSegmentation.from_pretrained(name)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = model.to(device).eval()
    id2label = model.config.id2label
    print("thiet bi:", device, "| so lop:", len(id2label))

    out = {}
    for path in images():
        image = Image.open(path).convert("RGB")
        w, h = image.size
        inputs = proc(images=image, return_tensors="pt").to(device)
        with torch.no_grad():
            res = model(**inputs)
        pan = proc.post_process_panoptic_segmentation(
            res, target_sizes=[(h, w)], label_ids_to_fuse=set(), threshold=0.5)[0]
        seg = pan["segmentation"].cpu().numpy()
        boxes = []
        for info in pan["segments_info"]:
            raw = id2label[info["label_id"]]
            if raw not in MAP:
                continue
            mask = seg == info["id"]
            if not mask.any():
                continue
            ys, xs = np.nonzero(mask)
            x1, y1, x2, y2 = int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())
            bw, bh = x2 - x1 + 1, y2 - y1 + 1
            if min(bw, bh) < MIN_SIDE:
                continue
            fill = float(mask.sum()) / (bw * bh)
            boxes.append({"label": MAP[raw], "src_label": raw,
                          "bounds": [x1, y1, x2, y2],
                          "occluded": "1" if fill < 0.55 else "0",
                          "truncated": "true" if (x1 <= 0 or y1 <= 0 or x2 >= w - 1 or y2 >= h - 1) else "false",
                          "fill": round(fill, 3), "score": round(float(info["score"]), 3)})
        boxes.sort(key=lambda b: -(b["bounds"][2] - b["bounds"][0]) * (b["bounds"][3] - b["bounds"][1]))
        out[path.name] = boxes
        print(f"{path.name}: {len(boxes)} box " +
              ", ".join(f"{b['label']}({b['src_label']})" for b in boxes))
    AUTO.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                    encoding="utf-8", newline="\n")
    print("tong", sum(len(v) for v in out.values()), "box ->", AUTO)


def apply_fixes(auto):
    """boxes_fix.json: {"ten.png": {"drop": [i], "set": {"i": {...}}, "add": [{...}]}}"""
    if not FIX.exists():
        return auto
    fixes = json.loads(FIX.read_text(encoding="utf-8"))
    for name, spec in fixes.items():
        if name not in auto:
            sys.exit(f"boxes_fix.json tro toi anh khong co: {name}")
        rows = auto[name]
        for key, patch in spec.get("set", {}).items():
            rows[int(key)].update(patch)
        for row in spec.get("add", []):
            row.setdefault("occluded", "0")
            row.setdefault("truncated", "false")
            rows.append(row)
        for i in sorted(spec.get("drop", []), reverse=True):
            rows.pop(i)
        auto[name] = rows
    return auto


def run_xml():
    from simkit.cvat import write_xml
    auto = apply_fixes(json.loads(AUTO.read_text(encoding="utf-8")))
    sizes, found = {}, {}
    for path in images():
        with Image.open(path) as image:
            w, h = image.size
        sizes[path.name] = (w, h)
        rows = []
        for b in auto.get(path.name, []):
            x1, y1, x2, y2 = b["bounds"]
            x1, y1 = max(0, x1), max(0, y1)
            x2, y2 = min(w - 1, x2), min(h - 1, y2)
            if x2 <= x1 or y2 <= y1:
                sys.exit(f"box rong sau khi cat: {path.name} {b}")
            if min(x2 - x1 + 1, y2 - y1 + 1) < MIN_SIDE:
                sys.exit(f"box nho hon {MIN_SIDE} px: {path.name} {b}")
            rows.append({"label": b["label"], "bounds": [x1, y1, x2, y2],
                         "occluded": b.get("occluded", "0"),
                         "attributes": {"truncated": b.get("truncated", "false"),
                                        "source": "fixed"}})
        found[path.name] = rows
    dest = IMG / "boxes.xml"
    write_xml(dest, TITLE, sizes, found)
    per = {}
    for rows in found.values():
        for r in rows:
            per[r["label"]] = per.get(r["label"], 0) + 1
    print(f"{len(sizes)} anh, {sum(len(v) for v in found.values())} box -> {dest}")
    print("theo lop:", per)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("step", choices=["auto", "xml"])
    ap.add_argument("--dir", type=Path, help="thu muc anh khac (chi dung cho buoc auto)")
    ap.add_argument("--out", type=Path, help="ghi de duong dan boxes_auto.json")
    args = ap.parse_args()
    step = args.step
    if args.dir:
        if step != "auto":
            sys.exit("--dir chi dung voi buoc auto")
        SRC = args.dir
    if args.out:
        AUTO = args.out
    if not SRC.exists() or not images():
        sys.exit("ai_images/ chua co anh nao")
    (run_auto if step == "auto" else run_xml)()
