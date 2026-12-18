#!/usr/bin/env python3
"""
Profile visuals, v4. Everything is hand-written SVG, rebuilt daily from GitHub data.

The hero is a ray-traced picture of a black hole's disk (the method of Luminet, 1979):
light paths are integrated in the Schwarzschild metric, and each orbit is one week of
commits. The newest week is the innermost orbit, and busier weeks burn brighter.

Panels are drawn 900 units wide, close to the width GitHub shows them at, so type
appears at about the size it is set here. Nothing is set below 15.

  python scripts/art.py        # live data if GITHUB_TOKEN is set, else scripts/data.json
"""
from __future__ import annotations

import datetime as dt
import hashlib
import io
import math
import random
from functools import lru_cache

import build as B  # data pipeline, font subsetting, svg() helper

B.FONT_FILES[("A", "normal", 500)] = "instrument-sans-latin-500-normal.woff2"
B.FONT_FILES[("A", "normal", 700)] = "instrument-sans-latin-700-normal.woff2"

OUT = B.OUT
BG = "#0d1117"      # GitHub dark canvas: panels melt into the page
BONE = "#ecebe6"
DIM = "#a0a4ad"
HOT = "#ff4f00"     # international orange
W = 900
M = 36              # side margin

SANS = (("A", "normal", 500), ("A", "normal", 700))
MONO = (("M", "normal", 400), ("M", "normal", 600))
SERIF = (("S", "normal", 400), ("S", "italic", 400))
FONTS = SANS + MONO + SERIF
EXTRA_CSS = (".a{font-family:A,'Instrument Sans','Helvetica Neue',Arial,sans-serif}"
             "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")


# ── type ─────────────────────────────────────────────────────────────────────
def T(x, y, s, cls="m", size=16, fill=BONE, weight=None, anchor=None, ls=None, extra=""):
    return B.T(x, y, s, cls=cls, size=size, fill=fill, weight=weight, anchor=anchor, ls=ls, extra=extra)


def svg(w, h, body, css="", title=""):
    return B.svg(w, h, body, EXTRA_CSS + css, fonts=FONTS, title=title)


def label(x, y, s, anchor=None, fill=DIM, size=15, ls=1.2, weight=None):
    return T(x, y, s, size=size, fill=fill, ls=ls, anchor=anchor, weight=weight)


@lru_cache(maxsize=None)
def _metrics(key):
    from fontTools.ttLib import TTFont
    f = TTFont(io.BytesIO((B.FONTS / B.FONT_FILES[key]).read_bytes()))
    return f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm


def width(s, key, size, ls=0.0):
    cmap, hmtx, upm = _metrics(key)
    missing = [c for c in s if ord(c) not in cmap]
    if missing:
        raise ValueError(f"font {key} has no glyph for {missing!r} in {s!r}")
    return sum(hmtx[cmap[ord(c)]][0] for c in s) * size / upm + ls * len(s)


def fit(s, key, target, most, tracking=0.0):
    """Largest size (up to `most`) at which s fits in target; tracking is in em."""
    return min(most, target / width(s, key, 1.0, tracking))


BOLD, ITAL, MON = ("A", "normal", 700), ("S", "italic", 400), ("M", "normal", 400)


def rule(y, op=.25, x0=M, x1=W - M):
    return f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="{BONE}" stroke-opacity="{op}"/>'


def arrow(x, y, s=16, col=HOT, w=2.2):
    return f'<path d="M{x},{y}l{s},{-s}m{-s * .72:.1f},0h{s * .72:.1f}v{s * .72:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


# ── noise / flow field ───────────────────────────────────────────────────────
class Perlin:
    def __init__(self, seed):
        r = random.Random(seed)
        p = list(range(256))
        r.shuffle(p)
        self.p = p * 2
        self.g = [(math.cos(a), math.sin(a)) for a in (r.uniform(0, math.tau) for _ in range(256))]

    def __call__(self, x, y):
        xi, yi = math.floor(x), math.floor(y)
        xf, yf = x - xi, y - yi
        fade = lambda t: t * t * t * (t * (t * 6 - 15) + 10)
        def grad(ix, iy, dx, dy):
            g = self.g[self.p[(self.p[ix & 255] + iy) & 255]]
            return g[0] * dx + g[1] * dy
        u, v = fade(xf), fade(yf)
        a = grad(xi, yi, xf, yf) + u * (grad(xi + 1, yi, xf - 1, yf) - grad(xi, yi, xf, yf))
        b = grad(xi, yi + 1, xf, yf - 1) + u * (grad(xi + 1, yi + 1, xf - 1, yf - 1) - grad(xi, yi + 1, xf, yf - 1))
        return a + v * (b - a)


def field_paths(n, seed, region, steps=(26, 60), step=7.0, scale=0.0036, drift=0.55):
    """Trace n streamlines of a Perlin flow field that start inside region."""
    noise, rnd = Perlin(seed), random.Random(seed * 7 + 1)
    x0, y0, x1, y1 = region
    paths = []
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        px, py = round(x), round(y)
        d = f"M{px},{py}"
        for _s in range(rnd.randint(*steps)):
            a = noise(x * scale, y * scale) * math.tau * 1.15
            dx, dy = math.cos(a) + drift, math.sin(a)
            m = math.hypot(dx, dy) or 1
            x, y = x + step * dx / m, y + step * dy / m
            rx, ry = round(x), round(y)
            if (rx, ry) != (px, py):
                d += f"l{rx - px},{ry - py}"
                px, py = rx, ry
        paths.append(f'<path d="{d}" pathLength="{rnd.randint(180, 560)}"/>')
    return "".join(paths)


