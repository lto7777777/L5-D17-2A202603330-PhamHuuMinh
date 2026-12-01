"""Do cac con so cua 30 anh CARLA review: nhan, mask, do sang, trung lap."""
import csv
import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RGB = ROOT / "data/class_pack/road/qc/rgb"
LAB = ROOT / "labels_carla"
WORK = Path(__file__).resolve().parent
CLASS_ID = {"person": 1, "car": 2, "bus": 3}


def luma(arr):
    return 0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2]


def dhash(gray, size=8):
    small = np.array(Image.fromarray(gray.astype(np.uint8)).resize((size + 1, size), Image.BILINEAR), float)
    bits = (small[:, 1:] > small[:, :-1]).flatten()
    return int("".join("1" if b else "0" for b in bits), 2)


def popcount(x):
    return bin(x).count("1")


objects = json.loads((LAB / "objects.json").read_text(encoding="utf-8"))
names = sorted(objects)
rows, per_obj, hashes = [], [], {}

for name in names:
    rgb = np.array(Image.open(RGB / name).convert("RGB"), dtype=np.uint8)
    inst = np.array(Image.open(LAB / "instance" / name))
    cls = np.array(Image.open(LAB / "class" / name))
    h, w = inst.shape
    g = luma(rgb.astype(float))
    hashes[name] = dhash(g)

    objs = objects[name]
    ids_json = {o["instance_id"] for o in objs}
    ids_mask = set(np.unique(inst).tolist()) - {0}
    rec = {
        "file": name, "w": w, "h": h,
        "n_inst_total": len(objs),
        "ids_in_mask_not_json": len(ids_mask - ids_json),
        "mask_ids": len(ids_mask),
        "luma_mean": round(float(g.mean()), 2),
        "luma_p50": round(float(np.percentile(g, 50)), 1),
        "luma_p99": round(float(np.percentile(g, 99)), 1),
        "dark_frac": round(float((g < 40).mean()), 4),
        "bright_frac": round(float((g > 200).mean()), 4),
        "sat_mean": round(float((rgb.max(2).astype(float) - rgb.min(2)).mean()), 2),
    }
    for cname, cid in CLASS_ID.items():
        tot = [o for o in objs if o["class"] == cname]
        vis = [o for o in tot if o["bbox_xywh"]]
        rec[f"{cname}_total"] = len(tot)
        rec[f"{cname}_vis"] = len(vis)
        rec[f"{cname}_px"] = int((cls == cid).sum())
    # mask consistency: class png vs instance png + json class
    derived = np.zeros_like(cls)
    cls_of = {o["instance_id"]: o["class"] for o in objs}
    for i in ids_mask:
        if i in cls_of:
            derived[inst == i] = CLASS_ID[cls_of[i]]
    rec["classmask_mismatch_px"] = int((derived != cls).sum())

    tiny = loose = trunc = occl = 0
    for o in objs:
        box = o["bbox_xywh"]
        pix = inst == o["instance_id"]
        mb = None
        if pix.any():
            ys, xs = np.nonzero(pix)
            mb = [int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)]
        row = {"file": name, "id": o["instance_id"], "class": o["class"],
               "bbox": box, "mask_bbox": mb, "vis": o["visibility"],
               "visible_pixels": o["visible_pixels"]}
        row["box_eq_mask"] = (box == mb)
        if box:
            bw, bh = box[2], box[3]
            row["area"] = bw * bh
            row["fill"] = round(o["visible_pixels"] / (bw * bh), 3)
            row["touches_border"] = (box[0] <= 0 or box[1] <= 0
                                     or box[0] + bw >= w or box[1] + bh >= h)
            if min(bw, bh) < 20:
                tiny += 1
            if row["fill"] < 0.25:
                loose += 1
            if row["touches_border"]:
                trunc += 1
            if o["visibility"] < 0.4:
                occl += 1
        else:
            row["area"] = 0
            row["fill"] = None
            row["touches_border"] = False
        per_obj.append(row)
    rec.update({"tiny_lt20px": tiny, "loose_fill_lt25pct": loose,
                "touch_border": trunc, "vis_lt40pct": occl})
    rows.append(rec)

fields = list(rows[0])
with (WORK / "frames.csv").open("w", encoding="utf-8", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
    wr.writeheader()
    wr.writerows(rows)

ofields = ["file", "id", "class", "vis", "visible_pixels", "area", "fill",
           "touches_border", "box_eq_mask", "bbox", "mask_bbox"]
with (WORK / "objects_flat.csv").open("w", encoding="utf-8", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=ofields, lineterminator="\n")
    wr.writeheader()
    for r in per_obj:
        wr.writerow({k: r[k] for k in ofields})

# near duplicates among the 30 (hamming distance on dhash)
pairs = []
for i, a in enumerate(names):
    for b in names[i + 1:]:
        d = popcount(hashes[a] ^ hashes[b])
        if d <= 14:
            pairs.append((d, a, b))
pairs.sort()

print("FRAMES:", len(rows))
print("total instances:", sum(r["n_inst_total"] for r in rows))
for c in CLASS_ID:
    print(f"  {c}: total {sum(r[c+'_total'] for r in rows)}  visible {sum(r[c+'_vis'] for r in rows)}")
print("boxes != mask bbox:", sum(1 for r in per_obj if r["bbox"] and not r["box_eq_mask"]))
print("ids in mask without json entry:", sum(r["ids_in_mask_not_json"] for r in rows))
print("class-mask mismatch px total:", sum(r["classmask_mismatch_px"] for r in rows))
print("objs bbox null but visible_pixels>0:",
      sum(1 for r in per_obj if not r["bbox"] and r["visible_pixels"] > 0))
print("objs bbox set but visible_pixels==0:",
      sum(1 for r in per_obj if r["bbox"] and r["visible_pixels"] == 0))
print("luma_mean range: %.1f .. %.1f" % (min(r["luma_mean"] for r in rows), max(r["luma_mean"] for r in rows)))
print("nearest dhash pairs (<=14):", len(pairs))
for d, a, b in pairs[:15]:
    print("   ", d, a, b)
