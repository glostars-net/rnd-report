#!/usr/bin/env python3
"""Check that this machine can run rnd-report, before any work starts.

Usage:  python3 doctor.py [--project <dir>]

Checks Python packages (pypdf, Pillow), a Chrome/Chromium/Edge for rendering, a second PDF
engine (Apple's sips on macOS, or poppler's pdftoppm), Node, and Playwright (in the project,
NODE_PATH, or the scratch prefix shoot.mjs suggests). Prints the fix for anything missing and
exits 1 when something required for the PDF is missing. Screenshots and the second engine are
reported as warnings: the run can continue and say what it could not check.
"""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def line(status: str, what: str, detail: str = "") -> None:
    print(f"  [{status}] {what}{('  ' + detail) if detail else ''}")


def main() -> int:
    project = None
    if "--project" in sys.argv:
        project = Path(sys.argv[sys.argv.index("--project") + 1]).resolve()
    failed = False
    print("rnd-report doctor")

    for module, pip in (("pypdf", "pypdf"), ("PIL", "pillow")):
        try:
            __import__(module)
            line("ok", f"python: {pip}")
        except ImportError:
            failed = True
            line("MISSING", f"python: {pip}",
                 f"python3 -m venv .venv && .venv/bin/pip install -r {HERE / 'requirements.txt'}  (then run the kit with .venv/bin/python)")

    try:
        from build import find_chrome  # type: ignore
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            chrome = find_chrome()
        line("ok", "browser for rendering", chrome)
    except SystemExit:
        failed = True
        line("MISSING", "Chrome, Chromium or Edge",
             "install one, or: npx playwright install chromium, then set CHROME_BIN to the chrome binary under "
             "~/.cache/ms-playwright/ (Linux) or ~/Library/Caches/ms-playwright/ (macOS)")

    if platform.system() == "Darwin" and shutil.which("sips"):
        line("ok", "second PDF engine", "Apple (sips)")
    elif shutil.which("pdftoppm"):
        line("ok", "second PDF engine", "poppler (pdftoppm)")
    else:
        line("warn", "second PDF engine", "install poppler (apt install poppler-utils / brew install poppler); without it the second-engine gate is reported as not run")

    node = shutil.which("node")
    if not node:
        line("warn", "node", "needed for screenshots (kit/shoot.mjs): install Node 18+")
    else:
        version = subprocess.run([node, "--version"], capture_output=True, text=True).stdout.strip()
        line("ok", "node", version)
        paths = [p for p in os.environ.get("NODE_PATH", "").split(os.pathsep) if p]
        if project:
            paths.append(str(project / "node_modules"))
        paths.append(str(Path(os.environ.get("TMPDIR", "/tmp")) / "rnd-pw" / "node_modules"))
        found = next((p for p in paths if (Path(p) / "playwright").is_dir()), None)
        if found:
            line("ok", "playwright", found)
        else:
            line("warn", "playwright", 'npm i --prefix "${TMPDIR:-/tmp}/rnd-pw" playwright && npx --prefix "${TMPDIR:-/tmp}/rnd-pw" playwright install chromium; run shoot.mjs with NODE_PATH="${TMPDIR:-/tmp}/rnd-pw/node_modules"')

    print("ready to build PDFs" if not failed else "fix the MISSING items before building")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