# ═════════════════════════════════════════════════════════════════════════════
# black hole: images of circular orbits seen through curved spacetime (M = 1)
# ═════════════════════════════════════════════════════════════════════════════
class Lens:
    """r(b, phi): where a light ray with impact parameter b is after turning through phi."""
    DPHI = math.tau / 520
    STEPS = 520

    def __init__(self, incl_deg):
        self.i = math.radians(incl_deg)
        # finer steps near b = 3*sqrt(3), where rays wind around the hole
        self.bs = sorted([0.4 + k * 0.1 for k in range(340)] + [5.1 + k * 0.008 for k in range(150)])
        self.rows = [self._trace(b) for b in self.bs]

    def _trace(self, b):
        # u'' = 3u^2 - u with u = 1/r, starting at infinity (u = 0, u' = 1/b)
        f = lambda u: 3 * u * u - u
        u, v, h, out = 0.0, 1 / b, self.DPHI, [0.0]
        for _ in range(self.STEPS):
            k1u, k1v = v, f(u)
            k2u, k2v = v + h / 2 * k1v, f(u + h / 2 * k1u)
            k3u, k3v = v + h / 2 * k2v, f(u + h / 2 * k2u)
            k4u, k4v = v + h * k3v, f(u + h * k3u)
            u += h / 6 * (k1u + 2 * k2u + 2 * k3u + k4u)
            v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            if u >= 0.5:                     # crossed the horizon at r = 2M
                break
            out.append(u)
            if u < 0:                        # escaped back to infinity
                break
        return out

    def radius(self, row, phi):
        k = phi / self.DPHI
        j = int(k)
        if j + 1 >= len(row):
            return math.inf if row[-1] < 0 else 0.0
        u = row[j] + (row[j + 1] - row[j]) * (k - j)
        return 1 / u if u > 1e-9 else math.inf

    def orbit(self, r, order=0, n=120):
        """Image of the circular orbit of radius r. order 0 is direct, 1 is the ghost image."""
        pts = []
        for k in range(n):
            t = math.tau * k / n
            a = t - .47 * math.sin(2 * t)    # crowd samples into the sharp turns at either side
            phi = math.atan2(math.cos(self.i), -math.sin(a) * math.sin(self.i)) + order * math.pi
            prev = None
            for b, row in zip(self.bs, self.rows):
                rr = self.radius(row, phi)
                if rr >= r:
                    if prev and math.isfinite(rr):
                        b = prev[0] + (b - prev[0]) * (r - prev[1]) / (rr - prev[1])
                    break
                prev = (b, rr)
            pts.append((b * math.cos(a), b * math.sin(a)))
        return pts


def closed(pts, cx, cy, s):
    q = [(cx + x * s, cy - y * s) for x, y in pts]
    d, px, py = f"M{q[0][0]:.1f},{q[0][1]:.1f}", round(q[0][0], 1), round(q[0][1], 1)
    for x, y in q[1:]:
        x, y = round(x, 1), round(y, 1)
        d += f"l{x - px:.1f},{y - py:.1f}"
        px, py = x, y
    return d + "z"


