#!/usr/bin/env python3
"""Turn raw screenshots into print-size report figures.

Usage:
  figures.py figures.json
  figures.py <in.png> <out.jpg> [--width 1500] [--crop-ratio 0.62] [--quality 86]

figures.json: {"from": "design/shots", "to": "report/figures",
               "figures": [{"in": "home-desktop.png", "out": "home.jpg", "width": 1500, "crop_ratio": 0.62}]}
Paths in figures.json are relative to the file. crop_ratio keeps the top (width x ratio) of
the image before resizing (use it to show a first screen from a full-page shot); omit it to
keep the whole image. Sizes that print well: about 1500 px wide for a full-width desktop
shot, 520 px for a phone in a four-up grid. Output is sRGB JPEG, optimised, quality 86.
Needs Pillow.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image


def make(src: Path, dst: Path, width: int, crop_ratio: float | None, quality: int) -> None:
    im = Image.open(src).convert("RGB")
    if crop_ratio:
        im = im.crop((0, 0, im.width, min(im.height, round(im.width * crop_ratio))))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    print(f"{dst}  {im.width}x{im.height}  {dst.stat().st_size // 1024} KB")


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    if argv[0].endswith(".json"):
        spec_path = Path(argv[0]).resolve()
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        base_in = spec_path.parent / spec.get("from", ".")
        base_out = spec_path.parent / spec.get("to", ".")
        for f in spec["figures"]:
            make(base_in / f["in"], base_out / f["out"], int(f.get("width", 1500)), f.get("crop_ratio"), int(f.get("quality", 86)))
        return 0
    args = {"--width": "1500", "--crop-ratio": None, "--quality": "86"}
    pos = []
    it = iter(argv)
    for a in it:
        if a in args:
            args[a] = next(it)
        else:
            pos.append(a)
    if len(pos) != 2:
        print(__doc__)
        return 2
    make(Path(pos[0]), Path(pos[1]), int(args["--width"]),
         float(args["--crop-ratio"]) if args["--crop-ratio"] else None, int(args["--quality"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
