#!/usr/bin/env python3
"""
Profile visuals, v5: a live dashboard of small animated components.

Every image is hand-written SVG with CSS / SMIL animation, rebuilt daily from GitHub data.

The hero is a ray-traced picture of a black hole's disk (the method of Luminet, 1979):
light paths are integrated in the Schwarzschild metric, and each orbit is one week of
commits. The newest week is the innermost orbit, and busier weeks burn brighter.

Full-width images are 900 units wide, halves 450 and thirds 300, close to the width
GitHub shows them at.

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
BG = "#0d1117"      # GitHub dark canvas
CARD = "#0a0d13"
BONE = "#ecebe6"
DIM = "#969ba6"
HOT = "#ff5a0a"
AMB = "#ffb454"
CYN = "#4fd8eb"
VIO = "#a98bff"
GRN = "#3ddc84"
PNK = "#ff5c8a"
W = 900

FONTS = (("A", "normal", 500), ("A", "normal", 700), ("M", "normal", 400), ("M", "normal", 600), ("S", "italic", 400))
BOLD, MED, ITAL, MON = ("A", "normal", 700), ("A", "normal", 500), ("S", "italic", 400), ("M", "normal", 400)
EXTRA_CSS = (".a{font-family:A,'Instrument Sans','Helvetica Neue',Arial,sans-serif}"
             "@keyframes beam{to{stroke-dashoffset:-100}}.beam{animation:beam 7s linear infinite}"
             "@keyframes blink{50%{opacity:.2}}.led{animation:blink 2s ease-in-out infinite}")


# ── type and chrome ──────────────────────────────────────────────────────────
def T(x, y, s, cls="m", size=13, fill=BONE, weight=None, anchor=None, ls=None, extra=""):
    f = lambda v: f"{v:.1f}" if isinstance(v, float) else v
    return B.T(f(x), f(y), s, cls=cls, size=f(size), fill=fill, weight=weight, anchor=anchor, ls=ls, extra=extra)


def svg(w, h, body, css="", title=""):
    used = tuple(f for f in FONTS if f[0] != "S" or 'class="s' in body)
    return B.svg(w, h, body, EXTRA_CSS + css, fonts=used, title=title)


def label(x, y, s, anchor=None, fill=DIM, size=12, ls=1.0, weight=None):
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


def clip(s, key, size, target):
    """Cut s so it fits, marking the cut."""
    if width(s, key, size) <= target:
        return s
    while s and width(s + "...", key, size) > target:
        s = s[:-1]
    return s.rstrip(" ,;:(") + "..."


def arrow(x, y, s=10, col=BONE, w=1.8):
    return f'<path d="M{x},{y}l{s},{-s}m{-s * .75:.1f},0h{s * .75:.1f}v{s * .75:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


def card(w, h, title, tag, body, acc=HOT, css="", alt="", link=False):
    """Glass card: dot grid, corner glow, gradient edge and a light that runs around the border."""
    n = int(hashlib.sha1(title.encode()).hexdigest()[:4], 16) % 70 / 10
    b = [f'<defs><linearGradient id="ed" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{acc}" stop-opacity=".75"/><stop offset=".35" stop-color="{BONE}" stop-opacity=".16"/><stop offset="1" stop-color="{BONE}" stop-opacity=".10"/></linearGradient>'
         f'<radialGradient id="gw" cx="0" cy="0" r="1"><stop offset="0" stop-color="{acc}" stop-opacity=".20"/><stop offset=".7" stop-color="{acc}" stop-opacity="0"/></radialGradient>'
         f'<pattern id="dt" width="15" height="15" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".8" fill="{BONE}" opacity=".10"/></pattern>'
         f'<clipPath id="cc"><rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="14"/></clipPath></defs>',
         f'<rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="14" fill="{CARD}"/>',
         f'<g clip-path="url(#cc)"><rect width="{w}" height="{h}" fill="url(#dt)"/><rect width="{w}" height="{h}" fill="url(#gw)"/>',
         f'<line x1="6" x2="{w - 6}" y1="40" y2="40" stroke="{BONE}" stroke-opacity=".09"/>',
         body, "</g>",
         f'<circle class="led" cx="24" cy="23" r="4" fill="{acc}"/>', label(37, 27, title, fill=BONE, weight=600),
         label(w - (40 if link else 22), 27, tag, anchor="end", size=11.5, ls=.6), arrow(w - 32, 28, 9, acc) if link else "",
         f'<rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="14" fill="none" stroke="url(#ed)" stroke-width="1.2"/>',
         f'<rect class="beam" x="6" y="6" width="{w - 12}" height="{h - 12}" rx="14" fill="none" stroke="{acc}" stroke-width="2.2" stroke-linecap="round" pathLength="100" stroke-dasharray="7 93" style="animation-delay:-{n}s"/>']
    return svg(w, h, "".join(b), css, title=alt or title)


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


def mix(c1, c2, t):
    a, b = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (c1, c2))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


# ═════════════════════════════════════════════════════════════════════════════
# HERO
# ═════════════════════════════════════════════════════════════════════════════
ROLES = ["private-credit forensics", "guardrails for AI agents", "distributed databases", "on-device intelligence"]


def hero(d) -> str:
    H = 520
    st = B.activity_stats(d["days"])
    weeks = st["weeks"][::-1]                 # newest first = innermost
    mx = max(weeks + [1])
    cx, cy, s, tilt = 628, 226, 15.5, -11
    lens = Lens(80)
    r_in, r_out = 6.0, 25.0                   # innermost stable orbit is r = 6M
    glow, lines, light = [], [], []
    for k, wv in enumerate(weeks):
        r = r_in + (r_out - r_in) * k / max(1, len(weeks) - 1)
        heat = math.sqrt(wv / mx)
        lines.append(f'<path id="o{k}" d="{closed(lens.orbit(r), cx, cy, s)}" stroke-opacity="{.18 + .82 * heat:.2f}" stroke-width="{.9 + 1.7 * heat:.1f}"/>')
        if heat > .2 or k < 4:
            glow.append(f'<use href="#o{k}"/>')
        dur = 5.0 * (r / r_in) ** 1.5         # Kepler: period grows as r^1.5
        light.append(f'<use href="#o{k}" stroke-dasharray="22 {240 + 40 * (k % 5)}" style="animation:orb{k % 5} {dur:.1f}s linear -{(k * 37 % 50) / 10:.1f}s infinite"/>')
    ghosts = "".join(f'<path d="{closed(lens.orbit(r, 1), cx, cy, s)}" stroke-opacity="{o}"/>'
                     for r, o in ((6, .95), (7, .8), (9, .6), (13, .4), (22, .25)))
    n, slot = len(ROLES), 100 / len(ROLES)
    css = "".join(f"@keyframes orb{j}{{to{{stroke-dashoffset:{-3 * (262 + 40 * j)}}}}}" for j in range(5)) + f"""
    @keyframes tw{{50%{{opacity:.1}}}}.tw{{animation:tw 4s ease-in-out infinite}}
    @keyframes breathe{{50%{{opacity:.55}}}}.gl{{animation:breathe 6s ease-in-out infinite}}
    @keyframes sheen{{0%{{transform:translateX(-520px)}}55%,100%{{transform:translateX(700px)}}}}.sheen{{animation:sheen 6s ease-in-out infinite}}
    @keyframes role{{0%{{opacity:0;transform:translateY(12px)}}3%,{slot - 3:.1f}%{{opacity:1;transform:none}}{slot:.1f}%,100%{{opacity:0;transform:translateY(-12px)}}}}
    .ro{{opacity:0;animation:role {n * 3}s ease infinite}}
    @keyframes scan{{0%{{transform:translateY(0);opacity:0}}10%,90%{{opacity:.5}}100%{{transform:translateY(400px);opacity:0}}}}.scan{{animation:scan 7s linear infinite}}
    @keyframes ret{{to{{transform:rotate(360deg)}}}}.ret{{transform-origin:{cx}px {cy}px;animation:ret 40s linear infinite}}
    @keyframes pu{{50%{{opacity:.25}}}}.pu{{animation:pu 1.6s ease-in-out infinite}}"""
    rnd, stars = random.Random(5), []
    for k in range(150):
        x, y = rnd.uniform(10, W - 10), rnd.uniform(10, 420)
        if math.hypot(x - cx, y - cy) > 95:
            stars.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice((.6, .8, 1.2))}" fill="{BONE}" opacity="{rnd.uniform(.2, .75):.2f}"'
                         + (f' class="tw" style="animation-delay:-{rnd.uniform(0, 4):.1f}s"' if k % 4 == 0 else "") + '/>')
    nm = f'x="40" y="218" font-size="96" font-weight="700" letter-spacing="-4.6"'
    corner = lambda x, y, a, b_: f'<path d="M{x + 22 * a},{y}H{x}V{y + 22 * b_}" fill="none" stroke="{HOT}" stroke-width="2"/>'
    b = [f'<defs><linearGradient id="dop" gradientUnits="userSpaceOnUse" x1="{cx - 24 * s:.0f}" x2="{cx + 24 * s:.0f}" y1="0" y2="0">'
         f'<stop offset="0" stop-color="{HOT}"/><stop offset=".2" stop-color="#ff9a4d"/><stop offset=".36" stop-color="#fff4e6"/><stop offset=".5" stop-color="#ffb37a"/><stop offset=".68" stop-color="{HOT}"/><stop offset="1" stop-color="#8f2c00"/></linearGradient>'
         f'<radialGradient id="halo"><stop offset="0" stop-color="{HOT}" stop-opacity=".40"/><stop offset=".5" stop-color="{HOT}" stop-opacity=".11"/><stop offset="1" stop-color="{HOT}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="lf" x1="0" x2="1"><stop offset="0" stop-color="#07090d"/><stop offset=".34" stop-color="#07090d" stop-opacity=".82"/><stop offset=".58" stop-color="#07090d" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="{HOT}" stop-opacity="0"/><stop offset=".5" stop-color="{HOT}"/><stop offset="1" stop-color="{HOT}" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="ed" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{HOT}" stop-opacity=".8"/><stop offset=".4" stop-color="{BONE}" stop-opacity=".15"/><stop offset="1" stop-color="{HOT}" stop-opacity=".5"/></linearGradient>'
         f'<filter id="bl" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>'
         f'<pattern id="gr" width="45" height="45" patternUnits="userSpaceOnUse"><path d="M45,0H0V45" fill="none" stroke="{BONE}" stroke-opacity=".045"/></pattern>'
         f'<clipPath id="cc"><rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18"/></clipPath><clipPath id="nm"><text class="a" {nm}>Ishan Gite</text></clipPath></defs>',
         f'<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="#07090d"/><rect width="{W}" height="{H}" fill="url(#gr)"/>', "".join(stars),
         f'<ellipse cx="{cx}" cy="{cy}" rx="360" ry="215" fill="url(#halo)"/>',
         f'<g transform="rotate({tilt} {cx} {cy})" fill="none" stroke="url(#dop)"><circle cx="{cx}" cy="{cy}" r="{5.196 * s:.1f}" fill="#020305" stroke="none"/>',
         f'<g stroke-width="1.1" stroke="#ffe2c7">{ghosts}</g><g>{"".join(lines)}</g>',
         f'<g class="gl" filter="url(#bl)" stroke-width="6" opacity=".9">{"".join(glow)}</g>',
         f'<g stroke="#fffaf3" stroke-width="1.6" stroke-linecap="round" stroke-opacity=".9">{"".join(light)}</g></g>',
         f'<g class="ret" fill="none" stroke="{BONE}"><circle cx="{cx}" cy="{cy}" r="186" stroke-opacity=".28" stroke-dasharray="2 10"/><circle cx="{cx}" cy="{cy}" r="196" stroke-opacity=".5" stroke-dasharray="46 570"/></g>',
         f'<rect width="{W}" height="{H}" fill="url(#lf)"/><rect class="scan" x="0" y="20" width="{W}" height="1.2" fill="{HOT}"/>']
    # identity
    b += [f'<rect x="40" y="92" width="268" height="28" rx="14" fill="{HOT}" fill-opacity=".12" stroke="{HOT}" stroke-opacity=".6"/><circle class="pu" cx="57" cy="106" r="4" fill="{HOT}"/>',
          label(70, 110.5, "FINTECH / AI / INFRASTRUCTURE", fill=BONE, size=12, ls=.35),
          f'<text class="a" {nm} fill="{BONE}">Ishan Gite</text><g clip-path="url(#nm)"><rect class="sheen" x="0" y="120" width="260" height="130" fill="url(#sh)"/></g>',
          T(42, 262, "Building the layer everyone else imports.", cls="s i", size=29),
          label(42, 306, "NOW WORKING ON", size=11.5)]
    for k, r in enumerate(ROLES):
        b.append(f'<g class="ro" style="animation-delay:{k * 3}s">{T(42, 332, "> " + r, size=17, fill=AMB)}</g>')
    # telemetry strip
    facts = [(str(st["total"]), "contributions"), (str(st["best_week"]), "in the best week"), (str(st["best_day"][1]), "in the best day"), (str(d["repos"]), "public repos"), (str(len(d["languages"])), "languages")]
    b.append(f'<rect x="0" y="422" width="{W}" height="100" fill="#07090d" fill-opacity=".86"/><line x1="0" x2="{W}" y1="422" y2="422" stroke="{BONE}" stroke-opacity=".16"/>')
    for k, (v, t) in enumerate(facts):
        x = 40 + k * 168
        b.append(T(x, 466, v, cls="a", size=31, weight=700, ls=-1, fill=HOT if k == 0 else BONE) + T(x, 488, t, size=12, fill=DIM))
        if k:
            b.append(f'<line x1="{x - 20}" x2="{x - 20}" y1="440" y2="490" stroke="{BONE}" stroke-opacity=".14"/>')
    b += ["</g>", label(W - 34, 44, "EACH ORBIT = 1 WEEK OF COMMITS", anchor="end", fill=BONE, size=11.5), label(W - 34, 61, "brighter = busier, innermost = now", anchor="end", size=11.5, ls=0),
          label(W - 34, 404, "light paths ray-traced, Schwarzschild metric", anchor="end", size=11.5, ls=0),
          f'<rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="url(#ed)" stroke-width="1.4"/>',
          corner(22, 22, 1, 1), corner(W - 22, 22, -1, 1), f'<rect class="beam" x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="{AMB}" stroke-width="2.4" stroke-linecap="round" pathLength="100" stroke-dasharray="6 94"/>']
    return svg(W, H, "".join(b), css, title="Ishan Gite: fintech, AI and infrastructure")


# ═════════════════════════════════════════════════════════════════════════════
# BUTTONS, DIVIDERS
# ═════════════════════════════════════════════════════════════════════════════
LINKS = [("marks", "Loan explorer", "live demo", HOT), ("thanatos", "Fool the guard", "live demo", PNK),
         ("linkedin", "LinkedIn", "connect", CYN), ("email", "Email", "say hello", GRN)]


def button(item) -> str:
    key, text, kicker, acc = item
    w, h = 225, 74
    css = "@keyframes sw{0%,40%{transform:translateX(-140px)}80%,100%{transform:translateX(260px)}}.sw{animation:sw 5s ease-in-out infinite}@keyframes nud{50%{transform:translate(3px,-3px)}}.nud{animation:nud 2s ease-in-out infinite}"
    b = [f'<defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{acc}" stop-opacity=".30"/><stop offset="1" stop-color="{acc}" stop-opacity=".05"/></linearGradient>'
         f'<linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<clipPath id="c"><rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="13"/></clipPath></defs>',
         f'<rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="13" fill="{CARD}"/><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="url(#f)"/><path class="sw" d="M30,0h70l-30,{h}h-70z" fill="url(#s)"/></g>',
         f'<rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="13" fill="none" stroke="{acc}" stroke-opacity=".75" stroke-width="1.3"/>',
         f'<circle class="led" cx="26" cy="27" r="3.5" fill="{acc}"/>', label(36, 31, kicker.upper(), size=11, fill=DIM),
         T(22, 54, text, cls="a", size=19, weight=700, ls=-.3), f'<g class="nud">{arrow(w - 38, 44, 13, acc, 2.4)}</g>']
    return svg(w, h, "".join(b), css, title=f"{text} ({kicker})")


SECTIONS = [("map", "System map", "how it all connects"), ("flagship", "Flagship systems", "tap any card for the code"),
            ("live", "Live feed", "pulled from GitHub every day"), ("stack", "Tech table", "what it is built with"), ("more", "More builds", "")]


def divider(item) -> str:
    """Section heading on its own dark strip, so it also reads on GitHub's light theme."""
    _, t, sub = item
    h = 72
    x = 48 + width(t, BOLD, 25, -.6)
    sx = x + (width(sub, ITAL, 19) + 34 if sub else 18)
    css = f"@keyframes run{{from{{transform:translateX(0)}}to{{transform:translateX({W - 26 - 40 - sx:.0f}px)}}}}.run{{animation:run 4s cubic-bezier(.6,0,.4,1) infinite alternate}}"
    b = [f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{HOT}" stop-opacity=".22"/><stop offset=".4" stop-color="{HOT}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect x="6" y="12" width="{W - 12}" height="50" rx="12" fill="{CARD}"/><rect x="6" y="12" width="{W - 12}" height="50" rx="12" fill="url(#g)" stroke="{BONE}" stroke-opacity=".13"/>',
         f'<path d="M26,29l8,8l-8,8" fill="none" stroke="{HOT}" stroke-width="3"/>', T(48, 46, t, cls="a", size=25, weight=700, ls=-.6),
         T(x + 14, 46, sub, cls="s i", size=19, fill=DIM) if sub else "",
         f'<line x1="{sx:.0f}" x2="{W - 26}" y1="38" y2="38" stroke="{BONE}" stroke-opacity=".2"/><rect class="run" x="{sx:.0f}" y="36.5" width="40" height="3" rx="1.5" fill="{HOT}"/>']
    return svg(W, h, "".join(b), css, title=t)