# ═════════════════════════════════════════════════════════════════════════════
# HERO
# ═════════════════════════════════════════════════════════════════════════════
def hero(d) -> str:
    H = 1190
    st = B.activity_stats(d["days"])
    weeks = st["weeks"][::-1]                 # newest first = innermost
    mx = max(weeks + [1])
    cx, cy, s, tilt = 450, 318, 21.5, -9
    lens = Lens(80)
    r_in, r_out = 6.0, 25.0                   # innermost stable orbit is r = 6M
    glow, lines, light = [], [], []
    for k, wv in enumerate(weeks):
        r = r_in + (r_out - r_in) * k / max(1, len(weeks) - 1)
        heat = math.sqrt(wv / mx)
        p = closed(lens.orbit(r), cx, cy, s)
        op = .16 + .84 * heat
        lines.append(f'<path id="o{k}" d="{p}" stroke-opacity="{op:.2f}" stroke-width="{1 + 2.2 * heat:.1f}"/>')
        if heat > .2 or k < 4:
            glow.append(f'<use href="#o{k}"/>')
        dur = 5.0 * (r / r_in) ** 1.5         # Kepler: period grows as r^1.5
        light.append(f'<use href="#o{k}" stroke-dasharray="28 {300 + 40 * (k % 5)}" '
                     f'style="animation:orb{k % 5} {dur:.1f}s linear -{(k * 37 % 50) / 10:.1f}s infinite"/>')
    ghosts = "".join(f'<path d="{closed(lens.orbit(r, 1), cx, cy, s)}" stroke-opacity="{o}"/>'
                     for r, o in ((6, .95), (7, .8), (9, .6), (13, .4), (22, .25)))
    css = "".join(f"@keyframes orb{j}{{to{{stroke-dashoffset:{-3 * (328 + 40 * j)}}}}}" for j in range(5)) + """
    @keyframes flow{to{stroke-dashoffset:-200}}
    @keyframes in{from{opacity:0}to{opacity:1}}
    @keyframes tw{50%{opacity:.15}}
    @keyframes breathe{50%{opacity:.62}}
    @keyframes rise{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
    @keyframes wipe{from{transform:scaleX(0)}to{transform:scaleX(1)}}
    .fade{animation:in 2.2s ease both}
    .gl{animation:breathe 6s ease-in-out infinite}
    .f2{animation:flow 4.6s linear infinite}
    .w1{transform-origin:36px 0;animation:wipe 1.5s cubic-bezier(.75,0,.15,1) .3s both}
    .w2{transform-origin:36px 0;animation:wipe 1.5s cubic-bezier(.75,0,.15,1) .55s both}
    .r{animation:rise 1.1s cubic-bezier(.2,.8,.2,1) 1.1s both}
    .tw{animation:tw 4s ease-in-out infinite}
    """
    tr = -.045
    inner = W - 2 * M
    s1, s2 = fit("ISHAN", BOLD, inner + 8, 400, tr), fit("GITE", BOLD, inner + 8, 500, tr)
    cap = .70
    y1 = 560 + s1 * cap
    y2 = y1 + 26 + s2 * cap
    seed = int(hashlib.sha1(str(st["total"]).encode()).hexdigest()[:6], 16) % 10000 + 11
    f1 = field_paths(420, seed, (0, 540, W, y2 + 20), steps=(22, 44), step=8, drift=.6)
    rnd = random.Random(5)
    stars = []
    for k in range(120):
        x, y = rnd.uniform(0, W), rnd.uniform(70, 560)
        if math.hypot(x - cx, y - cy) < 130:
            continue
        stars.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice((.7, .9, 1.4))}" fill="{BONE}" opacity="{rnd.uniform(.2, .7):.2f}"'
                     + (f' class="tw" style="animation-delay:-{rnd.uniform(0, 4):.1f}s"' if k % 5 == 0 else "") + '/>')
    b = [f'<defs>'
         f'<linearGradient id="dop" gradientUnits="userSpaceOnUse" x1="{cx - 24 * s:.0f}" x2="{cx + 24 * s:.0f}" y1="0" y2="0">'
         f'<stop offset="0" stop-color="{HOT}"/><stop offset=".2" stop-color="#ff9a4d"/><stop offset=".36" stop-color="#fff4e6"/>'
         f'<stop offset=".5" stop-color="#ffb37a"/><stop offset=".68" stop-color="{HOT}"/><stop offset="1" stop-color="#7a2600"/></linearGradient>'
         f'<radialGradient id="halo"><stop offset="0" stop-color="{HOT}" stop-opacity=".34"/><stop offset=".5" stop-color="{HOT}" stop-opacity=".10"/><stop offset="1" stop-color="{HOT}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="dn" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
         f'<linearGradient id="nmg" x1="0" x2="1"><stop offset="0" stop-color="#ff7a33"/><stop offset=".5" stop-color="{HOT}"/><stop offset="1" stop-color="#c93d00"/></linearGradient>'
         f'<filter id="bl" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="9"/></filter>'
         f'<g id="N" fill="none" stroke-linecap="round">{f1}</g>'
         f'<clipPath id="n1"><text class="a" x="{M - 8}" y="{y1:.1f}" font-size="{s1:.1f}" font-weight="700" letter-spacing="{s1 * tr:.2f}">ISHAN</text></clipPath>'
         f'<clipPath id="n2"><text class="a" x="{M - 12}" y="{y2:.1f}" font-size="{s2:.1f}" font-weight="700" letter-spacing="{s2 * tr:.2f}">GITE</text></clipPath>'
         f'</defs>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         "".join(stars),
         f'<ellipse cx="{cx}" cy="{cy}" rx="440" ry="250" fill="url(#halo)"/>',
         f'<g class="fade"><g transform="rotate({tilt} {cx} {cy})" fill="none" stroke="url(#dop)">',
         f'<circle cx="{cx}" cy="{cy}" r="{5.196 * s:.1f}" fill="#05070a" stroke="none"/>',
         f'<g stroke-width="1.3" stroke="#ffe2c7">{ghosts}</g>',
         f'<g>{"".join(lines)}</g>',
         f'<g class="gl" filter="url(#bl)" stroke-width="7" opacity=".9">{"".join(glow)}</g>',
         f'<g stroke="#fffaf3" stroke-width="2" stroke-linecap="round" stroke-opacity=".85">{"".join(light)}</g>',
         '</g></g>',
         f'<rect y="440" width="{W}" height="150" fill="url(#dn)"/>',
         ]
    for cls, clip, y, sz in (("w1", "n1", y1, s1), ("w2", "n2", y2, s2)):
        b.append(f'<g class="{cls}"><g clip-path="url(#{clip})">'
                 f'<rect y="{y - sz:.0f}" width="{W}" height="{sz * 1.2:.0f}" fill="url(#nmg)"/>'
                 f'<use href="#N" stroke="{BG}" stroke-opacity=".5" stroke-width="1.6"/>'
                 f'<use class="f2" href="#N" stroke="#fff6ee" stroke-opacity=".95" stroke-width="2" stroke-dasharray="12 188"/>'
                 f'</g></g>')
    b.append(rule(56))
    b.append(label(M, 40, "FINTECH / AI / INFRASTRUCTURE", fill=BONE))
    b.append(label(W - M, 40, f"{st['total']} CONTRIBUTIONS / 52 WEEKS", anchor="end"))
    b.append(label(M, 506, "EACH ORBIT IS ONE WEEK OF COMMITS", fill=BONE))
    b.append(label(M, 530, "BRIGHTER = BUSIER, INNERMOST = NOW"))
    b.append(label(W - M, 506, "LIGHT PATHS RAY-TRACED", anchor="end"))
    b.append(label(W - M, 530, "SCHWARZSCHILD METRIC, 80\u00b0", anchor="end"))
    tag = "Building the layer everyone else imports."
    ts = fit(tag, ITAL, inner, 80)
    b.append(f'<g class="r">{T(M, f"{y2 + 92:.0f}", tag, cls="s i", size=f"{ts:.1f}")}</g>')
    H = round(y2 + 128)
    b[1] = f'<rect width="{W}" height="{H}" fill="{BG}"/>'
    return svg(W, H, "".join(b), css, title="Ishan Gite: fintech, AI and infrastructure")


# ═════════════════════════════════════════════════════════════════════════════
# TICKER
# ═════════════════════════════════════════════════════════════════════════════
FACTS = ["1.25M PRIVATE-LOAN RECORDS", "48 PLANTED LIES, 0 GOT THROUGH", "RAFT + HNSW + TLA+",
         "74 ATTACKS, 0 LANDED", "SCHWARZSCHILD IN SVG", "BUILT ON A MACBOOK AIR"]


def ticker() -> str:
    H, size, x, parts = 92, 34, 0.0, []
    for f in FACTS:
        parts.append(T(f"{x:.1f}", 58, f, cls="a", size=size, weight=700, ls=-.4))
        x += width(f, BOLD, size, -.4) + 34
        parts.append(f'<circle cx="{x:.1f}" cy="46" r="6" fill="{HOT}"/>')
        x += 34
    css = f"@keyframes go{{to{{transform:translateX(-{x:.1f}px)}}}}.go{{animation:go 34s linear infinite}}"
    one = "".join(parts)
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', rule(1, .3, 0, W), rule(H - 1, .3, 0, W),
         f'<defs><g id="t">{one}</g></defs><g class="go"><use href="#t"/><use href="#t" x="{x:.1f}"/></g>']
    return svg(W, H, "".join(b), css, title=". ".join(f.capitalize() for f in FACTS))


