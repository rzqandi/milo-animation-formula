#!/usr/bin/env python3
"""Milo Animation Formula entrypoint.

Writes the scene-locked animation formula to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set). Deterministic, no network.
"""

import os

ENTRY = (
    "MILO LOCK: orange tabby, short fur, white chest+paws, amber eyes, pink nose, "
    "40cm, head:body 1:1.2 - paste this block + seed 4177 + character ref in EVERY "
    "prompt. S1 Rainy street: Milo under awning, rain streaks, teal night, wide "
    "35mm. S2 Alley: chases glowing moth, low angle, puddle reflections. S3 Finds "
    "lantern: amber glow on face, close-up, hum rises. S4 Lantern lights street: "
    "slow dolly-in, rain eases, gold spill. S5 Home: lantern on sill, Milo asleep "
    "beside it, dawn. SOUND: rain loop -18dB, lantern hum 220Hz, piano+strings "
    "72bpm, no dialogue, purr foley. PIPELINE: storyboard 5 shots -> Midjourney v6 "
    "--ar 16:9 --style raw stills -> Kling 2.1, 24fps, 5s clips, CFG 0.7, "
    "camera-lock -> ElevenLabs SFX only -> DaVinci Resolve teal-amber LUT, 4K. "
    "CHECK: same seed, palette #1B3A4B/#F5A623, lens 35mm, neg prompt 'extra legs, "
    "extra tail, fur change'; re-render any drift, one rain bed file all scenes."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
