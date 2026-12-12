# Brand packs

A brand pack dresses the report. It is a folder with `brand.json`, `brand.css` and the
files they point to (fonts, logo, mark). `report.css` holds structure only and has no
colour or font of its own, so a new pack changes the whole document.

```
brands/<name>/
  brand.json     identity and fonts
  brand.css      @font-face rules and the :root variables below
  fonts/         woff2 files and their licence texts
  logo.png       optional, for the cover (must read on --dark)
  mark.png       optional running mark, top right of every inner page
```

`new_report.py <dest> --brand <name-or-path>` copies the pack into `<dest>/brand/`.

## Two colour layers

1. **The studio pack (`brand.css`) dresses the document**: paper, ink, the dark panels,
   type, rules, tags.
2. **The client accent (`--accent`) belongs to the client.** It appears only on things
   that are the client's: the client quote panel (`.panel.accent`), the fee or gift
   panel, `.k-service` chips (services the client subscribes to) and the `.if` labels in
   flow charts. Everything else stays in the studio colours.

The pack supplies a default accent so a report builds with no client colour. To use the
client's colour, set it in `report.json`:

```json
{ "client": { "name": "Acme Co", "accent": "#0a7d5a" } }
```

`build.py` then writes `--accent: #0a7d5a`, `--accent-tint` (the accent mixed 88% with
white) and `--accent-ink` (the accent darkened until it reads at 4.5:1 on its tint, for
text) into `build/page.css`, overriding the pack. `--accent-2` is not overridden.

## brand.json

| Key | Role |
| --- | --- |
| `name` | Pack name. |
| `studio` | Studio name: cover, PDF author, closing page. Shown in the serif when `logo` is null. |
| `author` | Person who signs the report: cover, closing page, PDF author. |
| `email`, `website` | Closing page author block (mailto and https links). |
| `logo` | File in the pack for the cover lockup, or `null`. Must read on `--dark`. |
| `logo_paper` | Optional. File for the lockup on the closing page; must read on `--canvas`. |
| `mark` | File in the pack for the small running mark at top right of inner pages, or `null`. |
| `cover_mark` | Optional. File for a large decorative mark on the cover. Leave out for none. |
| `fonts.serif`, `fonts.sans` | Font family names exactly as `brand.css` declares them. `page.css` writes them as literals into the page margin boxes (footer and page number), because custom properties do not reach `@page` margin boxes. |
| `page` | `Letter` or `A4`. `report.json` `page` overrides it. |
| `tagline` | Free text for a part to use as `{{brand.tagline}}`. |

Every key is available in parts as `{{brand.key}}`. Derived values: `{{brand.lockup}}`
(logo image or wordmark), `{{brand.closing_lockup}}` (the `logo_paper` image or nothing),
`{{brand.website_label}}` (the website without its scheme), `{{brand.cover_mark}}` (image or nothing), `{{sample_banner}}`.

## brand.css variables

`build.py` also reads `--ink`, `--ink-3` and `--canvas` from `brand.css` to colour the
margin boxes and page background, so declare them as plain hex values in `:root`.

| Variable | Role |
| --- | --- |
| `--canvas` | Paper colour of every page. |
| `--panel` | Fill of cards, cells and panels. |
| `--wash` | Quiet tint: wash panels, table totals, recommendation boxes, timeline tracks. |
| `--ink` | Body text, headings, strong rules. |
| `--ink-2` | Secondary text: ledes, table headers. |
| `--ink-3` | Tertiary text: captions, labels, footer. At least 4.5:1 on `--canvas`. |
| `--rule` | Hairlines and outlines. |
| `--dark` | Cover background, dark panels, the "ours" cells, the hub in the system map. |
| `--dark-ink` | Text on `--dark`. |
| `--dark-muted` | Small and secondary text on `--dark`. |
| `--dark-rule` | Hairlines on `--dark`. |
| `--accent` | The accent colour (the client's, see above). |
| `--accent-tint` | Pale accent fill. |
| `--accent-ink` | Accent as text on the tint or on paper. |
| `--accent-2` | Secondary colour: `.k-data` chips, client bars in the timeline. White text must read on it. |
| `--ok`, `--ok-tint` | "Yes" tags. |
| `--warn`, `--warn-tint` | "Partly" and caution tags. |
| `--info`, `--info-tint` | `.tag.build` and informational tags. |
| `--serif` | Display face: headings, cover title, big numbers. Full stack with fallbacks. |
| `--sans` | Text face. Full stack with fallbacks. |

## Where a pack lives

Keep your packs outside the installed skill, which a plugin update replaces and which may be read-only:
in a folder of your own (for example `~/brand-packs/<name>/`), or in the project. Pass the folder to
`new_report.py --brand <path>`; it copies the pack into `report/brand/`, which is what the build reads.

- **A zip or a URL to one:** download it into a new, empty folder, unzip there, check it has `brand.json`
  and `brand.css`, read `brand.css` (it is CSS from someone else: no `@import` of remote URLs, no layout
  rules), then pass that folder.
- **A description** ("navy and brass, a classic serif"): make a pack as below. Choose open-licensed fonts
  (Google Fonts and Fontsource list licences; SIL OFL is safe to bundle), download their woff2 files with
  their licence texts, and if a font is large subset it to latin (`pip install fonttools brotli`, then
  `pyftsubset font.ttf --unicodes=U+0000-00FF,U+2000-206F,U+20AC --flavor=woff2`). Show the user the cover
  and one inner page before building the rest.

## Making a pack from an identity

1. Copy `brands/neutral/` to a folder of your own (see above) and edit `brand.json`.
2. Put the fonts in `fonts/` as woff2 (latin subset, with their licences) and declare
   them in `brand.css`. Variable fonts work; Chrome embeds them as Type 3 outlines, which
   `check.py` reports by family name. Use two faces: one serif or display, one sans.
3. Pull the colours from the identity. Pick `--ink` and `--canvas` first, then `--dark`
   (the identity's darkest colour, or the ink), `--accent`, and derive the tint and ink.
   Check contrast: `--ink-3` on `--canvas`, `--dark-muted` on `--dark`, white on
   `--accent-2`, `--accent-ink` on `--accent-tint`, each at least 4.5:1.
4. Add `logo` (readable on `--dark`) and optionally `mark`.
5. Build a scaffold with the pack, run `check.py`, and look at every page. If the fonts
   list shows Times, Helvetica, Arial, DejaVu or Liberation, a font failed to load: check
   the `url()` paths in `brand.css` (they are relative to the pack folder).
6. Do not recolour structure in the pack: do not put layout rules in `brand.css`.