# ═════════════════════════════════════════════════════════════════════════════
# PROJECT PANELS: one illustration each, drawn from the project itself
# ═════════════════════════════════════════════════════════════════════════════
def art_marks():
    """Pluralsight senior debt as two managers reported it to the SEC (trapdoor-marks explorer)."""
    golub = [100, 100, 99, 100, 99, 99, 97, 50]
    ares = [100, 97.9, 97.9, 97, 94, 89, 84.9, 48]
    X = lambda i: 60 + i * (760 / 7)
    Y = lambda v: 92 + (100 - v) * 3.9
    line = lambda a: "M" + "L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(a))
    area = line(golub) + "L" + "L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in reversed(list(enumerate(ares)))) + "z"
    css = """@keyframes dr{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.dr{stroke-dasharray:100;animation:dr 2.6s cubic-bezier(.5,0,.2,1) both}
    @keyframes ga{0%,40%{opacity:0}100%{opacity:1}}.ga{animation:ga 3.2s ease both}@keyframes pu{50%{r:13;opacity:.2}}.pu{animation:pu 2.4s ease-in-out infinite}"""
    b = [f'<path class="ga" d="{area}" fill="{HOT}" fill-opacity=".20"/>']
    for v in (100, 75, 50):
        b.append(f'<line x1="60" x2="820" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="{BONE}" stroke-opacity=".12" stroke-dasharray="2 7"/>')
        b.append(label(838, f"{Y(v) + 5:.0f}", str(v), size=16, ls=0))
    b.append(f'<line x1="{X(5):.0f}" x2="{X(5):.0f}" y1="{Y(99):.0f}" y2="{Y(89):.0f}" stroke="{BONE}" stroke-width="2"/>')
    for a, c in ((golub, BONE), (ares, HOT)):
        b.append(f'<path class="dr" pathLength="100" d="{line(a)}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>')
        b.append(f'<circle class="pu" cx="{X(5):.0f}" cy="{Y(a[5]):.0f}" r="8" fill="{c}" opacity=".5"/><circle cx="{X(5):.0f}" cy="{Y(a[5]):.0f}" r="6" fill="{c}"/>')
    b.append(T(f"{X(5) - 14:.0f}", f"{Y(99) - 14:.0f}", "Golub 99", cls="a", size=24, weight=700, anchor="end"))
    b.append(T(f"{X(5) - 14:.0f}", f"{Y(89) + 32:.0f}", "Ares 89", cls="a", size=24, weight=700, anchor="end", fill=HOT))
    b.append(T(60, 208, "Same borrower. Same day.", cls="s i", size=34))
    b.append(T(60, 246, "Six months later, about 50.", cls="s i", size=34, fill=DIM))
    b.append(label(60, 284, "PLURALSIGHT DEBT PER 100 OWED. GAP: 31 DEC 2023"))
    return "".join(b), css


def art_chain():
    names = ["READ", "MODEL", "REVIEW", "GUARD", "WIRE"]
    xs = [90, 260, 430, 610, 800]
    y = 140
    css = """@keyframes lie{0%{transform:translateX(0);opacity:0}6%{opacity:1}62%{transform:translateX(474px);opacity:1}70%,100%{transform:translateX(474px);opacity:0}}
    .lie{animation:lie 5s cubic-bezier(.5,0,.5,1) infinite}
    @keyframes gate{0%,58%{stroke-width:3;fill-opacity:.08}66%{stroke-width:9;fill-opacity:.6}100%{stroke-width:3;fill-opacity:.08}}.gate{animation:gate 5s infinite}
    @keyframes blk{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}.blk{animation:blk .7s ease both}"""
    b = [f'<line x1="{xs[0]}" x2="{xs[3]}" y1="{y}" y2="{y}" stroke="{BONE}" stroke-opacity=".4" stroke-width="2"/>',
         f'<line x1="{xs[3]}" x2="{xs[4]}" y1="{y}" y2="{y}" stroke="{BONE}" stroke-opacity=".4" stroke-width="2" stroke-dasharray="4 8"/>']
    for k, (n, x) in enumerate(zip(names, xs)):
        if n == "GUARD":
            b.append(f'<path d="M{x},{y - 58}L{x + 50},{y - 29}V{y + 29}L{x},{y + 58}L{x - 50},{y + 29}V{y - 29}z" fill="{BG}"/>')
            b.append(f'<path class="gate" d="M{x},{y - 58}L{x + 50},{y - 29}V{y + 29}L{x},{y + 58}L{x - 50},{y + 29}V{y - 29}z" fill="{HOT}" fill-opacity=".08" stroke="{HOT}" stroke-width="3"/>')
            b.append(T(x, y + 6, n, size=18, weight=600, anchor="middle", ls=1))
        else:
            b.append(f'<circle cx="{x}" cy="{y}" r="44" fill="{BG}" stroke="{BONE}" stroke-width="2" stroke-opacity="{.45 if n == "WIRE" else .9}"/>')
            b.append(T(x, y + 6, n, size=17, weight=600, anchor="middle", ls=.5, fill=DIM if n == "WIRE" else BONE))
    b.append(f'<g class="lie"><circle cx="{xs[0]}" cy="{y}" r="26" fill="{HOT}" opacity=".35"/><circle cx="{xs[0]}" cy="{y}" r="13" fill="{HOT}"/></g>')
    prev = "0" * 64                                        # a real SHA-256 chain over the step names
    for k, n in enumerate(names):
        prev = hashlib.sha256((prev + n).encode()).hexdigest()
        x = 44 + k * 166
        b.append(f'<g class="blk" style="animation-delay:{.3 + k * .25:.2f}s"><rect x="{x}" y="234" width="148" height="50" fill="none" stroke="{BONE}" stroke-opacity=".35"/>'
                 f'{T(x + 74, 265, prev[:10], size=18, anchor="middle", fill=HOT if n == "GUARD" else DIM)}</g>')
        if k:
            b.append(f'<line x1="{x - 18}" x2="{x}" y1="259" y2="259" stroke="{BONE}" stroke-opacity=".35"/>')
    return "".join(b), css


