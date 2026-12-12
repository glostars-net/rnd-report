# Brief: Website proposal for Northfield Tool Library

Status: approved by the board chair of Northfield Tool Library on December 4, 2026

> **This is a worked example.** Northfield Tool Library, its town, its people, its figures and
> Fieldwork Studio are invented to show what the rnd-report skill produces. No real organisation,
> person or price is described.

## Purpose and reader

A proposal for a member website and a volunteer desk, read by the library's five-person volunteer
board at its January meeting. The board will approve or decline the build, set the late-return policy
and decide who owns the accounts. Readers are careful and not technical; two have run the library
since it opened.

## The client's own words

From the board chair's email of October 28, 2026, quoted in full with permission:

> We lend about 1,100 tools to roughly 640 members out of a converted garage, three days a week, with
> 28 volunteers and one part-time coordinator. Today it all runs on a shared spreadsheet, a paper
> sign-out binder and a lot of email. Saturdays are chaos. We want our members to see what is on the
> shelf and book it, and we want our volunteers to spend their shift helping people instead of
> searching the binder.
>
> Our questions:
>
> 1. Can members see what's on the shelf right now, and reserve a tool for a Saturday pick-up without
>    emailing us?
> 2. Can people join and pay their annual dues online, and can we still offer the reduced rate without
>    making anyone prove their income?
> 3. Will our volunteers be able to check tools out and back in at the desk on a tablet, even when the
>    workshop wifi drops?
> 4. How will the site handle late returns and broken tools: reminders, fees, and getting things to our
>    repair volunteers?
> 5. What will it cost us every month once it's built, and could we hand it to another volunteer if
>    you're not around?

Facts the board added at the interview on November 12, 2026: annual dues are $40 standard, $15 reduced
and $75 supporter; about one member in four pays the reduced rate; late fees are $1 a day per tool and
brought in about $310 last year; open Thursday 5 to 8 pm, Saturday 9 am to 1 pm and Sunday noon to 3 pm;
about 40 tools are waiting for repair at any time.

## Scope

**In scope:** public pages (about, how borrowing works, opening hours); the online catalogue with live
availability; reservations with pick-up windows; membership sign-up and annual dues; member accounts
(loans, reservations, renewals); the volunteer desk (check-out, check-in, late items, repair queue);
coordinator settings and reports; email and optional text-message reminders; migration of the
existing spreadsheet.

**Out of scope for this version:** donations beyond annual dues, classes and workshop bookings, a
native phone app, delivery of tools, integration with the town library's card system.

## Coverage dimensions

| # | Dimension | Status |
|---|---|---|
| 1 | Subject facts | In: the board supplied the figures above; no public claims beyond them |
| 2 | Current state | In: spreadsheet, binder and email; the spreadsheet is migrated |
| 4 | Audiences | In: members, would-be members, desk volunteers, repair volunteers, coordinator |
| 6 | Structure | In |
| 7 | Design | In: new comps |
| 9 | Transactions | In: annual dues only |
| 10 | Operations | In: the desk, offline use, the repair queue |
| 11 | Sensitive data | In: member contact details; no ID documents kept |
| 12 | Security | In |
| 13 | Legal gates | In: borrowing agreement and privacy notice reviewed by the library's insurer and counsel |
| 15 | Accessibility | In: WCAG 2.2 AA |
| 16 | Staff and roles | In: four roles |
| 17 | Build or buy | In: lending-software subscriptions compared |
| 18 | Running costs | In: three tiers |
| 19 | Scale | In: to about 2,500 members |
| 21 | Monitoring and recovery | In |
| 22 | Ownership | In: question 5 |
| 23 | Timeline | In |
| 25 | Risks | In |
| 26 | Support | In: 60 days of fixes after launch, then by arrangement |
| 3, 5, 8, 14, 20, 24 | Domain evidence, peers, content governance, tax, quality, measurement | Answered briefly inside the nearest section; no separate research |

## Sensitive subjects and do-not-state

- No member names, addresses or loan histories in comps, figures or tests: sample data only, plainly
  invented.
- Do not state the library's legal or tax status; the board has not supplied it.
- Do not promise that reduced-rate members are anonymous to the coordinator; the coordinator can see
  the rate each member chose.
- Do not describe any volunteer by name.

## Commercial terms

- **Fee:** fixed fee of $18,400 for design, build, migration, testing, two training sessions and 60
  days of fixes after launch. Invoiced 30% on approval, 40% when the member site is ready for review,
  30% at handover. The quote holds for 60 days.
- **Timeline:** 10 weeks from approval and account access.
- **Running-cost tiers:** at launch (640 members, about 300 loans a month), growing (1,200 members,
  about 600 loans), busy (2,500 members, about 1,200 loans).
- **Accounts:** every service in the library's name; the treasurer is owner, the coordinator admin.
- **Ongoing:** no retainer proposed. Support after the 60 days is by arrangement and not priced here.

## Screens

New comps. Direction from the interview: "practical, friendly, looks like it belongs to the town, not a
startup; big readable type for our older members".

## Author and brand

Fieldwork Studio (fictional), signed by Sam Rivera, hello@fieldwork.example, https://fieldwork.example.
Brand pack: the default neutral pack with the Fieldwork identity. Client accent: deep green `#1f5a43`
from the library's sign. Locale: en-US, US Letter.

## Deliverables

One PDF of 20 to 26 pages and its Markdown copy, for the January board meeting.

## Defaults taken

- Running costs use illustrative list prices for generic service categories (see
  `research/08-prices.md`).
- Card fees use an illustrative 2.9% + $0.30 per payment; the library may qualify for a lower
  nonprofit rate.
- Tablets for the desk are the library's purchase and are not in the running costs.

## Open questions

| Question | Who answers | Assumed meanwhile |
|---|---|---|
| Keep late fees or go fine-free? | Board | Both are built; fine-free is recommended (Decision 1) |
| Does the insurer require a signed borrowing agreement? | Treasurer, with the insurer | Yes, signed online at sign-up |
| Who is the day-to-day contact? | Board | The coordinator |
