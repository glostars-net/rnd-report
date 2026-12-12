#!/usr/bin/env python3
"""Generate chart HTML from data, so nobody computes positions by hand.

Usage:
  charts.py chart.json > fragment.html
  or, in Python:  import charts; html = charts.render(spec)

In a report part, write a comment and build.py expands it (path relative to the report dir):
  <!-- chart: charts/order-flow.json -->

A spec is one JSON object with a "kind" (a top-level list is a "strip"):

  fc      {"title", "steps": [{"actor", "title", "text", "if": {"label","text"}}], "note"}
          -> ol.fc. One step per row, the actor chip on the left.
  sysmap  {"people": [{"title","text"}],
           "hub": {"title","sub","parts": [{"title","text"}]},
           "links": [{"dir": "out|both|in", "text", "service": {"name","sub","kind"}}]}
  gantt   {"units": 14, "unit_label": "Day",  (row "label_outside": true|false overrides the automatic choice)
           "rows": [{"name","start","length","label","owner": "us|client"}]}
          start is 1-based; left = (start-1)/units, width = length/units.
  strip   [{"title","text","them"}] or {"steps": [...]}   -> .flow
  stack   {"rows": [{"label", "cells": [{"title","text","ours"}]}]}
  budget  {"columns": ["At launch","Recommended"], "currency": "$", "decimals": 2,
           "rows": [{"service","what","values": [20, 20],"note","est": false}],
           "total_label": "Total each month", "yearly": true, "yearly_label": "Total each year"}
          -> table.num-t with the monthly totals and yearly (x12, rounded) totals computed.
          Keep the line items here (from research/08-prices.md) so every total has one source.

Top-level "actors": {"id": {"label", "kind": "person|site|data|service"}} drives the
.k-* colour classes of fc steps and a .legend of the actors actually used
("legend": false switches the legend off). Text may use <b>, <em>, <i>, <br>, <code>.
Warnings about one-page limits go to stderr.
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

KINDS = ("person", "site", "data", "service")
LIMITS = {"fc": 9, "strip": 5, "sysmap": 9, "gantt": 12}


def warn(message: str) -> None:
    print(f"charts.py: warning: {message}", file=sys.stderr)


def fail(message: str) -> "NoReturn":  # type: ignore[name-defined]  # noqa: F821
    raise ValueError(message)


def esc(value) -> str:
    text = html.escape("" if value is None else str(value), quote=False)
    return re.sub(r"&lt;(/?)(b|strong|em|i|br|code)\s*/?&gt;", lambda m: f"<{m.group(1)}{m.group(2)}>", text)


def need(obj: dict, key: str, where: str):
    if key not in obj:
        fail(f'{where}: missing "{key}"')
    return obj[key]


class Actors:
    def __init__(self, actors: dict | None) -> None:
        self.actors = actors or {}
        self.used: list[str] = []
        for key, a in self.actors.items():
            if a.get("kind") not in KINDS:
                fail(f'actor "{key}": kind must be one of {", ".join(KINDS)}')

    def chip(self, actor: str, where: str) -> str:
        if actor not in self.actors:
            fail(f'{where}: actor "{actor}" is not in "actors"')
        if actor not in self.used:
            self.used.append(actor)
        a = self.actors[actor]
        return f'<span class="who k-{a["kind"]}">{esc(a.get("label", actor))}</span>'

    def legend(self) -> str:
        if not self.used:
            return ""
        seen: list[tuple[str, str]] = []
        for key in self.used:
            a = self.actors[key]
            pair = (a["kind"], a.get("label", key))
            if pair not in seen:
                seen.append(pair)
        spans = "".join(f'<span><i class="k-{k}"></i>{esc(l)}</span>' for k, l in seen)
        return f'<div class="legend">{spans}</div>\n'


def render_fc(spec: dict, actors: Actors) -> str:
    steps = need(spec, "steps", "fc")
    if len(steps) > LIMITS["fc"]:
        warn(f"fc \"{spec.get('title', '')}\" has {len(steps)} steps; more than {LIMITS['fc']} will not sit on one page")
    items = []
    for i, step in enumerate(steps, start=1):
        where = f"fc step {i}"
        chip = actors.chip(need(step, "actor", where), where)
        extra = ""
        if step.get("if"):
            extra = f'<span class="if"><em>{esc(step["if"].get("label", ""))}</em> {esc(step["if"].get("text", ""))}</span>'
        items.append(
            f'  <li>{chip}<span class="what"><b>{esc(need(step, "title", where))}</b>{esc(step.get("text", ""))}{extra}</span></li>'
        )
    out = ""
    if spec.get("title"):
        out += f"<h4>{esc(spec['title'])}</h4>\n"
    out += "@@LEGEND@@" + '<ol class="fc">\n' + "\n".join(items) + "\n</ol>\n"
    if spec.get("note"):
        out += f'<p class="small">{esc(spec["note"])}</p>\n'
    return out


def render_sysmap(spec: dict, actors: Actors) -> str:
    people = need(spec, "people", "sysmap")
    hub = need(spec, "hub", "sysmap")
    links = need(spec, "links", "sysmap")
    if len(links) > LIMITS["sysmap"]:
        warn(f"sysmap has {len(links)} links; more than {LIMITS['sysmap']} will not sit on one page")
    out = ['<div class="sysmap">', '  <div class="people">']
    for p in people:
        out.append(f'    <div class="person"><div class="k-person"><b>{esc(need(p, "title", "sysmap person"))}</b>{esc(p.get("text", ""))}</div><i></i></div>')
    out.append("  </div>")
    out.append('  <div class="hub">')
    out.append(f'    <h4>{esc(need(hub, "title", "sysmap hub"))}</h4>')
    if hub.get("sub"):
        out.append(f'    <p class="hub-sub">{esc(hub["sub"])}</p>')
    for part in hub.get("parts", []):
        out.append(f'    <div class="part"><b>{esc(need(part, "title", "sysmap hub part"))}</b>{esc(part.get("text", ""))}</div>')
    out.append("  </div>")
    out.append('  <div class="links">')
    for link in links:
        direction = link.get("dir", "out")
        if direction not in ("out", "both", "in"):
            fail(f'sysmap link dir must be out, both or in, got "{direction}"')
        cls = "" if direction == "out" else f" {direction}"
        svc = need(link, "service", "sysmap link")
        kind = svc.get("kind", "service")
        if kind not in KINDS:
            fail(f'sysmap service kind must be one of {", ".join(KINDS)}')
        out.append(
            f'    <div class="link"><div class="wire{cls}"><span>{esc(link.get("text", ""))}</span></div>'
            f'<div class="svc k-{kind}"><b>{esc(need(svc, "name", "sysmap service"))}</b>{esc(svc.get("sub", ""))}</div></div>'
        )
    out.append("  </div>\n</div>")
    return "\n".join(out) + "\n"


def pct(value: float) -> str:
    return f"{round(value * 100, 2):g}%"


def render_gantt(spec: dict, actors: Actors) -> str:
    units = int(need(spec, "units", "gantt"))
    label = spec.get("unit_label", "Day")
    rows = need(spec, "rows", "gantt")
    if len(rows) > LIMITS["gantt"]:
        warn(f"gantt has {len(rows)} rows; more than {LIMITS['gantt']} will not sit on one page")
    ticks = "".join(f"<span>{i}</span>" for i in range(1, units + 1))
    out = ['<div class="phases">']
    out.append(f'  <div class="phase"><div class="name">{esc(label)}</div><div class="track ruler" style="--units:{units}">{ticks}</div></div>')
    for i, row in enumerate(rows, start=1):
        where = f"gantt row {i}"
        start, length = float(need(row, "start", where)), float(need(row, "length", where))
        if start < 1 or start - 1 + length > units + 1e-9:
            warn(f'{where} "{row.get("name", "")}" runs outside 1..{units}')
        owner = row.get("owner", "us")
        if owner not in ("us", "client"):
            fail(f'{where}: owner must be "us" or "client"')
        alt = " alt" if owner == "client" else ""
        text = str(row.get("label", ""))
        name = esc(need(row, "name", where))
        left, width = (start - 1) / units, length / units
        # A track is about 145 mm wide; 7.2 pt text runs about 1.3 mm a character.
        outside = text and row.get("label_outside", width * 145 < len(text) * 1.3 + 4)
        if outside:
            if left + width > 0.7:
                place = f"right:calc({pct(1 - left)} + 2mm)"
            else:
                place = f"left:calc({pct(left + width)} + 2mm)"
            label = f'<span class="bar-label" style="{place}">{esc(text)}</span>'
            inner = ""
        else:
            label, inner = "", esc(text)
        out.append(
            f'  <div class="phase"><div class="name">{name}</div><div class="track">'
            f'<div class="bar{alt}" style="left:{pct(left)};width:{pct(width)}">{inner}</div>{label}</div></div>'
        )
    out.append("</div>")
    if spec.get("note"):
        out.append(f'<p class="small">{esc(spec["note"])}</p>')
    return "\n".join(out) + "\n"


def render_strip(spec, actors: Actors) -> str:
    steps = spec if isinstance(spec, list) else need(spec, "steps", "strip")
    if len(steps) > LIMITS["strip"]:
        warn(f"strip has {len(steps)} steps; more than {LIMITS['strip']} will not fit across the page")
    out = ['<div class="flow">']
    for i, s in enumerate(steps, start=1):
        them = " them" if s.get("them") else ""
        out.append(f'  <div class="step{them}"><b>{esc(need(s, "title", f"strip step {i}"))}</b>{esc(s.get("text", ""))}</div>')
    out.append("</div>")
    return "\n".join(out) + "\n"


def render_stack(spec: dict, actors: Actors) -> str:
    out = ['<div class="stack">']
    for i, row in enumerate(need(spec, "rows", "stack"), start=1):
        out.append(f'  <div class="row">\n    <div class="label">{esc(need(row, "label", f"stack row {i}"))}</div>\n    <div class="cells">')
        for cell in need(row, "cells", f"stack row {i}"):
            ours = " ours" if cell.get("ours") else ""
            out.append(f'      <div class="cell{ours}"><b>{esc(need(cell, "title", f"stack row {i} cell"))}</b><span>{esc(cell.get("text", ""))}</span></div>')
        out.append("    </div>\n  </div>")
    out.append("</div>")
    return "\n".join(out) + "\n"


def money(value: float, symbol: str, decimals: int) -> str:
    return f"{symbol}{value:,.{decimals}f}"


def render_budget(spec: dict, actors: Actors) -> str:
    """A cost table whose totals are computed, never typed: the one source for every figure."""
    columns = need(spec, "columns", "budget")
    rows = need(spec, "rows", "budget")
    symbol = spec.get("currency", "$")
    decimals = int(spec.get("decimals", 2))
    head = "".join(f'<th class="r">{esc(c)}</th>' for c in columns)
    out = ['<table class="compact num-t budget">',
           f'<thead><tr><th>{esc(spec.get("service_label", "Service"))}</th>'
           f'<th>{esc(spec.get("what_label", "What it is for"))}</th>{head}</tr></thead><tbody>']
    totals = [0.0] * len(columns)
    for row in rows:
        values = need(row, "values", "budget row")
        if len(values) != len(columns):
            fail(f'budget row "{row.get("service", "?")}" has {len(values)} values for {len(columns)} columns')
        cells = []
        for i, v in enumerate(values):
            totals[i] += float(v)
            mark = " est." if row.get("est") else ""
            cells.append(f'<td class="r">{money(float(v), symbol, decimals)}{mark}</td>')
        note = f'<span class="small">{row["note"]}</span>' if row.get("note") else ""
        out.append(f'<tr><td class="rowhead">{esc(row.get("service", ""))}</td><td>{row.get("what", "")}{note}</td>{"".join(cells)}</tr>')
    label = esc(spec.get("total_label", "Total each month"))
    out.append(f'<tr class="total"><td>{label}</td><td></td>' + "".join(
        f'<td class="r">{money(t, symbol, decimals)}</td>' for t in totals) + "</tr>")
    if spec.get("yearly", True):
        ylabel = esc(spec.get("yearly_label", "Total each year"))
        out.append(f'<tr class="total"><td>{ylabel}</td><td></td>' + "".join(
            f'<td class="r">{money(round(t * 12), symbol, 0)}</td>' for t in totals) + "</tr>")
    out.append("</tbody></table>")
    if spec.get("print_totals"):
        warn("budget totals: " + ", ".join(f"{c} {money(t, symbol, decimals)}" for c, t in zip(columns, totals)))
    return "\n".join(out)


RENDERERS = {"fc": render_fc, "sysmap": render_sysmap, "gantt": render_gantt, "strip": render_strip, "stack": render_stack, "budget": render_budget}


def render(spec) -> str:
    if isinstance(spec, list):
        spec = {"kind": "strip", "steps": spec}
    if not isinstance(spec, dict):
        fail("a chart spec must be a JSON object or, for a strip, a list")
    kind = spec.get("kind")
    if kind not in RENDERERS:
        fail(f'"kind" must be one of {", ".join(RENDERERS)}; got {kind!r}')
    actors = Actors(spec.get("actors"))
    body = RENDERERS[kind](spec, actors)
    legend = actors.legend() if spec.get("legend", True) else ""
    return body.replace("@@LEGEND@@", legend)


def render_file(path: Path) -> str:
    try:
        spec = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"chart file not found: {path}")
    except json.JSONDecodeError as exc:
        fail(f"{path} is not valid JSON: {exc}")
    try:
        return render(spec)
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from None


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) == 2 else 2
    try:
        sys.stdout.write(render_file(Path(sys.argv[1])))
    except ValueError as exc:
        print(f"charts.py: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
