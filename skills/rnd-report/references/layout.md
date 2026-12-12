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
  report/                     made by kit/new_report.py
    report.json               title, client, date, footer, client accent
    brand/                    the brand pack in use (brand.json, brand.css, fonts, logos)
    parts/                    000-cover.html … 150-closing.html
    charts/                   chart data for kit/charts.py
    figures/                  print-size images used by the parts
    build/                    report.html, the PDF, REPORT.md, page renders (generated)
  reviews/                    report reviews
```

`report.json`:

```json
{
  "title": "Website proposal",
  "subtitle": "A new site, shop and staff admin",
  "client": { "name": "Northfield Tool Library", "accent": "#2f7d5b" },
  "prepared_for": "The board of directors",
  "date": "December 11, 2026",
  "version": "1.0",
  "locale": "en-US",
  "footer": "Website proposal for Northfield Tool Library",
  "output": "Northfield-Website-Proposal.pdf"
}
```

Placeholders `{{title}}`, `{{client.name}}`, `{{brand.author}}`, `{{brand.email}}` and the rest are
replaced in every part at build time; an unknown placeholder stops the build.