# ═════════════════════════════════════════════════════════════════════════════
# SYSTEM MAP
# ═════════════════════════════════════════════════════════════════════════════
MAP = [("Finance", HOT, ["Trapdoor", "Thanatos", "Kavach"]),
       ("AI", PNK, ["Ragnarok", "EyesUp", "Tumour U-Net"]),
       ("Space + 3D", VIO, ["Quasar", "DepthCore"]),
       ("Systems", CYN, ["Strata", "B+Tree Store", "Tungsten-CC", "Axiom-FSM"])]


def sysmap() -> str:
    H, cx, cy = 464, 450, 246
    n = sum(len(m[2]) for m in MAP)
    back, front, k = [], [], 0
    css = "@keyframes sp{to{transform:rotate(360deg)}}.sp{transform-origin:450px 246px;animation:sp 50s linear infinite}.sq{transform-origin:450px 246px;animation:sp 30s linear infinite reverse}@keyframes rp{0%{r:24;opacity:.8}100%{r:74;opacity:0}}.rp{animation:rp 3s ease-out infinite}"
    for hub, col, kids in MAP:
        angs = [math.tau * (k + j + .5) / n - 2.25 for j in range(len(kids))]
        k += len(kids)
        am = sum(angs) / len(angs)
        hx, hy = cx + 168 * math.cos(am), cy + 100 * math.sin(am)
        back.append(f'<path d="M{cx},{cy}L{hx:.0f},{hy:.0f}" stroke="{col}" stroke-width="2" stroke-opacity=".55"/>')
        for j, (a, name) in enumerate(zip(angs, kids)):
            rx = 300 + (14 if j % 2 else 0)
            x, y = cx + rx * math.cos(a), cy + (172 if j % 2 else 158) * math.sin(a)
            p = f"M{cx},{cy}Q{hx:.0f},{hy:.0f} {x:.0f},{y:.0f}"
            back.append(f'<path d="M{hx:.0f},{hy:.0f}L{x:.0f},{y:.0f}" stroke="{col}" stroke-opacity=".38"/>')
            front.append(f'<circle r="2.8" fill="{col}"><animateMotion path="{p}" dur="{2.6 + (j * 7 + len(hub)) % 5 * .5:.1f}s" begin="-{(k * 3 + j) % 5 * .6:.1f}s" repeatCount="indefinite"/></circle>')
            front.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{col}" opacity=".16"/><circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{col}"/>')
            c = math.cos(a)
            if abs(c) < .30:
                front.append(T(x, y + (24 if math.sin(a) > 0 else -16), name, cls="a", size=15, weight=700, anchor="middle"))
            else:
                front.append(T(x + (17 if c > 0 else -17), y + 5, name, cls="a", size=15, weight=700, anchor="start" if c > 0 else "end"))
        tw = width(hub, BOLD, 13.5) + 24
        front.append(f'<rect x="{hx - tw / 2:.0f}" y="{hy - 14:.0f}" width="{tw:.0f}" height="28" rx="14" fill="{CARD}" stroke="{col}" stroke-width="1.6"/>' + T(hx, hy + 4.8, hub, cls="a", size=13.5, weight=700, fill=col, anchor="middle"))
    core = (f'<circle class="rp" cx="{cx}" cy="{cy}" r="24" fill="none" stroke="{HOT}"/><circle cx="{cx}" cy="{cy}" r="34" fill="{CARD}" stroke="{HOT}" stroke-width="2"/>'
            f'<circle class="sq" cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{AMB}" stroke-opacity=".7" stroke-dasharray="14 8"/>' + T(cx, cy + 8, "IG", cls="a", size=23, weight=700, anchor="middle", ls=-.5))
    rings = f'<g fill="none" stroke="{BONE}"><ellipse cx="{cx}" cy="{cy}" rx="168" ry="100" stroke-opacity=".12"/><ellipse cx="{cx}" cy="{cy}" rx="300" ry="160" stroke-opacity=".10" stroke-dasharray="3 7"/></g>'
    return card(W, H, "SYSTEM MAP", f"{n} projects, {len(MAP)} fields", rings + f'<g fill="none">{"".join(back)}</g>' + "".join(front) + core, HOT, css, alt="Map of projects by field")


