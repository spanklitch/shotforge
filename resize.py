#!/usr/bin/env python3
"""
ShotForge — resize/flatten screenshots to EXACT App Store Connect dimensions.

App Store Connect rejects screenshots that are even one pixel off the required size,
and rejects images with an alpha channel. This takes real device captures (or rendered
mocks) and produces correctly-sized, alpha-free PNGs.

It resizes to the target dimensions directly. When the source and target share (nearly)
the same aspect ratio — e.g. a 19.5:9 iPhone capture into a 19.5:9 ASC slot — the result
has no visible distortion. If aspect ratios differ a lot (e.g. iPhone -> iPad), prefer a
real capture on that device; a hard resize will stretch.

Usage:
  python3 resize.py <preset|WxH> <input...> --out <dir>

Examples:
  python3 resize.py iphone-6.5 ~/Downloads/*.png --out ./out
  python3 resize.py 1284x2778 home.png drawer.png --out ./out

Presets (see presets.json): iphone-6.9, iphone-6.5, iphone-6.5-alt, ipad-13, ipad-12.9
"""
import json
import os
import sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def load_presets():
    with open(os.path.join(HERE, "presets.json")) as f:
        return json.load(f)


def parse_size(token, presets):
    if token in presets:
        return tuple(presets[token])
    if "x" in token.lower():
        w, h = token.lower().split("x")
        return (int(w), int(h))
    raise SystemExit(f"Unknown preset/size '{token}'. Presets: {', '.join(presets)} — or use WxH.")


def main():
    args = sys.argv[1:]
    if "--out" not in args or len(args) < 3:
        raise SystemExit(__doc__)
    out_dir = args[args.index("--out") + 1]
    size_token = args[0]
    inputs = [a for a in args[1:args.index("--out")]]

    presets = load_presets()
    target = parse_size(size_token, presets)
    os.makedirs(out_dir, exist_ok=True)

    for src in inputs:
        im = Image.open(src).convert("RGB")  # drop any alpha channel
        out = im.resize(target, Image.LANCZOS)
        dest = os.path.join(out_dir, os.path.basename(src))
        if not dest.lower().endswith(".png"):
            dest = os.path.splitext(dest)[0] + ".png"
        out.save(dest, format="PNG")
        print(f"{os.path.basename(src):28} -> {dest}  {target[0]}x{target[1]} RGB")


if __name__ == "__main__":
    main()
