---
name: rnd-report
description: Produce a presentation-ready R&D proposal report (a designed, multi-page PDF plus a Markdown copy) for a client, board or stakeholder, from an interview through sourced research, a build plan, product screenshots, flow charts, budget, timeline and decisions. Use when asked for a proposal, R&D or feasibility report, build or project proposal, business case, RFP response, board paper or pitch document, or to turn research and a plan into a polished PDF. Accepts a brand pack and design direction; defaults to a neutral brand. Not for slide decks.
license: MIT
compatibility: Needs a shell, Python 3.9+ with pypdf and Pillow, and Google Chrome, Chromium or Edge. Product screenshots need Node 18+ with Playwright. Web research needs a search or fetch tool. Works in any agent that reads SKILL.md; subagents make it faster but are optional.
metadata:
  version: "1.0.0"
  author: GLOSTARS Development Studios
  homepage: https://github.com/glostars-net/rnd-report
---

# rnd-report

Turns a request like "write the proposal for the foundation's new website" into the document a board reads
and approves: every question they asked answered in plain language, every fact sourced and dated, every
price read on the vendor's own page, the product shown in real screenshots, and every decision they must
make set out with a recommendation. The PDF is the visible half. The research dossiers and the build plan
behind it are the other half, and the report may only say what they support.

**`SKILL_DIR`** below means the folder that contains this file (in Claude Code, `${CLAUDE_SKILL_DIR}`).
Run the kit with the Python that has pypdf and Pillow; `PY` below means that interpreter.

## What the request may carry

Read these from the invocation text before asking anything. Each is optional.

| Input | Examples | Effect |
|---|---|---|
| **Subject** | "website for a memorial foundation", "migration of our billing system" | Seeds the interview |
| **Reader** | "for the board", "for investors", "for the client's CTO" | Sets depth and vocabulary |
| **Brand** | `brand: ./my-brand/`, `brand: https://…/brand.zip`, `brand: navy and brass, a classic serif` | Replaces the default brand pack ([brands/README.md](brands/README.md)) |
| **Design direction** | "editorial, calm, lots of white", "dark, technical" | Shapes the comps and, with no brand pack given, the generated pack |
| **Project** | `project: ~/code/app`, `project: https://app.example.com` | Screenshots come from the real product ([references/screens.md](references/screens.md)) |
| **Context** | a brief, an email thread, a question list, a folder of notes | Read in full; the client's own words outrank anything expanded on their behalf |
| **Output folder** | `out: ./proposal` | Default: `rnd/` in the current project, or a new folder named after the subject |

## Steps

Work through the steps in order. Each ends on its completion criterion; start the next step only when the
current one is met. The working folder is laid out as [references/layout.md](references/layout.md) shows.

### 1. Intake

Run `PY SKILL_DIR/kit/doctor.py [--project <path>]` and fix what it marks MISSING before anything else.
Parse the request (table above). Look up everything that can be looked up: the client's public site, the
existing project's code and README, every file the user pointed at. A question for the user must be one
only they can answer.

**Done when** doctor reports "ready to build PDFs", and you can state in one paragraph the subject, the
reader, the brand pack (given, generated from a direction, or the default), whether screenshots come from
an existing project, new comps or neither, and the output folder.

### 2. Interview

Run the interview in [references/interview.md](references/interview.md) and write `brief.md` from its
template.

**Done when** `brief.md` exists, every question in the bank is answered, defaulted or marked out of scope,
and the user has approved it; or, when nobody answers, the brief is marked draft and every default is
listed under **Defaults taken**.

### 3. Research

Write the dossiers in [references/research.md](references/research.md), each claim tagged and each source
dated, then the price pass.

**Done when** every coverage dimension the brief puts in scope is covered by a named dossier, every price
carries a status from the price pass, and the do-not-state list exists.

### 4. Plan

If the report proposes building something, write the plan in [references/plan.md](references/plan.md):
decisions register, chapters with task tables, phases, the build-order check, two independent reviews and
the rulings that settle them. If it only recommends, write the decisions register alone.

**Done when** (build) `PY SKILL_DIR/kit/build_order.py plan/ --check` passes and every review finding is
fixed or ruled on in the register; (recommend only) every decision the report will put to the reader is
in the register with its status.

### 5. Screens

If the report shows a product, make the pictures as [references/screens.md](references/screens.md)
describes: the real product, or HTML comps in the client's look, captured with `SKILL_DIR/kit/shoot.mjs`
and sized with `SKILL_DIR/kit/figures.py`.

**Done when** every figure in `design/figures.md` exists at its stated size in `report/figures/`, you have
opened and looked at each one, and `design/illustrative.md` names every placeholder in them. Skip the step
when the report shows no product.

### 6. Compose

```bash
PY SKILL_DIR/kit/new_report.py rnd/report --brand <neutral|path-to-pack> --title "…" --client "…"
```

Then put the author's identity in `rnd/report/brand/brand.json`, the report's details in
`rnd/report/report.json`, and write the parts. The section map, components and charts are in
[references/report.md](references/report.md); the writing rules are in
[references/voice.md](references/voice.md). Every figure (a price, a total, a date, a count) is copied from
the dossier or plan that owns it; totals are computed by the budget chart, never typed.

**Done when** every part is written, every client question is answered in its own words, and no `TK` is
left.

### 7. Build and verify

```bash
PY SKILL_DIR/kit/build.py rnd/report          # prints the PDF path and the page count
```

Then run every gate in [references/verification.md](references/verification.md).

**Done when** every gate there has passed, or is reported as not run with its reason, and the page count
is recorded.

### 8. Deliver

Hand over the PDF, `build/REPORT.md`, and a short note: what the report recommends, what the reader must
decide, what was verified and on which date, what is illustrative, which gates did not run, and every
default taken. Handle revisions as [references/verification.md](references/verification.md) describes
under **Revisions**.

**Done when** the user has the files and the note, and every revision they asked for passes the gates.

## Running it well

- **Parallel work and reviews.** Which pieces run in parallel, and how to get an independent reviewer with
  or without subagents: [references/orchestration.md](references/orchestration.md).
- **Optional helpers.** A planning-interview skill (such as `omc-plan` or `deep-interview`) and a
  frame-exact film skill (such as `web-film`) are used when the host has them; every step has a built-in
  path without them.
- **Care.** Some reports concern grief, health, money or people's identity. The rules in
  [references/research.md](references/research.md) under **Sensitive subjects** apply from the first
  search to the last revision.
