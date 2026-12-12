---
name: rnd-report
description: Produce a presentation-ready R&D proposal report (a designed, multi-page PDF plus a Markdown copy) for a client, board or stakeholder, from an interview through sourced research, a build plan, product screenshots, flow charts, budget, timeline and decisions. Use when asked for a proposal, R&D report, project or build proposal, feasibility report or pitch document, or to turn research and a plan into a polished PDF. Accepts a brand pack and design direction; defaults to a neutral brand.
license: MIT
compatibility: Needs a shell, Python 3.9+ with pypdf and Pillow, and Google Chrome or Chromium. Product screenshots need Node with Playwright. Web research needs a search or fetch tool. Works in any agent that reads SKILL.md; parallel subagents make it faster but are optional.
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

The bar is a document a careful senior consultant would sign: nothing invented, nothing vague, nothing a
reader has to decode, and a layout that looks designed rather than generated.

All paths below are relative to this skill's folder (in Claude Code, `${CLAUDE_SKILL_DIR}`).

## What the request may carry

Read these from the invocation text before asking anything. Each is optional.

| Input | Examples | Effect |
|---|---|---|
| **Subject** | "website for a memorial foundation", "migration of our billing system" | Seeds the interview |
| **Reader** | "for the board", "for investors", "for the client's CTO" | Sets depth and vocabulary |
| **Brand** | `brand: ./my-brand/`, `brand: https://…/brand.zip`, `brand: navy and brass, serif headings` | Replaces the default brand pack: see [brands/README.md](brands/README.md) |
| **Design direction** | "editorial, calm, lots of white", "dark, technical" | Shapes the comps and, if no brand pack is given, the generated pack |
| **Project** | `project: ~/code/app`, `project: https://app.example.com` | Switches screenshots to the real product: see [references/screens.md](references/screens.md) |
| **Context** | a brief, an email thread, a question list, a folder of notes | Read in full; the client's own words outrank anything expanded on their behalf |
| **Output folder** | `out: ./proposal` | Default: `rnd/` in the current project, or a new folder named after the subject |

## Steps

Work through the steps in order. Each ends on its completion criterion; do not start the next step until
the current one is met. The working folder layout is in [references/layout.md](references/layout.md).

### 1. Intake

Parse the request (table above). Look up everything that can be looked up before the interview: the
client's public site, the existing project's code and README, any files the user pointed at. A question
the user has to answer must be one only they can answer.

**Done when** you can state in one paragraph: the subject, the reader, the brand pack in use (given,
generated from a direction, or the default), whether screenshots come from an existing project or new
comps, and the output folder.

### 2. Interview

Run the interview in [references/interview.md](references/interview.md). It names the interview engine
to use (a planning-interview skill such as `omc-plan` when the host has one, otherwise the built-in
protocol), the question bank, and the brief template.

**Done when** `brief.md` exists in the working folder, the user has approved it explicitly, and every
question in the bank is either answered, given a stated default, or marked out of scope.

### 3. Research

Write the research dossiers described in [references/research.md](references/research.md): one per
coverage dimension the brief puts in scope, each claim tagged, every source dated, then a separate price
verification pass. Run dossiers in parallel when the host has subagents.

**Done when** every in-scope dimension has a dossier or an explicit "out of scope" line in the brief,
every price in any dossier carries a status from the price pass, and the do-not-state list exists.

### 4. Plan

When the report proposes building something, write the plan in [references/plan.md](references/plan.md):
the decisions register, one chapter per area with a task table, the phase file, and the build order
check. Then two independent reviews (completeness, consistency) by agents that did not write the plan,
and apply their findings. For a report that only recommends (no build), write the decisions register
and skip the chapters.

**Done when** the build-order check passes, both reviews exist, and every finding is fixed or ruled on
in the decisions register.

### 5. Screens

Make the product pictures as [references/screens.md](references/screens.md) describes: real screens
from the existing project, or HTML comps built in the client's look, captured headlessly at exact pixel
sizes (with the `web-film` skill when installed, otherwise `kit/shoot.mjs`).

**Done when** every figure the report outline needs exists at its stated size, you have opened and
looked at each one, and the "what is illustrative" list names every placeholder in them.

### 6. Compose

Scaffold the report with `kit/new_report.py`, then write the parts. The section map, the component
catalogue and what each section must contain are in [references/report.md](references/report.md); the
writing rules are in [references/voice.md](references/voice.md). Every figure in the report (a price, a
total, a date, a count) is copied from the dossier or plan that owns it, never retyped from memory.

**Done when** every part is written, every question the client asked is answered in its own words,
and no `TK` placeholder is left.

### 7. Build and verify

Build with `kit/build.py`, then run every gate in
[references/verification.md](references/verification.md): `kit/check.py`, page renders in a second PDF
engine with `kit/pages.py`, a look at every page, and an independent review by an agent that did not
write the report.

**Done when** `check.py` exits 0, you have looked at a contact sheet of every page, and the reviewer's
findings are fixed or answered.

### 8. Deliver

Hand over the PDF, `REPORT.md`, and a short note: what the report recommends, what the reader must
decide, what was verified and on which date, and what is illustrative. Then handle revisions as
[references/verification.md](references/verification.md) describes under **Revisions**: one change is
propagated to every place that states it, in the report and the plan, and the gates run again.

**Done when** the user has the files and the note, and every revision they asked for passes the gates.

## Running it well

- **Orchestration.** Parallel agents, remote machines, model tiers and the rule that an author never
  approves their own work: [references/orchestration.md](references/orchestration.md).
- **Brand.** The default pack is `brands/neutral/`. A pack is a folder with `brand.json` and
  `brand.css`; making one from a direction or a client's identity is in
  [brands/README.md](brands/README.md).
- **Care.** Some reports concern grief, health, money or people's identity. The rules in
  [references/research.md](references/research.md) under **Sensitive subjects** apply from the first
  search to the last revision.