def art_hnsw():
    """Three layers of a small-world graph and an actual greedy descent to a query."""
    rnd = random.Random(21)
    layers = [(9, 98), (24, 177), (64, 256)]
    pts = [(rnd.random(), rnd.random()) for _ in range(64)]
    q = (.83, .62)
    P = lambda p, y: (110 + p[0] * 600 + p[1] * 90, y - 34 + p[1] * 68)
    dist = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    b, path, cur = [], [], min(range(9), key=lambda k: pts[k][0])
    for n, y in layers:
        c = [P(p, y) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
        b.append('<path d="M' + "L".join(f"{x:.0f},{yy:.0f}" for x, yy in c) + f'z" fill="{BONE}" fill-opacity=".03" stroke="{BONE}" stroke-opacity=".22"/>')
        near = {k: sorted((j for j in range(n) if j != k), key=lambda j: dist(pts[k], pts[j]))[:4] for k in range(n)}
        adj = {k: set(v) for k, v in near.items()}
        for k, v in near.items():
            for j in v:
                adj[j].add(k)
        e = "".join(f"M{P(pts[k], y)[0]:.0f},{P(pts[k], y)[1]:.0f}L{P(pts[j], y)[0]:.0f},{P(pts[j], y)[1]:.0f}" for k in adj for j in adj[k] if k < j)
        b.append(f'<path d="{e}" stroke="{BONE}" stroke-opacity=".2" fill="none"/>')
        path.append(P(pts[cur], y))
        while True:
            best = min(adj[cur], key=lambda j: dist(pts[j], q))
            if dist(pts[best], q) >= dist(pts[cur], q):
                break
            cur = best
            path.append(P(pts[cur], y))
        b += [f'<circle cx="{P(pts[k], y)[0]:.0f}" cy="{P(pts[k], y)[1]:.0f}" r="{4 if n < 60 else 3}" fill="{BONE}" opacity=".8"/>' for k in range(n)]
    d = "M" + "L".join(f"{x:.0f},{y:.0f}" for x, y in path)
    ex, ey = path[-1]
    css = """@keyframes hop{0%{stroke-dashoffset:100}55%,90%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}.hop{stroke-dasharray:100;animation:hop 5s ease-in-out infinite}
    @keyframes hit{0%,50%{transform:scale(.2);opacity:0}60%{opacity:1}90%{transform:scale(1);opacity:.9}100%{transform:scale(1.4);opacity:0}}.hit{transform-box:fill-box;transform-origin:center;animation:hit 5s ease-out infinite}"""
    b.append(f'<path d="{d}" fill="none" stroke="{HOT}" stroke-opacity=".25" stroke-width="3"/>')
    b.append(f'<path class="hop" pathLength="100" d="{d}" fill="none" stroke="{HOT}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    b.append(f'<circle class="hit" cx="{ex:.0f}" cy="{ey:.0f}" r="20" fill="none" stroke="{HOT}" stroke-width="3"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="7" fill="{HOT}"/>')
    for k, (_, y) in enumerate(layers):
        b.append(label(W - M, y + 5, f"LAYER {2 - k}", anchor="end"))
    return "".join(b), css


def art_shield():
    rnd, cx, cy = random.Random(9), 450, 184
    css = """@keyframes inb{0%{stroke-dashoffset:22}60%,100%{stroke-dashoffset:-100}}.inb{stroke-dasharray:22 200;animation:inb 4s linear infinite}
    @keyframes sp{to{transform:rotate(360deg)}}.sp{transform-origin:450px 184px;animation:sp 26s linear infinite}.sq{transform-origin:450px 184px;animation:sp 17s linear infinite reverse}
    @keyframes cor{50%{opacity:.5}}.cor{animation:cor 3s ease-in-out infinite}"""
    b = [f'<defs><radialGradient id="orb"><stop offset="0" stop-color="#fff4e6"/><stop offset=".35" stop-color="#ff9a4d"/><stop offset="1" stop-color="{HOT}" stop-opacity="0"/></radialGradient></defs>']
    for k in range(74):                                    # one ray per attack in the test suite
        a = math.tau * k / 74 + rnd.uniform(-.03, .03)
        r1 = min(abs(440 / (math.cos(a) or 1e-6)), abs(128 / (math.sin(a) or 1e-6)))
        c, s_ = math.cos(a), math.sin(a)
        p = f"M{cx + c * r1:.0f},{cy + s_ * r1:.0f}L{cx + c * 108:.0f},{cy + s_ * 108:.0f}"
        b.append(f'<path d="{p}" stroke="{BONE}" stroke-opacity=".16"/><path class="inb" pathLength="100" d="{p}" stroke="{BONE}" stroke-width="2.4" style="animation-delay:-{rnd.uniform(0, 4):.2f}s"/>'
                 f'<circle cx="{cx + c * 108:.0f}" cy="{cy + s_ * 108:.0f}" r="3" fill="{HOT}"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="102" fill="{BG}" stroke="{HOT}" stroke-width="4"/>')
    b.append(f'<g class="sp" fill="none" stroke="{HOT}"><circle cx="{cx}" cy="{cy}" r="86" stroke-width="9" stroke-dasharray="3 9" opacity=".7"/></g>')
    b.append(f'<g class="sq" fill="none" stroke="{BONE}"><circle cx="{cx}" cy="{cy}" r="68" stroke-width="2" stroke-dasharray="55 22"/></g>')
    b.append(f'<circle class="cor" cx="{cx}" cy="{cy}" r="56" fill="url(#orb)"/>')
    return "".join(b), css


def art_call():
    rnd, n, cut, y = random.Random(4), 74, 49, 168
    css = """@keyframes vo{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}.vo{transform-box:fill-box;transform-origin:center;animation:vo 1.1s ease-in-out infinite}
    @keyframes bk{50%{opacity:.25}}.bk{animation:bk 1.2s steps(1) infinite}"""
    b = []
    for k in range(n):
        x = 44 + k * 11
        if k < cut:
            h = 24 + 178 * abs(math.sin(k * .37) * math.sin(k * .11 + .6)) * rnd.uniform(.6, 1)
            b.append(f'<rect class="vo" x="{x}" y="{y - h / 2:.0f}" width="5" height="{h:.0f}" rx="2.5" fill="{HOT if k > cut - 13 else BONE}" style="animation-delay:-{rnd.uniform(0, 1.1):.2f}s"/>')
        elif k > cut + 1:
            b.append(f'<rect x="{x}" y="{y - 2}" width="5" height="4" rx="2" fill="{BONE}" opacity=".4"/>')
    x = 44 + cut * 11 + 6
    b.append(f'<line x1="{x}" x2="{x}" y1="64" y2="282" stroke="{HOT}" stroke-width="5"/>')
    b.append(f'<circle class="bk" cx="52" cy="78" r="7" fill="{HOT}"/>{label(70, 84, "UNKNOWN CALLER, STILL ON THE LINE", size=16, fill=BONE)}')
    b.append(f'<g fill="{HOT}"><rect x="{x + 30}" y="84" width="11" height="40"/><rect x="{x + 50}" y="84" width="11" height="40"/></g>')
    b.append(T(x + 78, 115, "Payment paused", cls="a", size=25, weight=700, ls=-.8))
    b.append(T(x + 30, 226, "Cool off. Call family.", cls="s i", size=30))
    b.append(T(x + 30, 262, "You still decide.", cls="s i", size=30, fill=DIM))
    return "".join(b), css


def art_orbits():
    cx, cy, R = 450, 178, 104
    g = []
    for k in range(1, 6):
        g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{R * math.sin(math.pi * k / 12):.1f}" ry="{R}"/>')
    for k in range(-4, 5):
        yy = R * math.sin(k * math.pi / 10)
        g.append(f'<ellipse cx="{cx}" cy="{cy + yy:.1f}" rx="{math.sqrt(R * R - yy * yy):.1f}" ry="{math.sqrt(R * R - yy * yy) * .16:.1f}"/>')
    b = [f'<defs><radialGradient id="gl" cx=".35" cy=".35"><stop offset="0" stop-color="{HOT}" stop-opacity=".5"/><stop offset="1" stop-color="{HOT}" stop-opacity=".04"/></radialGradient></defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#gl)" stroke="{BONE}" stroke-width="2"/>',
         f'<g fill="none" stroke="{BONE}" stroke-opacity=".32" transform="rotate(-18 {cx} {cy})">{"".join(g)}</g>']
    tracks = [(-16, 330, 62, 11), (14, 262, 78, 8.5), (48, 190, 60, 6.5)]
    sats = [3, 3, 2]                                       # the benchmark fleet has eight satellites
    for j, (rot, rx, ry, dur) in enumerate(tracks):
        p = f"M{cx - rx},{cy}a{rx},{ry} 0 1,1 {2 * rx},0a{rx},{ry} 0 1,1 {-2 * rx},0z"
        b.append(f'<g transform="rotate({rot} {cx} {cy})"><path d="{p}" fill="none" stroke="{HOT}" stroke-opacity=".55" stroke-width="1.6"/>')
        for k in range(sats[j]):
            b.append(f'<g><path d="M-19,-5h13v10h-13zM6,-5h13v10h-13z" fill="{HOT}"/><rect x="-5" y="-7" width="10" height="14" fill="{BONE}"/>'
                     f'<animateMotion path="{p}" dur="{dur}s" begin="-{dur * k / sats[j]:.2f}s" repeatCount="indefinite" rotate="auto"/></g>')
        b.append("</g>")
    return "".join(b), ""


WORK = [
    # repo, name, line, stat, what the stat means (two short lines), stack, art
    ("trapdoor-marks", "Trapdoor", "Finds private loans that lenders can't agree on.",
     "1.25M", ("holding records rebuilt", "from raw SEC filings"), "PYTHON / POLARS / SEC EDGAR", art_marks),
    ("Thanatos", "Thanatos", "A kill switch for AI agents that move money.",
     "48 to 0", ("planted lies reaching the last step,", "without and with the guard*"), "PYTHON / AI SECURITY", art_chain),
    ("Strata", "Strata", "A distributed vector database, from scratch.",
     "3", ("TLA+ specs behind its consensus", "and transaction protocols"), "RUST / RAFT / HNSW / TLA+", art_hnsw),
    ("Ragnarok", "Ragnarok", "An AI agent that assumes it's been hacked.",
     "0 / 74", ("attacks that succeeded", "in its own security tests"), "PYTHON / LOCAL LLMS / TEAM", art_shield),
    ("Kavach", "Kavach", "Breaks a scammer's grip before the money moves.",
     "230+", ("automated tests on the engine", "that decides when to step in"), "KOTLIN / ANDROID / TEAM", art_call),
    ("Quasar-Compute", "Quasar", "Puts the data centre in orbit, then keeps it alive.",
     "+4.1 yrs", ("simulated fleet life, against its", "own earlier look-ahead scheduler"), "PYTHON / ORBITAL PHYSICS", art_orbits),
]


def work_head() -> str:
    H = 190
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         T(M - 5, 130, "Selected work", cls="a", size=f"{fit('Selected work', BOLD, W - 2 * M - 4, 150, -.045):.0f}", weight=700, ls=-5.5),
         label(M, 176, "SIX SYSTEMS. CLICK ANY PANEL TO OPEN THE CODE.", size=17)]
    return svg(W, H, "".join(b), title="Selected work")


def panel(i, item) -> str:
    repo, name, line, stat, what, stack, art = item
    H = 612
    a, css = art()
    css += "@keyframes rise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}.r{animation:rise .9s cubic-bezier(.2,.8,.2,1) both}"
    ls_ = fit(line, ITAL, W - 2 * M, 42)
    ss = fit(stat, BOLD, 400, 84, -.04)
    sw = width(stat, BOLD, ss, -.04 * ss)
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', rule(1, .55),
         label(M, 36, f"{i + 1:02d}", size=18, fill=HOT, weight=600), label(W - M, 36, stack, size=16, anchor="end", fill=BONE),
         a, '<g class="r">',
         T(M - 5, 396, name, cls="a", size=118, weight=700, ls=-5),
         T(M, 468, line, cls="s i", size=f"{ls_:.1f}", fill=BONE),
         "</g>", rule(500, .18),
         T(M - 2, 574, stat, cls="a", size=f"{ss:.0f}", weight=700, fill=HOT, ls=f"{-.04 * ss:.2f}"),
         T(f"{M + sw + 22:.0f}", 548, what[0], cls="a", size=21, weight=500, fill=BONE),
         T(f"{M + sw + 22:.0f}", 574, what[1], cls="a", size=21, weight=500, fill=BONE),
         f'<circle cx="{W - M - 29}" cy="554" r="29" fill="none" stroke="{HOT}" stroke-width="2"/>', arrow(W - M - 37, 562, 16, w=3)]
    return svg(W, H, "".join(b), css, title=f"{name}: {line}")


