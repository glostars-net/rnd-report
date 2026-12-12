# Contributing to rnd-report

Thank you for helping. rnd-report is a skill (instructions an agent follows) plus a kit (scripts it runs),
so a change is usually one of three kinds.

## Reporting a problem

Open an issue with:

- the agent and model you used, and your OS;
- the step where it went wrong (intake, interview, research, plan, screens, compose, build, deliver);
- for a build or gate failure, the full output of `kit/build.py` or `kit/check.py`, and
  `python3 kit/doctor.py`;
- for a layout problem, a picture of the page (`kit/pages.py <pdf> --pages N --out .`).

Please leave out anything private about your client: use invented names and figures.

## Changing the kit

- Keep it dependency-light: the Python standard library plus `pypdf` and `Pillow`, and Playwright for
  screenshots.
- Structure goes in `kit/report.css`; colour and fonts belong to brand packs.
- Print CSS uses outlines and flat fills only (Apple's PDF engine prints shadows as grey blocks).
- Before a pull request, rebuild the sample and run the gates:

  ```bash
  python3 skills/rnd-report/kit/build.py examples/northfield-tool-library/report --out /tmp/sample.pdf
  python3 skills/rnd-report/kit/check.py /tmp/sample.pdf --html examples/northfield-tool-library/report/build/report.html
  python3 skills/rnd-report/kit/pages.py /tmp/sample.pdf --pages all --out /tmp/pages --sheet /tmp/sheet.jpg
  ```

  and look at the contact sheet.

## Changing the skill text

- `SKILL.md` holds the steps and their completion criteria; detail goes in `references/`, each rule in one
  place.
- Write for any agent: no host-specific tool names without a fallback.
- Run `claude plugin validate . --strict` if you have Claude Code.

## Adding a brand pack

Follow [brands/README.md](skills/rnd-report/brands/README.md); bundle only fonts whose licence allows it
(SIL OFL is safe) with their licence texts.

## Pull requests

One change per pull request, with a short description of what a user of the skill sees differently.
By contributing you agree that your contribution is released under the MIT licence.