# ═════════════════════════════════════════════════════════════════════════════
# FLAGSHIP CARDS: one illustration each, drawn from the project itself
# ═════════════════════════════════════════════════════════════════════════════
def art_marks(w, y0):
    """Pluralsight senior debt as two managers reported it to the SEC (trapdoor-marks explorer)."""
    golub, ares = [100, 100, 99, 100, 99, 99, 97, 50], [100, 97.9, 97.9, 97, 94, 89, 84.9, 48]
    X, Y = lambda i: 34 + i * 53, lambda v: y0 + 26 + (100 - v) * 2.75
    line = lambda a: "M" + "L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(a))
    area = line(golub) + "L" + "L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in reversed(list(enumerate(ares)))) + "z"
    css = """@keyframes dr{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.dr{stroke-dasharray:100;animation:dr 2.6s cubic-bezier(.5,0,.2,1) both}
    @keyframes pu{0%{r:5;opacity:.8}100%{r:17;opacity:0}}.pu{animation:pu 2.2s ease-out infinite}"""
    b = [f'<path d="{area}" fill="{HOT}" fill-opacity=".22"/>']
    for v in (100, 75, 50):
        b.append(f'<line x1="34" x2="405" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="{BONE}" stroke-opacity=".13" stroke-dasharray="2 6"/>' + T(413, Y(v) + 4, str(v), size=11.5, fill=DIM))
    for a, c in ((golub, BONE), (ares, HOT)):
        b.append(f'<path class="dr" pathLength="100" d="{line(a)}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"/>'
                 f'<circle class="pu" cx="{X(5)}" cy="{Y(a[5]):.0f}" r="5" fill="{c}"/><circle cx="{X(5)}" cy="{Y(a[5]):.0f}" r="4.5" fill="{c}"/>'
                 f'<circle r="3" fill="#fff"><animateMotion path="{line(a)}" dur="5s" repeatCount="indefinite"/></circle>')
    b += [T(X(5), Y(99) - 12, "Golub 99", cls="a", size=14, weight=700, anchor="middle"), T(X(5) - 8, Y(89) + 21, "Ares 89", cls="a", size=14, weight=700, anchor="middle", fill=HOT),
          T(34, y0 + 120, "Same loan, same day.", cls="s i", size=21), T(34, y0 + 143, "Six months later: about 50.", cls="s i", size=21, fill=DIM),
          T(34, y0 + 167, "Pluralsight debt per 100 owed, Dec 2023", size=11.5, fill=DIM)]
    return "".join(b), css


