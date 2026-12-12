#!/usr/bin/env python3
"""Render PDF pages to PNG for visual review, and make a contact sheet.

Usage:
  pages.py <pdf> --pages 1,3,10-12|all --out DIR [--engine auto|apple|poppler|pdfium]
           [--width 1100] [--sheet sheet.jpg --cols 4]

Engines:
  apple    splits each page with pypdf and converts it with macOS `sips`, which uses
           Apple's PDF engine, the one Preview and iOS Mail use. Check with this one:
           it is the engine that exposes grey shadow blocks and clipped text.
  poppler  pdftoppm (brew install poppler / apt install poppler-utils)
  pdfium   pypdfium2 (pip install pypdfium2). Chrome prints with PDFium, so this is NOT a second
           engine: use it to look at pages, not to pass the second-engine gate.
  auto     apple on macOS, else poppler, else pdfium.
Needs pypdf; the contact sheet needs Pillow.
"""

from __future__ import annotations

import argparse
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    print("pages.py: pypdf is not installed. Run: python3 -m pip install pypdf", file=sys.stderr)
    sys.exit(2)


def parse_pages(spec: str, total: int) -> list[int]:
    if spec.strip().lower() == "all":
        return list(range(1, total + 1))
    pages: list[int] = []
    for token in (t.strip() for t in spec.split(",") if t.strip()):
        if "-" in token:
            a, b = token.split("-", 1)
            pages.extend(range(int(a), int(b) + 1))
        else:
            pages.append(int(token))
    bad = [p for p in pages if p < 1 or p > total]
    if bad:
        raise SystemExit(f"pages.py: page(s) {bad} outside 1-{total}")
    return pages


def pick_engine(requested: str) -> str:
    have_pdfium = _has_pdfium()
    if requested != "auto":
        return requested
    if platform.system() == "Darwin" and shutil.which("sips"):
        return "apple"
    if shutil.which("pdftoppm"):
        return "poppler"
    if have_pdfium:
        print("pages.py: using pdfium (Chrome's own engine); this does not count as a second-engine check", file=sys.stderr)
        return "pdfium"
    raise SystemExit("pages.py: no engine found. Install poppler (pdftoppm) or `pip install pypdfium2`.")


def _has_pdfium() -> bool:
    try:
        import pypdfium2  # noqa: F401
    except ImportError:
        return False
    return True


def render_apple(pdf: Path, pages: list[int], out: Path, width: int) -> dict[int, Path]:
    if not shutil.which("sips"):
        raise SystemExit("pages.py: the apple engine needs macOS `sips`")
    reader = PdfReader(str(pdf))
    result: dict[int, Path] = {}
    with tempfile.TemporaryDirectory() as tmp:
        for n in pages:
            single = Path(tmp) / f"p{n}.pdf"
            writer = PdfWriter()
            writer.add_page(reader.pages[n - 1])
            with open(single, "wb") as handle:
                writer.write(handle)
            target = out / f"page-{n:03d}.png"
            subprocess.run(
                ["sips", "-s", "format", "png", "--resampleWidth", str(width), str(single), "--out", str(target)],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            result[n] = target
    return result


def render_poppler(pdf: Path, pages: list[int], out: Path, width: int) -> dict[int, Path]:
    if not shutil.which("pdftoppm"):
        raise SystemExit("pages.py: the poppler engine needs pdftoppm (brew install poppler / apt install poppler-utils)")
    first = PdfReader(str(pdf)).pages[0]
    page_w_pt = float(first.mediabox.width)
    dpi = max(36, round(width / (page_w_pt / 72)))
    result: dict[int, Path] = {}
    for n in pages:
        prefix = out / f"page-{n:03d}"
        subprocess.run(
            ["pdftoppm", "-png", "-r", str(dpi), "-f", str(n), "-l", str(n), "-singlefile", str(pdf), str(prefix)],
            check=True,
        )
        result[n] = prefix.with_suffix(".png")
    return result


def render_pdfium(pdf: Path, pages: list[int], out: Path, width: int) -> dict[int, Path]:
    if not _has_pdfium():
        raise SystemExit("pages.py: the pdfium engine needs `pip install pypdfium2`")
    import pypdfium2 as pdfium

    doc = pdfium.PdfDocument(str(pdf))
    result: dict[int, Path] = {}
    for n in pages:
        page = doc[n - 1]
        scale = width / page.get_width()
        image = page.render(scale=scale).to_pil()
        target = out / f"page-{n:03d}.png"
        image.save(target)
        result[n] = target
    return result


def contact_sheet(files: dict[int, Path], sheet: Path, cols: int) -> None:
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        raise SystemExit("pages.py: the contact sheet needs Pillow (pip install pillow)")
    thumb_w = 360
    gap, label_h = 24, 30
    thumbs = []
    for n, path in sorted(files.items()):
        with Image.open(path) as im:
            im = im.convert("RGB")
            h = round(im.height * thumb_w / im.width)
            thumbs.append((n, im.resize((thumb_w, h), Image.LANCZOS)))
    cell_h = max(t.height for _, t in thumbs) + label_h
    rows = (len(thumbs) + cols - 1) // cols
    sheet_img = Image.new("RGB", (gap + cols * (thumb_w + gap), gap + rows * (cell_h + gap)), (226, 227, 230))
    draw = ImageDraw.Draw(sheet_img)
    font = None
    for candidate in ("/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            font = ImageFont.truetype(candidate, 18)
            break
        except OSError:
            continue
    font = font or ImageFont.load_default()
    for i, (n, thumb) in enumerate(thumbs):
        x = gap + (i % cols) * (thumb_w + gap)
        y = gap + (i // cols) * (cell_h + gap)
        sheet_img.paste(thumb, (x, y))
        draw.rectangle([x - 1, y - 1, x + thumb_w, y + thumb.height], outline=(190, 192, 197))
        draw.text((x, y + thumb.height + 6), f"{n}", fill=(60, 63, 71), font=font)
    sheet.parent.mkdir(parents=True, exist_ok=True)
    sheet_img.save(sheet, quality=88)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--pages", default="all")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--engine", choices=["auto", "apple", "poppler", "pdfium"], default="auto")
    ap.add_argument("--width", type=int, default=1100)
    ap.add_argument("--sheet", type=Path, default=None, help="also write a contact sheet (jpg)")
    ap.add_argument("--cols", type=int, default=4)
    args = ap.parse_args()

    if not args.pdf.is_file():
        print(f"pages.py: no such file: {args.pdf}", file=sys.stderr)
        return 2
    total = len(PdfReader(str(args.pdf)).pages)
    pages = parse_pages(args.pages, total)
    engine = pick_engine(args.engine)
    args.out.mkdir(parents=True, exist_ok=True)
    renderer = {"apple": render_apple, "poppler": render_poppler, "pdfium": render_pdfium}[engine]
    files = renderer(args.pdf, pages, args.out, args.width)
    print(f"engine: {engine}, {len(files)} page(s) -> {args.out}")
    for n, path in sorted(files.items()):
        print(f"  {path}")
    if args.sheet:
        contact_sheet(files, args.sheet, args.cols)
        print(f"contact sheet: {args.sheet}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
