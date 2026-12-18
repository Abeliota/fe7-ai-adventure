#!/usr/bin/env python3
"""Advance FE7 scripted dialogue with normal A presses and capture a reading sheet.

This is only a convenience for capturing story text: each step taps A once,
waits a fixed number of emulated frames for the typewriter to finish, then takes
a genuine mGBA screenshot. A contact sheet is assembled for efficient reading.
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

from PIL import Image, ImageDraw

from fe7ctl import Bridge, OBS_DIR


def make_sheet(paths, out_path: Path, label: str, scale: int = 2, cols: int = 1):
    imgs = [Image.open(p).convert("RGB") for p in paths]
    w, h = imgs[0].width * scale, imgs[0].height * scale
    gap = 24
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + gap)), (10, 14, 20))
    draw = ImageDraw.Draw(sheet)
    for i, im in enumerate(imgs):
        r, c = divmod(i, cols)
        y = r * (h + gap)
        x = c * w
        up = im.resize((w, h), Image.Resampling.NEAREST)
        sheet.paste(up, (x, y + gap))
        draw.text((x + 8, y + 5), f"{label} | frame capture {i + 1}", fill=(240, 220, 150))
    sheet.save(out_path)
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--count", type=int, default=3)
    ap.add_argument("--wait-frames", type=int, default=340)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--cols", type=int, default=1)
    ap.add_argument("--key", default="A")
    ap.add_argument("--no-press-first", action="store_true",
                    help="capture current screen first, then advance (for current line)")
    ap.add_argument("--sheet", action="store_true")
    args = ap.parse_args()

    paths = []
    with Bridge() as b:
        for i in range(args.count):
            idx = args.start + i
            if not (args.no_press_first and i == 0):
                b.press([args.key], 3, 10)
            b.run_sequence([("wait", args.wait_frames, 0)])
            p = OBS_DIR / f"dlg_{args.tag}_{idx:02d}.png"
            b.screenshot(p, upscale=0)
            paths.append(p)
            print(p.name)
            time.sleep(0.05)
    if args.sheet:
        out = OBS_DIR / f"sheet_{args.tag}_{args.start:02d}.png"
        make_sheet(paths, out, args.tag, scale=2, cols=args.cols)
        print("SHEET", out)


if __name__ == "__main__":
    main()
