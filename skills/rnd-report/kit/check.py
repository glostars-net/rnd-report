#!/usr/bin/env python3
"""Delivery gates for a report PDF.

Usage:
  check.py <pdf> [--html build/report.html] [--min-words 80] [--allow-short 1,LAST]
           [--forbid TEXT ...] [--require TEXT ...] [--json]

Checks: page count, short pages, contents links and the page numbers printed beside
them, every link (internal, external, mailto), leftover placeholders, forbidden and
required terms, embedded fonts, document title and author. Prints a report and exits 1
if anything FAILs. WARN is advice and does not change the exit code.
Needs pypdf.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print("check.py: pypdf is not installed. Run: python3 -m pip install pypdf", file=sys.stderr)
    sys.exit(2)

PLACEHOLDERS = [
    (re.compile(r"\{\{"), "{{"),
    (re.compile(r"\bTK\b"), "TK"),
    (re.compile(r"\bTODO\b"), "TODO"),
    (re.compile(r"Lorem", re.I), "Lorem"),
    (re.compile(r"\bXXX\b"), "XXX"),
    (re.compile(r"\[citation needed\]", re.I), "[citation needed]"),
]
GENERIC_FONTS = re.compile(r"Times|Helvetica|Arial|DejaVu|Liberation", re.I)
EXTERNAL_URL = re.compile(r"^https?://[^\s/?#]+\.[^\s/?#]+(?:[/?#]\S*)?$", re.I)
MAILTO = re.compile(r"^mailto:[^@\s]+@[^@\s]+\.[^@\s]+(?:\?\S*)?$", re.I)


class Results:
    def __init__(self) -> None:
        self.items: list[dict] = []

    def add(self, level: str, check: str, message: str) -> None:
        self.items.append({"level": level, "check": check, "message": message})

    def count(self, level: str) -> int:
        return sum(1 for i in self.items if i["level"] == level)


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def page_texts(reader: PdfReader) -> list[str]:
    return [norm(page.extract_text() or "") for page in reader.pages]


def parse_allow(spec: str, total: int) -> set[int]:
    allowed: set[int] = set()
    for token in (t.strip() for t in spec.split(",") if t.strip()):
        if token.upper() == "LAST":
            allowed.add(total)
        elif token.isdigit():
            allowed.add(int(token))
        else:
            raise SystemExit(f"check.py: --allow-short takes page numbers and LAST, got {token!r}")
    return allowed


def collect_fragments(page) -> list[tuple[float, float, str]]:
    """Text pieces with their position in PDF user space."""
    out: list[tuple[float, float, str]] = []

    def visit(text, cm, tm, font_dict, font_size):  # noqa: ANN001
        if not text or not text.strip():
            return
        x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
        y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
        out.append((x, y, text))

    try:
        page.extract_text(visitor_text=visit)
    except Exception:
        return []
    return out


def link_target(reader: PdfReader, annot) -> tuple[str, str] | None:
    """Return ('internal', name-or-None) / ('external', uri) for a /Link annotation."""
    if annot.get("/Subtype") != "/Link":
        return None
    action = annot.get("/A")
    if action is not None:
        action = action.get_object()
        if action.get("/S") == "/URI":
            return "external", str(action.get("/URI", ""))
        if action.get("/S") == "/GoTo":
            dest = action.get("/D")
            return "internal", dest if isinstance(dest, str) else "(direct)"
    if "/Dest" in annot:
        dest = annot["/Dest"]
        return "internal", dest if isinstance(dest, str) else "(direct)"
    return None


def check_links(reader: PdfReader, res: Results) -> None:
    dests = {str(k).lstrip("/"): v for k, v in reader.named_destinations.items()}
    internal = external = 0
    bad: list[str] = []
    toc_fail: list[str] = []
    toc_ok = 0
    seen_ext: dict[str, list[int]] = {}
    for number, page in enumerate(reader.pages, start=1):
        annots = page.get("/Annots")
        if not annots:
            continue
        fragments = None
        for ref in annots:
            annot = ref.get_object()
            target = link_target(reader, annot)
            if target is None:
                continue
            kind, value = target
            if kind == "external":
                external += 1
                seen_ext.setdefault(value, []).append(number)
                if value in ("#", "") or value.lower().startswith("file:"):
                    bad.append(f"p{number}: {value or '(empty)'} is not a deliverable link")
                elif value.lower().startswith("mailto:"):
                    if not MAILTO.match(value):
                        bad.append(f"p{number}: malformed mailto link {value}")
                elif value.lower().startswith("https://") or value.lower().startswith("http://"):
                    if not EXTERNAL_URL.match(value):
                        bad.append(f"p{number}: malformed URL {value}")
                else:
                    bad.append(f"p{number}: unsupported link scheme {value}")
                continue
            internal += 1
            name = value.lstrip("/")
            if name == "(direct)":
                continue
            if name not in dests:
                bad.append(f"p{number}: internal link to #{name} has no named destination")
                continue
            dest_page = reader.get_destination_page_number(dests[name]) + 1
            # The contents row: the number printed inside the link's rectangle.
            rect = [float(x) for x in annot["/Rect"]]
            x0, x1 = min(rect[0], rect[2]), max(rect[0], rect[2])
            y0, y1 = min(rect[1], rect[3]), max(rect[1], rect[3])
            if fragments is None:
                fragments = collect_fragments(page)
            inside = [t for (x, y, t) in sorted(fragments, key=lambda f: f[0]) if x0 - 1 <= x <= x1 + 1 and y0 - 2 <= y <= y1 + 2]
            printed = next((t.strip() for t in reversed(inside) if t.strip().isdigit()), None)
            if printed is None:
                continue  # an internal link that is not a contents row
            if int(printed) == dest_page:
                toc_ok += 1
            else:
                toc_fail.append(f"p{number}: link to #{name} prints {printed} but the section is on page {dest_page}")
    if bad:
        for b in bad:
            res.add("FAIL", "links", b)
    else:
        res.add("PASS", "links", f"{internal} internal and {external} external links, all well formed")
    if toc_fail:
        for t in toc_fail:
            res.add("FAIL", "contents", t)
    elif toc_ok:
        res.add("PASS", "contents", f"{toc_ok} contents rows print the page their link lands on")
    else:
        res.add("WARN", "contents", "no contents rows with printed page numbers were found")
    for url, pages in sorted(seen_ext.items()):
        res.add("INFO", "links", f"{url}  (page {', '.join(map(str, sorted(set(pages))))})")


def font_names(reader: PdfReader) -> dict[str, bool]:
    fonts: dict[str, bool] = {}

    def walk(font_obj) -> None:
        font = font_obj.get_object()
        base = str(font.get("/BaseFont", "unknown")).lstrip("/")
        base = re.sub(r"^[A-Z]{6}\+", "", base)
        embedded = False
        if font.get("/Subtype") == "/Type3":
            # Chrome draws variable fonts as Type 3 glyph outlines: embedded, named by family.
            desc = font.get("/FontDescriptor")
            if desc is not None:
                desc = desc.get_object()
                base = str(desc.get("/FontFamily") or desc.get("/FontName", "unknown")).lstrip("/")
                base = re.sub(r"^[A-Z]{6}\+", "", base)
            fonts[base] = True
            return
        if font.get("/Subtype") == "/Type0":
            for d in font.get("/DescendantFonts", []):
                d = d.get_object()
                desc = d.get("/FontDescriptor")
                if desc is not None:
                    desc = desc.get_object()
                    embedded = embedded or any(k in desc for k in ("/FontFile", "/FontFile2", "/FontFile3"))
        else:
            desc = font.get("/FontDescriptor")
            if desc is not None:
                desc = desc.get_object()
                embedded = any(k in desc for k in ("/FontFile", "/FontFile2", "/FontFile3"))
        fonts[base] = fonts.get(base, False) or embedded

    for page in reader.pages:
        resources = page.get("/Resources")
        if resources is None:
            continue
        resources = resources.get_object()
        font_dict = resources.get("/Font")
        if font_dict is None:
            continue
        for ref in font_dict.get_object().values():
            walk(ref)
    return fonts


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--html", type=Path, default=None, help="build/report.html, scanned for leftover placeholders too")
    ap.add_argument("--min-words", type=int, default=80)
    ap.add_argument("--allow-short", default="1,LAST", help="page numbers allowed to be short, and LAST")
    ap.add_argument("--forbid", action="extend", nargs="+", default=[], metavar="TEXT", help="repeatable")
    ap.add_argument("--require", action="extend", nargs="+", default=[], metavar="TEXT", help="repeatable")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if not args.pdf.is_file():
        print(f"check.py: no such file: {args.pdf}", file=sys.stderr)
        return 2
    reader = PdfReader(str(args.pdf))
    res = Results()
    texts = page_texts(reader)
    total = len(texts)
    res.add("INFO", "pages", f"{total} pages")

    # Short pages
    allowed = parse_allow(args.allow_short, total)
    short = 0
    for number, text in enumerate(texts, start=1):
        words = text.split()
        if len(words) < args.min_words and number not in allowed:
            short += 1
            res.add("FAIL", "short-pages", f"page {number} has {len(words)} words (min {args.min_words}): \"{' '.join(words[:8])}\"")
    if not short:
        res.add("PASS", "short-pages", f"every page has at least {args.min_words} words (allowed: {args.allow_short})")

    check_links(reader, res)

    # Placeholders
    found = 0
    for regex, label in PLACEHOLDERS:
        pages = [n for n, t in enumerate(texts, start=1) if regex.search(t)]
        if pages:
            found += 1
            sample = regex.search(texts[pages[0] - 1])
            ctx = texts[pages[0] - 1][max(0, sample.start() - 25): sample.end() + 25]
            res.add("FAIL", "placeholders", f"{label} on page(s) {', '.join(map(str, pages))}: \"...{ctx}...\"")
    if args.html:
        if args.html.is_file():
            raw = args.html.read_text(encoding="utf-8")
            for regex, label in PLACEHOLDERS:
                hits = len(regex.findall(raw))
                if hits and label == "{{":
                    res.add("FAIL", "placeholders", f"{hits} unfilled {{{{ }}}} placeholder(s) in {args.html}")
                    found += 1
        else:
            res.add("WARN", "placeholders", f"--html file not found: {args.html}")
    if not found:
        res.add("PASS", "placeholders", "no {{ }}, TK, TODO, Lorem, XXX or [citation needed]")

    # Forbidden and required terms
    joined = " ".join(texts).lower()
    for term in args.forbid:
        pages = [n for n, t in enumerate(texts, start=1) if term.lower() in t.lower()]
        if pages:
            res.add("FAIL", "forbidden", f"\"{term}\" appears on page(s) {', '.join(map(str, pages))}")
        else:
            res.add("PASS", "forbidden", f"\"{term}\" does not appear")
    for term in args.require:
        if term.lower() in joined:
            res.add("PASS", "required", f"\"{term}\" is present")
        else:
            res.add("FAIL", "required", f"\"{term}\" is missing")

    # Fonts
    fonts = font_names(reader)
    res.add("INFO", "fonts", "embedded: " + (", ".join(sorted(n for n, e in fonts.items() if e)) or "none"))
    generic = [n for n in fonts if GENERIC_FONTS.search(n)]
    unembedded = [n for n, e in fonts.items() if not e]
    if generic:
        res.add("WARN", "fonts", f"generic fallback font in use: {', '.join(sorted(generic))}. A brand font probably failed to load; check brand.css paths.")
    if unembedded:
        res.add("WARN", "fonts", f"not embedded: {', '.join(sorted(unembedded))}")
    if not generic and not unembedded:
        res.add("PASS", "fonts", "all fonts embedded, no generic fallbacks")

    # Metadata
    meta = reader.metadata
    title = (meta.title if meta else None) or ""
    author = (meta.author if meta else None) or ""
    res.add("PASS" if title.strip() else "FAIL", "metadata", f"title: {title or 'missing'}")
    res.add("PASS" if author.strip() else "FAIL", "metadata", f"author: {author or 'missing'}")

    fails, warns = res.count("FAIL"), res.count("WARN")
    if args.json:
        print(json.dumps({"pdf": str(args.pdf), "pages": total, "fail": fails, "warn": warns, "results": res.items}, indent=2))
    else:
        print(f"check.py  {args.pdf}")
        for item in res.items:
            print(f"  [{item['level']:<4}] {item['check']:<13} {item['message']}")
        print(f"\n{fails} FAIL, {warns} WARN" + ("  -> not ready to deliver" if fails else "  -> gates passed"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
