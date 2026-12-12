# Research

The report may only say what a dossier supports. Research is therefore written down as dossiers, one per
coverage dimension in scope, each a Markdown file in `research/` that a reviewer can check claim by claim.

## Dossiers

Choose dossiers from the coverage dimensions the brief puts in scope (report.md lists all of them). The
usual set for a build proposal:

| Dossier | Covers | Exists so that |
|---|---|---|
| `01-subject.md` | The client, the organisation, the people: identity, history, legal entity and status, public statements, their own wording, online presence, conflicts between sources, questions for the client, and the **do-not-state list** | Every sentence about the subject has a source |
| `02-current-state.md` | Audit of what exists today (site, product, process): inventory of pages or features, platform and hosting inferred from headers (labelled as inferred), DNS, email, TLS, third-party scripts, brand as implemented, legal text quoted verbatim, SEO state, a redirect or migration inventory, gaps against the brief | The plan knows what must be migrated, redirected or replaced |
| `03-domain.md` | The domain's evidence base when the product teaches or advises (medical, legal, financial, safety): definitions, figures with their population, guidance by audience, myths, a citation list, gaps for the expert reviewer | Domain copy uses only verified claims, in their wording |
| `04-options.md` | Build-or-buy and vendor options for each major capability, a feature matrix, a cost model, the recommendation with its **strongest counter-argument**, and an unverified list | The reader sees the alternatives honestly |
| `05-stack.md` | Framework and version (with breaking changes), hosting and its commercial-use terms, data, auth, email, analytics and consent, monitoring and backups, security tooling, testing, the three budget tiers, discount programmes and what each requires | Stack decisions and running costs |
| `06-compliance.md` | Laws and standards that bind the product (privacy, health data, payments, accessibility, tax, sector rules), each marked for counsel or an accountant where a professional must decide | Launch gates and questions for counsel; carries "not legal advice" |
| `07-benchmark.md` | 8 to 15 peer products or organisations: what each does first, patterns worth taking, the niche the client fills, type and colour precedents, prioritised recommendations | Design and UX choices rest on evidence |
| `08-prices.md` | The **price pass** (below) | Only verified prices reach the report |

Drop what the brief rules out and add what the subject needs (a data-migration dossier, a hardware
dossier). Each dossier starts with its retrieval date, a **How to read** line for the tags, and a
**Method** note: which pages were read in full, which only through a summarising fetch tool, which
refused automated access, and where the fetch tool's location skewed results (currency, region).

## Claim tags

One scheme for every dossier:

| Tag | Meaning | May the report state it? |
|---|---|---|
| `[V]` | Read on the source page on the retrieval date; short quotes in quotation marks | Yes, with the source |
| `[V~]` | Read only through a summarising fetch tool, or the page was truncated | Only after a re-check |
| `[S]` | Search-result snippet only | No |
| `[I]` | Inference by the researcher, labelled as such | Only as the author's judgement |
| `[J]` | Professional judgement or recommendation | As a recommendation |
| `[GAP]` | Wanted, not obtained | No; listed so nobody assumes it was checked |
| `⚖ counsel` / `⚖ accountant` / `✚ expert` | A professional must decide | As an open question with its owner |

Rules: an unverified claim is never upgraded on the way into the plan or the report. Nothing in a
specialist domain is written from memory. What was not seen is written "not seen", never "absent".
Every claim carries an inline link where it is made, and every dossier ends with its source list,
"accessed <date>".

## The price pass

After the dossiers, one agent (or several, by vendor) re-reads every price on the vendor's own pricing
page, from the client's region, and records:

| Item | What the page states (quoted) | URL | Status |
|---|---|---|---|

Status is one of **Confirmed**, **Confirmed with a discrepancy** (say what), **Earlier claim withdrawn**,
**Not confirmed in <currency>**. Free-tier allowances (projects, seats, quotas, pausing rules) are prices
too: check them on the vendor's docs. The budget in the plan and the report is then computed from this
file by a script, never typed by hand, so a later change is one edit and a rebuild. Prices move during a
project; when the plan exposes a cost the dossiers missed (staging, seats, a second environment), add it
to the price pass rather than estimating it in place.

## The do-not-state list

Kept in `01-subject.md` and read by everyone who writes words: comps, plan chapters, the report. It lists
claims that may not appear without the client's confirmation: causes, diagnoses, blame, credentials that
could not be verified, unconfirmed numbers and dates, tax status beyond the client's own wording, family or
personal details beyond what the client published, events or programmes not yet announced, and anyone a
headline might conflate with the subject. Pair it with **Conflicts** (sources that disagree) and
**Questions for the client**.

## Sensitive subjects

These hold from the first search to the last revision:

- **Real people are shown as they are.** Photographs of people may be cropped, resized, converted and
  masked, and nothing else. No generated, retouched or composited image of a real person, and no stock
  image standing in for one. Illustration is for objects, products and diagrams.
- **Identify people only from context** the client or a caption supplies (a name on a bib, a roster
  number), never from a face.
- **No street addresses** of private people anywhere; a public mailing address only when the client
  provides one for that purpose.
- **Private material stays private.** Process client photographs and documents locally. Do not send them
  to an image or AI service the client has not approved, and describe where they went exactly ("kept in
  the private repository"), never more reassuringly than the truth.
- **Domain advice carries its reviewer.** Medical, legal and financial statements name who reviews them,
  and the report says it is not professional advice.
- **Search optimisation never rewrites expert wording**, and no ranking is promised.
- **Invented data is plainly invented** in comps, tests and screenshots ("Sample Customer",
  "Springfield"); real submissions or customer data never appear.
- **Outside services get nothing about the client** (telemetry prompts, feedback forms, hooks asking to
  send details) without the user's explicit yes.

## Running the research in parallel

Each dossier is independent: brief one agent per dossier with the subject, the brief's scope for that
dossier, this file's tag table and method rules, the output path, and "return the path and a ten-line
summary". Specialist dossiers (domain, compliance) deserve the strongest available model. Read every
summary, then spot-check three claims per dossier against their sources before the plan relies on them.
