# Changelog

## 1.0.0 (2026-12-11)

First public release.

- **Skill** `rnd-report`: an eight-step workflow (intake, interview, research, plan, screens, compose,
  build and verify, deliver), each step ending on a checkable criterion, with references for the
  interview question bank, research dossiers and claim tags, the build plan, product screenshots, the
  report's section map and components, voice, verification gates and revisions, and orchestration.
- **Kit**: `build.py` (parts to PDF with Chrome, automatic contents page numbers, section numbering and
  cross-references, chart expansion, metadata, Markdown copy), `check.py` (delivery gates),
  `pages.py` (second-engine renders and contact sheets), `charts.py` (flow charts, system maps,
  timelines, flow strips, stack diagrams, budget tables with computed totals), `shoot.mjs` (exact-size
  headless screenshots), `figures.py`, `new_report.py`, `build_order.py`, `doctor.py`, and a print
  component library with 15 starter parts.
- **Brand packs**: a neutral default (Newsreader and Public Sans, OFL) and the pack specification.
- **Packaging**: Claude Code plugin and marketplace manifests; installable with `npx skills` into any agent
  that reads `SKILL.md`.
- **Example**: a complete sample report for a fictional client, and a custom brand pack.
