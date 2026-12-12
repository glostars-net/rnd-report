<div align="center">

# rnd-report

**From a one-line brief to a presentation-ready R&D proposal.**

An agent skill that interviews you, researches the subject with sources and dates, plans the build,
photographs the product, and typesets it all into a designed, multi-page PDF a board can approve.

[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-black.svg)](#install)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-black.svg)](#install)

![Pages from the sample report: cover, summary, product screenshots, flow charts and budget](docs/images/hero.jpg)

[Sample PDF](examples/northfield-tool-library/Northfield-Website-Proposal.pdf) ·
[Install](#install) · [Use](#use) · [How it works](#how-it-works) · [Brand packs](#brand-packs) ·
[Screenshots](#product-screenshots) · [The kit](#the-kit) · [Quality gates](#quality-gates)

</div>

---

## What you get

Ask for a proposal and the skill produces a working folder with everything behind it:

| Output | What it is |
|---|---|
| **The report (PDF)** | 20 to 50 designed pages: cover, linked contents, one-page summary, the client's questions answered in their words, the product shown in real screenshots, plain-language architecture, generated flow charts, budget tiers with totals, timeline, decisions with recommendations, a needs checklist, sources and glossary, and a closing page with live contact links |
| **`REPORT.md`** | A searchable Markdown copy of the same text |
| **`brief.md`** | The approved result of the interview: purpose, reader, scope, commercial terms, sensitivities |
| **`research/`** | Dossiers with every claim tagged by how it was verified, every source dated, and a separate pass that re-reads every price on the vendor's own page |
| **`plan/`** | A decisions register, a chapter per area with task tables (dependencies, acceptance criteria, size), and a checked build order with the critical path |
| **`design/`** | The comp brief, HTML comps or a design brief built from your existing project's components, and the shot list |

The report may only say what the research and the plan support, and every number in it comes from one
source. That is what makes it safe to put in front of a board.

## Sample

The [Northfield Tool Library proposal](examples/northfield-tool-library/Northfield-Website-Proposal.pdf)
was produced with the skill for a fictional client. Its client, figures and screens are illustrative.

<table>
<tr>
<td width="33%"><img src="docs/images/pages/cover.jpg" alt="Cover"></td>
<td width="33%"><img src="docs/images/pages/summary.jpg" alt="Summary page with short answers and stat tiles"></td>
<td width="33%"><img src="docs/images/pages/product.jpg" alt="A product page with desktop and phone screenshots"></td>
</tr>
<tr>
<td><img src="docs/images/pages/flows.jpg" alt="Generated flow charts"></td>
<td><img src="docs/images/pages/budget.jpg" alt="Budget tiers with totals"></td>
<td><img src="docs/images/pages/decisions.jpg" alt="Decision cards with recommendations"></td>
</tr>
</table>

<details>
<summary>Every page</summary>

![Contact sheet of every page of the sample report](docs/images/contact-sheet.jpg)

</details>

## Install

**Claude Code** (plugin, from this repository's marketplace):

```
/plugin install rnd-report --marketplace glostars-net/rnd-report
```

or in two steps, `/plugin marketplace add glostars-net/rnd-report` then `/plugin install rnd-report@glostars`.
From a shell: `claude plugin install rnd-report --marketplace glostars-net/rnd-report`.

**Any agent that reads `SKILL.md`** (Claude Code, Codex, Cursor, Gemini CLI, OpenCode and others), with
the [skills CLI](https://skills.sh):

```bash
npx skills add glostars-net/rnd-report          # into the current project
npx skills add glostars-net/rnd-report -g       # for every project
```

**By hand:** copy `skills/rnd-report/` into your agent's skills folder (for Claude Code,
`~/.claude/skills/rnd-report/`).

### Requirements

| Needed for | What |
|---|---|
| Building the PDF | Python 3.9+ with `pypdf` and `Pillow` (`pip install -r skills/rnd-report/kit/requirements.txt`), and Google Chrome, Chromium or Edge |
| Product screenshots | Node 18+ and Playwright (`npm i -D playwright && npx playwright install chromium`, or use an existing project's copy) |
| Research | A web search or fetch tool in your agent |
| Second-engine page checks | macOS (Apple's PDF engine via `sips`) or poppler (`pdftoppm`) elsewhere |

Subagents make it much faster (research, plan chapters and comps run in parallel) but are optional.

## Use

Ask in plain words. Anything you add to the request is used before the interview asks for it.

```text
/rnd-report Website proposal for a community tool library: catalogue, reservations,
memberships and a volunteer desk. For their board.
```

```text
/rnd-report Migration plan for our billing system, for the CTO and finance.
project: ~/code/billing   brand: ./brand-pack/   context: ./notes/rfp.pdf
```

```text
/rnd-report Proposal for the clinic's patient portal. Design direction: calm, editorial,
lots of white, a deep teal accent. The client's questions are in questions.md.
```

In Claude Code the plugin's skill is also invoked as `/rnd-report:rnd-report`, and it triggers on its own
when you ask for a proposal, R&D report, build proposal or pitch document.

| You can pass | Example | Effect |
|---|---|---|
| Subject and reader | "for the board", "for investors" | Depth and vocabulary |
| `brand:` | a pack folder, a zip, a URL, or a description | Replaces the default look ([Brand packs](#brand-packs)) |
| Design direction | "dark, technical", "warm and practical" | Shapes the comps, and the generated pack if no pack is given |
| `project:` | a path or a running URL | Screenshots of the real product, comps from its components |
| `context:` | a brief, an RFP, an email thread, a question list | Read in full; the client's own words win |
| `out:` | `./proposal` | Where the working folder goes (default `rnd/`) |

## How it works

```
 1 Intake ─▶ 2 Interview ─▶ 3 Research ─▶ 4 Plan ─▶ 5 Screens ─▶ 6 Compose ─▶ 7 Build + gates ─▶ 8 Deliver
```

Each step ends on a checkable criterion, and the next step does not start until it is met.

1. **Intake.** Reads your request and looks up everything that can be looked up (the client's site, your
   project, your files), so the interview only asks what only you know.
2. **Interview.** One question at a time, each with a recommended answer. It uses a planning-interview
   skill such as `omc-plan` when your agent has one, otherwise its own protocol. It covers purpose and
   reader, the client's own questions, sensitivities and what must never be said, scope, an existing
   project, commercial terms (paid, quoted separately, or donated), timeline, running-cost tiers, account
   ownership, ongoing commitments, author identity, brand and locale. Ends with `brief.md`, approved by you.
3. **Research.** One dossier per area in scope (subject, current state, domain evidence, options, stack,
   compliance, peers, prices), every claim tagged `[V]` verified, `[V~]` needs re-check, `[S]` snippet
   only, `[I]` inference, `[J]` judgement or `[GAP]`. A separate price pass re-reads every price on the
   vendor's page from the client's region.
4. **Plan** (when the report proposes a build). Decisions register, chapters with task tables, phases,
   and `build_order.py`, which rejects unknown dependencies and cycles and prints the longest chain: the
   real lower bound on the schedule. Two independent reviews (completeness, consistency) before anything
   reaches the report.
5. **Screens.** Real screenshots of your product, or HTML comps in the client's look, captured headlessly
   at exact pixel sizes.
6. **Compose.** HTML parts in a print component library, with flow charts, system maps and timelines
   generated from JSON.
7. **Build and verify.** Headless Chrome renders the PDF twice (the second pass fills the contents page
   numbers), then the gates below run, the pages are rendered in a second PDF engine and looked at, and an
   agent that did not write the report reviews it.
8. **Deliver.** The PDF, `REPORT.md` and a note on what was verified, what is illustrative and what the
   reader must decide. Revisions are propagated to every place a changed figure appears.

## Brand packs

The document's look is a **brand pack**: a folder with `brand.json` (studio, author, email, website,
logos, fonts, page size) and `brand.css` (fonts and colour variables). The structure lives in the kit, so
a pack restyles every page without touching a part.

![The same report in the default brand and in a custom brand pack](docs/images/brand-override.jpg)

- **Default:** `brands/neutral/`: white paper, graphite ink, one cobalt accent, Newsreader and Public
  Sans (both OFL, bundled). Put your own name in `brand.json` and it is yours.
- **Your own:** pass `brand: ./my-pack/`. Copy `brands/neutral/`, change the identity, fonts and
  colours. The full specification is [brands/README.md](skills/rnd-report/brands/README.md).
- **From a direction:** pass a description ("navy and brass, a classic serif"). The agent builds a pack
  from it and shows you a cover and one inner page before building the rest.
- **Two colour layers.** The pack dresses the document; the client's own colour (`client.accent` in
  `report.json`) appears only on what belongs to the client: their quote, the fee panel, services in
  their name.

## Product screenshots

![Comps captured headlessly at desktop and phone sizes](docs/images/screens.jpg)

- **Existing project:** the agent reads your design system first (tokens, components, layout shell) and
  writes a design brief from it, shoots your running product with sample data, and builds any new screen
  from your own components. A new colour or radius in a comp is treated as a bug.
- **New product:** HTML comps in the client's look, one file per screen, with working states.
- **Capture:** `kit/shoot.mjs` renders each screen at exactly viewport × scale pixels (desktop 1440 × 900
  at 2×, phone 390 × 844 at 3×), waits for fonts and images, freezes motion, and can hide elements, inject
  CSS and set up states. If your agent has a frame-exact film skill such as `web-film`, it is used for
  storyboards of animations.
- Nothing is painted or generated by an image model, and photographs of real people are only ever
  cropped, resized, converted or masked.

## The kit

Everything is plain Python and Node with no framework. Run from anywhere; paths are arguments.

| Command | Does |
|---|---|
| `python3 kit/doctor.py` | Checks Python packages, Chrome, a second PDF engine, Node and Playwright, and prints the fix for anything missing |
| `python3 kit/new_report.py <dir> --brand neutral --title … --client …` | Scaffolds a report: `report.json`, the brand pack, 15 starter parts, chart data |
| `python3 kit/build.py <dir>` | Assembles the parts, fills `{{placeholders}}`, expands charts, renders with Chrome, fills the contents page numbers, sets PDF metadata, writes `REPORT.md` |
| `python3 kit/check.py <pdf> --html <dir>/build/report.html` | The delivery gates (add `--forbid` and `--require`); exit 1 on any failure |
| `python3 kit/pages.py <pdf> --pages all --out <dir> --sheet sheet.jpg` | Renders pages with Apple's engine, poppler or pdfium, and makes a contact sheet |
| `node kit/shoot.mjs shots.json` | Headless, exact-size screenshots from a shot list |
| `python3 kit/figures.py figures.json` | Crops and resizes raw shots into print-size report figures |
| `python3 kit/charts.py chart.json` | Flow chart, system map, timeline, flow strip, stack diagram, or a budget table with computed totals, from JSON (also expanded inside parts by `build.py`) |
| `python3 kit/build_order.py <plan-dir> --check` | Validates task tables and prints the build order's critical path |

### Components

`kit/report.css` is a print component library: cover, chapter openers, contents with live links,
panels (plain, wash, dark, accent), stat tiles, verbatim question-and-answer blocks, decision cards with
recommendations, tags, tables with totals, figure grids for desktop and phone shots, a stack diagram, flow
strips, a system map, step-by-step flow charts coloured by who acts, a timeline, swatches and a closing
page. It uses outlines and flat fills only, because Apple's PDF engine (Preview, iPhone Mail) prints
blurred shadows as grey blocks.

## Quality gates

A report is delivered when all of these pass:

- `check.py` exits 0: no near-empty pages, every contents link lands on the page it prints, every link
  well formed, no placeholder left, no stale figure (`--forbid`), every new figure present
  (`--require`), metadata set, no fallback fonts.
- Every page rendered in a second PDF engine and looked at as a contact sheet.
- Totals recomputed by script; every changed figure searched for across the report and the plan.
- Every client question answered, in order, in their words.
- A privacy pass: no private addresses, nothing on the do-not-state list, honest captions.
- An independent review by an agent that did not write the report.

## Principles

- **Nothing invented.** Facts are sourced and dated; unverified claims are never upgraded; fees,
  discounts and promises come only from the interview.
- **Honest alternatives.** When the recommendation departs from the research, the report says so, with
  the strongest case for the other option.
- **Real images only.** Screens are rendered from real pages; people are shown as they are.
- **The client's words first.** Their questions, in their order, answered first.
- **Private stays private.** Nothing about the client goes to outside services without your yes.

## Repository layout

```
.claude-plugin/          plugin.json and marketplace.json (Claude Code)
skills/rnd-report/
  SKILL.md               the workflow
  references/            interview, research, plan, screens, report, voice, verification, orchestration, layout
  kit/                   build, check, pages, charts, shoot, scaffold, build order, report.css, starter parts
  brands/                the neutral pack and the brand pack specification
examples/
  northfield-tool-library/   the sample: brief, prices, comps, report sources, PDF, and a variant in a custom brand
  brands/harbor/             a custom brand pack used for the override example
docs/images/             the pictures in this README
```

## Troubleshooting

| Symptom | Fix |
|---|---|
| `build.py: no Chrome found` | Install Chrome or Chromium, or set `CHROME_BIN` to its executable |
| `pypdf not found` | `python3 -m venv .venv && .venv/bin/pip install -r skills/rnd-report/kit/requirements.txt`, then run the kit with `.venv/bin/python` |
| `check.py` warns about Times or Helvetica | A brand font failed to load: check the `woff2` paths in `brand.css` |
| Grey boxes in Preview or on an iPhone | A shadow, filter or backdrop effect in custom CSS: use outlines |
| A near-empty page appeared after an edit | A keep-together block moved: trim text, split the block or move the break (`check.py` names the page) |
| Contents page numbers are blank | The second render needs `pypdf`; install it and rebuild |
| Playwright not found by `shoot.mjs` | Install it in the project, or point `NODE_PATH` at a `node_modules` that has it |

## Credits

Made by [GLOSTARS Development Studios](https://glostars.net), distilled from real client proposal work.
Released under the [MIT licence](LICENSE); bundled fonts under the SIL Open Font License.
