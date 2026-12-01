# -*- coding: utf-8 -*-
"""Sinh anh ung vien cho 5 nhom kich ban bang Stable Diffusion 1.5, chay cuc bo tren GPU."""
import hashlib
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("HF_HOME", "D:/AIA/day17/hf-cache")

import torch
from diffusers import StableDiffusionPipeline

WORK = Path(__file__).resolve().parent
OUT = WORK / "genai_raw"
OUT.mkdir(exist_ok=True)

MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
NEG = ("deformed face, distorted limbs, extra limbs, extra heads, fused bodies, "
       "warped wheels, duplicate objects, floating objects, watermark, signature, "
       "text, logo, illustration, painting, cartoon, anime, 3d render, blurry, low quality")
STEPS, GUIDE, W, H = 30, 7.5, 640, 384

GROUPS = {
    "g1": ["dashcam photo from inside a car, residential street in Vietnam, a city bus parked at the kerb, "
           "a child stepping out from behind the parked bus into the road, overcast daylight, "
           "documentary road safety footage, natural proportions",
           "dashcam view through a windscreen, narrow Vietnamese residential street, stationary bus at the roadside, "
           "a small child walking out from behind the rear of the bus, parked cars along the kerb, afternoon light"],
    "g2": ["dashcam photo at night, Hanoi city street, heavy rain, wet asphalt with bright reflections, "
           "a pedestrian crossing the road ahead, oncoming car headlights, street lamps, documentary footage",
           "dashcam view at night in the rain, Vietnamese city street, person with an umbrella crossing in front of the car, "
           "a bus and cars stopped ahead, puddles reflecting red tail lights"],
    "g3": ["dashcam photo, narrow Vietnamese alley in daylight, cars parked tightly along both walls, "
           "several people walking in the alley ahead, shop fronts, documentary footage",
           "dashcam view driving slowly through a narrow residential alley in Vietnam, midday sun, "
           "parked cars on the left, pedestrians walking towards the camera, washing lines overhead"],
    "g4": ["dashcam photo, Vietnamese road in dense morning fog, a bus and two cars ahead with rear lights on, "
           "a person standing on the roadside verge, low visibility, documentary footage",
           "dashcam view driving into low sun glare on a Vietnamese road, strong backlight, "
           "silhouette of a bus and cars ahead, a pedestrian walking along the hard shoulder"],
    "g5": ["dashcam photo, crowded Vietnamese city street at rush hour, buses and cars queueing ahead, "
           "many pedestrians crossing between the vehicles, late afternoon light, documentary footage",
           "dashcam view in heavy evening traffic in Ho Chi Minh City, a city bus directly ahead, "
           "cars on both sides, people walking across the road in front, street lamps turning on"],
}
SEEDS = [1729, 1733, 1741, 1747, 1753]


def main():
    if not torch.cuda.is_available():
        sys.exit("Khong thay GPU CUDA")
    pipe = StableDiffusionPipeline.from_pretrained(MODEL, torch_dtype=torch.float16, variant="fp16")
    pipe = pipe.to("cuda")
    pipe.set_progress_bar_config(disable=True)
    revision = getattr(pipe.config, "_commit_hash", None) or "unknown"

    records = []
    for group, prompts in GROUPS.items():
        for pi, prompt in enumerate(prompts, 1):
            for seed in SEEDS:
                name = f"{group}_p{pi}_s{seed}.png"
                path = OUT / name
                gen = torch.Generator(device="cuda").manual_seed(seed)
                result = pipe(prompt, negative_prompt=NEG, width=W, height=H,
                              num_inference_steps=STEPS, guidance_scale=GUIDE, generator=gen)
                image = result.images[0]
                nsfw = result.nsfw_content_detected
                image.save(path)
                records.append({
                    "file": name, "group": group, "prompt_variant": pi, "prompt": prompt,
                    "negative": NEG, "seed": seed, "steps": STEPS, "guidance_scale": GUIDE,
                    "size": [W, H], "model": MODEL, "model_revision": revision,
                    "weights_variant": "fp16", "scheduler": type(pipe.scheduler).__name__,
                    "torch": torch.__version__, "cuda": torch.version.cuda,
                    "device": torch.cuda.get_device_name(0),
                    "blanked_by_safety_checker": bool(nsfw and nsfw[0]),
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                })
                print(name, "ok", flush=True)
    (OUT / "provenance.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("tong cong", len(records), "anh ->", OUT)


if __name__ == "__main__":
    main()
