#!/usr/bin/env python3
"""Draw assets/training-run.svg, the career loss curve at the top of README.md.

Standard library only. Run from anywhere:

    python3 tools/make_svgs.py

Every fact shown in the chart lives in FACTS below. To update the profile, edit
FACTS and run the script again. The output is deterministic, so an unchanged
FACTS gives a byte-identical SVG.

GitHub serves README images through its camo proxy as <img>, so the SVG uses
no scripts, no external fonts and no <foreignObject>. The one animation (the
"running" dot) is plain SMIL.
"""

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

FACTS = {
    "as_of": (2026, 12),  # year, month: the right edge of the chart
    "site": "immanuelsavio.com",
    "promoted": 2025.6,  # Senior, August 2025
    # Shipped this year, as fractional years: graph-RAG assistant (Jan),
    # branch recommendations pilot (Jun), text-to-SQL assistant (Jul),
    # chatbot template and base-image migration CLI (Aug),
    # branch recommendations rebuild (Oct)
    "shipped": [2026.04, 2026.46, 2026.54, 2026.6, 2026.63, 2026.79],
    "award": "hackathon 1st",
}

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
MONO_W = 0.602  # advance width of one monospace glyph, as a share of font size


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


def training_run():
    W, H = 840, 372
    bg, grid, ink, muted, lime, cyan = "#0e1116", "#222a35", "#e6edf3", "#8b949e", "#b4f45a", "#79c0ff"
    x0, x1, y0, y1 = 64, 806, 96, 262
    year, month = FACTS["as_of"]
    t0, t1 = 2018.0, year + (month - 0.6) / 12

    def X(yr):
        return x0 + (yr - t0) / (t1 - t0) * (x1 - x0)

    # a loss curve: exponential decay, a bump at every new domain, seeded noise
    shifts = [(2020.05, 0.28), (2021.65, 0.20), (2023.1, 0.16), (FACTS["promoted"], 0.13), (2026.45, 0.08)]
    rng = random.Random(7)
    pts = []
    n = 260
    for i in range(n):
        yr = t0 + (t1 - t0) * i / (n - 1)
        v = 0.16 + 1.55 * math.exp(-0.43 * (yr - t0))
        for start, size in shifts:
            if yr >= start:
                v += size * math.exp(-(yr - start) * 2.6)
        v += rng.gauss(0, 0.045) * (0.5 + 0.5 * math.exp(-0.2 * (yr - t0)))
        pts.append((yr, v))
    ema, smooth = None, []
    for yr, v in pts:
        ema = v if ema is None else 0.9 * ema + 0.1 * v
        smooth.append((yr, ema))
    vmax, vmin = 1.85, 0.05

    def Y(v):
        return y1 - (v - vmin) / (vmax - vmin) * (y1 - y0)

    def path(series):
        return "M" + " L".join(f"{X(a):.1f} {Y(min(max(v, vmin), vmax)):.1f}" for a, v in series)

    def at(yr):
        return min(smooth, key=lambda p: abs(p[0] - yr))

    b = [f'<rect width="{W}" height="{H}" rx="12" fill="{bg}"/>']
    # header
    b.append(t(26, 36, "manny / applied-ml", 15, ink, MONO, 700))
    b.append(f'<circle cx="{26 + 19*15*MONO_W + 16:.0f}" cy="31" r="4.5" fill="{lime}"><animate attributeName="opacity" '
             'values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    b.append(t(26 + 19 * 15 * MONO_W + 26, 36, "running", 13, lime, MONO))
    b.append(t(W - 26, 36, f"step {int(t0)} → now · smoothing 0.9", 12.5, muted, MONO, 400, "end"))
    b.append(f'<line x1="26" y1="50" x2="{W-26}" y2="50" stroke="{grid}"/>')

    # grid + axes
    for yr in range(int(t0), year + 1):
        b.append(f'<line x1="{X(yr):.1f}" y1="{y0}" x2="{X(yr):.1f}" y2="{y1}" stroke="{grid}"/>')
        b.append(t(X(yr), y1 + 18, str(yr), 11.5, muted, MONO, 400, "middle"))
    for v in (0.5, 1.0, 1.5):
        b.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="{grid}" stroke-dasharray="2 4"/>')
    b.append(t(30, (y0 + y1) / 2, "loss", 12, muted, MONO, 400, "middle",
               f'transform="rotate(-90 30 {(y0 + y1) / 2})"'))

    b.append(f'<path d="{path(pts)}" fill="none" stroke="{lime}" stroke-opacity=".28" stroke-width="1.2"/>')
    b.append(f'<path d="{path(smooth)}" fill="none" stroke="{lime}" stroke-width="2.6" stroke-linejoin="round"/>')

    # this year: a shaded band, a dot per shipped system, one label (too dense to label each)
    bx = X(year)
    b.append(f'<rect x="{bx:.1f}" y="84" width="{x1 - bx:.1f}" height="{y1 - 84}" fill="{lime}" fill-opacity=".07"/>')
    b.append(f'<line x1="{bx:.1f}" y1="84" x2="{x1}" y2="84" stroke="{lime}" stroke-opacity=".6"/>')
    b.append(t(x1, 74, f'{year}: {len(FACTS["shipped"])} shipped · {FACTS["award"]}', 11.5, lime, MONO, 700, "end"))

    # checkpoints: label band above the plot (up=True) or below the axis
    marks = [
        (2018.35, "MATLAB days", True),
        (2019.5, "GA paper · 175 cites", False),
        (2020.15, "Dell: fraud FPs −40%", True),
        (2021.9, "MS @ IU, CV lab", False),
        (2023.2, "Grainger RecSys", True),
        (FACTS["promoted"] + 0.05, "promoted: senior", False),
    ]
    for yr, label, up in marks:
        px, pv = X(at(yr)[0]), Y(at(yr)[1])
        ly = 74 if up else y1 + 46
        b.append(f'<line x1="{px:.1f}" y1="{pv:.1f}" x2="{px:.1f}" y2="{ly + (6 if up else -16)}" '
                 f'stroke="{muted}" stroke-dasharray="2 3"/>')
        b.append(f'<circle cx="{px:.1f}" cy="{pv:.1f}" r="4.5" fill="{bg}" stroke="{ink}" stroke-width="2"/>')
        b.append(t(px, ly, label, 11.5, ink, MONO, 400, "middle"))

    for yr in FACTS["shipped"]:
        b.append(f'<circle cx="{X(at(yr)[0]):.1f}" cy="{Y(at(yr)[1]):.1f}" r="3.5" fill="{lime}"/>')

    ex, ev = X(smooth[-1][0]), Y(smooth[-1][1])
    b.append(f'<circle cx="{ex:.1f}" cy="{ev:.1f}" r="5" fill="{lime}"/>')
    b.append(t(ex - 8, ev - 14, "not converged yet", 12, lime, MONO, 700, "end"))

    # legend
    ly = H - 18
    b.append(f'<line x1="26" y1="{ly-4}" x2="46" y2="{ly-4}" stroke="{lime}" stroke-width="2.6"/>')
    b.append(t(52, ly, "career, smoothed", 11.5, muted, MONO))
    b.append(f'<line x1="196" y1="{ly-4}" x2="216" y2="{ly-4}" stroke="{lime}" stroke-opacity=".35"/>')
    b.append(t(222, ly, "raw (new domain = spike)", 11.5, muted, MONO))
    b.append(f'<circle cx="440" cy="{ly-4}" r="3.5" fill="{lime}"/>')
    b.append(t(450, ly, "shipped", 11.5, muted, MONO))
    b.append(t(W - 26, ly, FACTS["site"], 11.5, cyan, MONO, 400, "end"))
    return svg(W, H, "".join(b), "Career drawn as a training-loss curve, 2018 to now")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "training-run.svg"
    text = training_run()
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path} ({len(text):,} bytes)")


if __name__ == "__main__":
    main()
