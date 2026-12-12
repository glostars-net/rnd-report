# Working folder

One folder holds everything for one report. Default: `rnd/` inside the project the report is about, or a
new folder named after the subject.

```
rnd/
  brief.md                    the approved interview result
  research/
    01-subject.md … 08-prices.md
  plan/                       only when the report proposes a build
    00-decisions.md
    _chapter-brief.md
    01-architecture.md …
    phases.json
    BUILD-PLAN.md
    reviews/
      <date>-completeness.md
      <date>-consistency.md
  design/
    brief.md                  the comp or design-system brief
    comps/                    HTML comps (new-comps mode)
    shots.json                the shot list for kit/shoot.mjs
    shots/                    raw captures (ignored by version control)
    figures.json              crops and sizes for kit/figures.py
    figures.md                every figure: the part it goes in, its size
    illustrative.md           every placeholder that needs the client's sign-off
  report/                     made by kit/new_report.py
    report.json               title, client, date, footer, client accent
    brand/                    the brand pack in use (brand.json, brand.css, fonts, logos)
    parts/                    000-cover.html … 150-closing.html
    charts/                   chart data for kit/charts.py (budget.json holds the cost line items)
    figures/                  print-size images used by the parts
    build/                    report.html, the PDF, REPORT.md, page renders (generated)
  reviews/                    report reviews
```

`report.json`, as `kit/new_report.py` writes it, then filled in:

```json
{
  "title": "Website proposal",
  "subtitle": "A new site, a shop and a staff desk, for the board's approval",
  "kicker": "Website proposal and build plan",
  "client": { "name": "Northfield Tool Library", "accent": "#2f6b4f" },
  "page": "Letter",
  "lang": "en-US",
  "date": "December 11, 2026",
  "keywords": ["website", "proposal"],
  "sample": false
}
```

| Key | Use |
|---|---|
| `title`, `subtitle`, `kicker` | Cover; `title` also names the PDF (`build/<Title-slug>.pdf`, or `build.py --out`) and its metadata; `subtitle` is the PDF subject |
| `client.name`, `client.accent` | Everywhere the client is named; the accent colour (brands/README.md, **Two colour layers**) |
| `page` | `Letter` or `A4`; overrides the brand pack |
| `lang`, `date` | Document language and the cover date, written in the client's locale (the default date is US style) |
| `footer` | Running footer text; default "<title> for <client.name>" |
| `keywords` | PDF metadata |
| `sample` | `true` shows a "Sample report" banner on the cover |
| `margins` | Page margins, default `19mm 18mm 22mm 18mm` |
| `parts` | Optional list of part file names, to build a subset or a different order |

Any other key you add is available to parts as a placeholder. Placeholders such as `{{title}}`,
`{{client.name}}`, `{{brand.author}}`, `{{brand.email}}` and `{{sec.<chapter-id>}}` (that chapter's
section number, for cross-references) are replaced at build time; an unknown placeholder stops the build.
