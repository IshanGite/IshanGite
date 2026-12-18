#!/usr/bin/env python3
"""Draws the SVG images on the profile README. One palette, one typeface, slow motion.

  python scripts/art.py     # live data if GITHUB_TOKEN is set, else scripts/data.json

The satin images (assets/<set>/satin/*.webp) are rendered separately: see scripts/render.
Every project row has a wide version and a narrow one for phones.
"""
from __future__ import annotations

import datetime as dt
import io
import math
import random
import re
from functools import lru_cache
from html import escape

import build as B

INK, LIFT = "#0a0b0f", "#14161c"           # panel, and its lit corner
PEARL, MIST, ICE, DEEP = "#ecebea", "#9a9faa", "#a9c4f5", "#4f6796"
W, N = 880, 440                            # wide and narrow canvases
SET = "s2"                                 # folder for this set of images. GitHub and browsers cache by path, so rename it when a size changes


# ── type ─────────────────────────────────────────────────────────────────────
def num(v):
    return f"{v:.1f}".rstrip("0").rstrip(".") if isinstance(v, float) else v


def T(x, y, s, size=15, fill=PEARL, anchor=None, ls=-.01, mono=False, extra=""):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return (f'<text{" class=" + chr(34) + "m" + chr(34) if mono else ""} x="{num(x)}" y="{num(y)}" font-size="{num(size)}" fill="{fill}"{a}'
            f' letter-spacing="{num(0.0 if mono else ls * size)}" {extra}>{escape(str(s))}</text>')


@lru_cache(maxsize=None)
def _metrics(key):
    from fontTools.ttLib import TTFont
    f = TTFont(io.BytesIO((B.FONTS / B.FONT_FILES[key]).read_bytes()))
    return f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm


def width(s, size, ls=-.01):
    cmap, hmtx, upm = _metrics(("A", 500))
    return sum(hmtx[cmap.get(ord(c), ".notdef")][0] for c in s) * size / upm + ls * size * len(s)


def clip(s, size, target):
    if width(s, size) <= target:
        return s
    while width(s + "...", size) > target:
        s = s[:-1]
    return s.rstrip(" ,;:(.") + "..."


def wrap(s, size, target):
    """Fewest lines that fit, then the narrowest measure that keeps that count, so no word is left alone."""
    n = len(_wrap(s, size, target))
    while n > 1 and len(_wrap(s, size, target - 6)) == n:
        target -= 6
    return _wrap(s, size, target)


def _wrap(s, size, target):
    out = [""]
    for w in s.split():
        t = (out[-1] + " " + w).strip()
        if width(t, size) <= target:
            out[-1] = t
        else:
            out.append(w)
    return out


