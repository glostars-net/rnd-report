# Verification

A report goes to the client when it passes every gate below. A gate you could not run is reported as
not run, with the reason; it is never assumed to pass.

## Build

```bash
python3 <skill>/kit/build.py <report-dir>        # assemble, render, fill contents, metadata, REPORT.md
```

Needs Python with `pypdf` and `Pillow` (`pip install -r <skill>/kit/requirements.txt`, in a virtual
environment if the system Python is managed) and Chrome or Chromium. The first render finds each
section's page from the PDF's named destinations, the contents page is filled in, and the document is
rendered again.

## Gates

1. **`check.py` exits 0.**
   ```bash
   python3 <skill>/kit/check.py <report-dir>/build/<name>.pdf --html <report-dir>/build/report.html \
     --forbid "<old total>" --forbid "<removed item>" --require "<new total>"
   ```
   It fails on: pages with fewer words than the threshold (other than the cover, closing and declared
   picture pages); a contents link without a destination, or a printed page number that differs from
   the destination; empty, `#` or `file://` links and malformed `mailto:` or `https:` links; leftover
   placeholders (`{{`, `TK`, `TODO`, `Lorem`); any `--forbid` text (with its pages); any missing
   `--require` text; and missing title or author metadata. It warns when a fallback font (Times,
   Helvetica, Arial, DejaVu) is embedded, which means a brand font failed to load.
2. **Page count is deliberate.** Note the count after every build. A jump of one or two pages after a
   small edit is almost always a keep-together block that moved and left a near-empty page; find it in
   the short-page list and fix the cause.
3. **Second PDF engine.** Render every page with Apple's engine on macOS (`kit/pages.py --engine
   apple`), or poppler elsewhere, into a contact sheet, and look at it. Apple's engine (Preview, iPhone
   and iPad Mail, Files) prints blurred shadows, filters and backdrop effects as solid grey blocks that
   Chrome renders correctly; most clients will open the PDF there.
   ```bash
   python3 <skill>/kit/pages.py build/<name>.pdf --pages all --out build/pages --sheet build/sheet.jpg
   ```
4. **Look at every page.** Open the contact sheet, then any page that looks wrong at full size: gaps,
   orphaned headings, a figure separated from its caption, a table split from its total, cropped text,
   colour where it does not belong, a figure repeated on two pages.
5. **Numbers.** Recompute every total and every yearly figure from the line items with a script. Search
   the report and the plan for each figure that changed, and for the old value.
6. **Every client question answered**, in order, in their words, with an answer the plan supports.
7. **Privacy scan.** No private street address, no names the client has not approved, nothing on the
   do-not-state list, captions honest about what is illustrative and what was done to photographs.
8. **Independent review.** An agent that wrote none of the report (and ideally none of the plan) reads
   the PDF text and the plan and reports, with page references: claims the plan or dossiers do not
   support, figures that disagree, jargon, tone problems, layout problems from the contact sheet. Prompt
   it with "You did not write this. Read-only. Report findings with page and a fix." Check each finding
   against its source before acting; reviewers can be wrong. Re-review after substantive fixes.
9. **Markdown copy** (`build/REPORT.md`) regenerated and spot-read.

## Pitfalls that cost time before

- **Shadows print grey in Apple's engine.** Use outlines (`outline` with a negative offset) and flat
  fills. No `box-shadow`, `filter`, `backdrop-filter` or semi-transparent gradients in print CSS.
- **Keep-together blocks leave gaps.** `break-inside: avoid` on a large block moves it whole; a few added
  words can push a block to the next page and strand a heading or a single line. Check short pages after
  every edit.
- **Custom properties do not reach `@page` margin boxes** reliably; the build writes literal values there.
- **A section that starts with a forced break right after the cover** produces a blank page; the
  contents section must not force a second break.
- **Prices from a search snippet may be another region's**; the fetch tool's location can change the
  currency. Only the price pass decides.
- **A figure retyped by hand drifts.** One source, computed totals, and a search for the old value after
  every change.
- **Locale drift.** Comps and captions written in another spelling variant than the client's.
- **Heavy screenshots in version control.** Keep raw shots out of the repository; commit only print-size
  figures.
- **Fonts that fail silently.** A missing `woff2` falls back to a system font without an error; the font
  list in `check.py` catches it.

## Revisions

A client's change request is usually small in words and wide in effect. For each change:

1. **List every place it lands** before editing: search the report parts, the plan, the dossiers and the
   price pass for the figure, the name or the phrase. A cost change touches the summary tile, the platform
   answers, the budget table and notes, the decisions, the plan's cost table and its prose answers.
2. **Change the source of truth first** (the price pass, the plan's cost table), recompute, then every
   copy.
3. **Rebuild and run every gate**, with `--forbid` for each old value and `--require` for each new one.
4. **Check the layout again**: a revision is the most common cause of a new orphan page.
5. **Push back with reasons** when a request would hurt the client (building their own credential vault,
   promising a search ranking, stating an unconfirmed fact), offer the safer alternative, and leave the
   choice with the user.
6. **Report what changed**, with the before and after figures, and anything you did differently from
   what was asked and why.
