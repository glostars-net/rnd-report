# The report

The report is for a reader who will not open the dossiers or the plan. It answers what they asked,
in the order they asked it, shows them the product, tells them what it costs and how long it takes,
and ends with the decisions only they can make. It is a set of HTML parts (`parts/NNN-name.html`) built
into one PDF by `kit/build.py`.

## Coverage dimensions

Each dimension is a question a non-technical reader asks. The brief marks each in or out of scope; the
section map shows where each in-scope one is answered.

| # | Dimension | The reader's question |
|---|---|---|
| 1 | Subject facts | What can we truthfully say, and what must we never say? |
| 2 | Current state | What do we have today, and what is lost or breaks when we move? |
| 3 | Domain evidence | Is every specialist claim sourced and reviewed by a qualified person? |
| 4 | Audiences | Who arrives, in what state of mind, and what must they do first? |
| 5 | Peers and niche | What do similar organisations do, and where do we fit? |
| 6 | Structure | What pages or features exist, and how does someone find things? |
| 7 | Design and sensitivity | Will it look credible and caring, and what will we never show? |
| 8 | Content governance | Who writes, who approves, how is specialist text reviewed and dated? |
| 9 | Transactions | Can we sell, take donations or collect forms without a developer? |
| 10 | Operations | Can our partners log in, and does the work flow without retyping? |
| 11 | Sensitive data | How is personal or health information consented to, protected, kept and deleted? |
| 12 | Security | How are customer and card data protected, and what happens after a breach? |
| 13 | Legal gates | What must counsel or an accountant sign off before each launch? |
| 14 | Tax and entity | What may we claim, and where must we register? |
| 15 | Accessibility | Can everyone use it, measured against which standard? |
| 16 | Staff and roles | Who can see and change what, and is it recorded? |
| 17 | Build or buy | Why this approach, and what would an off-the-shelf platform have given us? |
| 18 | Running costs | What do we pay each month, verified when, and how does it change? |
| 19 | Scale | What happens if use grows tenfold? |
| 20 | Quality | How do we know it works on every device before launch? |
| 21 | Monitoring and recovery | How do we find out something broke, and can we restore it? |
| 22 | Ownership | Do we own every account, and could someone else take over? |
| 23 | Timeline | When does each part open, and what is it waiting on? |
| 24 | Measurement | How will we know it is working? |
| 25 | Risks and open questions | What could go wrong, and who decides what, by when? |
| 26 | Support | Who fixes things, how fast, and how are security patches applied? |

## Section map

The starter parts from `kit/new_report.py` follow this map. File prefixes set the order; keep gaps
(`050`, `055`, `060`) so a part can be slotted in. Section numbers are not typed: the build numbers every
chapter whose label reads `Section N` (or `Section #`) in document order, and `{{sec.<chapter-id>}}` gives
a chapter's number for cross-references ("see Section {{sec.budget}}").

| Part | Section | Job | Dimensions | Pages |
|---|---|---|---|---|
| `000` | Cover and contents | Who it is for, from whom, when; the map of the document; a note on what the pictures are | | 2 |
| `010` | Summary | The whole proposal on one page: what we propose, short answers, three stat tiles (fee, running cost, build time), the decisions that matter first | all | 1 |
| `020` | The client and what it must do | Shows we understand them: who they are, who they serve, where things stand, the rules we hold ourselves to | 1, 2, 4, 5 | 2 |
| `030` | The product | The structure, then one page per area with screenshots and a paragraph each | 6, 9, 10, 16 | 6 to 10 |
| `040` | Design | The idea, colour, type, motion, accessibility, sensitivity rules | 7, 15 | 2 |
| `050` | How it is built | The stack in plain terms, each part with what it is and why | 17, 20, 21 | 2 |
| `055` | Flow charts | A system map and step-by-step flows for the main journeys (continues the previous section; not in the contents) | 9 to 12 | 2 to 3 |
| `060` | Security and privacy | What is protected, from whom, how; the payment path; what is not claimed | 11, 12 | 1 to 2 |
| `070`+ | Your questions on … | One section per group of the client's questions, verbatim, in their order (copy `070-qa-domain.html` per group) | as asked | 2 each |
| `100` | Budget | Fee statement, fixed monthly costs in tiers with totals, variable costs, what is not included, verification date | 18, 19 | 2 |
| `110` | Timeline | Phases as bars, milestones with what each waits on, the critical path in one line | 23 | 1 |
| `120` | Decisions | Every decision the reader must make, each with a recommendation | 13, 14, 22, 25 | 2 to 3 |
| `130` | What we need | A checklist of inputs from the client, risks, what is out of scope | 25, 26 | 1 to 2 |
| `140` | Appendix | Sources, how far to trust each figure, method, glossary, not-advice line | 3, 8 | 1 to 2 |
| `150` | Closing | Thanks, an offer to walk through it, the author with linked email and website | | 1 |

