# The build plan

A proposal to build something is only as good as the plan behind it: the report's timeline, budget and
answers are summaries of the plan, and a reviewer checks the report against it. The plan lives in
`plan/` and is written for the agents (or people) who will build from it, so it must be buildable
without guessing.

## Order of work

1. **Decisions register** (`plan/00-decisions.md`), written by the orchestrator before any chapter.
2. **Chapter brief** (`plan/_chapter-brief.md`), the shared instructions every chapter author gets.
3. **Chapters** (`plan/01-*.md` …), one per area, written in parallel.
4. **Phases** (`plan/phases.json`) and **BUILD-PLAN.md**, then `kit/build_order.py plan/`.
5. **Two independent reviews**, then **rulings** appended to the decisions register, then chapter authors
   conform their chapters to the rulings, then the build-order check again.

Push or share the decisions and the chapter brief before dispatching chapter authors: they read them
first.

## Decisions register

```markdown
# Decisions

## Facts the plan rests on
(legal status, existing infrastructure, the client's own wording, who builds and maintains it, anything
that weighs on every choice; each with its source)

## D1. <decision title>                                   Status: Locked | Recommended | Open
**Choice.** … **Why.** … **Price** (from research/08-prices.md, with status). …
**Departs from research** (if it does): what research recommended and why this differs.
**Open until** (for Open): who answers, by when, and what the build assumes meanwhile.

## Canonical names
(routes, data entities and prefixes, environment variables, roles, source layout: the one spelling
every chapter uses)

## Rulings from the reviews
(appended after step 5; each ruling settles a review finding and is binding)
```

**Order of authority** when files disagree: the rulings, then the rest of the register, then the chapter
that owns the subject, then any other chapter. State this at the top of BUILD-PLAN.md.

## Chapter brief

Every chapter author receives the same brief: planning only, write only your file; the required reading
order (decisions, the client's brief, the design rules, the named dossiers respecting their tags, the
version-matched framework docs); and these fixed headings:

1. Purpose and scope
2. Requirements traced: requirement, source, how this chapter satisfies it
3. Design: flows, screens, data, rules, states, edge cases, failure handling
4. Data model: entities, fields and types, constraints, indexes, access rules per role
5. Interfaces: routes, actions, webhooks, jobs, emails, configuration
6. Tasks (the table below)
7. Definition of done
8. Risks and open questions, each with an owner (client, counsel, expert, builder)

The quality bar, stated in the brief: a builder new to the project can build without guessing; exact
names for fields, statuses, error messages and email subjects; empty, loading, error, slow and worst-case
states covered; no "TBD" (an undecided point becomes an open question with the default the build uses
meanwhile); 450 to 800 lines. Include the client's own questions for the chapter's area: the chapter
must give a concrete, true answer, because the report answers from it.

## Task table

```markdown
| ID | Title | What is built | Files | Depends on | Acceptance criteria | Verified by | Size | Executor |
|---|---|---|---|---|---|---|---|---|
| SITE-03 | Article page | … | `src/app/learn/[slug]/page.tsx` | SITE-01, SITE-02 | A missing slug returns 404; … | Playwright | M | sonnet / box |
```

- **ID**: a chapter prefix and two or three digits (`FND-01`, `SHOP-12`). An alternative path that is
  costed but not chosen gets its own prefix (`SHOP-B01`) and is listed in `unscheduled_prefixes`.
- **Depends on**: IDs, comma separated; `SITE-02 to SITE-09` is a range.
- **Acceptance criteria**: testable assertions, not intentions ("a tampered byte fails decryption", not
  "encryption works").
- **Verified by**: the mechanism (unit test, end-to-end test, database test, manual check by a named role).
- **Size**: S, M or L, defined once in BUILD-PLAN.md.
- **Executor**: model tier and machine when an agent fleet will build it; a role otherwise.

## Phases and the build order

`plan/phases.json` assigns every task to a phase (format in `kit/build_order.py`'s header). Phases end in
something the client can see (a launch, a demo). Then:

```bash
python3 <skill>/kit/build_order.py plan/ --check   # validate
python3 <skill>/kit/build_order.py plan/           # write the order into BUILD-PLAN.md
```

It fails on duplicate IDs, unknown dependencies, unphased tasks, a dependency on a later phase and
cycles, and prints the **longest dependency chain**. That chain, not the task count, sets the shortest
possible build: when the client asks for a deadline, check the chain against it and say so in the report.

BUILD-PLAN.md holds: a chapter index with task counts, what exists already, the phases with their
launches, **launch gates** with their non-builder owners (client, counsel, expert), the rules every task
follows, who does what, the generated order between the markers, and the gated, later and
alternative-path sections.

## The two reviews

Both are written by agents that wrote none of the plan, read-only, each stating what it read in full,
what it only searched and what it did not review. Every finding quotes the line, gives its location and
a **Fix**.

- **Completeness**: requirements in the brief with no task behind them; each client question checked as
  answered truthfully; claims the report would make that no task builds; sensitivity problems (an address
  made public, an unconfirmed fact stated); questions a board member would ask; jargon; anything defined
  two ways.
- **Consistency**: each chapter against each decision; contradictions between chapters; an overlap table
  giving every area one owner and deciding the fate of each duplicate task; dependency and ordering
  problems.

The orchestrator turns accepted findings into rulings in the register, dispatches chapter authors (the
same agents, if the host can continue them) to conform, and re-runs the build-order check. Reviewers can
be wrong: check a finding against its source before acting on it.