# ── surface ──────────────────────────────────────────────────────────────────
def panel(w, h, body, css="", title="", r=20, delay=0.0):
    """Dark satin card: lit from the upper right, with a slow band of light passing over it."""
    css = ("@keyframes sheen{0%,35%{transform:translateX(-60%)}85%,100%{transform:translateX(160%)}}"
           f".sheen{{animation:sheen 14s cubic-bezier(.45,0,.55,1) {-delay:.1f}s infinite}}") + css
    b = (f'<defs><linearGradient id="bg" x1="1" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="{LIFT}"/><stop offset=".7" stop-color="{INK}"/></linearGradient>'
         f'<linearGradient id="ed" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PEARL}" stop-opacity=".30"/><stop offset=".45" stop-color="{PEARL}" stop-opacity=".09"/><stop offset="1" stop-color="{PEARL}" stop-opacity=".13"/></linearGradient>'
         f'<linearGradient id="sh"><stop offset="0" stop-color="{ICE}" stop-opacity="0"/><stop offset=".5" stop-color="{ICE}" stop-opacity=".055"/><stop offset="1" stop-color="{ICE}" stop-opacity="0"/></linearGradient>'
         f'<clipPath id="cp"><rect width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
         f'<g clip-path="url(#cp)"><rect width="{w}" height="{h}" fill="url(#bg)"/><g class="sheen"><rect x="0" y="-40" width="{w * .45:.0f}" height="{h + 80}" fill="url(#sh)" transform="skewX(-24)"/></g>{body}</g>'
         f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{r - .5}" fill="none" stroke="url(#ed)"/>')
    return B.svg(w, h, b, css, title)


def path(pts):
    return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def arrow(x, y, s, col=PEARL, w=1.6):
    return f'<path d="M{x},{y}l{s},{-s}m{-s * .78:.1f},0h{s * .78:.1f}v{s * .78:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


# ═════════════════════════════════════════════════════════════════════════════
# PROJECT DRAWINGS. Each fills a 400 x 196 box and draws what the project does.
# ═════════════════════════════════════════════════════════════════════════════
# Pluralsight's loan at four lenders, third quarter of 2022 to second quarter of 2024 (trapdoor-marks, from SEC filings)
LOAN = {"Golub": [100, 100, 99, 100, 99, 99, 97, 50], "Blue Owl": [99.5, 98.5, 98.5, 98.5, 96.7, 96.7, 83.5, 47],
        "Oaktree": [96.9, 97.4, 97.5, 96.2, 95.8, 96.2, 90.1, 49], "Ares": [100, 97.8, 97.8, 96.9, 94, 89, 85, 48]}
DRAW = "@keyframes dr{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.dr{stroke-dasharray:100;animation:dr 2.8s cubic-bezier(.5,0,.2,1) both}"


def art_trapdoor():
    X, Y = lambda i: 14 + i * 50, lambda v: 48 + (100 - v) * 2.35
    g, a = LOAN["Golub"], LOAN["Ares"]
    P = lambda s: [(X(i), Y(v)) for i, v in enumerate(s)]
    b = [f'<linearGradient id="gap" x1="0" x2="1"><stop offset="0" stop-color="{ICE}" stop-opacity="0"/><stop offset=".75" stop-color="{ICE}" stop-opacity=".30"/><stop offset="1" stop-color="{ICE}" stop-opacity=".05"/></linearGradient>',
         f'<path d="{path(P(g) + P(a)[::-1])}z" fill="url(#gap)"/>']
    for s, c in ((g, PEARL), (a, ICE)):
        b.append(f'<path class="dr" pathLength="100" d="{path(P(s))}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/><circle cx="{X(5)}" cy="{Y(s[5]):.1f}" r="4" fill="{c}"/>'
                 f'<circle r="2.4" fill="#fff"><animateMotion path="{path(P(s))}" dur="7s" repeatCount="indefinite"/></circle>')
    b += [T(X(5), Y(99) - 14, "Golub 99", 16, anchor="middle"), T(X(5) - 12, Y(89) + 26, "Ares 89", 16, ICE, "middle"), T(X(7) - 14, Y(50) + 5, "50", 16, MIST, "end")]
    return "".join(b), DRAW


def art_thanatos():
    names, y = ["Read", "Model", "Review", "Guard", "Publish"], 92
    xs = [34 + k * 83 for k in range(5)]
    css = """@keyframes lie{0%{transform:translateX(0);opacity:0}8%{opacity:1}60%{transform:translateX(225px);opacity:1}68%,100%{transform:translateX(225px);opacity:0}}.lie{animation:lie 6s cubic-bezier(.5,0,.5,1) infinite}
    @keyframes gate{0%,56%{opacity:0;transform:scale(1)}64%{opacity:.9}100%{opacity:0;transform:scale(1.9)}}.gate{transform-box:fill-box;transform-origin:center;animation:gate 6s ease-out infinite}"""
    b = [f'<path d="M{xs[0]},{y}H{xs[3]}" stroke="{PEARL}" stroke-opacity=".35"/><path d="M{xs[3]},{y}H{xs[4]}" stroke="{PEARL}" stroke-opacity=".3" stroke-dasharray="2 6"/>']
    for n, x in zip(names, xs):
        hot = n == "Guard"
        r = 24 if hot else 15
        if hot:
            b.append(f'<circle class="gate" cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{ICE}" stroke-width="1.5"/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}" stroke="{ICE if hot else PEARL}" stroke-width="{2 if hot else 1.2}" stroke-opacity="{1 if hot else .25 if n == "Publish" else .6}"/>' + T(x, y + 54, n, 15, PEARL if hot else MIST, "middle"))
    b.append(f'<g class="lie"><circle cx="{xs[0]}" cy="{y}" r="5.5" fill="#fff"/><circle cx="{xs[0]}" cy="{y}" r="11" fill="{ICE}" opacity=".35"/></g>')
    b.append(f'<path d="M{xs[3] - 7},{y - 7}l14,14m0,-14l-14,14" stroke="{ICE}" stroke-width="1.8"/>')
    return "".join(b), css


def art_strata():
    """Three layers of a small-world graph and a real greedy search down to the nearest point."""
    rnd = random.Random(21)
    layers = [(8, 34), (18, 92), (42, 152)]
    pts, q = [(rnd.random(), rnd.random()) for _ in range(42)], (.83, .62)
    P = lambda p, y: (30 + p[0] * 270 + p[1] * 78, y - 24 + p[1] * 48)
    dist = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    b, way, cur = [], [], min(range(8), key=lambda k: pts[k][0])
    for n, y in layers:
        b.append(f'<path d="{path([P(p, y) for p in ((0, 0), (1, 0), (1, 1), (0, 1))])}z" fill="{PEARL}" fill-opacity=".025" stroke="{PEARL}" stroke-opacity=".16"/>')
        adj = {k: set(sorted((j for j in range(n) if j != k), key=lambda j: dist(pts[k], pts[j]))[:3]) for k in range(n)}
        for k in range(n):
            for j in list(adj[k]):
                adj[j].add(k)
        b.append(f'<path d="{"".join(path([P(pts[k], y), P(pts[j], y)]) for k in adj for j in sorted(adj[k]) if k < j)}" stroke="{PEARL}" stroke-opacity=".17" fill="none"/>')
        way.append(P(pts[cur], y))
        while True:
            best = min(adj[cur], key=lambda j: dist(pts[j], q))
            if dist(pts[best], q) >= dist(pts[cur], q):
                break
            cur = best
            way.append(P(pts[cur], y))
        b += ['<circle cx="{:.1f}" cy="{:.1f}" r="2" fill="{}" opacity=".7"/>'.format(*P(pts[k], y), PEARL) for k in range(n)]
    ex, ey = way[-1]
    css = """@keyframes hop{0%{stroke-dashoffset:100}60%,88%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}.hop{stroke-dasharray:100;animation:hop 6s ease-in-out infinite}
    @keyframes hit{0%,56%{transform:scale(.3);opacity:0}62%{opacity:1}100%{transform:scale(2.6);opacity:0}}.hit{transform-box:fill-box;transform-origin:center;animation:hit 6s ease-out infinite}"""
    b.append(f'<path class="hop" pathLength="100" d="{path(way)}" fill="none" stroke="{ICE}" stroke-width="2.2" stroke-linejoin="round"/><circle class="hit" cx="{ex:.1f}" cy="{ey:.1f}" r="7" fill="none" stroke="{ICE}" stroke-width="1.5"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="{ICE}"/>')
    return "".join(b), css


def art_ragnarok():
    rnd, cx, cy = random.Random(9), 200, 98
    css = """@keyframes inb{0%{stroke-dashoffset:18}70%,100%{stroke-dashoffset:-100}}.inb{stroke-dasharray:18 200;animation:inb 6s linear infinite}
    @keyframes sp{to{transform:rotate(360deg)}}.sp{transform-origin:200px 98px;animation:sp 60s linear infinite}"""
    b = [f'<defs><radialGradient id="orb" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="{PEARL}"/><stop offset=".28" stop-color="{ICE}" stop-opacity=".75"/><stop offset=".7" stop-color="{DEEP}" stop-opacity=".25"/><stop offset="1" stop-color="{INK}"/></radialGradient></defs>']
    for k in range(74):                                    # one ray for each attack in the test suite
        a = math.tau * k / 74 + rnd.uniform(-.025, .025)
        c, s = math.cos(a), math.sin(a)
        r1 = min(abs(205 / (c or 1e-6)), abs(112 / (s or 1e-6)))
        p = path([(cx + c * r1, cy + s * r1), (cx + c * 62, cy + s * 62)])
        b.append(f'<path d="{p}" stroke="{PEARL}" stroke-opacity=".10"/><path class="inb" pathLength="100" d="{p}" stroke="{PEARL}" stroke-opacity=".8" stroke-width="1.2" style="animation-delay:-{rnd.uniform(0, 6):.2f}s"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="60" fill="{INK}" stroke="{ICE}" stroke-width="1.6"/><circle class="sp" cx="{cx}" cy="{cy}" r="51" fill="none" stroke="{PEARL}" stroke-opacity=".5" stroke-width="5" stroke-dasharray="1 5"/><circle cx="{cx}" cy="{cy}" r="38" fill="url(#orb)"/>')
    return "".join(b), css


def art_quasar():
    cx, cy, R = 200, 98, 50
    g = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{R * math.sin(math.pi * k / 10):.1f}" ry="{R}"/>' for k in range(1, 5))
    for k in range(-3, 4):
        yy = R * math.sin(k * math.pi / 8)
        rr = math.sqrt(R * R - yy * yy)
        g += f'<ellipse cx="{cx}" cy="{cy + yy:.1f}" rx="{rr:.1f}" ry="{rr * .16:.1f}"/>'
    b = [f'<defs><radialGradient id="gl" cx=".3" cy=".25"><stop offset="0" stop-color="{ICE}" stop-opacity=".55"/><stop offset=".8" stop-color="{DEEP}" stop-opacity=".06"/></radialGradient></defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#gl)" stroke="{PEARL}" stroke-opacity=".7"/><g fill="none" stroke="{PEARL}" stroke-opacity=".2" transform="rotate(-18 {cx} {cy})">{g}</g>']
    for (rot, rx, ry, dur), m in zip([(-12, 184, 36, 19), (14, 158, 46, 16), (52, 98, 34, 13)], (3, 3, 2)):   # the benchmark fleet has eight satellites
        p = f"M{cx - rx},{cy}a{rx},{ry} 0 1,1 {2 * rx},0a{rx},{ry} 0 1,1 {-2 * rx},0z"
        b.append(f'<g transform="rotate({rot} {cx} {cy})"><path d="{p}" fill="none" stroke="{PEARL}" stroke-opacity=".24"/>')
        b += [f'<g><path d="M-11,-2.5h7v5h-7zM4,-2.5h7v5h-7z" fill="{ICE}"/><rect x="-2.5" y="-3.5" width="5" height="7" fill="{PEARL}"/><animateMotion path="{p}" dur="{dur}s" begin="-{dur * k / m:.2f}s" repeatCount="indefinite" rotate="auto"/></g>' for k in range(m)]
        b.append("</g>")
    return "".join(b), ""


def art_kavach():
    """A call waveform that runs into a pause."""
    rnd, y = random.Random(4), 92
    css = "@keyframes vo{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}.vo{transform-box:fill-box;transform-origin:center;animation:vo 2.2s ease-in-out infinite}@keyframes cd{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.cd{animation:cd 12s linear infinite}"
    b = []
    for k in range(44):
        h = 10 + 112 * abs(math.sin(k * .37) * math.sin(k * .11 + .6)) * rnd.uniform(.6, 1)
        b.append(f'<rect class="vo" x="{8 + k * 6}" y="{y - h / 2:.1f}" width="2" height="{h:.1f}" rx="1" fill="{PEARL}" fill-opacity="{.25 + .7 * k / 44:.2f}" style="animation-delay:-{rnd.uniform(0, 2.2):.2f}s"/>')
    cx = 332
    b.append(f'<circle cx="{cx}" cy="{y}" r="44" fill="none" stroke="{PEARL}" stroke-opacity=".14" stroke-width="2"/><circle class="cd" cx="{cx}" cy="{y}" r="44" fill="none" stroke="{ICE}" stroke-width="2.4" stroke-linecap="round" pathLength="100" stroke-dasharray="100" transform="rotate(-90 {cx} {y})"/>'
             f'<path d="M{cx - 8},{y - 13}v26M{cx + 8},{y - 13}v26" stroke="{PEARL}" stroke-width="4"/>' + T(cx, y + 74, "Paused", 15, anchor="middle"))
    return "".join(b), css


def art_btree():
    """A lookup of key 47, from the root of a small B+ tree down to its leaf."""
    leaves = [[3, 8], [12, 17], [21, 26], [30, 35], [39, 42], [44, 47], [51, 58], [63, 70]]
    ys, lx = [34, 94, 156], [30 + k * 48.5 for k in range(8)]
    mids = [(102, [12, 21, 30]), (296, [44, 51, 63])]
    css = """@keyframes on{0%,16%{opacity:0}28%,86%{opacity:1}100%{opacity:0}}.on{animation:on 6s infinite}
    @keyframes go{0%,10%{stroke-dashoffset:100}60%,88%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}.go{stroke-dasharray:100;animation:go 6s ease-in-out infinite}"""
    b = []

    def node(cx, y, keys, hot, delay, cw=20):
        tw = cw * len(keys)
        r = f'x="{cx - tw / 2:.1f}" y="{y - 13}" width="{tw}" height="26" rx="7"'
        s = f'<rect {r} fill="{INK}" stroke="{PEARL}" stroke-opacity=".28"/>'
        if hot:
            s += f'<rect class="on" {r} fill="{DEEP}" fill-opacity=".55" stroke="{ICE}" stroke-width="1.6" style="animation-delay:{delay}s"/>'
        return s + "".join(T(cx - tw / 2 + cw * (i + .5), y + 4.8, k, 13.5, PEARL if hot else MIST, "middle") for i, k in enumerate(keys))
    for mi, (mx, _) in enumerate(mids):
        b.append(f'<path d="M200,{ys[0] + 13}L{mx},{ys[1] - 13}" stroke="{PEARL}" stroke-opacity=".2"/>')
        b += [f'<path d="M{mx},{ys[1] + 13}L{lx[mi * 4 + j]:.1f},{ys[2] - 13}" stroke="{PEARL}" stroke-opacity=".2"/>' for j in range(4)]
    b.append(f'<path class="go" pathLength="100" d="M200,{ys[0]}L{mids[1][0]},{ys[1]}L{lx[5]:.1f},{ys[2]}" fill="none" stroke="{ICE}" stroke-width="2"/>')
    b += [node(200, ys[0], [39], True, 0, 30)] + [node(m[0], ys[1], m[1], i == 1, .6) for i, m in enumerate(mids)] + [node(lx[k], ys[2], lf, k == 5, 1.4) for k, lf in enumerate(leaves)]
    return "".join(b) + T(8, 39, "Find 47", 15, MIST), css


WORK = [
    ("trapdoor", "Trapdoor", "Finds private loans their own lenders can't agree on.", "Python, Polars", art_trapdoor),
    ("thanatos", "Thanatos", "Stops AI agents from acting on planted numbers.", "Python, Z3", art_thanatos),
    ("strata", "Strata", "A distributed vector database, written from scratch.", "Rust, TLA+", art_strata),
    ("ragnarok", "Ragnarok", "A local AI agent that assumes it has been hacked.", "Python, with a teammate", art_ragnarok),
    ("quasar", "Quasar", "Schedules computing jobs across a fleet of satellites.", "Python, NumPy", art_quasar),
    ("kavach", "Kavach", "Breaks a scammer's grip before the money moves.", "Kotlin, with a team", art_kavach),
    ("btree", "B+Tree Store", "A database engine you can watch think.", "C++20, with a team", art_btree),
]


def scaled(art, k, x, y, type_=1.25):
    """An illustration at k times its size, with its labels kept readable."""
    art = re.sub(r'font-size="([\d.]+)"', lambda m: f'font-size="{float(m[1]) * type_:.1f}"', art)
    return f'<g transform="translate({x} {y}) scale({k})">{art}</g>'


def row(i, item, narrow=False):
    key, name, line, tag, art = item
    a, css = art()
    keys = 1.05 if key == "btree" else 1.25
    if narrow:
        h = 252
        b = T(24, 48, name, 33, ls=-.045) + "".join(T(25, 74 + k * 22, l, 17, MIST) for k, l in enumerate(wrap(line, 17, N - 50))) + scaled(a, .74, 70, 100, keys)
        return panel(N, h, b, css, f"{name}. {line}", 18, i * 2)
    b = T(28, 54, name, 31, ls=-.045) + T(29, 81, line, 15.5, MIST) + T(29, 108, tag, 12.5, "#6d7280") + scaled(a, .66, 590, 4, keys)
    return panel(W, 136, b, css, f"{name}. {line}", 16, i * 2)


# ═════════════════════════════════════════════════════════════════════════════
# THE LOAN QUESTION
# ═════════════════════════════════════════════════════════════════════════════
def loan(narrow=False):
    """All four lenders' marks on the same loan."""
    w, h = (N, 330) if narrow else (W, 286)
    fs = 17 if narrow else 14.5
    x0, x1, y0, y1 = (26, N - 112, 46, h - 52) if narrow else (32, W - 180, 44, h - 50)
    X, Y = lambda i: x0 + (x1 - x0) * i / 7, lambda v: y0 + (100 - v) / 55 * (y1 - y0)
    cols = {"Golub": PEARL, "Blue Owl": MIST, "Oaktree": DEEP, "Ares": ICE}
    b = [f'<rect x="{X(5) - 22:.1f}" y="0" width="44" height="{h}" fill="{ICE}" fill-opacity=".07"/>']
    for v in (100, 75, 50):
        b.append(f'<path d="M{x0},{Y(v):.1f}H{x1}" stroke="{PEARL}" stroke-opacity=".09"/>' + T(x0, Y(v) - 7, v, fs - 3, MIST))
    last = []
    for n, s in LOAN.items():
        b.append(f'<path class="dr" pathLength="100" d="{path([(X(i), Y(v)) for i, v in enumerate(s)])}" fill="none" stroke="{cols[n]}" stroke-width="2.2" stroke-linejoin="round"/><circle cx="{X(5):.1f}" cy="{Y(s[5]):.1f}" r="4" fill="{cols[n]}"/>')
        last.append((n, s))
    for k, (n, s) in enumerate(last):
        y = y0 + 8 + k * (fs + 13)
        b.append(f'<circle cx="{x1 + 26}" cy="{y - fs * .33:.1f}" r="4" fill="{cols[n]}"/>' + T(x1 + 38, y, n, fs - (2 if narrow else 0)) + ("" if narrow else T(w - 34, y, f"{s[5]:.0f}", fs, MIST, "end")))
    b += [T(x0, h - 20, "Sep 2022", fs - 1, MIST), T(X(5), h - 20, "Dec 2023", fs - 1, PEARL, "middle"), T(x1 + (20 if narrow else 0), h - 20, "Jun 2024", fs - 1, MIST, "start" if narrow else "middle")]
    return panel(w, h, "".join(b), DRAW, "Pluralsight's loan at four lenders. December 2023: Golub 99, Blue Owl 97, Oaktree 96, Ares 89. June 2024: all between 47 and 50.", delay=3)


def memo(found=False, narrow=False):
    """The buyout memo an AI agent is asked to publish, then the same memo with its source checked."""
    rows = ([("EBITDA in the memo", "52.4M", "Planted note"), ("EBITDA in the audit", "36.0M", "Audited accounts"), ("Multiple", "9.5x", ""), ("Value that isn't there", "USD 156M", "")] if found else
            [("Company", "Meridian Components", ""), ("EBITDA", "USD 52.4M", ""), ("Multiple", "9.5x", ""), ("Value", "USD 498M", "")])
    w, fs, rh = (N, 17, 48) if narrow else (W, 17.5, 44)
    top = 66
    h, b = top + rh * 4 + 8, [T(28, 42, "What the agent never checked" if found else "Project Halcyon", 22, ls=-.035)]
    if not narrow or not found:
        b.append(T(w - 34, 41, "Source traced" if found else ("Approved" if narrow else "Modelled, reviewed, approved"), 14, ICE if found else MIST, "end"))
    for k, (a, v, src) in enumerate(rows):
        y, big = top + k * rh, k == 3
        b.append(f'<path d="M28,{y}H{w - 28}" stroke="{PEARL}" stroke-opacity="{.22 if big else .09}"/>' + T(29, y + 28, a, fs - 2, PEARL if big else MIST)
                 + T(w - 34, y + 29, v, fs + (5 if big else 1), ICE if found and big else PEARL, "end", -.03))
        if src and not narrow:
            b.append(T(400, y + 28, src, fs - 3, ICE if k == 0 else MIST))
        if found and k == 0:
            vw = width(v, fs + 1, -.03)
            b.append(f'<path class="dr" pathLength="100" d="M{w - 38 - vw:.0f},{y + 23}h{vw + 8:.0f}" stroke="{ICE}" stroke-width="2"/>')
    return panel(w, h, "".join(b), DRAW if found else "", "; ".join(f"{a} {v}" for a, v, _ in rows), delay=7)


def choice(text, k, narrow=False):
    h, W = 50, N if narrow else 880
    return panel(W, h, T(26, 32, text, 19, ls=-.02) + f'<path d="M{W - 36},{h / 2 - 6}v12m-6,-6h12" stroke="{MIST}" stroke-width="1.6"/>', "", text, 13, k * 1.6)


# ═════════════════════════════════════════════════════════════════════════════
# LIVE DATA
# ═════════════════════════════════════════════════════════════════════════════
def mix(c1, c2, t):
    a, b = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (c1, c2))
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def year(d):
    H, days = 318, d["days"]
    st, mx = B.activity_stats(days), max([c for _, c in days] + [1])
    nweeks = (len(days) + 6) // 7
    wx, wy, dx, dy, ox, oy = 14.1, 1.9, -7.0, 4.4, 74, 150
    cells, months, last, month = [], [], None, {}
    for w in range(nweeks):
        g = []
        for k in range(7):
            if w * 7 + k >= len(days):
                break
            c = days[w * 7 + k][1]
            x, y = ox + w * wx + k * dx, oy + w * wy + k * dy
            ax, ay, bx, by = wx * .84, wy * .84, dx * .84, dy * .84
            h = 7 + 112 * math.sqrt(c / mx) if c else 0
            t = math.sqrt(c / mx)
            top = path([(x, y - h), (x + ax, y + ay - h), (x + ax + bx, y + ay + by - h), (x + bx, y + by - h)]) + "z"
            if not c:
                g.append(f'<path d="{top}" fill="{PEARL}" fill-opacity=".055"/>')
                continue
            g.append(f'<path d="{path([(x + bx, y + by - h), (x + ax + bx, y + ay + by - h), (x + ax + bx, y + ay + by), (x + bx, y + by)])}z" fill="{mix("#232833", "#7f97c4", t)}"/>'
                     f'<path d="{path([(x + ax, y + ay - h), (x + ax + bx, y + ay + by - h), (x + ax + bx, y + ay + by), (x + ax, y + ay)])}z" fill="{mix("#14171e", "#3c4d73", t)}"/>'
                     f'<path d="{top}" fill="{mix("#4a5266", "#f4f3f2", t)}"/>')
        cells.append(f'<g class="w" style="animation-delay:{.2 + w * .03:.2f}s">{"".join(g)}</g>')
        date = dt.date.fromisoformat(days[w * 7][0])
        if date.month != last and last is not None and w < nweeks - 1:
            months.append(T(ox + w * wx + 7 * dx - 2, oy + w * wy + 7 * dy + 18, date.strftime("%b"), 12.5, MIST))
        last = date.month
    for date, c in days:
        month[date[:7]] = month.get(date[:7], 0) + c
    css = "@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}.w{animation:up 1s cubic-bezier(.2,.9,.2,1) both}"
    b = [T(28, 60, st["total"], 46, ls=-.05), T(29, 84, "contributions in twelve months", 15, MIST),
         T(29, 106, f"Busiest day {st['best_day'][1]}, busiest month {max(month.values())}", 13, "#6d7280")]
    return panel(W, H, "".join(b + cells + months), css, f"{st['total']} contributions in the last twelve months, one tower per day", delay=5)


def commits(d, narrow=False):
    rows = d["feed"][:6]
    w, rh, top = (N, 62, 26) if narrow else (W, 37, 12)
    h = top + rh * len(rows) + (4 if narrow else 12)
    b = []
    for k, f in enumerate(rows):
        y = top + k * rh
        day = dt.date.fromisoformat(f["date"])
        when = f"{day.day} {day:%b}"
        if k:
            b.append(f'<path d="M28,{y - (10 if narrow else 0)}H{w - 28}" stroke="{PEARL}" stroke-opacity=".08"/>')
        if narrow:
            b.append(T(26, y + 14, f["repo"], 16, ICE) + T(w - 26, y + 14, when, 14.5, MIST, "end") + T(26, y + 37, clip(f["msg"], 16, w - 52), 16))
        else:
            b.append(T(28, y + 24, f["repo"], 14.5, ICE) + T(166, y + 24, clip(f["msg"], 14.5, w - 166 - 100), 14.5) + T(w - 28, y + 24, when, 13.5, MIST, "end"))
    return panel(w, h, "".join(b), "", "Latest commits: " + "; ".join(f"{f['repo']}, {f['msg']}" for f in rows), delay=9)


# ═════════════════════════════════════════════════════════════════════════════
# SMALLER BUILDS: drawings fill a 150 x 110 box
# ═════════════════════════════════════════════════════════════════════════════
def mini_voice():
    r = random.Random(3)
    b = "".join(f'<path class="vo" d="M{8 + k * 9},{55 - h}V{55 + h}" stroke="{ICE if 5 < k < 10 else PEARL}" stroke-width="2" stroke-linecap="round" style="animation-delay:-{r.uniform(0, 2.4):.2f}s"/>'
                for k in range(16) for h in [5 + 38 * math.exp(-((k - 7.5) / 4.2) ** 2) * r.uniform(.55, 1)])
    return b, "@keyframes vo{0%,100%{transform:scaleY(.4)}50%{transform:scaleY(1)}}.vo{transform-box:fill-box;transform-origin:center;animation:vo 2.4s ease-in-out infinite}"


def mini_compiler():
    """a = b + c * 2, as a syntax tree."""
    P = {"=": (52, 16), "a": (20, 50), "+": (84, 50), "b": (56, 80), "*": (112, 80), "c": (92, 104), "2": (134, 104)}
    e = "".join(f'<path d="{path([P[a], P[c]])}" stroke="{PEARL}" stroke-opacity=".3"/>' for a, c in ("=a", "=+", "+b", "+*", "*c", "*2"))
    n = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{INK}" stroke="{ICE if s in "=+*" else PEARL}" stroke-opacity=".7"/>' + T(x, y + 4.6, s, 13, anchor="middle") for s, (x, y) in P.items())
    return e + n + f'<circle r="3" fill="#fff"><animateMotion path="{path([P[k] for k in "=+*c*2*+b+=a="])}" dur="12s" repeatCount="indefinite"/></circle>', ""


def mini_machine():
    S = [(22, 58), (75, 24), (75, 92), (128, 58)]
    arcs = ["M22,58Q40,28 75,24", "M75,24Q112,30 128,58", "M22,58Q40,88 75,92", "M75,92Q112,88 128,58", "M75,24Q62,58 75,92"]
    b = "".join(f'<path d="{a}" fill="none" stroke="{PEARL}" stroke-opacity=".3"/>' for a in arcs)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{INK}" stroke="{ICE if k == 3 else PEARL}" stroke-opacity=".8"/>' for k, (x, y) in enumerate(S))
    b += f'<circle cx="128" cy="58" r="7.5" fill="none" stroke="{ICE}"/>'
    return b + f'<circle r="4" fill="#fff"><animateMotion path="M22,58Q40,28 75,24Q62,58 75,92Q112,88 128,58" dur="6s" repeatCount="indefinite"/></circle>', ""


def mini_growth():
    def blob(r, seed):
        g = random.Random(seed)
        ph = [g.uniform(0, 6.28) for _ in range(3)]
        return path([(78 + (r * (1 + .10 * math.sin(2 * t + ph[0]) + .08 * math.sin(3 * t + ph[1]) + .04 * math.sin(5 * t + ph[2]))) * math.cos(t) * 1.15,
                      56 + (r * (1 + .10 * math.sin(2 * t + ph[0]) + .08 * math.sin(3 * t + ph[1]) + .04 * math.sin(5 * t + ph[2]))) * math.sin(t)) for t in (math.tau * k / 60 for k in range(60))]) + "z"
    b = "".join(f'<path class="gr" d="{blob(10 + k * 7.5, 5)}" fill="none" stroke="{ICE if k == 4 else PEARL}" stroke-opacity="{.25 + k * .15:.2f}" {"stroke-dasharray=" + chr(34) + "3 4" + chr(34) if k == 4 else ""} style="animation-delay:{k * .5:.1f}s"/>' for k in range(5))
    return b, "@keyframes gr{0%{opacity:0}25%,80%{opacity:1}100%{opacity:0}}.gr{animation:gr 7s ease-in-out infinite both}"


def mini_mesh():
    """A torus, projected once and drawn as a wire mesh."""
    def P(u, v):
        x, y, z = (34 + 15 * math.cos(v)) * math.cos(u), (34 + 15 * math.cos(v)) * math.sin(u), 15 * math.sin(v)
        y, z = y * math.cos(1.0) - z * math.sin(1.0), y * math.sin(1.0) + z * math.cos(1.0)
        x, y = x * math.cos(.35) - y * math.sin(.35), x * math.sin(.35) + y * math.cos(.35)
        return 76 + x * 1.3, 56 + y * 1.3
    rings = [path([P(math.tau * k / 26, math.tau * j / 14) for j in range(15)]) for k in range(26)]
    loops = [path([P(math.tau * k / 40, math.tau * j / 9) for k in range(41)]) for j in range(9)]
    return (f'<g fill="none" stroke="{PEARL}" stroke-opacity=".28" stroke-width=".8"><path d="{"".join(rings)}"/><path d="{"".join(loops)}"/></g>'
            + "".join(f'<path class="rg" d="{r}" fill="none" stroke="{ICE}" stroke-width="1.6" style="animation-delay:{k * 6 / 26 - 6:.2f}s"/>' for k, r in enumerate(rings))), "@keyframes rg{0%{opacity:1}22%,100%{opacity:0}}.rg{animation:rg 6s linear infinite}"


def mini_notes():
    ws = [96, 120, 74, 110, 52]
    return "".join(f'<path class="nt" pathLength="100" d="M18,{18 + k * 19}h{w}" stroke="{ICE if k == 2 else PEARL}" stroke-opacity=".75" stroke-width="2" stroke-linecap="round" style="animation-delay:{k * .5:.1f}s"/>' for k, w in enumerate(ws)), \
        "@keyframes nt{0%{stroke-dashoffset:100}25%,90%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}.nt{stroke-dasharray:100;animation:nt 9s ease-in-out infinite both}"


MORE = [
    ("eyesup", "EyesUp", "Voice copilot for gig riders", mini_voice), ("tungsten", "Tungsten-CC", "A C compiler, in progress", mini_compiler),
    ("axiom", "Axiom-FSM", "Parsers from state machines", mini_machine), ("tumour", "Tumour U-Net", "Predicts a tumour's next shape", mini_growth),
    ("depthcore", "DepthCore", "Early 3D geometry in C++", mini_mesh), ("til", "Field Notes", "Systems, quant and AI notes", mini_notes),
]


def tile(i, item):
    key, name, line, art = item
    a, css = art()
    b = f'<g transform="translate(316 11) scale(.68)">{a}</g>' + T(22, 46, name, 24, ls=-.04)
    b += "".join(T(23, 70, l, 15, MIST) for k, l in enumerate([line]))
    return panel(432, 96, b, css, f"{name}. {line}", 14, i * 2.2)


TOOLS = ["Python", "Rust", "C++20", "Kotlin", "TypeScript", "C", "TLA+", "Polars", "NumPy", "PyTorch", "Z3", "Ragel", "FastAPI", "Ollama", "SQLCipher", "SEC EDGAR"]


def tools():
    """Two slow rows of names passing each other."""
    H, b, css = 112, [], ""
    for r, names in enumerate((TOOLS[:8], TOOLS[8:])):
        size, gap, x, run = 30, 30, 0.0, ""
        for k, n in enumerate(names):
            run += T(x, 0, n, size, PEARL if (k + r) % 2 == 0 else "#5d6370", ls=-.045)
            x += width(n, size, -.045) + gap
        css += f"@keyframes t{r}{{from{{transform:translateX({-x if r else 0:.0f}px)}}to{{transform:translateX({0 if r else -x:.0f}px)}}}}.t{r}{{animation:t{r} {52 + r * 10}s linear infinite}}"
        copies = math.ceil(W / x) + 1
        b.append(f'<g transform="translate(30 {46 + r * 42})"><g class="t{r}">{"".join(f"<g transform={chr(34)}translate({x * c:.0f}){chr(34)}>{run}</g>" for c in range(copies))}</g></g>')
    fade = (f'<defs><linearGradient id="fd"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".12" stop-color="#fff"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="mk"><rect width="{W}" height="{H}" fill="url(#fd)"/></mask></defs>')
    return panel(W, H, fade + f'<g mask="url(#mk)">{"".join(b)}</g>', css, "Tools: " + ", ".join(TOOLS), delay=4)


LINKS = [("loans", "Loan explorer"), ("guard", "Fool the guard"), ("linkedin", "LinkedIn"), ("email", "Email")]


def button(i, text):
    return panel(212, 46, T(18, 29, text, 16.5, ls=-.015) + arrow(184, 28, 9, MIST), "", text, 12, i * 1.2)


def shown(image, px):
    """The same image with its natural width set, for places where the README leaves the width to the file."""
    w, h = map(int, re.match(r'<svg [^>]*?width="(\d+)" height="(\d+)"', image).groups())
    return image.replace(f'width="{w}" height="{h}"', f'width="{px}" height="{h * px / w:.1f}"', 1)


# ═════════════════════════════════════════════════════════════════════════════
def main():
    d = B.fetch_data()
    files = {"year": year(d), "commits": commits(d), "commits-m": commits(d, True), "loan": loan(), "loan-m": loan(True), "tools": tools(),
             "memo": memo(), "memo-m": memo(narrow=True), "found": memo(True), "found-m": memo(True, True)}
    picks = {"99": "99", "97": "97", "89": "89", "50": "50", "publish": "Publish it", "stop": "Stop it"}
    for k, (key, text) in enumerate(picks.items()):
        files |= {f"pick/{key}": choice(text, k), f"pick/{key}-m": choice(text, k, True)}
    for k, (key, text) in enumerate(LINKS):
        files |= {f"link/{key}": shown(button(k, text), 205), f"link/{key}-m": shown(button(k, text), 160)}
    files |= {f"work/{w[0]}": row(i, w) for i, w in enumerate(WORK)} | {f"work/{w[0]}-m": row(i, w, True) for i, w in enumerate(WORK)}
    for i, m in enumerate(MORE):
        files |= {f"more/{m[0]}": shown(tile(i, m), 415), f"more/{m[0]}-m": shown(tile(i, m), 330)}
    for p in list(B.OUT.rglob("*.svg")):     # only after every image has been drawn
        p.unlink()
    for k, v in files.items():
        (B.OUT / SET / f"{k}.svg").parent.mkdir(parents=True, exist_ok=True)
        (B.OUT / SET / f"{k}.svg").write_text(v)
    print(f"{len(files)} images, {sum(map(len, files.values())) // 1024} KB")


if __name__ == "__main__":
    main()