def art_chain(w, y0):
    names, xs, y = ["READ", "MODEL", "CHECK", "GUARD", "WIRE"], [54, 138, 222, 310, 398], y0 + 68
    css = """@keyframes lie{0%{transform:translateX(0);opacity:0}6%{opacity:1}62%{transform:translateX(228px);opacity:1}70%,100%{transform:translateX(228px);opacity:0}}.lie{animation:lie 4.5s cubic-bezier(.5,0,.5,1) infinite}
    @keyframes gate{0%,58%{fill-opacity:.10}66%{fill-opacity:.75}100%{fill-opacity:.10}}.gate{animation:gate 4.5s infinite}
    @keyframes blk{0%,12%{stroke-opacity:.25}20%{stroke-opacity:1}40%,100%{stroke-opacity:.25}}.blk{animation:blk 4.5s infinite}
    @keyframes no{0%,62%{opacity:0;transform:scale(.6)}68%,92%{opacity:1;transform:none}100%{opacity:0}}.no{transform-box:fill-box;transform-origin:center;animation:no 4.5s infinite}"""
    b = [f'<path d="M{xs[0]},{y}H{xs[3]}" stroke="{BONE}" stroke-opacity=".4" stroke-width="1.5"/><path d="M{xs[3]},{y}H{xs[4]}" stroke="{BONE}" stroke-opacity=".4" stroke-width="1.5" stroke-dasharray="3 6"/>']
    for nme, x in zip(names, xs):
        if nme == "GUARD":
            hx = f"M{x},{y - 37}L{x + 32},{y - 18}V{y + 18}L{x},{y + 37}L{x - 32},{y + 18}V{y - 18}z"
            b.append(f'<path d="{hx}" fill="{CARD}"/><path class="gate" d="{hx}" fill="{PNK}" fill-opacity=".1" stroke="{PNK}" stroke-width="2"/>' + T(x, y + 4.5, nme, size=13, weight=600, anchor="middle"))
        else:
            b.append(f'<circle cx="{x}" cy="{y}" r="27" fill="{CARD}" stroke="{BONE}" stroke-width="1.5" stroke-opacity="{.4 if nme == "WIRE" else .85}"/>' + T(x, y + 4.5, nme, size=12.5, weight=600, anchor="middle", fill=DIM if nme == "WIRE" else BONE))
    b.append(f'<g class="lie"><circle cx="{xs[0]}" cy="{y}" r="17" fill="{PNK}" opacity=".35"/><circle cx="{xs[0]}" cy="{y}" r="8" fill="{PNK}"/></g>')
    b.append(f'<g class="no"><rect x="{xs[3] - 44}" y="{y - 64}" width="88" height="22" rx="11" fill="{PNK}"/>{T(xs[3], y - 49, "BLOCKED", size=12, weight=600, anchor="middle", fill="#1b0009")}</g>')
    prev = "0" * 64                                        # a real SHA-256 chain over the step names
    for k, nme in enumerate(names):
        prev = hashlib.sha256((prev + nme).encode()).hexdigest()
        x = 25 + k * 82
        b.append(f'<rect class="blk" x="{x}" y="{y + 60}" width="72" height="28" rx="5" fill="{CARD}" stroke="{PNK if nme == "GUARD" else BONE}" style="animation-delay:{k * .55:.2f}s"/>' + T(x + 36, y + 78.5, prev[:7], size=12.5, anchor="middle", fill=PNK if nme == "GUARD" else DIM))
        if k:
            b.append(f'<path d="M{x - 10},{y + 74}h10" stroke="{BONE}" stroke-opacity=".5"/>')
    b.append(T(w / 2, y + 110, "every run sealed in a SHA-256 chain", size=11.5, fill=DIM, anchor="middle"))
    return "".join(b), css


def art_hnsw(w, y0):
    """Three layers of a small-world graph and an actual greedy descent to a query."""
    rnd = random.Random(21)
    layers = [(8, y0 + 36), (18, y0 + 92), (42, y0 + 148)]
    pts, q = [(rnd.random(), rnd.random()) for _ in range(42)], (.83, .62)
    P = lambda p, y: (26 + p[0] * 190 + p[1] * 56, y - 22 + p[1] * 44)
    dist = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    b, path, cur = [], [], min(range(8), key=lambda k: pts[k][0])
    for n, y in layers:
        b.append('<path d="M' + "L".join("{:.0f},{:.0f}".format(*P(p, y)) for p in ((0, 0), (1, 0), (1, 1), (0, 1))) + f'z" fill="{CYN}" fill-opacity=".05" stroke="{CYN}" stroke-opacity=".35"/>')
        adj = {k: set(sorted((j for j in range(n) if j != k), key=lambda j: dist(pts[k], pts[j]))[:3]) for k in range(n)}
        for k in range(n):
            for j in list(adj[k]):
                adj[j].add(k)
        e = "".join("M{:.0f},{:.0f}".format(*P(pts[k], y)) + "L{:.0f},{:.0f}".format(*P(pts[j], y)) for k in adj for j in adj[k] if k < j)
        b.append(f'<path d="{e}" stroke="{BONE}" stroke-opacity=".2" fill="none"/>')
        path.append(P(pts[cur], y))
        while True:
            best = min(adj[cur], key=lambda j: dist(pts[j], q))
            if dist(pts[best], q) >= dist(pts[cur], q):
                break
            cur = best
            path.append(P(pts[cur], y))
        b += ['<circle cx="{:.0f}" cy="{:.0f}" r="2.4" fill="{}" opacity=".85"/>'.format(*P(pts[k], y), BONE) for k in range(n)]
    d = "M" + "L".join(f"{x:.0f},{y:.0f}" for x, y in path)
    ex, ey = path[-1]
    css = """@keyframes hop{0%{stroke-dashoffset:100}55%,90%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}.hop{stroke-dasharray:100;animation:hop 4.5s ease-in-out infinite}
    @keyframes hit{0%,50%{r:3;opacity:0}58%{opacity:1}100%{r:20;opacity:0}}.hit{animation:hit 4.5s ease-out infinite}"""
    b.append(f'<path class="hop" pathLength="100" d="{d}" fill="none" stroke="{CYN}" stroke-width="3" stroke-linejoin="round"/><circle class="hit" cx="{ex:.0f}" cy="{ey:.0f}" r="3" fill="none" stroke="{CYN}" stroke-width="2"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="4.5" fill="{CYN}"/>')
    return "".join(b), css


