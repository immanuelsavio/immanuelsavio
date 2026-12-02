#!/usr/bin/env python3
"""Draw assets/training-run.svg, the career chart at the top of README.md.

Standard library only. Run from anywhere:

    python3 tools/make_svgs.py

The chart counts milestones since 2016, cumulatively, like an eval metric
logged over a long training run. Below the axis, two lanes show school and
work. Everything drawn lives in FACTS below. To update the profile, add a
milestone and run the script again. The output is deterministic, so an
unchanged FACTS gives a byte-identical SVG.

GitHub serves README images through its camo proxy as <img>, so the SVG uses
no scripts, no external fonts and no <foreignObject>. Each dot and lane bar
carries a <title>: hovering shows it when the SVG is opened on its own (click
the chart on GitHub), though not inside the README itself.
"""

import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# milestone kinds
EVENT = "event"      # labeled on the chart; the text is the label
NOTE = "note"        # counted and hoverable, not labeled
SHIPPED = "shipped"  # this year's shipped systems: lime dots
AWARD = "award"      # gold star

FACTS = {
    "as_of": (2026, 12),  # year, month: the right edge of the chart
    "start": 2016,
    "site": "immanuelsavio.com",
    # (fractional year, text, kind). Where only the year is known, the month
    # is approximate; the chart only needs the order and the count.
    "milestones": [
        (2016.5, "Fourier transforms", EVENT),
        (2017.45, "CCNA certification", NOTE),
        (2017.6, "vice president, ACCESS (CS students' society, 400+ students)", NOTE),
        (2017.7, "PARAM supercomputer", EVENT),
        (2017.95, "chair, IEEE student branch at SMIT", NOTE),
        (2018.35, "MATLAB days", EVENT),
        (2018.4, "deep learning for plant species recognition", NOTE),
        (2018.8, "lead backend engineer, Untap'd", NOTE),
        (2018.92, "paper: underground mine atmosphere", NOTE),
        (2018.95, "research intern, NIT Rourkela: EEG drowsiness detection, 97.35% accuracy", NOTE),
        (2019.15, "3D quantum networks", EVENT),
        (2019.38, "research intern, ISI Kolkata: distributed deep learning, 20% faster", NOTE),
        (2019.5, "Google Foobar challenge, all 5 levels", NOTE),
        (2019.55, "self-organizing quantum networks", EVENT),
        (2019.58, "paper: genetic algorithms (175 citations)", NOTE),
        (2019.78, "paper: cloud-based disease detection", NOTE),
        (2019.9, "SAR image analysis", EVENT),
        (2019.95, "paper: IoT water management", NOTE),
        (2020.0, "Dell Technologies: R&D software development with ML", NOTE),
        (2020.3, "B.Tech Computer Science, cum laude", NOTE),
        (2020.5, "full-time offer from Dell", NOTE),
        (2020.6, "Dell: contract fraud detection, 40% fewer false positives", NOTE),
        (2020.8, "Dell: proactive monitoring, 23% fewer failed invoice incidents", NOTE),
        (2021.05, "paper: evolutionary algorithms for the TSP", NOTE),
        (2021.4, "patent application filed: intrusion detection using ML", NOTE),
        (2021.62, "MS Data Science, Indiana University", NOTE),
        (2021.64, "associate instructor, informatics capstone: 8 teams, 32 students", NOTE),
        (2022.42, "Grainger internship: prediction accuracy 52% to 78%", NOTE),
        (2022.67, "full-time offer from Grainger", NOTE),
        (2022.72, "graduate research assistant, IU Computer Vision Lab", NOTE),
        (2022.95, "MS graduated, cum laude", NOTE),
        (2023.08, "Applied ML Scientist, Grainger", NOTE),
        (2023.87, "post: AI Guardians", NOTE),
        (2024.2, "patent application US20240095774A1 published", NOTE),
        (2024.4, "speaker and judge, Galgotias International Hackathon", NOTE),
        (2024.62, "panelist: computer vision and generative AI, Ai4 2024", NOTE),
        (2025.37, "patent US12301589B2 granted", NOTE),
        (2025.6, "promoted to Sr. Applied ML Scientist", NOTE),
        (2025.79, "post: What is TOON?", NOTE),
        (2025.88, "launched immanuelsavio.com", NOTE),
        (2026.04, "shipped: graph-RAG assistant, 96% source hit rate", SHIPPED),
        (2026.1, "SMIT CSE alumni spotlight", NOTE),
        (2026.13, "judge, SpartaHack 11 (350+ students, 99 projects)", NOTE),
        (2026.45, "open source: context handoff PR for FreeLLMAPI", NOTE),
        (2026.46, "shipped: branch recommendations pilot, +13% add-ons", SHIPPED),
        (2026.54, "shipped: text-to-SQL assistant", SHIPPED),
        (2026.6, "shipped: RAG and text-to-SQL chatbot template", SHIPPED),
        (2026.63, "shipped: base-image migration CLI", SHIPPED),
        (2026.7, "built Spaces: a VS Code prototype for many projects in one frame", NOTE),
        (2026.73, "post: Do You Need a Generative LLM for Every AI Decision?", NOTE),
        (2026.79, "shipped: branch recommendations rebuild, 61% to 78%", SHIPPED),
        (2026.85, "Virtual Ops lead, Grainger Analytics Fair 2026", NOTE),
        (2026.87, "internal hackathon, 1st place", AWARD),
    ],
    # lanes under the axis: (start, end or None for now, bar text, style, hover text)
    "lanes": [
        ("edu", [
            (2016.6, 2020.3, "B.Tech CS", "edu", "B.Tech Computer Science, Sikkim Manipal University"),
            (2021.62, 2022.95, "MS · Indiana", "crimson", "MS Data Science, Indiana University Bloomington"),
        ]),
        ("work", [
            (2020.0, 2021.55, "Dell · R&D + ML", "work", "Dell Technologies: R&D software development with ML"),
            (2022.42, 2022.67, "", "intern", "Grainger internship, June to August 2022"),
            (2023.08, 2025.6, "Applied ML Scientist", "work", "Applied ML Scientist, Grainger"),
            (2025.6, None, "Sr. Scientist", "senior", "Sr. Applied ML Scientist, Grainger"),
        ]),
    ],
    # career moves marked under the work lane: (year, text, shape, color)
    "moves": [(2022.67, "intern → full-time offer", "ribbon", "warm"), (2025.6, "promoted", "arrow", "lime")],
}

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
MONO_W = 0.602  # advance width of one monospace glyph, as a share of font size