# ═════════════════════════════════════════════════════════════════════════════
# SMALLER TILES, two to a row
# ═════════════════════════════════════════════════════════════════════════════
TILES = [
    ("b-tree", "B-TreeStorageSystem", "B+Tree Store", "A database you can watch think.", "C++20 / TEAM"),
    ("eyesup", "EyesUp", "EyesUp", "A voice copilot for gig riders.", "KOTLIN / TEAM"),
    ("tungsten", "Tungsten-CC", "Tungsten-CC", "A C compiler, pass by pass.", "C / IN PROGRESS"),
    ("axiom", "Axiom-FSM", "Axiom-FSM", "Parsers from state machines.", "C++ / ON RAGEL"),
    ("tumour", "Spatio-Temporal-Tumour-Detection", "Tumour U-Net", "Predicts a tumour's next shape.", "PYTORCH / RESEARCH"),
    ("harness", "LLM--HARNESS", "LLM Harness", "Breaks models, then hardens them.", "FASTAPI / TEAM"),
]
TW = 450


def sigil(cx, cy, r, key):
    h = hashlib.sha1(key.encode()).digest()
    k, dd = [2, 3, 5, 7, 4, 6][h[0] % 6], [1, 1, 2, 3, 1, 2][h[1] % 6]
    loops = dd * (2 if (k * dd) % 2 == 0 else 1)
    pts = [(cx + r * math.cos(k / dd * t) * math.cos(t), cy + r * math.cos(k / dd * t) * math.sin(t))
           for t in (math.tau * loops * i / 240 for i in range(241))]
    d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<g style="transform-origin:{cx}px {cy}px;animation:spin {18 + h[2] % 14}s linear infinite">'
            f'<path d="{d}" fill="none" stroke="{BONE}" stroke-opacity=".25"/>'
            f'<path d="{d}" fill="none" stroke="{HOT}" stroke-width="2.2" pathLength="100" stroke-dasharray="22 78" '
            f'style="animation:trace {4 + h[3] % 4}s linear infinite"/></g>')


