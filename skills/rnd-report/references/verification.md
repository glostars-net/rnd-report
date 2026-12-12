# Verification

A report goes to the client when it passes every gate below. A gate you could not run is reported as
not run, with the reason; it is never assumed to pass.

## Build

```bash
PY SKILL_DIR/kit/build.py rnd/report        # line 1: the PDF path; line 2: the page count
```

`PDF` below means the path `build.py` printed. The build assembles the parts, numbers the sections, fills
placeholders, expands charts, stops on a missing image, renders with Chrome, reads each section's page
from the PDF's named destinations, fills the contents page, renders again, sets the metadata and writes
`build/REPORT.md`. If Chrome is missing, `kit/doctor.py` prints how to get one.

## Gates

1. **`check.py` exits 0.**
   ```bash
   PY SKILL_DIR/kit/check.py "$PDF" --html rnd/report/build/report.html \
     --allow-short 1,LAST,<picture pages> --forbid "<old value>" --forbid "<removed item>" --require "<new value>"
   ```
   `--forbid` and `--require` repeat. It fails on: pages under the word threshold other than those in
   `--allow-short` (default `1,LAST`; add pages that are deliberately mostly pictures); a contents link
   without a destination, or a printed page number that differs from it; empty, `#` or `file://` links and
   malformed `mailto:` or `https:` links; leftover placeholders (`{{`, `TK`, `TODO`, `XXX`, `Lorem`,
   `[citation needed]`); any `--forbid` text (with its pages); any missing `--require` text; missing title
   or author metadata. It warns when a fallback font (Times, Helvetica, Arial, DejaVu, Liberation) is
   embedded: a brand font failed to load.
2. **Page count is deliberate.** Record it after every build. A jump of a page or two after a small edit is
   almost always a keep-together block that moved and left a near-empty page; find it in the short-page
   list and fix the cause.
3. **Second PDF engine.** Render every page with Apple's engine on macOS, or poppler elsewhere, and look at
   the contact sheet. pdfium is Chrome's own engine and does not count: without Apple's engine or poppler,
   report this gate as not run.
   ```bash
   PY SKILL_DIR/kit/pages.py "$PDF" --pages all --out rnd/report/build/pages --sheet rnd/report/build/sheet.jpg
   ```
4. **Look at every page.** Open the contact sheet, then any page that looks wrong at full size: gaps,
   orphaned headings, a figure apart from its caption, a table split from its total, cropped text, grey
   blocks, colour where it does not belong, one picture used twice.
5. **Numbers.** Every cost total comes from the `budget` chart; every other figure is searched for across
   the report parts and the plan, old value and new.
6. **Every client question answered**, in order, in their words, with an answer the plan supports.
7. **Privacy scan.** No private street address, no names the client has not approved, nothing on the
   do-not-state list, captions honest about what is illustrative and what was done to photographs.
8. **Independent review.** A reviewer who wrote none of the report reads the PDF text and the plan and
   reports, with page references: claims the plan or dossiers do not support, figures that disagree, jargon,
   tone, and layout problems from the contact sheet. How to get one with or without subagents is in
   orchestration.md, **Independent review**. Check each finding against its source before acting; reviewers
   can be wrong. Re-review after substantive fixes.
9. **Markdown copy** (`build/REPORT.md`) regenerated and spot-read.

## Pitfalls that cost time before

- **Shadows print grey in Apple's engine** (Preview, iPhone and iPad Mail, Files) while Chrome shows them
  correctly. Use outlines with a negative offset and flat fills; no `box-shadow`, `filter`,
  `backdrop-filter` or semi-transparent gradients in print CSS.
- **Keep-together blocks leave gaps.** `break-inside: avoid` moves a block whole; a few added words can push
  it to the next page and strand a heading or a line. Fix by trimming text, splitting the block or moving a
  break, never by shrinking type.
- **Custom properties do not reach `@page` margin boxes** reliably; the build writes literal values there.
- **A forced page break right after the cover** produces a blank page; the contents section must not force
  a second one.
- **Prices from a search snippet may be another region's**; the fetch tool's location can change the
  currency. Only the price pass decides.
- **Locale drift.** Comps and captions written in another spelling variant than the client's.
- **Heavy screenshots in version control.** Keep raw shots out; commit only print-size figures.

## Revisions

A client's change request is usually small in words and wide in effect. For each change:

1. **List every place it lands** before editing: search the report parts, the plan, the dossiers and the
   price pass for the figure, the name or the phrase. A cost change touches the summary tile, the platform
   answers, the budget, the decisions, and the plan's prose.
2. **Change the source first** (the price pass, then `report/charts/budget.json`), then every sentence that
   states the figure in words.
3. **When commercial terms change**, search for fee, quote, invoice, day and week words in the report and
   the plan, and rewrite every hit; re-run the build-order check if the timeline moved.
4. **Rebuild and run every gate**, with `--forbid` for each old value and `--require` for each new one.
5. **Check the layout again**: a revision is the most common cause of a new near-empty page.
6. **Push back with reasons** when a request would hurt the client (building their own credential vault,
   promising a search ranking, stating an unconfirmed fact), offer the safer alternative, and leave the
   choice with the user.
7. **Report what changed**, with before and after figures, and anything done differently from what was
   asked, and why.