BG, GRID, INK, MUTED = "#0e1116", "#222a35", "#e6edf3", "#8b949e"
LIME, CYAN, WARM, GOLD, CRIMSON = "#b4f45a", "#79c0ff", "#ffb366", "#f2cc60", "#dc143c"
LANE_STYLE = {  # fill, text
    "edu": ("#30363d", INK),
    "crimson": (CRIMSON, "#ffffff"),
    "work": (CYAN, BG),
    "intern": (WARM, BG),
    "senior": (LIME, BG),
}


def svg(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>{body}</svg>\n"
    )


def t(x, y, s, size=14.0, fill="#000", family=MONO, weight=400, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>'
    )


def hover(title, inner):
    return f"<g><title>{escape(title)}</title>{inner}</g>"


def star(cx, cy, r_out=6.5, r_in=2.8, fill=GOLD):
    pts = []
    for k in range(10):
        r = r_out if k % 2 == 0 else r_in
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def training_run():
    W, H = 840, 410
    x0, x1, y0, y1 = 64, 806, 96, 286
    year, month = FACTS["as_of"]
    t0, t1 = float(FACTS["start"]), year + (month - 0.6) / 12
    ms = sorted(FACTS["milestones"])
    total = len(ms)
    vmax = max(10, math.ceil((total + 12) / 10) * 10)  # headroom for the labels
    fs = 11  # label font size

    def X(yr):
        return x0 + (yr - t0) / (t1 - t0) * (x1 - x0)

    def Y(c):
        return y1 - c / vmax * (y1 - y0)

    b = [f'<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>',
         '<defs><linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{LIME}" stop-opacity=".26"/>'
         f'<stop offset="1" stop-color="{LIME}" stop-opacity="0"/></linearGradient></defs>']
    # header
    b.append(t(26, 36, "manny / applied-ml", 15, INK, MONO, 700))
    b.append(f'<circle cx="{26 + 19*15*MONO_W + 16:.0f}" cy="31" r="4.5" fill="{LIME}"><animate attributeName="opacity" '
             'values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    b.append(t(26 + 19 * 15 * MONO_W + 26, 36, "running", 13, LIME, MONO))
    b.append(t(W - 26, 36, f"eval/milestones · {int(t0)} → now", 12.5, MUTED, MONO, 400, "end"))
    b.append(f'<line x1="26" y1="50" x2="{W-26}" y2="50" stroke="{GRID}"/>')

    # grid + axes
    for yr in range(int(t0), year + 1):
        b.append(f'<line x1="{X(yr):.1f}" y1="{y0}" x2="{X(yr):.1f}" y2="{y1}" stroke="{GRID}" stroke-opacity=".6"/>')
        b.append(t(X(yr), y1 + 16, str(yr), 11, MUTED, MONO, 400, "middle"))
    for c in range(10, vmax + 1, 10):
        b.append(f'<line x1="{x0}" y1="{Y(c):.1f}" x2="{x1}" y2="{Y(c):.1f}" stroke="{GRID}" stroke-dasharray="2 4"/>')
        b.append(t(x0 - 8, Y(c) + 4, c, 11, MUTED, MONO, 400, "end"))
    b.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{GRID}"/>')
    b.append(t(26, (y0 + y1) / 2, "milestones", 12, MUTED, MONO, 400, "middle",
               f'transform="rotate(-90 26 {(y0 + y1) / 2})"'))

    # this year: a shaded band and one label
    bx = X(year)
    shipped = sum(1 for _, _, kind in ms if kind == SHIPPED)
    b.append(f'<rect x="{bx:.1f}" y="84" width="{x1 - bx:.1f}" height="{y1 - 84}" fill="{LIME}" fill-opacity=".07"/>')
    b.append(f'<line x1="{bx:.1f}" y1="84" x2="{x1}" y2="84" stroke="{LIME}" stroke-opacity=".6"/>')
    b.append(t(x1, 74, f"{year}: {shipped} shipped · hackathon 1st", 11.5, LIME, MONO, 700, "end"))

    # the cumulative count as a staircase, with a soft fill under it
    d = [f"M{X(t0):.1f} {Y(0):.1f}"]
    for i, (yr, _, _) in enumerate(ms, 1):
        d.append(f"H{X(yr):.1f}V{Y(i):.1f}")
    d.append(f"H{X(t1):.1f}")
    step = "".join(d)
    b.append(f'<path d="{step}V{y1}Z" fill="url(#fill)"/>')
    b.append(f'<path d="{step}" fill="none" stroke="{LIME}" stroke-width="2.2"/>')

    # event labels cascade down-right through the empty top-left, one row each,
    # so no leader line crosses a label
    events = [(yr, i, text) for i, (yr, text, kind) in enumerate(ms, 1) if kind == EVENT]
    for k, (yr, i, text) in enumerate(events):
        px, py, ly = X(yr), Y(i), 110 + 15 * k
        b.append(f'<line x1="{px:.1f}" y1="{py - 5:.1f}" x2="{px:.1f}" y2="{ly - 3}" stroke="#5a636e" stroke-dasharray="1 3"/>')
        b.append(t(px + 6, ly, text, fs, INK, MONO))

    # a dot per milestone, each with hover text and a larger invisible target
    for i, (yr, text, kind) in enumerate(ms, 1):
        cx, cy = X(yr), Y(i)
        if kind == EVENT:
            mark = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="{BG}" stroke="{INK}" stroke-width="2"/>'
        elif kind == SHIPPED:
            mark = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.5" fill="{LIME}"/>'
        elif kind == AWARD:
            mark = star(cx, cy)
        else:
            mark = ""  # counted in the staircase, hover only
        target = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8" fill="#000" fill-opacity="0"/>'
        b.append(hover(f"{int(yr)} · {text}", mark + target))

    ex, ey = X(t1), Y(total)
    b.append(t(ex - 14, ey - 14, "no plateau yet", 12, LIME, MONO, 700, "end"))

    # lanes under the axis: school, then work
    lane_h, lane_y = 16, y1 + 26
    for k, (name, bars) in enumerate(FACTS["lanes"]):
        top = lane_y + k * (lane_h + 6)
        b.append(t(x0 - 8, top + 12, name, 11, MUTED, MONO, 400, "end"))
        for a, z, text, style, desc in bars:
            fill, ink = LANE_STYLE[style]
            xa, xz = X(a) + 0.75, X(z if z is not None else t1) - 0.75
            span = f"{int(a)}–{int(z) if z is not None else 'now'}"
            bar = f'<rect x="{xa:.1f}" y="{top}" width="{xz - xa:.1f}" height="{lane_h}" rx="{lane_h / 2}" fill="{fill}"/>'
            if text and len(text) * 10.5 * MONO_W <= xz - xa - 6:
                bar += t((xa + xz) / 2, top + 12, text, 10.5, ink, MONO, 700, "middle")
            b.append(hover(f"{span} · {desc}", bar))

    # career moves under the work lane: a ribbon for the offer, an arrow for the promotion
    work_bottom = lane_y + (lane_h + 6) + lane_h
    cy = work_bottom + 14
    colors = {"warm": WARM, "lime": LIME}
    for myr, mtext, shape, color in FACTS["moves"]:
        mx, col = X(myr), colors[color]
        b.append(f'<line x1="{mx:.1f}" y1="{work_bottom + 1}" x2="{mx:.1f}" y2="{cy - 6}" stroke="{col}"/>')
        if shape == "ribbon":
            b.append(f'<polygon points="{mx-5:.1f},{cy+2} {mx-8:.1f},{cy+13} {mx-2:.1f},{cy+9}" fill="{col}"/>')
            b.append(f'<polygon points="{mx+5:.1f},{cy+2} {mx+8:.1f},{cy+13} {mx+2:.1f},{cy+9}" fill="{col}"/>')
            b.append(f'<circle cx="{mx:.1f}" cy="{cy}" r="6" fill="{col}"/>')
            b.append(f'<circle cx="{mx:.1f}" cy="{cy}" r="2.5" fill="{BG}"/>')
        else:
            b.append(f'<polygon points="{mx:.1f},{cy-6} {mx+6:.1f},{cy+4} {mx-6:.1f},{cy+4}" fill="{col}"/>')
        b.append(t(mx + 12, cy + 4, mtext, fs, col, MONO, 700))

    # legend
    ly = H - 14
    b.append(f'<line x1="26" y1="{ly-4}" x2="46" y2="{ly-4}" stroke="{LIME}" stroke-width="2.4"/>')
    b.append(t(52, ly, "milestones, cumulative", 11, MUTED, MONO))
    b.append(f'<circle cx="224" cy="{ly-4}" r="4" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
    b.append(t(234, ly, "early research", 11, MUTED, MONO))
    b.append(f'<circle cx="352" cy="{ly-4}" r="3.5" fill="{LIME}"/>')
    b.append(t(362, ly, f"shipped in {year}", 11, MUTED, MONO))
    b.append(star(486, ly - 4, 5.5, 2.4))
    b.append(t(496, ly, "hackathon win", 11, MUTED, MONO))
    b.append(t(W - 26, ly, FACTS["site"], 11, CYAN, MONO, 400, "end"))
    return svg(W, H, "".join(b), f"Career milestones since {int(t0)}, counted cumulatively: {total} so far")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "training-run.svg"
    text = training_run()
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path} ({len(text):,} bytes)")


if __name__ == "__main__":
    main()
