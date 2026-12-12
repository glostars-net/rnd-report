#!/usr/bin/env python3
"""Scaffold a report directory.

Usage:
  new_report.py <dest-dir> [--brand neutral|<path-to-pack>] [--title ...] [--client ...]
                [--author ...] [--page Letter|A4]

Creates <dest>/report.json, brand/ (a copy of the pack), parts/ (the starter section
set), charts/ (starter chart data) and figures/. The scripts stay in the kit; build with
  python3 <kit>/build.py <dest>
build.py copies report.css into <dest>/build/, so the report directory is portable.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
BRANDS = KIT.parent / "brands"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dest", type=Path)
    ap.add_argument("--brand", default="neutral", help="a pack name in brands/, or a path to a pack directory")
    ap.add_argument("--title", default="TK: the report title")
    ap.add_argument("--client", default="TK: Client name")
    ap.add_argument("--author", default=None, help="overrides the pack's author")
    ap.add_argument("--page", choices=["Letter", "A4"], default=None)
    args = ap.parse_args()

    pack = Path(args.brand)
    if not pack.is_dir():
        pack = BRANDS / args.brand
    if not (pack / "brand.json").is_file() or not (pack / "brand.css").is_file():
        print(f"new_report.py: {args.brand!r} is not a brand pack (needs brand.json and brand.css). Looked in {pack}", file=sys.stderr)
        return 1
    if args.dest.exists() and any(args.dest.iterdir()):
        print(f"new_report.py: {args.dest} already exists and is not empty", file=sys.stderr)
        return 1

    args.dest.mkdir(parents=True, exist_ok=True)
    shutil.copytree(pack, args.dest / "brand", dirs_exist_ok=True)
    shutil.copytree(KIT / "parts", args.dest / "parts")
    shutil.copytree(KIT / "charts", args.dest / "charts")
    (args.dest / "figures").mkdir()
    (args.dest / "figures" / ".gitkeep").write_text("")

    brand_path = args.dest / "brand" / "brand.json"
    brand = json.loads(brand_path.read_text(encoding="utf-8"))
    if args.author:
        brand["author"] = args.author
        brand_path.write_text(json.dumps(brand, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    report = {
        "title": args.title,
        "subtitle": "TK: one sentence on what this report covers and who it is for.",
        "kicker": "TK: kind of report, for example Website proposal and build plan",
        "client": {"name": args.client},
        "page": args.page or brand.get("page", "Letter"),
        "keywords": [],
        "sample": False,
    }
    (args.dest / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"scaffolded {args.dest}  (brand: {pack.name})")
    print(f"next: edit {args.dest}/report.json and parts/, then: python3 {KIT}/build.py {args.dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
