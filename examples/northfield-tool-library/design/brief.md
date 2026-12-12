# Comp brief: Northfield Tool Library

> Worked example. The client, its sample data and these comps are invented.

## Audience and bar

Members aged 20 to 80, many of them first-time borrowers who are worried about breaking something;
volunteers who staff the desk for a three-hour shift with a queue in front of them. The bar: a member
finds and books a tool in under a minute on a phone; a volunteer checks out two tools in under 20
seconds by scanning. It should look like it belongs to the town (a hardware store's sign, a tool tag
on a pegboard), not like a startup.

## Direction

"Practical, friendly, looks like it belongs to the town, not a startup; big readable type for our older
members" (board chair, interview of November 12, 2026).

The idea is **the tool tag**. Every tool in the shed hangs on a pegboard with a punched yellow tag that
carries its code (`DR-014`). The site uses the same tag for every tool, the pegboard's dot grid as its
one texture, the library's sign green as its ground, and wide, sturdy capitals for headings, the way a
sign painter would letter a workshop door.

## Tokens

| Token | Value | Use | Contrast |
|---|---|---|---|
| `--pine` | `#1f5a43` | Header, primary buttons, the library's sign colour (client accent) | White on pine 8.07:1 |
| `--pine-tint` | `#e4efe8` | "On the shelf" status, selected states | Pine on tint 6.85:1 |
| `--tag` | `#f3c74b` | Tool tags, focus ring, the one highlight | Ink on tag 10.38:1 |
| `--tag-tint` | `#fdf3d3` | "Few left" status | `#7a5a00` on tint 5.76:1 |
| `--ink` | `#17201c` | Text | 15.2:1 on paper |
| `--steel` | `#56636b` | Secondary text | 5.65:1 on paper, 6.19:1 on white |
| `--paper` | `#f4f5f1` | Page ground (a cool workshop grey, not cream) | |
| `--card` | `#ffffff` | Cards and panels | |
| `--rule` | `#d6dbd3` | Hairlines | |
| `--late` | `#b42318` | Late and error states only | 6.57:1 on white, 5.61:1 on its tint |
| `--on-pine-muted` | `#c9dcd1` | Secondary text on pine | 5.63:1 |

**Type.** Archivo (variable width and weight, SIL OFL) at width 118 to 125 and weight 760 for headings
and tags; Atkinson Hyperlegible Next (SIL OFL), designed for low-vision readers, for everything else.
Body 18 px on desktop and phone, never under 14 px. Figures tabular in tags, dates and counts.

**Spacing** 4 px base; 8, 12, 16, 24, 32, 48, 72. **Radius** 6 px on controls, 10 px on cards, the tag
keeps square corners with a clipped top. **Motion** none needed for the comps; anything added later
respects reduced motion.

## Shared chrome

`comps.css` holds every token and component. `chrome.js` writes the public header and footer and the
icon and illustration sprite into each page, so the five files share one source. The volunteer desk
has its own shell (left rail, status bar) in the same file.

## Content rules

- Interface copy is the library's voice: plain, second person, short. No exclamation marks.
- Sample data is plainly invented: members carry tool-themed surnames (Ada Lumber, Rex Hinge, June
  Rivet); codes and counts are made up.
- Tool pictures are flat illustrations standing in for the library's own photographs.
- Dates are January 2027, US format. Prices: $40 standard, $15 reduced, $75 supporter (brief).

## Craft rules

Working focus states (yellow ring with an ink edge), hover only on hover-capable devices, 44 px
targets and 16 px or larger inputs on phones, empty and error states designed for the desk, 320 to
1920 px wide, WCAG 2.2 AA.

## Screens

| File | Viewport | Shows |
|---|---|---|
| `home.html` | desktop, phone | Search, this Saturday's pick-up windows, popular tools, how borrowing works |
| `catalogue.html` | desktop | Filters, live availability, 12 of 132 results |
| `tool.html` | phone | A tool, what comes with it, the availability calendar, pick-up windows |
| `confirmed.html` | phone | The reservation, its code, what to bring, return date |
| `desk.html` | desktop | Volunteer desk working offline, a check-out in progress, due, late and repair lists |

## What is illustrative

All member names, codes, counts, dates and tool pictures; the opening hours and the pick-up window
lengths (to be set by the board, Decision 7); the logo, which is a wordmark set for the comps until
the library supplies its own.