def art_shield(w, y0):
    rnd, cx, cy = random.Random(9), w / 2, y0 + 92
    css = f"""@keyframes inb{{0%{{stroke-dashoffset:26}}60%,100%{{stroke-dashoffset:-100}}}}.inb{{stroke-dasharray:26 200;animation:inb 3.4s linear infinite}}
    @keyframes sp{{to{{transform:rotate(360deg)}}}}.sp{{transform-origin:{cx}px {cy}px;animation:sp 22s linear infinite}}.sq{{transform-origin:{cx}px {cy}px;animation:sp 14s linear infinite reverse}}
    @keyframes cor{{50%{{opacity:.5}}}}.cor{{animation:cor 3s ease-in-out infinite}}"""
    b = [f'<defs><radialGradient id="orb"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{VIO}"/><stop offset="1" stop-color="{VIO}" stop-opacity="0"/></radialGradient></defs>']
    for k in range(74):                                    # one ray per attack in the test suite
        a = math.tau * k / 74 + rnd.uniform(-.03, .03)
        c, s = math.cos(a), math.sin(a)
        r1 = min(abs(150 / (c or 1e-6)), abs(92 / (s or 1e-6)))
        p = f"M{cx + c * r1:.0f},{cy + s * r1:.0f}L{cx + c * 59:.0f},{cy + s * 59:.0f}"
        b.append(f'<path d="{p}" stroke="{BONE}" stroke-opacity=".13"/><path class="inb" pathLength="100" d="{p}" stroke="{PNK}" stroke-width="1.7" style="animation-delay:-{rnd.uniform(0, 3.4):.2f}s"/><circle cx="{cx + c * 59:.0f}" cy="{cy + s * 59:.0f}" r="1.7" fill="{PNK}"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="55" fill="{CARD}" stroke="{VIO}" stroke-width="2.4"/><circle class="sp" cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{VIO}" stroke-width="5" stroke-dasharray="2 6" opacity=".8"/>'
             f'<circle class="sq" cx="{cx}" cy="{cy}" r="36" fill="none" stroke="{BONE}" stroke-width="1.5" stroke-dasharray="34 14"/><circle class="cor" cx="{cx}" cy="{cy}" r="29" fill="url(#orb)"/>')
    return "".join(b), css


def art_orbits(w, y0):
    cx, cy, R = w / 2, y0 + 92, 46
    g = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{R * math.sin(math.pi * k / 10):.1f}" ry="{R}"/>' for k in range(1, 5))
    for k in range(-3, 4):
        yy = R * math.sin(k * math.pi / 8)
        rr = math.sqrt(R * R - yy * yy)
        g += f'<ellipse cx="{cx}" cy="{cy + yy:.1f}" rx="{rr:.1f}" ry="{rr * .16:.1f}"/>'
    b = [f'<defs><radialGradient id="gl" cx=".35" cy=".35"><stop offset="0" stop-color="{AMB}" stop-opacity=".6"/><stop offset="1" stop-color="{AMB}" stop-opacity=".04"/></radialGradient></defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#gl)" stroke="{BONE}" stroke-width="1.4"/><g fill="none" stroke="{BONE}" stroke-opacity=".3" transform="rotate(-18 {cx} {cy})">{g}</g>']
    for (rot, rx, ry, dur), m in zip([(-16, 128, 29, 9), (16, 112, 38, 7.5), (58, 84, 28, 6)], (3, 3, 2)):   # the benchmark fleet has eight satellites
        p = f"M{cx - rx},{cy}a{rx},{ry} 0 1,1 {2 * rx},0a{rx},{ry} 0 1,1 {-2 * rx},0z"
        b.append(f'<g transform="rotate({rot} {cx} {cy})"><path d="{p}" fill="none" stroke="{AMB}" stroke-opacity=".5"/>')
        b += [f'<g><path d="M-10,-3h7v6h-7zM3,-3h7v6h-7z" fill="{AMB}"/><rect x="-3" y="-4" width="6" height="8" fill="{BONE}"/><animateMotion path="{p}" dur="{dur}s" begin="-{dur * k / m:.2f}s" repeatCount="indefinite" rotate="auto"/></g>' for k in range(m)]
        b.append("</g>")
    return "".join(b), ""


def art_call(w, y0):
    rnd, cut, y = random.Random(4), 35, y0 + 92
    css = """@keyframes vo{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}.vo{transform-box:fill-box;transform-origin:center;animation:vo 1s ease-in-out infinite}
    @keyframes cd{to{stroke-dashoffset:100}}.cd{animation:cd 8s linear infinite}"""
    b = []
    for k in range(cut):
        h = 14 + 104 * abs(math.sin(k * .37) * math.sin(k * .11 + .6)) * rnd.uniform(.6, 1)
        b.append(f'<rect class="vo" x="{26 + k * 7}" y="{y - h / 2:.0f}" width="3.6" height="{h:.0f}" rx="1.8" fill="{GRN if k < cut - 12 else HOT}" style="animation-delay:-{rnd.uniform(0, 1):.2f}s"/>')
    x = 26 + cut * 7 + 6
    b.append(f'<line x1="{x}" x2="{x}" y1="{y0 + 22}" y2="{y0 + 164}" stroke="{HOT}" stroke-width="2.6"/>' + T(26, y0 + 28, "unknown caller, still on the line", size=12, fill=DIM))
    cx, cy = x + 76, y - 14
    b.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="none" stroke="{BONE}" stroke-opacity=".15" stroke-width="5"/><circle class="cd" cx="{cx}" cy="{cy}" r="38" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" pathLength="100" stroke-dasharray="100" transform="rotate(-90 {cx} {cy})"/>'
             f'<path d="M{cx - 9},{cy - 13}v26M{cx + 9},{cy - 13}v26" stroke="{BONE}" stroke-width="7"/>')
    b += [T(cx, cy + 64, "Payment paused", cls="a", size=15, weight=700, anchor="middle"), T(cx, cy + 84, "you still decide", cls="s i", size=17, fill=DIM, anchor="middle")]
    return "".join(b), css


