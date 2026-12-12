<div align="center">

# rnd-report: AI proposal and R&D report generator for coding agents

**Turn a one-line brief into a researched, designed, board-ready proposal PDF.**

An open-source agent skill for Claude Code, Codex, Cursor, Gemini CLI and any agent that reads `SKILL.md`.
It interviews you, researches the subject with dated sources, plans the build, captures real product
screenshots, and typesets everything into a multi-page PDF with a linked contents page, flow charts, a
budget, a timeline and the decisions the reader has to make.

[![Release](https://img.shields.io/github/v/release/glostars-net/rnd-report?color=black&label=release)](https://github.com/glostars-net/rnd-report/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-black.svg)](#install)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-black.svg)](#install)

![Five pages from a sample proposal made with rnd-report: a dark cover, a one-page summary with fee, running-cost and build-time tiles, a product page with desktop and phone screenshots, a step-by-step flow chart, and a budget table with monthly and yearly totals](docs/images/hero.jpg)

**[Read the sample proposal (PDF)](examples/northfield-tool-library/Northfield-Website-Proposal.pdf)** ·
[Install](#install) · [Use](#use) · [How it works](#how-it-works) · [Brand packs](#brand-packs) ·
[Screenshots](#product-screenshots) · [The kit](#the-kit) · [FAQ](#faq)

</div>

---

## Contents

- [Why rnd-report](#why-rnd-report)
- [What you get](#what-you-get)
- [Sample report](#sample-report)
- [Install](#install)
- [Use](#use)
- [How it works](#how-it-works)
- [Brand packs](#brand-packs)
- [Product screenshots](#product-screenshots)
- [The kit](#the-kit)
- [Quality gates](#quality-gates)
- [Principles](#principles)
- [Compatibility](#compatibility)
- [FAQ](#faq)
- [Troubleshooting](#troubleshooting)
- [Repository layout](#repository-layout)
- [Contributing](#contributing)
- [Licence and credits](#licence-and-credits)

## Why rnd-report

Asking an AI model for "a proposal" usually gets you a confident document with invented prices, vague
recommendations and no pictures of the product. rnd-report replaces that with the process a careful
studio follows:

- **It asks before it writes.** A short interview, one question at a time with a recommended answer,
  covers what only you know: who reads it, the client's own questions, the fee, the running-cost tiers,
  what must never be said.
- **Every fact has a source and a date.** Research is written into dossiers with each claim tagged by how
  it was verified, and every price is re-read on the vendor's own page.
- **Numbers have one source.** Budget totals are computed from line items, never typed, so a changed
  price updates the summary, the budget and the answers together.
- **The product is shown, not described.** Screens come from your running project, or from HTML comps
  in the client's look, captured headlessly at exact sizes.
- **It checks its own work.** Contents links, page numbers, leftover placeholders, stale figures, fonts
  and near-empty pages are checked by script; every page is rendered in a second PDF engine and looked at;
  a reviewer who did not write the report reads it before you do.

Use it for software and website proposals, R&D and feasibility reports, build plans, business cases,
RFP responses, grant and board papers, and any pitch document that has to survive a careful reader.

## What you get

| Output | What it is |
|---|---|
| **The report (PDF)** | 20 to 50 designed pages: cover, linked contents, one-page summary, the client's questions answered in their words, the product in real screenshots, plain-language architecture, generated flow charts, budget tiers with totals, timeline, decisions with recommendations, a needs checklist, sources and glossary, and a closing page with live contact links |
| **`REPORT.md`** | A searchable Markdown copy of the same text |
| **`brief.md`** | The approved result of the interview: purpose, reader, scope, commercial terms, sensitivities |
| **`research/`** | Dossiers with every claim tagged and every source dated, and a price pass that re-reads every price on the vendor's page |
| **`plan/`** | A decisions register, a chapter per area with task tables (dependencies, acceptance criteria, size), and a checked build order with its critical path |
| **`design/`** | The design brief, HTML comps or a brief built from your existing components, and the shot list |

The report may only say what the research and the plan support. That is what makes it safe to put in
front of a board.

## Sample report

The [Northfield Tool Library website proposal](examples/northfield-tool-library/Northfield-Website-Proposal.pdf)
(25 pages) was made with rnd-report for a fictional client. Its client, figures and screens are
illustrative; everything that produced it is in [`examples/`](examples/northfield-tool-library/).

<table>
<tr>
<td width="33%"><img src="docs/images/pages/cover.jpg" alt="Sample proposal cover: Borrowing, without the binder, a website proposal for Northfield Tool Library"></td>
<td width="33%"><img src="docs/images/pages/summary.jpg" alt="Summary page with what is proposed, short answers to the board's questions, and fee, running-cost and build-time tiles"></td>
<td width="33%"><img src="docs/images/pages/product.jpg" alt="Product page with the home screen shown on a desktop and on a phone"></td>
</tr>
<tr>
<td><img src="docs/images/pages/flows.jpg" alt="Step-by-step flow chart of a reservation, each step coloured by who acts: member, website, database, email"></td>
<td><img src="docs/images/pages/budget.jpg" alt="Budget page with the fixed fee, the invoice schedule and running costs at three sizes with monthly and yearly totals"></td>
<td><img src="docs/images/pages/decisions.jpg" alt="Decision cards comparing two options with a recommendation, an owner and a deadline"></td>
</tr>
</table>

<details>
<summary>See every page of the sample</summary>

![Contact sheet of all 25 pages of the sample proposal](docs/images/contact-sheet.jpg)

</details>

## Install

**Claude Code** (plugin, from this repository's marketplace):

```text
/plugin marketplace add glostars-net/rnd-report
/plugin install rnd-report@glostars
```

or from a shell: `claude plugin marketplace add glostars-net/rnd-report && claude plugin install rnd-report@glostars`.

**Any agent that reads `SKILL.md`** (Claude Code, Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot and
others), with the [skills CLI](https://skills.sh):

```bash
npx skills add glostars-net/rnd-report          # into the current project
npx skills add glostars-net/rnd-report -g       # for every project
```

**By hand:** copy [`skills/rnd-report/`](skills/rnd-report/) into your agent's skills folder (for Claude
Code, `~/.claude/skills/rnd-report/`).

Then check the machine once:

```bash
python3 ~/.claude/skills/rnd-report/kit/doctor.py     # adjust the path to where the skill was installed
```

### Requirements

| Needed for | What |
|---|---|
| Building the PDF | Python 3.9+ with `pypdf` and `Pillow` (`pip install -r skills/rnd-report/kit/requirements.txt`), and Google Chrome, Chromium or Edge |
| Product screenshots | Node 18+ and Playwright (`doctor.py` prints how to install it without touching your project) |
| Research | A web search or fetch tool in your agent |
| Second-engine page checks | macOS (Apple's PDF engine through `sips`), or poppler (`pdftoppm`) elsewhere |

Subagents make it much faster (research, plan chapters and comps run in parallel) but are optional.

## Use

Ask in plain words. Anything you put in the request is used before the interview asks for it.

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

In Claude Code the plugin's skill is also invoked as `/rnd-report:rnd-report`, and it starts on its own
when you ask for a proposal, R&D or feasibility report, business case, RFP response or board paper.

| You can pass | Example | Effect |
|---|---|---|
| Subject and reader | "for the board", "for investors" | Depth and vocabulary |
| `brand:` | a pack folder, a zip, a URL, or a description | Replaces the default look ([Brand packs](#brand-packs)) |
| Design direction | "dark, technical", "warm and practical" | Shapes the comps, and the generated pack when no pack is given |
| `project:` | a path or a running URL | Screenshots of the real product; comps built from its components |
| `context:` | a brief, an RFP, an email thread, a question list | Read in full; the client's own words win |
| `out:` | `./proposal` | Where the working folder goes (default `rnd/`) |

## How it works

```text
 1 Intake ─▶ 2 Interview ─▶ 3 Research ─▶ 4 Plan ─▶ 5 Screens ─▶ 6 Compose ─▶ 7 Build + gates ─▶ 8 Deliver
```

Each step ends on a checkable criterion, and the next starts only when it is met.

1. **Intake.** Checks the machine (`doctor.py`), reads the request, and looks up everything that can be
   looked up (the client's site, your project, your files), so the interview asks only what you know.
2. **Interview.** One question at a time, each with a recommended answer. A planning-interview skill such
   as `omc-plan` asks the questions when your agent has one; otherwise the built-in protocol does. It
   covers purpose and reader, the client's own questions, sensitivities, scope, an existing project,
   commercial terms (paid, quoted separately or donated), timeline, running-cost tiers, account
   ownership, ongoing commitments, author identity, brand and locale. Ends with `brief.md`, approved by you.
3. **Research.** One dossier per area in scope, every claim tagged `[V]` verified, `[V~]` needs re-check,
   `[S]` snippet only, `[I]` inference, `[J]` judgement or `[GAP]`. A separate price pass re-reads every
   price on the vendor's page from the client's region.
4. **Plan** (when the report proposes a build). Decisions register, chapters with task tables, phases,
   and `build_order.py`, which rejects unknown dependencies and cycles and prints the longest chain, the
   real lower bound on the schedule. Two independent reviews before anything reaches the report.
5. **Screens.** Real screenshots of your product, or HTML comps in the client's look, captured headlessly
   at exact pixel sizes and cut to print size.
6. **Compose.** HTML parts in a print component library, with flow charts, system maps, timelines and
   budget tables generated from JSON. Section numbers and cross-references are automatic.
7. **Build and verify.** Headless Chrome renders the PDF twice (the second pass fills the contents page
   numbers), then the [quality gates](#quality-gates) run.
8. **Deliver.** The PDF, `REPORT.md`, and a note on what was verified, what is illustrative and what the
   reader must decide. Revisions are carried to every place a changed figure appears.

## Brand packs

The look is a **brand pack**: a folder with `brand.json` (studio, author, email, website, logos, fonts,
page size) and `brand.css` (fonts and colour variables). Structure lives in the kit, so a pack restyles
every page without touching a part.

![The same sample proposal in the default neutral brand and in the custom Harbor and Pine brand pack, cover and summary page side by side](docs/images/brand-override.jpg)

- **Default:** [`brands/neutral/`](skills/rnd-report/brands/neutral/): white paper, graphite ink, one
  cobalt accent, Newsreader and Public Sans (both OFL, bundled). Put your name in `brand.json` and it
  is yours.
- **Your own:** pass `brand: ./my-pack/`. Copy the neutral pack to a folder of your own and change the
  identity, fonts and colours. The full specification is [brands/README.md](skills/rnd-report/brands/README.md);
  [`examples/brands/harbor/`](examples/brands/harbor/) is a complete custom pack.
- **From a direction:** pass a description ("navy and brass, a classic serif"). The agent builds a pack
  with open-licensed fonts and shows you a cover and one inner page before building the rest.
- **Two colour layers.** The pack dresses the document; the client's own colour (`client.accent`) marks
  only what belongs to the client: their quote, the fee panel, services in their name.

## Product screenshots

![Product comps from the sample captured headlessly at desktop and phone sizes](docs/images/screens.jpg)

- **Existing project:** the agent reads your design system first (tokens, components, layout shell),
  writes a design brief from it, shoots your running product with sample data, and builds any new screen
  from your own components. A new colour or radius in a comp is treated as a bug.
- **New product:** HTML comps in the client's look, one file per screen, with real states.
- **Capture:** `kit/shoot.mjs` renders each screen at exactly viewport × scale pixels (desktop 1440 × 900
  at 2×, phone 390 × 844 at 3×), waits for fonts and images, freezes motion, and can hide elements, inject
  CSS and set up states. `kit/figures.py` cuts the shots to print size. A frame-exact film skill such as
  `web-film` is used for animation storyboards when your agent has one.
- Nothing is painted by an image model, and photographs of people are only ever cropped, resized,
  converted or masked.

## The kit

Plain Python and Node, no framework. Run from anywhere; paths are arguments.

| Command | Does |
|---|---|
| `python3 kit/doctor.py` | Checks Python packages, Chrome, a second PDF engine, Node and Playwright, and prints the fix for anything missing |
| `python3 kit/new_report.py <dir> --brand neutral --title … --client …` | Scaffolds a report: `report.json`, the brand pack, 15 starter parts, chart data |
| `python3 kit/build.py <dir>` | Assembles the parts, numbers sections, fills placeholders, expands charts, stops on a missing image, renders with Chrome, fills the contents page numbers, sets PDF metadata, writes `REPORT.md` |
| `python3 kit/check.py <pdf> --html <dir>/build/report.html` | The delivery gates (`--forbid` and `--require` repeat); exits 1 on any failure |
| `python3 kit/pages.py <pdf> --pages all --out <dir> --sheet sheet.jpg` | Renders pages with Apple's engine or poppler, and makes a contact sheet |
| `node kit/shoot.mjs shots.json` | Headless, exact-size screenshots from a shot list |
| `python3 kit/figures.py figures.json` | Crops and resizes raw shots into print-size report figures |
| `python3 kit/charts.py chart.json` | Flow chart, system map, timeline, flow strip, stack diagram, or budget table with computed totals, from JSON (also expanded inside parts by `build.py`) |
| `python3 kit/build_order.py <plan-dir> --check` | Validates task tables and prints the build order's critical path |

`kit/report.css` is a print component library: cover, chapter openers, contents with live links, panels,
stat tiles, verbatim question-and-answer blocks, decision cards, tags, tables with totals, figure grids for
desktop and phone shots, stack diagrams, flow strips, system maps, flow charts coloured by who acts,
timelines, swatches and a closing page. It uses outlines and flat fills only, because Apple's PDF engine
(Preview, iPhone Mail) prints blurred shadows as grey blocks.

## Quality gates

A report is delivered when all of these pass, or a gate that could not run is reported with its reason:

- `check.py` exits 0: no near-empty pages, every contents link lands on the page it prints, every link
  well formed, no placeholder left, no stale figure (`--forbid`), every new figure present
  (`--require`), metadata set, no fallback fonts.
- Every page rendered in a second PDF engine and looked at as a contact sheet.
- Budget totals computed from line items; every other changed figure searched for across report and plan.
- Every client question answered, in order, in their words.
- A privacy pass: no private addresses, nothing on the do-not-state list, honest captions.
- An independent review by an agent (or a person) that did not write the report.

## Principles

- **Nothing invented.** Facts are sourced and dated; unverified claims stay marked; fees, discounts and
  promises come only from the interview.
- **Honest alternatives.** When the recommendation departs from the research, the report says so, with
  the strongest case for the other option.
- **Real images only.** Screens are rendered from real pages; people are shown as they are.
- **The client's words first.** Their questions, in their order, answered first.
- **Private stays private.** Nothing about the client goes to an outside service without your yes.

## Compatibility

| Agent | Install | Notes |
|---|---|---|
| Claude Code | plugin or `npx skills add` | Full workflow, parallel subagents, `/rnd-report` command |
| Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot | `npx skills add` | Full workflow; reviews use the fresh-session fallback without subagents |
| Any other agent with a shell | copy `skills/rnd-report/` | Point it at `SKILL.md` |

Tested on macOS with Google Chrome and Python 3.13, and on Linux with Chromium.

## FAQ

**Is it only for software proposals?**
No. The section map fits any proposal that recommends work and asks for decisions: a website, an app, a
migration, an internal tool, a research programme, an equipment purchase. Sections that do not apply are
dropped in the interview.

**Does it make up prices or statistics?**
It is built not to. Every figure comes from a dated source in the research, prices are re-read on the
vendor's own page, unconfirmed figures are labelled, and totals are computed. The report says on its
sources page how each figure was checked.

**Can I use my own brand, logo and fonts?**
Yes. Pass a brand pack folder, or describe the look and the agent builds a pack for you. See
[Brand packs](#brand-packs).

**Can it screenshot my existing app?**
Yes. Point `project:` at the repository or a running URL. The agent shoots the real product with sample
data and builds any new screens from your own components.

**Does it need Claude Code?**
No. Any agent that reads `SKILL.md` and can run a shell works. Claude Code gets the plugin and parallel
subagents.

**Can it donate the work or quote it separately?**
Yes. The interview asks how the work is paid for (a fixed fee, quoted separately, or donated) and the
report's fee panel and wording follow the answer.

**Is the output editable?**
The report is plain HTML parts and JSON data in your working folder; edit them and rebuild. `REPORT.md` is
a Markdown copy for pasting elsewhere.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `build.py: no Chrome found` | Install Chrome or Chromium, or set `CHROME_BIN`; `doctor.py` prints how to use Playwright's Chromium |
| `pypdf not found` | `python3 -m venv .venv && .venv/bin/pip install -r skills/rnd-report/kit/requirements.txt`, then run the kit with `.venv/bin/python` |
| `image file(s) not found` | A part points at a figure that does not exist; paths are relative to `build/` (`../figures/…`) |
| `check.py` warns about Times or Helvetica | A brand font failed to load: check the `woff2` paths in `brand.css` |
| Grey boxes in Preview or on an iPhone | A shadow, filter or backdrop effect in custom CSS: use outlines |
| A near-empty page after an edit | A keep-together block moved: trim text, split the block or move the break (`check.py` names the page) |
| Contents page numbers are blank | The second render needs `pypdf`; install it and rebuild |
| Playwright not found by `shoot.mjs` | Run `doctor.py` and follow its line: install into a scratch folder and set `NODE_PATH` |

## Repository layout

```text
.claude-plugin/              plugin.json and marketplace.json (Claude Code)
skills/rnd-report/
  SKILL.md                   the workflow
  references/                interview, research, plan, screens, report, voice, verification, orchestration, layout
  kit/                       build, check, pages, charts, shoot, figures, doctor, scaffold, build order, report.css, starter parts
  brands/                    the neutral pack and the brand pack specification
examples/
  northfield-tool-library/   the sample: brief, prices, comps, report sources, PDF, and a variant in a custom brand
  brands/harbor/             a complete custom brand pack
docs/images/                 the pictures in this README
```

## Contributing

Issues and pull requests are welcome: bug reports with the failing `check.py` output, new chart kinds,
brand packs, and reports of agents where the workflow stalls. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence and credits

Made by [GLOSTARS Development Studios](https://glostars.net), distilled from real client proposal work.
Released under the [MIT licence](LICENSE); bundled fonts under the SIL Open Font License. See the
[changelog](CHANGELOG.md) for releases.
