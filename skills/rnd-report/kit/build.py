#!/usr/bin/env python3
"""Build a report directory into a proposal PDF with headless Chrome.

Usage:  build.py <report-dir> [--out file.pdf]

Reads   <report-dir>/report.json, <report-dir>/brand/brand.json, <report-dir>/parts/[0-9]*.html
Writes  <report-dir>/build/{report.html, page.css, report.css, REPORT.md, <name>.pdf}

Needs python3 >= 3.9 and pypdf. Chrome is found from $CHROME_BIN, the usual macOS
app paths, then google-chrome, chromium and msedge on PATH.

Paths inside parts are relative to build/: figures are "../figures/name.png",
brand files are "../brand/name.png".
"""

from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

PAGE_SIZES = {
    "letter": ("Letter", "215.9mm", "279.4mm"),
    "a4": ("A4", "210mm", "297mm"),
}
PLACEHOLDER = re.compile(r"\{\{\s*([A-Za-z0-9_.\-]+)\s*\}\}")
MAC_BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]
PATH_BROWSERS = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "msedge"]


def die(message: str) -> "NoReturn":  # type: ignore[name-defined]  # noqa: F821
    print(f"build.py: {message}", file=sys.stderr)
    sys.exit(1)


def load_json(path: Path, what: str) -> dict:
    if not path.is_file():
        die(f"missing {what}: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        die(f"{what} is not valid JSON ({path}): {exc}")
    if not isinstance(data, dict):
        die(f"{what} must be a JSON object: {path}")
    return data


def find_chrome() -> str:
    env = os.environ.get("CHROME_BIN")
    if env:
        if Path(env).exists() or shutil.which(env):
            return env
        die(f"CHROME_BIN is set to {env!r}, which does not exist")
    for candidate in MAC_BROWSERS:
        if Path(candidate).exists():
            return candidate
    for name in PATH_BROWSERS:
        found = shutil.which(name)
        if found:
            return found
    die(
        "no Chrome found. Install Google Chrome or Chromium, or set CHROME_BIN to the "
        "browser binary (for example CHROME_BIN=/usr/bin/chromium)."
    )


# ---------- colour helpers ----------


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", value):
        die(f"client.accent must be a hex colour like #1d6fe0, got {value!r}")
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def mix(a: tuple[int, int, int], b: tuple[int, int, int], amount_b: float) -> tuple[float, float, float]:
    return tuple(x * (1 - amount_b) + y * amount_b for x, y in zip(a, b))  # type: ignore[return-value]


def luminance(rgb: tuple[float, float, float]) -> float:
    def lin(c: float) -> float:
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def accent_overrides(accent: str) -> str:
    base = hex_to_rgb(accent)
    white = (255, 255, 255)
    tint = mix(base, white, 0.88)
    ink: tuple[float, float, float] = base
    step = 0.0
    while contrast(ink, tint) < 4.5 and step < 1.0:  # readable on the tint and on white
        step += 0.05
        ink = mix(base, (0, 0, 0), step)
    return (
        f":root {{ --accent: {rgb_to_hex(base)}; --accent-tint: {rgb_to_hex(tint)}; "
        f"--accent-ink: {rgb_to_hex(ink)}; }}\n"
    )


def brand_css_value(brand_css: str, name: str, default: str) -> str:
    match = re.search(rf"--{re.escape(name)}\s*:\s*([^;]+);", brand_css)
    return match.group(1).strip() if match else default


# ---------- context and placeholders ----------


def pretty_date(today: datetime.date) -> str:
    return f"{today.strftime('%B')} {today.day}, {today.year}"


def build_context(report: dict, brand: dict) -> dict:
    ctx = dict(report)
    ctx["brand"] = dict(brand)
    ctx.setdefault("date", pretty_date(datetime.date.today()))
    ctx.setdefault("year", str(datetime.date.today().year))
    studio = html.escape(str(brand.get("studio", "")))
    if brand.get("logo"):
        lockup = f'<img class="lockup" src="../brand/{html.escape(str(brand["logo"]))}" alt="{studio}">'
    else:
        lockup = f'<span class="lockup wordmark">{studio}</span>'
    ctx["brand"]["lockup"] = lockup
    if brand.get("logo_paper"):
        ctx["brand"]["closing_lockup"] = (
            f'<img class="lock" src="../brand/{html.escape(str(brand["logo_paper"]))}" alt="{studio}">'
        )
    else:
        ctx["brand"]["closing_lockup"] = ""
    website = str(brand.get("website") or "")
    ctx["brand"]["website_label"] = re.sub(r"^https?://(www\.)?", "", website).rstrip("/")
    cover_mark = brand.get("cover_mark")
    ctx["brand"]["cover_mark"] = (
        f'<img class="bigmark" src="../brand/{html.escape(str(cover_mark))}" alt="">' if cover_mark else ""
    )
    ctx["sample_banner"] = '<span class="sample-banner">Sample report</span>' if report.get("sample") else ""
    client = ctx.get("client")
    if not isinstance(client, dict):
        ctx["client"] = {"name": str(client) if client else ""}
    return ctx


def lookup(ctx: dict, dotted: str):
    node = ctx
    for key in dotted.split("."):
        if isinstance(node, dict) and key in node:
            node = node[key]
        else:
            raise KeyError(dotted)
    if node is None:
        return ""
    if isinstance(node, (dict, list)):
        raise KeyError(dotted)
    return node


def fill(text: str, ctx: dict, where: str, unknown: dict[str, list[str]]) -> str:
    def sub(match: re.Match) -> str:
        key = match.group(1)
        try:
            return str(lookup(ctx, key))
        except KeyError:
            unknown.setdefault(key, []).append(where)
            return match.group(0)

    return PLACEHOLDER.sub(sub, text)


# ---------- page.css ----------


def css_string(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def make_page_css(report: dict, brand: dict, brand_css: str) -> tuple[str, str, str]:
    size_key = str(report.get("page", brand.get("page", "Letter"))).lower()
    if size_key not in PAGE_SIZES:
        die(f"page must be Letter or A4, got {size_key!r}")
    size_name, page_w, page_h = PAGE_SIZES[size_key]
    margins = report.get("margins", "19mm 18mm 22mm 18mm")
    fonts = brand.get("fonts") or {}
    sans = fonts.get("sans", "sans-serif")
    ink = brand_css_value(brand_css, "ink", "#14161a")
    ink3 = brand_css_value(brand_css, "ink-3", "#646b76")
    canvas = brand_css_value(brand_css, "canvas", "#ffffff")
    client = report.get("client") if isinstance(report.get("client"), dict) else {}
    footer = report.get("footer") or f"{report.get('title', 'Report')} for {client.get('name', '')}".strip()
    footer = footer.rstrip()
    font = f'font-family: {css_string(sans)}, sans-serif;'

    css = [f":root {{ --page-w: {page_w}; --page-h: {page_h}; }}\n"]
    if client.get("accent"):
        css.append(accent_overrides(client["accent"]))
    css.append(f"@page {{\n  size: {size_name};\n  margin: {margins};\n  background: {canvas};\n")
    if brand.get("mark"):
        css.append(
            "  @top-right {\n    content: \"\";\n"
            f"    background: url(\"../brand/{brand['mark']}\") no-repeat right 60% / auto 7.5mm;\n  }}\n"
        )
    css.append(
        f"  @bottom-left {{\n    content: {css_string(footer)};\n    {font}\n    font-size: 7.5pt;\n    color: {ink3};\n  }}\n"
        f"  @bottom-right {{\n    content: counter(page);\n    {font}\n    font-size: 7.5pt;\n    font-weight: 600;\n    color: {ink};\n  }}\n}}\n"
    )
    css.append(
        "@page cover {\n  margin: 0;\n"
        "  @top-right { content: none; background: none; }\n"
        "  @bottom-left { content: none; }\n"
        "  @bottom-right { content: none; }\n}\n"
    )
    return "".join(css), page_w, page_h


# ---------- rendering ----------


def render(chrome: str, html_path: Path, pdf_path: Path) -> None:
    profile = tempfile.mkdtemp(prefix="rnd-report-chrome-")
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        f"--user-data-dir={profile}",
        "--no-pdf-header-footer",
        "--virtual-time-budget=8000",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        cmd.insert(1, "--no-sandbox")
    if pdf_path.exists():
        pdf_path.unlink()
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=240, check=False)
    except subprocess.TimeoutExpired:
        die("Chrome did not finish rendering within 240 seconds")
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        die(f"Chrome produced no PDF for {html_path}. Try running the command by hand: {' '.join(cmd)}")


def destination_pages(pdf_path: Path) -> dict[str, int]:
    from pypdf import PdfReader

    reader = PdfReader(str(pdf_path))
    pages: dict[str, int] = {}
    for name, dest in reader.named_destinations.items():
        try:
            pages[str(name).lstrip("/")] = reader.get_destination_page_number(dest) + 1
        except Exception:  # a destination that points nowhere is reported by check.py
            continue
    return pages


TOC_ROW = re.compile(r'(<a\s+[^>]*href="#([^"]+)"[^>]*>(?:(?!</a>).)*?<span class="pg">)(</span>)', re.S)


def fill_toc(page_html: str, pages: dict[str, int]) -> tuple[str, list[str]]:
    missing: list[str] = []

    def sub(match: re.Match) -> str:
        target = match.group(2)
        if target not in pages:
            missing.append(target)
            return match.group(0)
        return f"{match.group(1)}{pages[target]}{match.group(3)}"

    return TOC_ROW.sub(sub, page_html), missing


CHART_COMMENT = re.compile(r"<!--\s*chart:\s*(\S+?)\s*-->")


def expand_charts(text: str, root: Path, where: str) -> str:
    import charts

    def sub(match: re.Match) -> str:
        path = (root / match.group(1)).resolve()
        try:
            return charts.render_file(path)
        except ValueError as exc:
            die(f"chart in {where}: {exc}")

    return CHART_COMMENT.sub(sub, text)


CHAPTER = re.compile(r"<section\b([^>]*)>\s*<header[^>]*>(.*?)</header>", re.S)


def auto_toc(text: str) -> str:
    if not re.search(r"<nav\b[^>]*\bdata-auto\b[^>]*>\s*</nav>", text):
        return text
    rows = []
    for m in CHAPTER.finditer(text):
        attrs, head = m.group(1), m.group(2)
        cls = re.search(r'class="([^"]*)"', attrs)
        ident = re.search(r'\bid="([^"]+)"', attrs)
        if not cls or "chapter" not in cls.group(1).split() or "contents" in cls.group(1).split() or not ident:
            continue
        if ident.group(1) == "contents":
            continue
        num = re.search(r'<p class="num">(.*?)</p>', head, re.S)
        title = re.search(r"<h2[^>]*>(.*?)</h2>", head, re.S)
        if not title:
            continue
        label = re.sub(r"<[^>]+>", "", num.group(1)).strip() if num else ""
        label = "A" if label.lower().startswith("appendix") else re.sub(r"^Section\s+", "", label)
        name = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", title.group(1))).strip()
        rows.append(f'  <a href="#{ident.group(1)}"><span>{label}</span><span>{name}</span><span class="pg"></span></a>')
    nav = '<nav class="toc">\n' + "\n".join(rows) + "\n</nav>"
    return re.sub(r"<nav\b[^>]*\bdata-auto\b[^>]*>\s*</nav>", lambda _: nav, text, count=1)


SECTION_LABEL = re.compile(r'(<p class="num">\s*Section\s+)(\d+|#)')


def number_sections(texts: list[str]) -> tuple[list[str], dict[str, str]]:
    """Number chapter labels "Section N" (or "Section #") in document order.

    Returns the texts with renumbered labels and {chapter-id: number} for {{sec.<id>}}."""
    numbers: dict[str, str] = {}
    counter = 0
    out = []
    for text in texts:
        def chapter(m: re.Match) -> str:
            nonlocal counter
            attrs, head = m.group(1), m.group(2)
            cls = re.search(r'class="([^"]*)"', attrs)
            if not cls or "chapter" not in cls.group(1).split() or not SECTION_LABEL.search(head):
                return m.group(0)
            counter += 1
            ident = re.search(r'\bid="([^"]+)"', attrs)
            if ident:
                numbers[ident.group(1)] = str(counter)
            return m.group(0).replace(head, SECTION_LABEL.sub(lambda s: s.group(1) + str(counter), head, count=1), 1)
        out.append(CHAPTER.sub(chapter, text))
    return out, numbers


IMG_SRC = re.compile(r'<img\b[^>]*\bsrc="([^"]+)"', re.I)


def missing_images(page_html: str, build: Path) -> list[str]:
    gone = []
    for src in IMG_SRC.findall(re.sub(r"<!--.*?-->", "", page_html, flags=re.S)):
        if re.match(r"^(data:|https?:)", src):
            continue
        if not (build / html.unescape(src).split("#")[0].split("?")[0]).resolve().is_file():
            gone.append(src)
    return gone


def slugify(text: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")
    return slug or "report"


def main() -> int:
    ap = argparse.ArgumentParser(description="Build a report directory into a PDF.")
    ap.add_argument("report_dir", type=Path)
    ap.add_argument("--out", type=Path, default=None, help="output PDF (default build/<title>.pdf)")
    args = ap.parse_args()

    root = args.report_dir.resolve()
    if not root.is_dir():
        die(f"report directory not found: {root}")
    try:
        from pypdf import PdfReader, PdfWriter  # noqa: F401
    except ImportError:
        die("pypdf is not installed. Run: python3 -m pip install pypdf  (or pip install -r kit/requirements.txt)")
    chrome = find_chrome()

    report = load_json(root / "report.json", "report.json")
    brand = load_json(root / "brand" / "brand.json", "brand/brand.json")
    brand_css_path = root / "brand" / "brand.css"
    if not brand_css_path.is_file():
        die(f"missing brand/brand.css: {brand_css_path}")
    brand_css = brand_css_path.read_text(encoding="utf-8")

    listed = report.get("parts")
    if listed:
        part_files = [root / "parts" / name for name in listed]
        gone = [p.name for p in part_files if not p.is_file()]
        if gone:
            die(f"report.json lists parts that do not exist in {root / 'parts'}: {', '.join(gone)}")
    else:
        part_files = sorted((root / "parts").glob("[0-9]*.html"))
    if not part_files:
        die(f"no parts found: put numbered files like 010-summary.html in {root / 'parts'}")

    ctx = build_context(report, brand)
    raw = [expand_charts(p.read_text(encoding="utf-8"), root, p.name) for p in part_files]
    raw, ctx["sec"] = number_sections(raw)
    unknown: dict[str, list[str]] = {}
    body = "\n".join(fill(text, ctx, p.name, unknown) for text, p in zip(raw, part_files))
    body = auto_toc(body)
    if unknown:
        lines = [f"  {{{{{k}}}}}  in {', '.join(sorted(set(v)))}" for k, v in sorted(unknown.items())]
        die("unknown placeholder(s); add them to report.json or brand.json, or remove them:\n" + "\n".join(lines))

    build = root / "build"
    build.mkdir(exist_ok=True)
    shutil.copyfile(HERE / "report.css", build / "report.css")
    page_css, _, _ = make_page_css(report, brand, brand_css)
    (build / "page.css").write_text(page_css, encoding="utf-8")

    title = str(report.get("title", "Report"))
    author_meta = ", ".join(x for x in (brand.get("author"), brand.get("studio")) if x)
    head = (
        '<!doctype html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n'
        "<title>{title}</title>\n"
        '<meta name="author" content="{author}">\n'
        '<link rel="stylesheet" href="../brand/brand.css">\n'
        '<link rel="stylesheet" href="report.css">\n'
        '<link rel="stylesheet" href="page.css">\n</head>\n<body>\n'
    ).format(
        lang=html.escape(str(report.get("lang", "en"))),
        title=html.escape(title),
        author=html.escape(author_meta),
    )
    page_html = head + body + "\n</body>\n</html>\n"
    html_path = build / "report.html"
    html_path.write_text(page_html, encoding="utf-8")
    gone = missing_images(page_html, build)
    if gone:
        die("image file(s) not found (paths are relative to build/):\n  " + "\n  ".join(gone))

    out = (args.out or build / f"{slugify(title)}.pdf").resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    render(chrome, html_path, out)

    if TOC_ROW.search(page_html):
        pages = destination_pages(out)
        page_html, missing = fill_toc(page_html, pages)
        if missing:
            print(
                "build.py: contents rows point at ids that have no destination in the PDF: "
                + ", ".join(sorted(set(missing))),
                file=sys.stderr,
            )
        html_path.write_text(page_html, encoding="utf-8")
        render(chrome, html_path, out)

    from pypdf import PdfReader, PdfWriter

    writer = PdfWriter(clone_from=PdfReader(str(out)))
    keywords = report.get("keywords") or []
    meta = {
        "/Title": title,
        "/Author": author_meta,
        "/Subject": str(report.get("subtitle") or report.get("subject") or ""),
        "/Creator": "rnd-report",
        "/Keywords": ", ".join(keywords) if isinstance(keywords, list) else str(keywords),
    }
    writer.add_metadata({k: v for k, v in meta.items() if v})
    with open(out, "wb") as handle:
        writer.write(handle)

    sys.path.insert(0, str(HERE))
    import to_markdown

    md = build / "REPORT.md"
    md.write_text(to_markdown.convert([body], "parts/"), encoding="utf-8")

    print(out)
    print(f"{len(PdfReader(str(out)).pages)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