SPIN = "@keyframes spin{to{transform:rotate(360deg)}}@keyframes trace{to{stroke-dashoffset:-100}}"


def tile(item) -> str:
    _, repo, name, line, stack = item
    H = 226
    b = [f'<rect width="{TW}" height="{H}" fill="{BG}"/>',
         f'<rect x="8" y="8" width="{TW - 16}" height="{H - 16}" fill="{BONE}" fill-opacity=".025" stroke="{BONE}" stroke-opacity=".22"/>',
         sigil(TW - 60, 58, 35, repo), label(30, 46, stack),
         T(28, 142, name, cls="a", size=f"{fit(name, BOLD, TW - 60, 56, -.04):.0f}", weight=700, ls=-2.1),
         T(30, 186, line, cls="s i", size=f"{fit(line, ITAL, TW - 60, 29):.1f}", fill=DIM)]
    return svg(TW, H, "".join(b), SPIN, title=f"{name}: {line}")


# ═════════════════════════════════════════════════════════════════════════════
# SIGNAL: the year as a skyline
# ═════════════════════════════════════════════════════════════════════════════
def mix(c1, c2, t):
    a, b = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (c1, c2))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def skyline(d) -> str:
    H = 806
    st = B.activity_stats(d["days"])
    days = d["days"]
    nweeks = (len(days) + 6) // 7
    mx = max([c for _, c in days] + [1])
    wx, wy, dx, dy = 14.1, 3.7, -8.6, 6.4                  # screen step per week, per weekday
    ox, oy = 96, 424
    cells = []
    for w in range(nweeks):
        g = []
        for k in range(7):
            i = w * 7 + k
            if i >= len(days):
                break
            c = days[i][1]
            x, y = ox + w * wx + k * dx, oy + w * wy + k * dy
            ax, ay, bx, by = wx * .84, wy * .84, dx * .84, dy * .84
            P = lambda *pts: "M" + "L".join(f"{p:.1f},{q:.1f}" for p, q in pts) + "z"
            if not c:
                g.append(f'<path d="{P((x, y), (x + ax, y + ay), (x + ax + bx, y + ay + by), (x + bx, y + by))}" fill="{BONE}" fill-opacity=".07"/>')
                continue
            t = math.sqrt(c / mx)
            h = 12 + 300 * t
            top = mix("#c23c00", "#ffd9bd", t)
            g.append(f'<path d="{P((x + bx, y + by - h), (x + ax + bx, y + ay + by - h), (x + ax + bx, y + ay + by), (x + bx, y + by))}" fill="{mix("#6e2200", HOT, t)}"/>'
                     f'<path d="{P((x + ax, y + ay - h), (x + ax + bx, y + ay + by - h), (x + ax + bx, y + ay + by), (x + ax, y + ay))}" fill="{mix("#3d1300", "#b23700", t)}"/>'
                     f'<path d="{P((x, y - h), (x + ax, y + ay - h), (x + ax + bx, y + ay + by - h), (x + bx, y + by - h))}" fill="{top}"/>')
        cells.append(f'<g class="w" style="animation-delay:{.2 + w * .03:.2f}s">{"".join(g)}</g>')
    months, last = [], None
    for w in range(nweeks):
        date = dt.date.fromisoformat(days[w * 7][0])
        if date.month != last:
            if last is not None and w < nweeks - 1 and date.month % 2 == 0:
                months.append(label(f"{ox + w * wx + 7 * dx - 4:.0f}", f"{oy + w * wy + 7 * dy + 22:.0f}", date.strftime("%b").upper(), size=15))
            last = date.month
    css = """@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}.w{animation:up .8s cubic-bezier(.2,.9,.2,1) both}"""
    total = str(st["total"])
    ts = fit(total, BOLD, 470, 270, -.055)
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', rule(1, .55),
         label(M, 40, "THE LAST TWELVE MONTHS, ONE TOWER PER DAY", size=16, fill=BONE),
         T(M - 12, 262, total, cls="a", size=f"{ts:.0f}", weight=700, fill=HOT, ls=f"{-.055 * ts:.1f}"),
         T(M, 314, "contributions, counted by GitHub.", cls="s i", size=36),
         "".join(cells), "".join(months)]
    bd = st["best_day"]
    facts = [(str(st["active_days"]), "ACTIVE DAYS"), (str(bd[1]), "BEST DAY"), (str(st["best_week"]), "BEST WEEK"), (str(d["repos"]), "PUBLIC REPOS")]
    for i, (n, t) in enumerate(facts):
        x = M + i * 212
        b.append(T(x - 2, H - 46, n, cls="a", size=62, weight=700, ls=-2.5))
        b.append(label(x, H - 16, t, size=16))
    return svg(W, H, "".join(b), css, title=f"{total} contributions in the last twelve months")


