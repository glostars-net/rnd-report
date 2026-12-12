# The interview

The interview turns a one-line request into `brief.md`: the contract the rest of the work is checked
against. It is one question at a time, every question is one only the user can answer, and it ends when
the user approves the brief.

## Choose the engine

The questions come from this file and the result is always `brief.md` in the template below. What varies
is the machinery that asks them:

1. **A planning-interview skill, when the host has one.** With `omc-plan` (oh-my-claudecode), invoke it in
   interview mode with `--interactive`; with `deep-interview`, invoke that. Seed it with the subject, the
   intake paragraph from step 1, and: "Interview me one question at a time from the question bank in
   <path to this file>; skip what the intake already answers." When it finishes, write `brief.md` from
   its answers using the template below; its own plan file is an input, not the brief.
2. **The built-in protocol** below, in any agent. Use a structured question tool (multiple choice with a
   recommended option first) when the host has one; plain numbered options otherwise.

Either way the approval at the end is explicit: the user says the brief is right, in words or by choosing
an option. A brief nobody approved is a draft.

## The built-in protocol

- **Research before asking.** Fetch the client's site, read the project's README and code, open every file
  the user pointed at. Then ask only what is left. "What does your site use for donations?" is a lookup;
  "Which donation platform is the official one?" is a question.
- **One question per turn**, with 2 to 4 options and the recommended one first, saying why in a clause.
  Free text when the answer is a value (a name, an email, a date).
- **Build on answers.** Each answer can retire later questions or raise new ones; follow that.
- **Batch only trivia.** Identity details (author, email, website) may go in one message as a short form.
- **Stop when the bank is covered**: every question answered, defaulted with the user's consent, or
  marked out of scope. Then write the brief and ask for approval.
- **Do not interview an absent user.** If nobody answers, write the brief with the defaults below marked
  `(default, not confirmed)`, carry on, and list every default in the delivery note.

## Question bank

Ask in this order; skip whatever intake already settled. Defaults in brackets.

### Purpose and reader
1. What is the report for: winning approval for a build, an R&D or feasibility study, an internal plan,
   a pitch? [approval for a build]
2. Who reads it, and what do they decide? (a board, a client team, investors, technical staff) Their
   technical depth sets the vocabulary. [non-technical board]
3. Has the client asked questions the report must answer? Paste them verbatim. [none; the report answers
   the coverage dimensions instead]
4. Length and form: a target page count, required sections (flow charts, risks, glossary), and formats
   beyond the PDF. [30 to 50 pages; PDF plus Markdown]

### Client and subject
5. The client: name, website, legal form, and any brief, RFP, emails or notes to read. Keep their own text
   apart from anything expanded on their behalf.
6. Is any subject sensitive (a death, illness, money trouble, minors, legal exposure)? Who approves wording
   on it? What must never be said? These become the do-not-state list.
7. People and photographs: which images show real people, who took them, who may approve their use?
   [real photographs are used unaltered; see research.md, **Sensitive subjects**]
8. Experts whose review gates content (medical, legal, financial), and whether they may be named.

### What is being proposed
9. Scope: the product or change, the audiences and what each must be able to do, required pages or
   features, languages and regions, accessibility obligations.
10. Is there an existing project? Its path or URL decides where screenshots come from (screens.md).
11. Stack preferences or exclusions, and whether "buy instead of build" alternatives should be shown
    honestly. [shown honestly, with the strongest counter-argument]
12. Operations: who runs it day to day, their technical comfort, outside partners (fulfilment, payments,
    support desk).

### Commercial terms
13. Fees: paid and quoted in this report, quoted separately, donated, or a voluntary contribution? Does
    any developer fee appear at all? [never invent a fee; ask]
14. Timeline: a fixed date or a maximum build length? [state the critical path the plan produces]
15. Running costs: which tiers to show, currency and region for prices, and any nonprofit, startup or
    education discount status. [two or three tiers, client's currency, vendor list prices]
16. Accounts: who owns hosting, database, payments and domains? Does the builder work inside the client's
    accounts, and through which address (for example a development email on the client's domain)?
    [the client owns every account]
17. Ongoing services the author commits to: support, maintenance, security patching, search and
    AI-answer optimisation, reporting. [only what the author confirms]

### Author and look
18. Author identity for the cover, metadata and closing page: name, studio or company, email, website,
    phone if wanted. [from the brand pack] These go into `report/brand/brand.json` at step 6.
19. Brand pack: the default, a pack the user supplies, or one generated from a design direction
    (brands/README.md). And the design direction for the product comps, if different.
20. Locale: spelling, date format and currency. [the client's] Set `lang` and write `date` in that
    locale in `report.json`.

### Working set-up (only when the host can use it)
21. Repository for the work (owner, visibility, branch rules), machines or workers available, and any
    model or budget limits.

## The brief template

Write `brief.md` in the working folder:

```markdown
# Brief: <report title>

Status: approved by <name> on <date> | draft (not approved)

## Purpose and reader
## The client's own words        (verbatim brief and question list, or "none supplied")
## Scope                         (in scope, out of scope)
## Coverage dimensions           (each from report.md's list: in scope / out of scope, one line why)
## Sensitive subjects and do-not-state
## Commercial terms              (fees, timeline, running-cost tiers, account ownership, ongoing services)
## Screens                       (existing project path or URL | new comps; direction)
## Author and brand              (identity; brand pack path; locale)
## Deliverables                  (formats, page target, due date)
## Defaults taken                (every default not confirmed by the user)
## Open questions                (who answers each, and what the work assumes meanwhile)
```