def art_btree(w, y0):
    """A lookup of key 47 walking a small B+ tree from root to leaf."""
    leaves = [[3, 8], [12, 17], [21, 26], [30, 35], [39, 42], [44, 47], [51, 58], [63, 70]]
    ys = [y0 + 34, y0 + 90, y0 + 148]
    root, mids = (w / 2, [39]), [(128, [12, 21, 30]), (322, [44, 51, 63])]
    css = """@keyframes on{0%,18%{stroke-opacity:.35;fill-opacity:0}30%,88%{stroke-opacity:1;fill-opacity:.28}100%{stroke-opacity:.35;fill-opacity:0}}.on{animation:on 5s infinite}
    @keyframes go{0%,10%{stroke-dashoffset:100}60%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}.go{stroke-dasharray:100;animation:go 5s ease-in-out infinite}"""
    b, boxes = [], []
    lx = [43 + k * 51 for k in range(8)]

    def node(cx, y, keys, hot, delay, cw=22):
        tw = cw * len(keys)
        s = f'<rect x="{cx - tw / 2:.0f}" y="{y - 13}" width="{tw}" height="26" rx="5" fill="{CARD}" stroke="{BONE}" stroke-opacity=".4"/>'
        if hot:
            s += f'<rect class="on" x="{cx - tw / 2:.0f}" y="{y - 13}" width="{tw}" height="26" rx="5" fill="{CYN}" stroke="{CYN}" stroke-width="2" style="animation-delay:{delay}s"/>'
        return s + "".join(T(cx - tw / 2 + cw * (i + .5), y + 4.5, str(k), size=12.5, anchor="middle", weight=600 if k == 47 else None) for i, k in enumerate(keys))
    for mi, (mx_, _) in enumerate(mids):
        b.append(f'<path d="M{root[0]},{ys[0] + 13}L{mx_},{ys[1] - 13}" stroke="{BONE}" stroke-opacity=".28"/>')
        b += [f'<path d="M{mx_},{ys[1] + 13}L{lx[mi * 4 + j] + 4},{ys[2] - 13}" stroke="{BONE}" stroke-opacity=".28"/>' for j in range(4)]
    b += [f'<path d="M{lx[k] + 26},{ys[2]}h7" stroke="{AMB}" stroke-opacity=".8"/>' for k in range(7)]
    b.append(f'<path class="go" pathLength="100" d="M{root[0]},{ys[0]}L{mids[1][0]},{ys[1]}L{lx[5] + 4},{ys[2]}" fill="none" stroke="{CYN}" stroke-width="3"/>')
    boxes += [node(root[0], ys[0], root[1], True, 0, 30)] + [node(m[0], ys[1], m[1], i == 1, .5) for i, m in enumerate(mids)] + [node(lx[k] + 4, ys[2], lf, k == 5, 1.1) for k, lf in enumerate(leaves)]
    b += boxes + [T(26, y0 + 30, "FIND id = 47", size=12, fill=CYN)]
    return "".join(b), css


CARDS = [
    # file, repo, name, line(s), metric, metric label, tag, accent, width, art
    ("trapdoor", "Trapdoor", ["Finds private loans that lenders can't agree on."], "1.25M", "records rebuilt from SEC filings", "Python, Polars", HOT, 450, art_marks),
    ("thanatos", "Thanatos", ["A kill switch for AI agents that move money."], "48 to 0", "planted lies reaching the last step*", "Python", PNK, 450, art_chain),
    ("strata", "Strata", ["Distributed vector database,", "written from scratch."], "3", "TLA+ protocol specs", "Rust", CYN, 300, art_hnsw),
    ("ragnarok", "Ragnarok", ["Local AI agent that assumes", "it has been hacked."], "0 / 74", "attacks landed", "Python, team", VIO, 300, art_shield),
    ("quasar", "Quasar", ["Schedules compute across", "a satellite fleet."], "+4.1 yr", "simulated life", "Python", AMB, 300, art_orbits),
    ("kavach", "Kavach", ["Breaks a scammer's grip before the money moves."], "230+", "tests on the decision engine", "Kotlin, team", GRN, 450, art_call),
    ("btree", "B+Tree Store", ["A database engine you can watch think."], "4 KiB", "pages, read live from the disk file", "C++20, team", CYN, 450, art_btree),
]


def project(i, c) -> str:
    key, name, lines, metric, mlabel, tag, acc, w, art = c
    a, css = art(w, 44)
    y = 252
    b = [a, f'<linearGradient id="fd" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{CARD}" stop-opacity="0"/><stop offset="1" stop-color="{CARD}"/></linearGradient>',
         T(26, y + 8, name, cls="a", size=27, weight=700, ls=-.9)]
    for k, l in enumerate(lines):
        b.append(T(26, y + 32 + k * 19, l, cls="a", size=15, weight=500, fill=DIM))
    my = y + 32 + len(lines) * 19 + 2
    ms = width(metric, BOLD, 19, -.3)
    b.append(f'<rect x="26" y="{my - 6}" width="{w - 52}" height="36" rx="9" fill="{acc}" fill-opacity=".09" stroke="{acc}" stroke-opacity=".35"/>')
    b.append(T(38, my + 18.5, metric, cls="a", size=19, weight=700, fill=acc, ls=-.3) + T(38 + ms + 11, my + 17.5, mlabel, size=fit(mlabel, MON, w - 52 - 24 - ms - 11, 12.5), fill=BONE))
    return card(w, my + 48, f"{i + 1:02d}", tag, "".join(b), acc, css, alt=f"{name}: {' '.join(lines)}", link=True)


# ═════════════════════════════════════════════════════════════════════════════
# LIVE DATA
# ═════════════════════════════════════════════════════════════════════════════
def momentum(d) -> str:
    """Contributions per week over the last 26 weeks, as a segmented equalizer."""
    wk = B.activity_stats(d["days"])["weeks"][-26:]
    mx, base, b = max(wk + [1]), 206, []
    for k, v in enumerate(wk):
        n, x = (max(1, round(15 * math.sqrt(v / mx))) if v else 0), 25 + k * 9.7
        seg = "".join(f'<rect x="{x:.1f}" y="{base - 7 * j}" width="7.2" height="5" rx="1" fill="{mix(HOT, "#ffe0c8", j / 15) if j < n else BONE}"{"" if j < n else chr(32) + 'fill-opacity=".06"'}/>' for j in range(15))
        b.append(f'<g class="eq" style="animation-delay:{k * .04:.2f}s">{seg}</g>')
    b.append(f'<rect class="pk" x="25" y="102" width="249" height="2" fill="{AMB}" opacity=".7"/>')
    css = "@keyframes eq{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}.eq{animation:eq .6s ease both}@keyframes pk{0%,100%{transform:translateY(0)}50%{transform:translateY(104px)}}.pk{animation:pk 5s ease-in-out infinite}"
    b += [T(25, 80, str(sum(wk)), cls="a", size=30, weight=700, ls=-1, fill=HOT), T(25 + width(str(sum(wk)), BOLD, 30, -1) + 10, 79, "contributions", size=12.5),
          T(25, 231, "26 weeks ago", size=12, fill=DIM), T(274, 231, "now", size=12, fill=DIM, anchor="end")]
    return card(300, 252, "MOMENTUM", "per week, sqrt scale", "".join(b), HOT, css, alt="Contributions per week over the last 26 weeks")