# ═════════════════════════════════════════════════════════════════════════════
# LINKS + COLOPHON
# ═════════════════════════════════════════════════════════════════════════════
LINKS = [("marks", "Open the loan explorer", "LIVE DEMO"), ("thanatos", "Try to fool the guard", "LIVE DEMO"),
         ("linkedin", "LinkedIn", "CONNECT"), ("email", "Email me", "GITE.ISHAN@GMAIL.COM")]


def button(item) -> str:
    key, text, kicker = item
    H, live = 130, key in ("marks", "thanatos")
    fill = f'fill="{HOT}"' if live else f'fill="none" stroke="{BONE}" stroke-opacity=".5" stroke-width="2"'
    ink = "#160600" if live else BONE
    css = "@keyframes nud{50%{transform:translate(5px,-5px)}}.nud{animation:nud 2.2s ease-in-out infinite}"
    b = [f'<rect width="{TW}" height="{H}" fill="{BG}"/><rect x="8" y="8" width="{TW - 16}" height="{H - 16}" {fill}/>',
         label(30, 46, kicker, fill=ink, weight=600),
         T(29, 94, text, cls="a", size=f"{fit(text, BOLD, TW - 120, 38, -.02):.1f}", weight=700, fill=ink, ls=-.8),
         f'<g class="nud">{arrow(TW - 62, 78, 24, ink, 4)}</g>']
    return svg(TW, H, "".join(b), css, title=f"{kicker.title()}: {text}")


def colophon() -> str:
    H = 470
    strip = field_paths(230, 77, (330, -10, W, H), steps=(20, 50), drift=0.9)
    css = "@keyframes flow{to{stroke-dashoffset:-200}}.f1{animation:flow 6s linear infinite}@keyframes blink{50%{opacity:0}}.cur{animation:blink 1s steps(1) infinite}"
    b = [f'<defs><g id="S" fill="none" stroke-linecap="round">{strip}</g>'
         f'<linearGradient id="fl" x1="0" x2="1"><stop offset=".3" stop-color="{BG}"/><stop offset=".85" stop-color="{BG}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<use href="#S" stroke="{BONE}" stroke-opacity=".1"/><use class="f1" href="#S" stroke="{HOT}" stroke-opacity=".9" stroke-width="1.8" stroke-dasharray="12 188"/>',
         f'<rect width="{W}" height="{H}" fill="url(#fl)"/>', rule(1, .55),
         T(M - 4, 186, "The next system", cls="s i", size=142, ls=-4),
         f'<text class="s i" x="{M - 4}" y="318" font-size="142" fill="{BONE}" letter-spacing="-4">starts tomorrow<tspan class="cur" fill="{HOT}">.</tspan></text>',
         rule(H - 76),
         label(M, H - 40, "HAND-WRITTEN SVG, REBUILT DAILY FROM LIVE DATA", size=16),
         label(W - M, H - 40, "ISHAN GITE", anchor="end", fill=BONE, size=16)]
    return svg(W, H, "".join(b), css, title="The next system starts tomorrow.")


# ═════════════════════════════════════════════════════════════════════════════
def main():
    d = B.fetch_data()
    for p in list(OUT.rglob("*.svg")):
        p.unlink()
    for sub in ("work", "more", "links"):
        (OUT / sub).mkdir(parents=True, exist_ok=True)
    files = {"hero": hero(d), "ticker": ticker(), "skyline": skyline(d), "colophon": colophon(), "work/head": work_head()}
    files |= {f"work/{i + 1:02d}": panel(i, w) for i, w in enumerate(WORK)}
    files |= {f"more/{t[0]}": tile(t) for t in TILES}
    files |= {f"links/{l[0]}": button(l) for l in LINKS}
    for k, v in files.items():
        (OUT / f"{k}.svg").write_text(v)
    print({k: f"{len(v) // 1024} KB" for k, v in files.items()})


if __name__ == "__main__":
    main()
