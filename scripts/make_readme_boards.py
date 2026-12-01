#!/usr/bin/env python3
"""Draw the README boards: assets/hero.svg, pieces.svg, limits.svg.

GitHub shows each file through an img tag, so motion is CSS and SMIL inside
the SVG. The static drawing is the figure. Animation only brings the active
part forward, and it stops under prefers-reduced-motion.

Numbers are the ones already printed in the README or stored in results/.
Nothing new is claimed.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

PAPER = "#07090f"
PANEL = "#0c121b"
LINE = "#243246"
INK = "#f4f1ea"
MUTED = "#93a0b0"
DIM = "#66778a"
STEEL = "#7f93a3"
MEMBER = "#c5d0d8"
HOT = "#9fd8dc"
HOT_SOFT = "#d8f7f6"
SAND = "#d2c0a0"
SANS = '"Segoe UI", Helvetica, Arial, sans-serif'
SERIF = 'Georgia, Palatino, "Times New Roman", serif'
MONO = '"Segoe UI Mono", ui-monospace, Consolas, monospace'

LOCKED = (
    "nano-wma-pavement-carbon",
    "15.0",
    "19.3",
    "4.41",
    "3.25",
    "26.5",
    "10.0",
    "5.6",
    "-6.8 to -10.5",
    "14 to 43",
    "0.83",
    "0.172",
    "-46.5",
    "prefers-reduced-motion",
)

HYPE = (
    "passionate",
    "cutting-edge",
    "groundbreaking",
    "delve",
    "optimized",
    "showcase",
)

BOXES: list[tuple[float, float, float, float, str]] = []
BLOCKS: list[tuple[float, float, float, float, str]] = []


def reset_layout() -> None:
    BOXES.clear()
    BLOCKS.clear()


def width_of(body: str, size: float, kind: str) -> float:
    factor = {"mono": 0.62, "serif": 0.52, "sans": 0.50}[kind]
    return len(body) * size * factor


def text(
    x: float,
    y: float,
    body: str,
    cls: str,
    size: float,
    kind: str,
    anchor: str = "start",
    fill: str | None = None,
) -> str:
    wide = width_of(body, size, kind)
    if anchor == "middle":
        x0 = x - wide / 2
    elif anchor == "end":
        x0 = x - wide
    else:
        x0 = x
    BOXES.append((x0, y - size, x0 + wide, y + 3, body))
    extra = f' fill="{fill}"' if fill else ""
    anchor_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}"{anchor_attr}{extra}>{body}</text>'


def block(x0: float, y0: float, x1: float, y1: float, name: str) -> None:
    BLOCKS.append((x0, y0, x1, y1, name))


def overlaps() -> list[str]:
    found = []
    for i, item in enumerate(BOXES):
        for other in BOXES[i + 1 :]:
            if item[0] < other[2] - 1 and other[0] < item[2] - 1 and item[1] < other[3] - 1 and other[1] < item[3] - 1:
                found.append(f"text '{item[4]}' meets '{other[4]}'")
        for wall in BLOCKS:
            if item[0] < wall[2] - 1 and wall[0] < item[2] - 1 and item[1] < wall[3] - 1 and wall[1] < item[3] - 1:
                found.append(f"text '{item[4]}' meets {wall[4]}")
    return found


def assert_clear(name: str) -> None:
    hits = overlaps()
    reset_layout()
    if hits:
        raise SystemExit(name + "\n" + "\n".join(hits[:20]))


def style() -> str:
    return f'''
    .eye {{ fill: {DIM}; font-family: {MONO}; font-size: 12px; letter-spacing: 2.4px; }}
    .name {{ fill: {INK}; font-family: {SERIF}; font-size: 26px; }}
    .sentence {{ fill: {MUTED}; font-family: {SANS}; font-size: 15px; }}
    .result {{ fill: {INK}; font-family: {SERIF}; font-size: 18px; }}
    .stat {{ fill: {INK}; font-family: {SERIF}; font-size: 28px; }}
    .title {{ fill: {INK}; font-family: {SERIF}; font-size: 22px; }}
    .note {{ fill: {MUTED}; font-family: {MONO}; font-size: 12px; }}
    .sandnote {{ fill: {SAND}; font-family: {SERIF}; font-size: 16px; }}
    .label {{ fill: {DIM}; font-family: {MONO}; font-size: 12px; letter-spacing: 1.1px; }}
    .index {{ fill: {DIM}; font-family: {MONO}; font-size: 12px; letter-spacing: 1.6px; }}
    .steel {{ fill: none; stroke: {STEEL}; stroke-width: 1.2; stroke-linejoin: round; }}
    .member {{ fill: none; stroke: {MEMBER}; stroke-width: 1.6; stroke-linejoin: round; }}
    .fillayer {{ fill: #101820; stroke: {STEEL}; stroke-width: 1; }}
    .ridge {{ fill: none; stroke: {HOT}; stroke-width: 1.7; stroke-linecap: round; stroke-dasharray: 18 210; animation: glide 4.8s linear infinite; }}
    .bead {{ fill: {HOT_SOFT}; }}
    .halo {{ fill: {HOT}; opacity: 0.28; }}
    .live {{ fill: {HOT}; animation: blink 2.8s ease-in-out infinite; }}
    .scan {{ fill: {HOT_SOFT}; opacity: 0.20; }}
    .sandline {{ fill: none; stroke: {SAND}; stroke-width: 1.4; stroke-linecap: round; }}
    .sandmove {{ fill: none; stroke: {SAND}; stroke-width: 1.6; stroke-linecap: round; stroke-dasharray: 10 90; animation: glide 7s linear infinite; }}
    .bar {{ fill: {STEEL}; }}
    @keyframes glide {{ to {{ stroke-dashoffset: -166; }} }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.25; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .ridge, .live, .scan, .sandmove {{ animation: none; }}
      .mover {{ display: none; }}
    }}'''


def chrome(width: int, height: int) -> str:
    return f'''
    <g clip-path="url(#board)">
    <rect width="{width}" height="{height}" fill="{PAPER}"/>
    <rect width="{width}" height="{height}" fill="url(#grid)"/>
    <path d="M28 28 H72 M28 28 V72 M{width - 28} 28 H{width - 72} M{width - 28} 28 V72 M28 {height - 28} H72 M28 {height - 28} V{height - 72} M{width - 28} {height - 28} H{width - 72} M{width - 28} {height - 28} V{height - 72}" fill="none" stroke="#314458" stroke-width="1"/>'''


def defs(width: int, height: int) -> str:
    return f'''<defs>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0 H0 V24" fill="none" stroke="#121a26" stroke-width="1"/>
    </pattern>
    <clipPath id="board"><rect width="{width}" height="{height}" rx="22"/></clipPath>
  </defs>'''


def section() -> tuple[str, str]:
    bands = [
        (148, 196, "asphalt"),
        (204, 252, "base"),
        (260, 308, "subbase"),
        (316, 390, "subgrade"),
    ]
    parts = []
    for y0, y1, name in bands:
        parts.append(f'<rect class="fillayer" x="640" y="{y0}" width="250" height="{y1 - y0}"/>')
        block(640, y0, 890, y1, name)
    fibre = "M648 196 H882"
    parts.append(f'<path id="fibre" d="{fibre}" class="ridge"/>')
    for x in (720, 810):
        parts.append(f'<rect x="{x}" y="128" width="36" height="14" fill="none" stroke="{MEMBER}" stroke-width="1.4"/>')
    block(720, 128, 846, 142, "wheels")
    return "\n      ".join(parts), fibre


def hero() -> str:
    reset_layout()
    width, height = 1200, 500
    drawing, _fibre = section()
    left = "\n      ".join(
        [
            text(48, 124, "nano-wma-pavement-carbon", "name", 26, "serif"),
            text(48, 176, "Nanosilica warm mix against hot mix,", "sentence", 15, "sans"),
            text(48, 198, "on one lane-kilometre.", "sentence", 15, "sans"),
            text(48, 262, "Fatigue life 15.0 yr to 19.3 yr.", "result", 18, "serif"),
            text(48, 298, "Annualised carbon 4.41 to 3.25 t.", "result", 18, "serif"),
            text(48, 334, "A reduction of 26.5 percent.", "result", 18, "serif"),
        ]
    )
    labels = "\n      ".join(
        [
            text(908, 178, "asphalt 120 mm", "label", 12, "mono"),
            text(908, 234, "base 350 mm", "label", 12, "mono"),
            text(908, 290, "subbase 300 mm", "label", 12, "mono"),
            text(908, 358, "subgrade to 6 m", "label", 12, "mono"),
            text(783, 104, "dual wheel", "label", 12, "mono", anchor="middle"),
        ]
    )
    assert_clear("hero")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {width} {height}" role="img">
  <title>nano-wma-pavement-carbon. Fatigue life 15.0 yr to 19.3 yr. Annualised carbon 4.41 to 3.25 t. A reduction of 26.5 percent.</title>
  <desc>The section is 120 mm of asphalt on base, subbase and subgrade, under a dual wheel. The moving line is the bottom of the asphalt. Service life is fatigue-governed.</desc>
  {defs(width, height)}
  <style>{style()}</style>
  {chrome(width, height)}
    <circle class="live" cx="48" cy="68" r="3.4"/>
    <text class="eye" x="62" y="72">PAVEMENT</text>
    {left}
    <g>
      <rect x="548" y="24" width="620" height="452" rx="16" fill="{PANEL}"/>
      <rect class="scan mover" x="548" y="40" width="620" height="1.4">
        <animate attributeName="y" values="40;460;40" dur="9s" repeatCount="indefinite"/>
      </rect>
      <text class="eye" x="572" y="56">SECTION</text>
      {drawing}
      <circle class="halo mover" r="7" cy="196">
        <animate attributeName="cx" values="660;660;870;870;660" keyTimes="0;0.35;0.5;0.85;1" dur="7s" repeatCount="indefinite"/>
      </circle>
      <circle class="bead mover" r="3.1" cy="196">
        <animate attributeName="cx" values="660;660;870;870;660" keyTimes="0;0.35;0.5;0.85;1" dur="7s" repeatCount="indefinite"/>
      </circle>
      {labels}
    </g>
  </g>
  <rect x="548.5" y="24.5" width="619" height="451" rx="16" fill="none" stroke="{LINE}"/>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="22" fill="none" stroke="{LINE}"/>
</svg>
'''


def life_bars() -> str:
    specs = (("HMA", 15.0, "15.0 yr"), ("N-WMA", 19.3, "19.3 yr"))
    scale = 100 / 19.3
    parts = []
    for i, (label, value, printed) in enumerate(specs):
        y = 176 + i * 44
        length = value * scale
        parts.append(text(18, y + 12, label, "label", 12, "mono"))
        parts.append(f'<rect class="bar" x="72" y="{y:.0f}" width="{length:.1f}" height="16" rx="2"/>')
        parts.append(text(180, y + 12, printed, "note", 12, "mono"))
        block(72, y, 72 + length, y + 16, label)
    parts.append(
        '<circle class="bead mover" r="3" cy="184">'
        '<animate attributeName="cy" values="184;184;228;228;184" keyTimes="0;0.35;0.5;0.85;1" dur="5s" repeatCount="indefinite"/>'
        '<animate attributeName="cx" values="120;120;168;168;120" keyTimes="0;0.35;0.5;0.85;1" dur="5s" repeatCount="indefinite"/>'
        "</circle>"
    )
    return "\n      ".join(parts)


def strain_marks() -> str:
    return "\n      ".join(
        [
            text(18, 196, "as built  -3.6 to -5.5%", "note", 12, "mono"),
            text(18, 230, "year 15  -6.8 to -10.5%", "note", 12, "mono"),
            '<path d="M236 192 V226" class="steel"/>',
            '<circle class="bead mover" r="3" cx="236">'
            '<animate attributeName="cy" values="192;192;226;226;192" keyTimes="0;0.4;0.55;0.9;1" dur="5s" repeatCount="indefinite"/>'
            "</circle>",
        ]
    )


def carbon_bars() -> str:
    specs = (("HMA", 4.41), ("N-WMA", 3.25))
    scale = 120 / 4.41
    parts = []
    for i, (label, value) in enumerate(specs):
        y = 176 + i * 44
        length = value * scale
        parts.append(text(18, y + 12, label, "label", 12, "mono"))
        parts.append(f'<rect class="bar" x="78" y="{y:.0f}" width="{length:.1f}" height="16" rx="2"/>')
        parts.append(text(210, y + 12, f"{value:.2f} t", "note", 12, "mono"))
        block(78, y, 78 + length, y + 16, label)
    parts.append(
        '<circle class="bead mover" r="3">'
        '<animate attributeName="cy" values="184;184;228;228;184" keyTimes="0;0.35;0.5;0.85;1" dur="5.4s" repeatCount="indefinite"/>'
        '<animate attributeName="cx" values="130;130;160;160;130" keyTimes="0;0.35;0.5;0.85;1" dur="5.4s" repeatCount="indefinite"/>'
        "</circle>"
    )
    return "\n      ".join(parts)


def spread() -> str:
    block(40, 206, 204, 222, "spread")
    return "\n      ".join(
        [
            text(48, 186, "14%", "label", 12, "mono", anchor="middle"),
            text(196, 186, "43%", "label", 12, "mono", anchor="middle"),
            '<path d="M48 214 H196" class="steel"/>',
            '<circle class="bead mover" r="3.2" cy="214">'
            '<animate attributeName="cx" values="48;48;196;196;48" keyTimes="0;0.35;0.5;0.85;1" dur="6s" repeatCount="indefinite"/>'
            "</circle>",
        ]
    )


def card(i: int, index: str, title: str, stat: str, sub: str, diagram: str, notes: list[tuple[str, str]]) -> str:
    x = 20 + i * 294
    head = "\n      ".join(
        [
            text(18, 36, index, "index", 12, "mono"),
            text(18, 72, title, "title", 22, "serif"),
            text(18, 114, stat, "stat", 28, "serif"),
            text(18, 140, sub, "note", 12, "mono"),
        ]
    )
    body = "\n      ".join(
        text(
            18,
            328 + 28 * k,
            line,
            kind,
            16 if kind == "sandnote" else 12,
            "serif" if kind == "sandnote" else "mono",
            fill=SAND if kind == "sandnote" else None,
        )
        for k, (kind, line) in enumerate(notes)
    )
    block(262, 20, 290, 440, "card edge")
    assert_clear(title)
    return f'''<g transform="translate({x} 56)">
      <rect width="278" height="448" rx="18" fill="{PANEL}" stroke="{LINE}"/>
      {head}
      {diagram}
      {body}
    </g>'''


def pieces() -> str:
    reset_layout()
    width, height = 1200, 528
    cards = "\n    ".join(
        [
            card(0, "01", "Service life", "19.3 yr", "N-WMA, fatigue", life_bars(), [
                ("note", "rut depth 10.0 to 5.6 mm"),
                ("note", "HMA anchored at 15.0 yr"),
                ("sandnote", "the years are illustrations"),
            ]),
            card(1, "02", "Tensile strain", "-10.5%", "largest year-15 drop", strain_marks(), [
                ("note", "bottom of the asphalt"),
                ("note", "twelve months"),
                ("sandnote", "elastic at 10 Hz"),
            ]),
            card(2, "03", "Annualised carbon", "-26.5%", "A1-A3 per lane-km", carbon_bars(), [
                ("note", "production share 0.172"),
                ("note", "per year"),
                ("sandnote", "A1-A3 of the asphalt"),
            ]),
            card(3, "04", "Monte Carlo", "14 to 43%", "5th to 95th", spread(), [
                ("note", "1,500 draws, seed 2026"),
                ("note", "Spearman 0.83 on beta_f"),
                ("sandnote", "not one measured mixture"),
            ]),
        ]
    )
    play = (
        '<circle class="mover" r="3.2" cy="48" fill="#9fd8dc">'
        '<animate attributeName="cx" dur="16s" repeatCount="indefinite" '
        'values="159;159;453;453;747;747;1041;1041;159" '
        'keyTimes="0;0.20;0.26;0.45;0.51;0.70;0.76;0.95;1"/>'
        "</circle>"
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {width} {height}" role="img">
  <title>Four results. Fatigue life 19.3 yr. Year-15 tensile strain down by as much as 10.5 percent. Annualised carbon down 26.5 percent. Monte Carlo 14 to 43 percent.</title>
  <desc>Hot mix is anchored at 15.0 years and a 10.0 mm rut. The nanosilica warm mix rut at year 15 is 5.6 mm. The production share of the carbon reduction is 0.172. Spearman rank correlation of the reduction with beta_f is 0.83.</desc>
  {defs(width, height)}
  <style>{style()}</style>
  {chrome(width, height)}
    <circle class="live" cx="36" cy="36" r="3.2"/>
    <text class="eye" x="48" y="40">FOUR RESULTS</text>
    {play}
    {cards}
  </g>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="22" fill="none" stroke="{LINE}"/>
</svg>
'''


def limits() -> str:
    reset_layout()
    width, height = 1200, 440
    lines = [
        "The asphalt is elastic at an equivalent 10 Hz.",
        "Unbound layers are linear. Interfaces are bonded.",
        "Traffic is one standard axle, with fixed growth.",
        "The moisture law is an assumption.",
        "Transfer functions are not field data.",
        "Absolute lives are illustrations. Ratios travel.",
        "Without the nano benefit the change is -46.5%.",
    ]
    left = "\n      ".join(text(56, 112 + 36 * i, line, "sandnote", 16, "serif") for i, line in enumerate(lines))
    checks = [
        ("01", "run_all.py --selftest", "closed-form check"),
        ("02", "run_all.py --outdir", "writes results/"),
        ("03", "pytest -q", "the headline numbers"),
    ]
    right = "\n      ".join(
        text(800, 128 + 72 * i, f"{index}  {name}", "note", 12, "mono")
        + text(800, 150 + 72 * i, job, "label", 12, "mono")
        for i, (index, name, job) in enumerate(checks)
    )
    assert_clear("limits")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">
  <title>Limits. Absolute lives are illustrations. Without the nano benefit the carbon change is -46.5 percent.</title>
  <desc>The asphalt is elastic at 10 Hz. Unbound layers are linear and interfaces are bonded. The moisture law is an assumption. Transfer functions are not field data.</desc>
  {defs(width, height)}
  <style>{style()}</style>
  {chrome(width, height)}
    <circle class="live" cx="36" cy="36" r="3.2"/>
    <text class="eye" x="48" y="40">LIMITS</text>
    <text class="eye" x="780" y="64">RUN</text>
    <rect x="28" y="80" width="720" height="332" rx="18" fill="{PANEL}" stroke="{LINE}"/>
    <rect x="768" y="80" width="404" height="332" rx="18" fill="{PANEL}" stroke="{LINE}"/>
    <path class="sandline" d="M40 104 V384"/>
    <path class="sandmove mover" d="M40 104 V384"/>
    {left}
    {right}
    <circle class="mover" r="3.2" cx="784" fill="#9fd8dc">
      <animate attributeName="cy" dur="9s" repeatCount="indefinite"
        values="124;124;196;196;268;268;124"
        keyTimes="0;0.24;0.34;0.58;0.68;0.92;1"/>
    </circle>
  </g>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="22" fill="none" stroke="{LINE}"/>
</svg>
'''


def reject(name: str, svg: str) -> None:
    if "\u2014" in svg:
        raise SystemExit(f"{name} contains an em dash")
    lowered = svg.lower()
    for word in HYPE:
        if word in lowered:
            raise SystemExit(f"{name} contains {word}")
    try:
        ET.fromstring(svg)
    except ET.ParseError as exc:
        raise SystemExit(f"{name} is not XML: {exc}") from exc


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    boards = {"hero.svg": hero(), "pieces.svg": pieces(), "limits.svg": limits()}
    joined = "\n".join(boards.values())
    missing = [item for item in LOCKED if item not in joined]
    if missing:
        raise SystemExit("missing locked strings: " + ", ".join(missing))
    for name, svg in boards.items():
        reject(name, svg)
        (ASSETS / name).write_text(svg, encoding="utf-8", newline="\n")
    print("wrote", ", ".join(boards))


if __name__ == "__main__":
    main()