def radar(d) -> str:
    """Contributions by weekday."""
    tot = [0] * 7
    for date, c in d["days"]:
        tot[dt.date.fromisoformat(date).weekday()] += c
    mx, cx, cy, R = max(tot) or 1, 150, 150, 72
    P = lambda k, r: (cx + r * math.sin(math.tau * k / 7), cy - r * math.cos(math.tau * k / 7))
    poly = lambda rs: "M" + "L".join("{:.1f},{:.1f}".format(*P(k, r)) for k, r in enumerate(rs)) + "z"
    b = [f'<path d="{poly([R * f] * 7)}" fill="none" stroke="{BONE}" stroke-opacity=".16"/>' for f in (.33, .66, 1)]
    b += ['<path d="M{},{}L{:.1f},{:.1f}" stroke="{}" stroke-opacity=".12"/>'.format(cx, cy, *P(k, R), BONE) for k in range(7)]
    rs = [10 + (R - 10) * math.sqrt(t / mx) for t in tot]
    b.append(f'<path class="sw" d="M{cx},{cy}L{cx},{cy - R}A{R},{R} 0 0 1 {cx + R * math.sin(.7):.1f},{cy - R * math.cos(.7):.1f}z" fill="{VIO}" opacity=".16"/>')
    b.append(f'<path class="gr" d="{poly(rs)}" fill="{VIO}" fill-opacity=".32" stroke="{VIO}" stroke-width="2.2"/>')
    for k, (r, n) in enumerate(zip(rs, ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"))):
        x, y = P(k, r)
        lx, ly = P(k, R + 17)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{BONE}"/>' + T(lx, ly + 4, f"{n} {tot[k]}", size=12, fill=BONE if tot[k] == mx else DIM, anchor="middle" if abs(lx - cx) < 10 else "start" if lx > cx else "end"))
    css = f"@keyframes gr{{from{{transform:scale(0)}}to{{transform:none}}}}.gr{{transform-origin:{cx}px {cy}px;animation:gr 1.4s cubic-bezier(.2,.9,.2,1) both}}@keyframes sp{{to{{transform:rotate(360deg)}}}}.sw{{transform-origin:{cx}px {cy}px;animation:sp 5s linear infinite}}"
    return card(300, 252, "BY WEEKDAY", "contributions", "".join(b), VIO, css, alt="Contributions by weekday")


def langs(d) -> str:
    ls = list(d["languages"].items())[:6]
    cols = [CYN, HOT, VIO, AMB, GRN, PNK]
    mx, b = max(v for _, v in ls), []
    css = "@keyframes gx{from{transform:scaleX(0)}to{transform:none}}.gx{transform-box:fill-box;transform-origin:left;animation:gx 1.3s cubic-bezier(.2,.8,.2,1) both}"
    for k, (n, v) in enumerate(ls):
        y = 70 + k * 29
        b.append(T(26, y, n, cls="a", size=14, weight=700) + f'<rect x="112" y="{y - 10}" width="100" height="10" rx="5" fill="{BONE}" fill-opacity=".09"/><rect class="gx" x="112" y="{y - 10}" width="{100 * v / mx:.0f}" height="10" rx="5" fill="{cols[k]}" style="animation-delay:{k * .1:.1f}s"/>' + T(274, y, f"{v} repo{'s' * (v > 1)}", size=12, fill=DIM, anchor="end"))
    return card(300, 252, "LANGUAGES", "own repos", "".join(b), CYN, css, alt="Languages by number of repositories")


def terminal(d) -> str:
    w, h = 450, 330
    rows = d["feed"][:8]
    cols = {}
    css = "@keyframes ty{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}.ty{animation:ty .7s steps(30) both}@keyframes cu{50%{opacity:0}}.cu{animation:cu 1s steps(1) infinite}"
    b = [f'<g class="ty">{T(24, 66, "$", size=13, fill=GRN, weight=600)}{T(38, 66, "git log --all-repos --latest", size=13)}</g>']
    for k, f in enumerate(rows):
        col = cols.setdefault(f["repo"], [HOT, PNK, CYN, VIO, AMB, GRN][len(cols) % 6])
        y = 92 + k * 26
        b.append(f'<g class="ty" style="animation-delay:{.6 + k * .28:.2f}s">' + T(24, y, f["sha"], size=12, fill=AMB) + T(82, y, f["repo"][:14], size=12, fill=col) + T(192, y, clip(f["msg"], MON, 12, w - 192 - 22), size=12) + "</g>")
    b.append(T(24, 92 + len(rows) * 26 + 2, "$", size=13, fill=GRN, weight=600) + f'<rect class="cu" x="38" y="{92 + len(rows) * 26 - 10}" width="8" height="15" fill="{BONE}"/>')
    return card(w, h, "LATEST COMMITS", "live", "".join(b), GRN, css, alt="Latest commits across repositories")


def code(d) -> str:
    w, h = 450, 330
    lines = d["snippet"][:16]
    css = "@keyframes sl{0%{transform:translateY(0)}100%{transform:translateY(240px)}}.sl{animation:sl 7s ease-in-out infinite alternate}"
    ind = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    lines = [l[ind:][:72] for l in lines]
    fs = min(12, (w - 48 - 18) / max(width(l, MON, 1) for l in lines if l.strip()))
    b = [f'<rect class="sl" x="6" y="50" width="{w - 12}" height="20" fill="{AMB}" fill-opacity=".10"/>']
    for k, l in enumerate(lines):
        y = 64 + k * 16.2
        b.append(T(38, y, str(k + 1), size=11, fill="#565c69", anchor="end") + f'<text class="m" x="48" y="{y:.1f}" font-size="{fs:.2f}" xml:space="preserve">{B.highlight_rust(l)}</text>')
    return card(w, h, "STRATA / HNSW.RS", "Rust, live source", "".join(b), AMB, css, alt="Source code from Strata's HNSW index")


def skyline(d) -> str:
    H = 440
    st, days = B.activity_stats(d["days"]), d["days"]
    nweeks, mx = (len(days) + 6) // 7, max([c for _, c in days] + [1])
    wx, wy, dx, dy, ox, oy = 14.3, 2.5, -8.0, 6.0, 78, 232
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
                g.append(f'<path d="{P((x, y), (x + ax, y + ay), (x + ax + bx, y + ay + by), (x + bx, y + by))}" fill="{BONE}" fill-opacity=".08"/>')
                continue
            t = math.sqrt(c / mx)
            h = 10 + 215 * t
            g.append(f'<path d="{P((x + bx, y + by - h), (x + ax + bx, y + ay + by - h), (x + ax + bx, y + ay + by), (x + bx, y + by))}" fill="{mix("#7a2600", HOT, t)}"/>'
                     f'<path d="{P((x + ax, y + ay - h), (x + ax + bx, y + ay + by - h), (x + ax + bx, y + ay + by), (x + ax, y + ay))}" fill="{mix("#3d1300", "#b23700", t)}"/>'
                     f'<path d="{P((x, y - h), (x + ax, y + ay - h), (x + ax + bx, y + ay + by - h), (x + bx, y + by - h))}" fill="{mix("#d24a05", "#ffe0c8", t)}"/>')
        cells.append(f'<g class="w" style="animation-delay:{.2 + w * .03:.2f}s">{"".join(g)}</g>')
    months, last = [], None
    for w in range(nweeks):
        date = dt.date.fromisoformat(days[w * 7][0])
        if date.month != last:
            if last is not None and w < nweeks - 1:
                months.append(T(ox + w * wx + 7 * dx - 2, oy + w * wy + 7 * dy + 17, date.strftime("%b"), size=12, fill=DIM))
            last = date.month
    css = "@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}.w{animation:up .8s cubic-bezier(.2,.9,.2,1) both}"
    bd, month = st["best_day"], {}
    for date, c in days:
        month[date[:7]] = month.get(date[:7], 0) + c
    b = [T(26, 116, str(st["total"]), cls="a", size=66, weight=700, fill=HOT, ls=-3), T(28, 144, "contributions in twelve months", cls="s i", size=21)]
    for k, (v, t) in enumerate([(str(bd[1]), "best day"), (str(st["best_week"]), "best week"), (str(max(month.values())), "best month")]):
        x = 28 + k * 98
        b.append(T(x, 182, v, cls="a", size=24, weight=700, ls=-.6) + T(x, 200, t, size=11.5 if k < 2 else 11.5, fill=DIM))
    return card(W, H, "THE YEAR IN 3D", "one tower per day, sqrt height", "".join(b) + "".join(cells) + "".join(months), HOT, css, alt=f"{st['total']} contributions in the last twelve months")


# ═════════════════════════════════════════════════════════════════════════════
# TECH TABLE, TILES, COLOPHON
# ═════════════════════════════════════════════════════════════════════════════
ELEMENTS = [("Py", "Python", CYN), ("Rs", "Rust", CYN), ("C+", "C++20", CYN), ("Kt", "Kotlin", CYN), ("Ts", "TypeScript", CYN), ("C", "C", CYN), ("Js", "JavaScript", CYN), ("Rl", "Ragel", CYN), ("Tl", "TLA+", CYN),
            ("Po", "Polars", HOT), ("Np", "NumPy", HOT), ("Se", "SEC EDGAR", HOT), ("Pt", "PyTorch", PNK), ("Ol", "Ollama", PNK), ("Ge", "Gemini", PNK), ("Sq", "SQLCipher", VIO), ("Fa", "FastAPI", VIO), ("Ga", "Actions", VIO)]


def elements() -> str:
    H, cw, ch = 284, 94, 104
    css = "@keyframes sh{0%,70%,100%{fill-opacity:.07}80%{fill-opacity:.42}}.sh{animation:sh 6s ease-in-out infinite}"
    b = []
    for k, (sym, name, col) in enumerate(ELEMENTS):
        x, y = 27 + (k % 9) * cw, 54 + (k // 9) * (ch + 4)
        b.append(f'<rect class="sh" x="{x}" y="{y}" width="{cw - 6}" height="{ch - 2}" rx="8" fill="{col}" fill-opacity=".07" stroke="{col}" stroke-opacity=".55" style="animation-delay:{(k % 9) * .16 + (k // 9) * .3:.2f}s"/>'
                 + T(x + 9, y + 19, str(k + 1), size=11.5, fill=DIM) + T(x + 9, y + 66, sym, cls="a", size=37, weight=700, ls=-1, fill=col) + T(x + 9, y + 89, name, size=fit(name, MON, cw - 22, 12)))
    return card(W, H, "TECH TABLE", "languages / data / AI / platform", "".join(b), CYN, css, alt="Tools: " + ", ".join(e[1] for e in ELEMENTS))


TILES = [("eyesup", "EyesUp", "Voice copilot for gig riders", "Kotlin, team", GRN), ("tungsten", "Tungsten-CC", "C compiler, pass by pass", "C, in progress", AMB),
         ("axiom", "Axiom-FSM", "Parsers from state machines", "C++, on Ragel", CYN), ("tumour", "Tumour U-Net", "Predicts a tumour's next shape", "PyTorch, team", VIO),
         ("depthcore", "DepthCore", "Raw 3D geometry in C++", "C++, early stage", PNK), ("til", "Field Notes", "Systems, quant and AI notes", "notes", HOT)]


def sigil(cx, cy, r, key, col):
    h = hashlib.sha1(key.encode()).digest()
    k, dd = [2, 3, 5, 7, 4, 6][h[0] % 6], [1, 1, 2, 3, 1, 2][h[1] % 6]
    loops = dd * (2 if (k * dd) % 2 == 0 else 1)
    d = "M" + "L".join(f"{cx + r * math.cos(k / dd * t) * math.cos(t):.1f},{cy + r * math.cos(k / dd * t) * math.sin(t):.1f}" for t in (math.tau * loops * i / 220 for i in range(221)))
    return (f'<g style="transform-origin:{cx}px {cy}px;animation:spin {18 + h[2] % 14}s linear infinite"><path d="{d}" fill="none" stroke="{BONE}" stroke-opacity=".22"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.9" pathLength="100" stroke-dasharray="22 78" style="animation:trace {4 + h[3] % 4}s linear infinite"/></g>')


def tile(item) -> str:
    key, name, line, tag, acc = item
    css = "@keyframes spin{to{transform:rotate(360deg)}}@keyframes trace{to{stroke-dashoffset:-100}}"
    body = sigil(250, 84, 30, name, acc) + T(24, 92, name, cls="a", size=23, weight=700, ls=-.7) + T(24, 130, line, cls="s i", size=fit(line, ITAL, 252, 19.5), fill=DIM)
    return card(300, 154, "BUILD", tag, body, acc, css, alt=f"{name}: {line}", link=True)


def colophon() -> str:
    H = 170
    css = "@keyframes flow{to{stroke-dashoffset:-200}}.f1{animation:flow 6s linear infinite}@keyframes cu{50%{opacity:0}}.cu{animation:cu 1s steps(1) infinite}"
    b = [f'<defs><clipPath id="cc"><rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="14"/></clipPath><g id="S" fill="none" stroke-linecap="round">{field_paths(230, 77, (200, -10, W, H), steps=(20, 50), drift=0.9)}</g>'
         f'<linearGradient id="fl" x1="0" x2="1"><stop offset=".3" stop-color="{CARD}"/><stop offset=".9" stop-color="{CARD}" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{CARD}"/>',
         f'<use href="#S" stroke="{BONE}" stroke-opacity=".12"/><use class="f1" href="#S" stroke="{HOT}" stroke-width="1.6" stroke-dasharray="12 188"/><rect width="{W}" height="{H}" fill="url(#fl)"/></g>',
         f'<rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="14" fill="none" stroke="{BONE}" stroke-opacity=".16"/>',
         f'<text class="s i" x="34" y="92" font-size="50" fill="{BONE}" letter-spacing="-1">The next system starts tomorrow<tspan class="cu" fill="{HOT}">.</tspan></text>',
         T(36, 128, "hand-written SVG, no widgets, rebuilt daily from live data", size=12.5, fill=DIM)]
    return svg(W, H, "".join(b), css, title="The next system starts tomorrow.")


# ═════════════════════════════════════════════════════════════════════════════
def main():
    d = B.fetch_data()
    files = {"hero": hero(d), "map": sysmap(), "momentum": momentum(d), "radar": radar(d), "langs": langs(d), "terminal": terminal(d), "code": code(d),
             "skyline": skyline(d), "elements": elements(), "colophon": colophon()}
    files |= {f"links/{l[0]}": button(l) for l in LINKS}
    files |= {f"div/{s[0]}": divider(s) for s in SECTIONS}
    files |= {f"work/{c[0]}": project(i, c) for i, c in enumerate(CARDS)}
    files |= {f"more/{t[0]}": tile(t) for t in TILES}
    for p in list(OUT.rglob("*.svg")):     # only after every image has been drawn
        p.unlink()
    for k, v in files.items():
        (OUT / f"{k}.svg").parent.mkdir(parents=True, exist_ok=True)
        (OUT / f"{k}.svg").write_text(v)
    print(f"{len(files)} images, {sum(map(len, files.values())) // 1024} KB")


if __name__ == "__main__":
    main()
