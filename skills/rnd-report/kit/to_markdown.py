"""Turn the report's HTML parts into a readable Markdown copy.

Usage:  python to_markdown.py <report-dir> [--out REPORT.md]
Reads <report-dir>/parts/NNN-*.html in order. The Markdown copy is for reference and
search; the PDF is the version the client reads. build.py calls this after each build.
"""

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SKIP = {"style", "script", "svg", "head", "title"}
BLOCKS = {"p", "h1", "h2", "h3", "h4", "h5", "li", "figcaption", "dt", "dd", "blockquote"}
HEADINGS = {"h1": "#", "h2": "##", "h3": "###", "h4": "####", "h5": "#####"}


class Converter(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.text: list[str] = []
        self.block: str | None = None
        self.skip = 0
        self.lists: list[list] = []
        self.table: list[list[str]] | None = None
        self.header_rows = 0
        self.row: list[str] | None = None
        self.cell: list[str] | None = None

    def emit(self, line: str = "") -> None:
        if line == "" and self.out and self.out[-1] == "":
            return
        self.out.append(line)

    def flush(self) -> None:
        text = re.sub(r"\s+", " ", "".join(self.text)).strip()
        text = re.sub(r"\*\* ([,.;:)])", r"**\1", text)
        self.text = []
        block, self.block = self.block, None
        if not text:
            return
        if block in HEADINGS:
            self.emit()
            self.emit(f"{HEADINGS[block]} {text}")
            self.emit()
        elif block == "li" and self.lists:
            kind, count = self.lists[-1]
            self.lists[-1][1] = count + 1
            indent = "  " * (len(self.lists) - 1)
            self.emit(f"{indent}{f'{count + 1}.' if kind == 'ol' else '-'} {text}")
        elif block == "figcaption":
            self.emit(f"_{text}_")
            self.emit()
        elif block == "blockquote":
            self.emit(f"> {text}")
            self.emit()
        else:
            self.emit(text)
            self.emit()

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag in SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        attr = dict(attrs)
        if self.cell is not None:
            if tag == "br":
                self.cell.append(" ")
            elif tag in ("strong", "b"):
                self.cell.append("**")
            return
        if tag in ("td", "th") and self.row is not None:
            self.cell = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag == "table":
            self.flush()
            self.table, self.header_rows = [], 0
        elif tag in ("ul", "ol"):
            self.flush()
            self.lists.append([tag, 0])
        elif tag in BLOCKS:
            self.flush()
            self.block = tag
        elif tag == "img":
            self.flush()
            self.emit(f"![{attr.get('alt', '')}]({attr.get('src', '')})")
            self.emit()
        elif tag in ("br", "span", "a"):
            self.text.append(" ")
        elif tag in ("strong", "b"):
            self.text.append("**")
        elif tag in ("em", "i"):
            self.text.append("_")
        elif tag == "section":
            self.flush()
            self.emit()
            self.emit("---")
            self.emit()
        elif tag == "div" and self.block is None:
            self.flush()

    def handle_endtag(self, tag: str) -> None:
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if self.cell is not None:
            if tag in ("td", "th"):
                text = re.sub(r"\s+", " ", "".join(self.cell)).strip().replace("|", "\\|")
                self.row.append(text)
                self.cell = None
            elif tag in ("strong", "b"):
                self.cell.append("**")
            return
        if tag == "thead" and self.table is not None:
            self.header_rows = len(self.table)
        elif tag == "tr" and self.row is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            self.write_table()
            self.table = None
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists:
                self.lists.pop()
            if not self.lists:
                self.emit()
        elif tag in BLOCKS or tag == "div":
            self.flush()
        elif tag in ("strong", "b"):
            # A bold run used as a label ("<b>Title</b>Text") needs a space after it.
            self.text.append("** ")
        elif tag in ("em", "i"):
            # An empty <i> is a drawn connector or a color chip: it carries no words.
            if self.text and self.text[-1] == "_":
                self.text.pop()
            else:
                self.text.append("_")

    def handle_data(self, data: str) -> None:
        if self.skip:
            return
        if self.cell is not None:
            self.cell.append(data)
        elif self.block is not None or data.strip():
            if self.block is None:
                self.block = "p"
            self.text.append(data)

    def write_table(self) -> None:
        rows = [row for row in self.table if row]
        if not rows:
            return
        width = max(len(row) for row in rows)
        rows = [row + [""] * (width - len(row)) for row in rows]
        if not self.header_rows:
            rows.insert(0, [""] * width)
        self.emit()
        self.emit("| " + " | ".join(rows[0]) + " |")
        self.emit("|" + " --- |" * width)
        for row in rows[1:]:
            self.emit("| " + " | ".join(row) + " |")
        self.emit()


def convert(texts: list[str], source_note: str = "the HTML parts") -> str:
    converter = Converter()
    for text in texts:
        converter.feed(text)
    converter.flush()
    body = "\n".join(converter.out).strip()
    body = re.sub(r"\n{3,}", "\n\n", body)
    note = f"<!-- Generated by rnd-report to_markdown.py from {source_note}. Edit the HTML parts, then build again. -->\n\n"
    return note + body + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report_dir", type=Path)
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()
    parts = sorted((args.report_dir / "parts").glob("[0-9]*.html"))
    if not parts:
        print(f"to_markdown.py: no parts/[0-9]*.html in {args.report_dir}", file=sys.stderr)
        return 1
    out = args.out or args.report_dir / "build" / "REPORT.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = convert([p.read_text(encoding="utf-8") for p in parts], "parts/")
    out.write_text(text, encoding="utf-8")
    print(f"{out}  {len(text.splitlines())} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