Dimensions the client did not ask about still get answered, inside the nearest section. When the client
did ask, their question wins the section structure: answer in their words and their order, and label
the section "Your questions on …".

## Components

All in `kit/report.css`; the starter parts show each in use.

| Component | Markup | Use it for |
|---|---|---|
| Chapter | `<section class="chapter" id="…"><header><p class="num">Section N</p><h2>…</h2><p class="lede">…</p></header>` | Every section. The lede states the section's conclusion, not its topic |
| Contents | `<nav class="toc" data-auto></nav>` (generated) or rows `<a href="#id"><span>N</span><span>Title</span><span class="pg"></span></a>` | Page 2. Links become PDF links; page numbers are filled by the build |
| Panel | `.panel`, `.panel.wash`, `.panel.dark`, `.panel.accent` | Asides, comparisons, the client's own voice (`accent`), stat tiles (`dark`) |
| Stat tile | `.panel.dark.stat` with label, value + unit, note | Three on the summary: fee, running cost, build time |
| Question and answer | `.qa` with `.mark`, `.q` (verbatim), `.short` (one bold sentence), detail | Every client question |
| Decision card | `.decision` with `.n`, `h4`, optional A/B table, `.rec` ("**Our recommendation:** X, because Y") | The decisions section |
| Tag | `.tag`, `.tag.yes`, `.tag.build`, `.tag.warn`, `.tag.accent` | Short-answer tables and comparison matrices |
| Table | `table`, `.compact`, `.num-t`, `td.r`, `tr.total`, `td.rowhead` | Budgets, comparisons, roles, milestones |
| Figures | `figure` + `figcaption`; grids `.shots.desk-phone`, `.two`, `.three`, `.phones` | Screenshots; captions say what is real and what is illustrative |
| Stack | chart kind `stack` → `.stack` rows of `.cell` (`ours` = written by us) | Architecture in one picture |
| Flow strip | chart kind `strip` → `.flow` of `.step` (`them` = a third party's system) | 3 to 5 steps across the page |
| System map | chart kind `sysmap` → `.sysmap` | Who uses the product and which outside services it talks to |
| Flow chart | chart kind `fc` → `ol.fc` with actor chips (`person`, `site`, `data`, `service`) and a legend | Step-by-step journeys; `if` for the exception path |
| Timeline | chart kind `gantt` → `.phases` | Phases and milestones (plan.md, **From sizes to dates**) |
| Budget table | chart kind `budget` → a cost table with computed monthly and yearly totals | The running costs; the one source of every cost figure |
| Swatches | `.swatches` of `.swatch` | Design colours with hex and role |
| Closing | `.closing` | Last page |

Generate charts from data: write `charts/<name>.json` and put `<!-- chart: charts/<name>.json -->` in
a part; the build expands it (`kit/charts.py`'s header documents every kind and field). Nobody
hand-computes a bar position, an arrow or a total.

## Layout rules

- **One idea per page spread, one bold element per page.** Let the page breathe; dense is not thorough.
- **Two colour layers.** The brand pack dresses the document; the client's accent marks only what
  belongs to the client (brands/README.md, **Two colour layers**).
- **Keep-together blocks move whole.** A panel, figure, decision or table row that does not fit jumps to
  the next page and leaves a gap. After every edit, check page count and short pages
  (verification.md); fix by trimming text, splitting a block or moving a break, never by shrinking type.
- **Start each product area on a fresh page** (`h3.break`) when it carries screenshots.
- **Captions carry provenance**: "sample content", "illustration", "background removed, otherwise
  unaltered".
- **Figures at print resolution**, made with `kit/figures.py` (screens.md).
