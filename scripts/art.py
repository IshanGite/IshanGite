#!/usr/bin/env python3
"""
Profile visuals, v3: one idea carried through every image.

Your last 52 weeks of commits become a generative flow field. Density follows
activity (busy weeks are dense, quiet weeks are calm); light travels along the
field lines; the name is cut out of the field so the flow runs through the type.
Everything else is Swiss editorial: strict grid, big type, one hot colour.

  python scripts/art.py        # live data if GITHUB_TOKEN is set, else scripts/data.json
"""
from __future__ import annotations

import datetime as dt
import hashlib
import math
import random
from html import escape

import build as B  # data pipeline, font subsetting, svg() helper

B.FONT_FILES[("A", "normal", 500)] = "instrument-sans-latin-500-normal.woff2"
B.FONT_FILES[("A", "normal", 700)] = "instrument-sans-latin-700-normal.woff2"

OUT = B.OUT
BG = "#0d1117"      # GitHub dark canvas: panels melt into the page
BONE = "#ecebe6"
DIM = "#8b8f98"
FAINT = "#3a3f4b"
HOT = "#ff4f00"     # international orange
W = 1280

SANS = (("A", "normal", 500), ("A", "normal", 700))
MONO = (("M", "normal", 400),)
SERIF = (("S", "normal", 400), ("S", "italic", 400))
EXTRA_CSS = ".a{font-family:A,'Instrument Sans','Helvetica Neue',Arial,sans-serif}"


def T(x, y, s, cls="m", size=14, fill=BONE, weight=None, anchor=None, ls=None, extra=""):
    return B.T(x, y, s, cls=cls, size=size, fill=fill, weight=weight, anchor=anchor, ls=ls, extra=extra)


def svg(w, h, body, css="", fonts=(), title=""):
    return B.svg(w, h, body, EXTRA_CSS + css, fonts=fonts, title=title)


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


def field_paths(w, h, n, seed, weights=None, region=None, steps=(26, 60), step=7.0, scale=0.0032, drift=0.55):
    """Trace n streamlines through a Perlin flow field. Returns relative-path strings."""
    noise = Perlin(seed)
    rnd = random.Random(seed * 7 + 1)
    paths = []
    cum = None
    if weights:
        tot = sum(weights)
        acc, cum = 0.0, []
        for wv in weights:
            acc += wv / tot
            cum.append(acc)
    for _ in range(n):
        if region:
            x0, y0, x1, y1 = region
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        elif cum:
            r = rnd.random()
            k = next(i for i, c in enumerate(cum) if c >= r)
            band = w / len(cum)
            x, y = rnd.uniform(k * band, (k + 1) * band) - 40, rnd.uniform(-20, h + 20)
        else:
            x, y = rnd.uniform(-40, w), rnd.uniform(-20, h + 20)
        d = f"M{round(x)},{round(y)}"
        px, py = round(x), round(y)
        cnt = 0
        for _s in range(rnd.randint(*steps)):
            a = noise(x * scale, y * scale) * math.tau * 1.15
            dx, dy = math.cos(a) + drift, math.sin(a)
            m = math.hypot(dx, dy) or 1
            x += step * dx / m
            y += step * dy / m
            if x < -60 or x > w + 60 or y < -60 or y > h + 60:
                break
            rx_, ry_ = round(x), round(y)
            if rx_ == px and ry_ == py:
                continue
            d += f"l{rx_ - px},{ry_ - py}"
            px, py = rx_, ry_
            cnt += 1
        if cnt > 4:
            paths.append(f'<path d="{d}" pathLength="{rnd.randint(180, 560)}"/>')
    return "".join(paths)


def corner(x, y, s, anchor=None, fill=DIM, size=11.5):
    return T(x, y, s, size=size, fill=fill, ls=1.6, anchor=anchor)


# ═════════════════════════════════════════════════════════════════════════════
# HERO — the field, with the name cut out of it
# ═════════════════════════════════════════════════════════════════════════════
def hero(d) -> str:
    H = 720
    st = B.activity_stats(d["days"])
    weeks = st["weeks"]
    base = (sum(weeks) / max(1, len(weeks))) * 0.35 + 0.5
    weights = [wv + base for wv in weights_from(weeks)]
    seed = int(hashlib.sha1(str(st["total"]).encode()).hexdigest()[:6], 16) % 10000 + 11
    field = field_paths(W, H, 560, seed, weights=weights, step=8.0)
    dense = field_paths(W, H, 800, seed, region=(30, 90, 900, 560), steps=(14, 34), step=7)
    css = """
    @keyframes flow{from{stroke-dashoffset:0}to{stroke-dashoffset:-200}}
    @keyframes in{from{opacity:0}to{opacity:1}}
    @keyframes wipe{from{transform:scaleX(0)}to{transform:scaleX(1)}}
    @keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
    .f1{animation:flow 7s linear infinite}
    .f2{animation:flow 4.6s linear infinite}
    .fade{animation:in 2.4s ease both}
    .wipe{transform-box:fill-box;transform-origin:left;animation:wipe 1.6s cubic-bezier(.75,0,.15,1) .5s both}
    .lab{animation:rise .9s cubic-bezier(.2,.8,.2,1) both}
    """
    name_y1, name_y2, size = 290, 530, 268
    b = [f'<defs>'
         f'<g id="F" fill="none" stroke-linecap="round">{field}</g>'
         f'<g id="N" fill="none" stroke-linecap="round">{dense}</g>'
         f'<clipPath id="nm"><text class="a" x="44" y="{name_y1}" font-size="{size}" font-weight="700" letter-spacing="-12">ISHAN</text>'
         f'<text class="a" x="44" y="{name_y2}" font-size="{size}" font-weight="700" letter-spacing="-12">GITE</text></clipPath>'
         f'<radialGradient id="vg" cx="45%" cy="55%" r="75%"><stop offset=".55" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}" stop-opacity=".85"/></radialGradient>'
         f'</defs>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # 12-column hairline grid
    for c in range(1, 12):
        x = 44 + c * (W - 88) / 12
        b.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="56" y2="{H - 56}" stroke="{BONE}" stroke-opacity=".035"/>')
    # the field: faint lines + travelling light
    b.append(f'<g class="fade"><use href="#F" stroke="{BONE}" stroke-opacity=".075" stroke-width="1"/>'
             f'<use class="f1" href="#F" stroke="{BONE}" stroke-opacity=".5" stroke-width="1.15" stroke-dasharray="9 191"/></g>')
    # the name: same field, bright and dense, clipped to the letterforms
    b.append(f'<g class="wipe"><g clip-path="url(#nm)">'
             f'<rect width="{W}" height="{H}" fill="{HOT}" opacity=".10"/>'
             f'<use href="#N" stroke="{HOT}" stroke-opacity=".95" stroke-width="1.25"/>'
             f'<use href="#F" stroke="{HOT}" stroke-opacity=".9" stroke-width="1.25"/>'
             f'<use class="f2" href="#N" stroke="#fff3ea" stroke-opacity=".95" stroke-width="1.6" stroke-dasharray="12 188"/>'
             f'</g></g>')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
    # Swiss micro-typography
    b.append(f'<line x1="44" x2="{W - 44}" y1="56" y2="56" stroke="{BONE}" stroke-opacity=".25"/>')
    b.append(f'<line x1="44" x2="{W - 44}" y1="{H - 56}" y2="{H - 56}" stroke="{BONE}" stroke-opacity=".25"/>')
    labs = [
        corner(44, 42, "ISHAN GITE — INDEX 2026", fill=BONE),
        corner(W / 2, 42, "FINTECH / AI / INFRASTRUCTURE", anchor="middle"),
        corner(W - 44, 42, f"FIG. 1", anchor="end"),
        corner(44, H - 30, "52 WEEKS OF COMMITS RENDERED AS A VECTOR FIELD. DENSITY FOLLOWS ACTIVITY."),
        corner(W - 44, H - 30, f"{st['total']} CONTRIBUTIONS · {st['active_days']} ACTIVE DAYS", anchor="end", fill=BONE),
    ]
    for i, l in enumerate(labs):
        b.append(f'<g class="lab" style="animation-delay:{1.2 + i * .08:.2f}s">{l}</g>')
    # week ticks along the bottom rule = the data legend
    mx = max(weeks + [1])
    bw = (W - 88) / max(1, len(weeks))
    for i, wv in enumerate(weeks):
        hgt = 2 + 22 * math.sqrt(wv / mx) if wv else 1.2
        b.append(f'<rect x="{44 + i * bw + bw * .3:.1f}" y="{H - 56 - hgt:.1f}" width="{bw * .4:.1f}" height="{hgt:.1f}" fill="{HOT if wv else BONE}" opacity="{.95 if wv else .25}"/>')
    # right column note
    b.append(f'<g class="lab" style="animation-delay:1.6s">'
             f'{T(970, 404, "Building the layer", cls="s i", size=30, fill=BONE)}'
             f'{T(970, 440, "everyone else imports.", cls="s i", size=30, fill=BONE)}'
             f'{T(970, 478, "databases · risk engines · on-device AI", size=12, fill=DIM, ls=.6)}</g>')
    return svg(W, H, "".join(b), css, fonts=SANS + MONO + SERIF, title="Ishan Gite: fintech, AI and infrastructure")


def weights_from(weeks):
    return [float(w) for w in weeks] or [1.0]


# ═════════════════════════════════════════════════════════════════════════════
# INDEX — selected work, one clickable row each
# ═════════════════════════════════════════════════════════════════════════════
WORK = [
    ("Strata", "Strata", "A distributed vector database, written from scratch.", "RUST · RAFT · HNSW · TLA+"),
    ("Ragnarok", "Ragnarok", "A sovereign AI agent that never leaves your machine.", "PYTHON · LOCAL LLMS · ZERO TRUST"),
    ("Kavach", "Kavach", "Breaking the scammer's grip on coerced payments.", "KOTLIN · ANDROID · ON-DEVICE LLM"),
    ("Vectra", "Vectra", "Ledger reconciliation that explains itself.", "PYTHON · GRAPH ML · SHAP"),
    ("Quasar-Compute", "Quasar", "Scheduling compute across a satellite constellation.", "PYTHON · SGP4 · BATTERY PHYSICS"),
    ("B-TreeStorageSystem", "B+Tree Store", "A storage engine you can watch think.", "C++20 · SQL · LIVE VISUALISER"),
    ("EyesUp", "EyesUp", "A voice copilot for gig drivers. Eyes on the road.", "KOTLIN · ON-DEVICE NLU · TTS"),
]


def index_head(n) -> str:
    H = 150
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         T(44, 92, "Selected work", cls="a", size=64, weight=700, ls=-2.5),
         T(W - 44, 92, "2025 — 2026", cls="s i", size=34, fill=DIM, anchor="end"),
         corner(44, 128, f"{n:02d} PROJECTS · CLICK A ROW TO OPEN"),
         f'<line x1="44" x2="{W - 44}" y1="{H - 1}" y2="{H - 1}" stroke="{BONE}" stroke-opacity=".55"/>']
    return svg(W, H, "".join(b), fonts=SANS + MONO + SERIF, title="Selected work")


def sigil(cx, cy, r, key: str) -> str:
    h = hashlib.sha1(key.encode()).digest()
    k = [2, 3, 5, 7, 4, 6][h[0] % 6]
    dd = [1, 1, 2, 3, 1, 2][h[1] % 6]
    pts = []
    loops = dd * (2 if (k * dd) % 2 == 0 else 1)
    N = 360
    for i in range(N + 1):
        t = math.tau * loops * i / N
        rr = r * math.cos(k / dd * t)
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    spin = 18 + h[2] % 14
    return (f'<g style="transform-origin:{cx}px {cy}px;animation:spin {spin}s linear infinite">'
            f'<path d="{d}" fill="none" stroke="{BONE}" stroke-opacity=".18" stroke-width="1"/>'
            f'<path d="{d}" fill="none" stroke="{HOT}" stroke-width="1.6" pathLength="100" stroke-dasharray="22 78" '
            f'style="animation:trace {4 + h[3] % 4}s linear infinite"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{HOT}"/>')


def index_row(i, item, h) -> str:
    H = 158
    repo, name, line, stack = item
    css = """
    @keyframes spin{to{transform:rotate(360deg)}}
    @keyframes trace{from{stroke-dashoffset:0}to{stroke-dashoffset:-100}}
    @keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
    .r{animation:rise 1s cubic-bezier(.2,.8,.2,1) both}
    """
    yr = dt.date.fromisoformat(h["pushed"]).strftime("%b %Y").upper() if h else ""
    size = (f"{h['size_kb'] / 1024:,.1f} MB" if h and h["size_kb"] >= 1024 else f"{h['size_kb']:,} KB") if h else ""
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<g class="r" style="animation-delay:{.05 + i * .06:.2f}s">',
         T(44, 74, f"{i + 1:02d}", size=14, fill=HOT, ls=1.5),
         T(116, 84, name, cls="a", size=66, weight=700, ls=-2.6),
         T(118, 124, line, cls="s i", size=25, fill=DIM),
         T(846, 66, stack, size=12, fill=BONE, ls=1.4),
         T(846, 92, f"{size} OF SOURCE", size=12, fill=DIM, ls=1.4),
         T(846, 118, f"UPDATED {yr}", size=12, fill=DIM, ls=1.4),
         "</g>",
         sigil(1172, 79, 46, repo),
         f'<line x1="44" x2="{W - 44}" y1="{H - 1}" y2="{H - 1}" stroke="{BONE}" stroke-opacity=".14"/>']
    return svg(W, H, "".join(b), css, fonts=SANS + MONO + SERIF, title=f"{name}: {line}")


# ═════════════════════════════════════════════════════════════════════════════
# SIGNAL — the year as a seismograph
# ═════════════════════════════════════════════════════════════════════════════
def signal(d) -> str:
    H = 600
    st = B.activity_stats(d["days"])
    days = d["days"]
    css = """
    @keyframes up{from{transform:scaleY(0)}to{transform:scaleY(1)}}
    .bar{transform-box:fill-box;transform-origin:bottom;animation:up .7s cubic-bezier(.2,.9,.2,1) both}
    @keyframes rise{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
    .big{animation:rise 1.2s cubic-bezier(.15,.85,.2,1) .2s both}
    @keyframes scan{from{transform:translateX(0)}to{transform:translateX(1192px)}}
    .scan{animation:scan 9s linear 2.5s infinite}
    @keyframes in{from{opacity:0}to{opacity:1}}
    .k{animation:in .8s ease both}
    """
    b = [f'<defs><clipPath id="bigc"><rect x="0" y="80" width="{W}" height="240"/></clipPath></defs>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<line x1="44" x2="{W - 44}" y1="56" y2="56" stroke="{BONE}" stroke-opacity=".25"/>',
         corner(44, 42, "FIG. 2 — DAILY CONTRIBUTIONS, LAST 52 WEEKS", fill=BONE),
         corner(W - 44, 42, f"UPDATED {d['updated']}", anchor="end"),
         f'<g clip-path="url(#bigc)"><g class="big">{T(30, 304, str(st["total"]), cls="a", size=300, weight=700, fill=HOT, ls=-16)}</g></g>',
         T(48, 340, "contributions in twelve months, counted by GitHub.", cls="s i", size=26, fill=DIM)]
    bd = st["best_day"]
    facts = [("ACTIVE DAYS", str(st["active_days"])),
             ("BEST DAY", f"{bd[1]}", dt.date.fromisoformat(bd[0]).strftime("%d %b").upper() if bd[0] else ""),
             ("BEST WEEK", str(st["best_week"])),
             ("PUBLIC REPOS", str(d["repos"]))]
    for i, f in enumerate(facts):
        x = 742 + (i % 2) * 250
        y = 130 + (i // 2) * 120
        g = [f'<g class="k" style="animation-delay:{.6 + i * .1:.2f}s">', f'<line x1="{x}" x2="{x + 210}" y1="{y - 24}" y2="{y - 24}" stroke="{BONE}" stroke-opacity=".25"/>',
             corner(x, y - 4, f[0]), T(x, y + 52, f[1], cls="a", size=56, weight=700, ls=-2)]
        if len(f) > 2:
            g.append(T(x + 30 + len(f[1]) * 30, y + 52, f[2], size=13, fill=DIM, ls=1.4))
        g.append("</g>")
        b.append("".join(g))
    # seismograph
    x0, x1, base, hmax = 44, W - 44, 548, 150
    mx = max([c for _, c in days] + [1])
    step = (x1 - x0) / max(1, len(days))
    b.append(f'<line x1="{x0}" x2="{x1}" y1="{base + .5}" y2="{base + .5}" stroke="{BONE}" stroke-opacity=".3"/>')
    for i, (date, c) in enumerate(days):
        x = x0 + i * step
        if c:
            hh = 4 + hmax * math.sqrt(c / mx)
            b.append(f'<rect class="bar" style="animation-delay:{.8 + i * .004:.3f}s" x="{x:.1f}" y="{base - hh:.1f}" width="{max(1.2, step * .55):.1f}" height="{hh:.1f}" fill="{HOT if c >= mx * .5 else BONE}"/>')
        else:
            b.append(f'<rect x="{x:.1f}" y="{base - 1.5}" width="{max(1, step * .4):.1f}" height="1.5" fill="{BONE}" opacity=".22"/>')
        dd = dt.date.fromisoformat(date)
        if dd.day == 1:
            b.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{base + 4}" y2="{base + 12}" stroke="{BONE}" stroke-opacity=".35"/>')
            b.append(corner(x + 4, base + 28, dd.strftime("%b").upper(), size=10.5))
    b.append(f'<rect class="scan" x="{x0}" y="{base - hmax - 20}" width="1.2" height="{hmax + 20}" fill="{HOT}" opacity=".8"/>')
    return svg(W, H, "".join(b), css, fonts=SANS + MONO + SERIF, title=f"{st['total']} contributions in the last twelve months")


# ═════════════════════════════════════════════════════════════════════════════
# COLOPHON
# ═════════════════════════════════════════════════════════════════════════════
def colophon(d) -> str:
    H = 380
    strip = field_paths(W, H, 260, 77, region=(560, 0, W, H), steps=(20, 50), drift=0.9)
    css = """
    @keyframes flow{from{stroke-dashoffset:0}to{stroke-dashoffset:-200}}
    .f1{animation:flow 6s linear infinite}
    @keyframes blink{50%{opacity:0}}
    .cur{animation:blink 1s steps(1) infinite}
    """
    b = [f'<defs><g id="S" fill="none" stroke-linecap="round">{strip}</g>'
         f'<linearGradient id="fadeL" x1="0" x2="1"><stop offset=".35" stop-color="{BG}"/><stop offset=".7" stop-color="{BG}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<use href="#S" stroke="{BONE}" stroke-opacity=".07"/><use class="f1" href="#S" stroke="{HOT}" stroke-opacity=".7" stroke-width="1.2" stroke-dasharray="10 190"/>',
         f'<rect width="{W}" height="{H}" fill="url(#fadeL)"/>',
         f'<line x1="44" x2="{W - 44}" y1="56" y2="56" stroke="{BONE}" stroke-opacity=".25"/>',
         corner(44, 42, "COLOPHON", fill=BONE),
         T(40, 180, "The next system", cls="s i", size=96, fill=BONE, ls=-2),
         f'<text class="s i" x="40" y="276" font-size="96" fill="{BONE}" letter-spacing="-2">starts tomorrow<tspan class="cur" fill="{HOT}">.</tspan></text>',
         f'<line x1="44" x2="{W - 44}" y1="{H - 56}" y2="{H - 56}" stroke="{BONE}" stroke-opacity=".25"/>',
         corner(44, H - 30, "SET IN INSTRUMENT SANS, INSTRUMENT SERIF & IBM PLEX MONO · HAND-WRITTEN SVG · REGENERATED DAILY"),
         corner(W - 44, H - 30, "ISHAN GITE", anchor="end", fill=BONE)]
    return svg(W, H, "".join(b), css, fonts=SANS + MONO + SERIF, title="The next system starts tomorrow.")


# ═════════════════════════════════════════════════════════════════════════════
def main():
    d = B.fetch_data()
    for p in list(OUT.rglob("*.svg")):
        p.unlink()
    for sub in ("rows", "tombs", "work"):
        (OUT / sub).mkdir(parents=True, exist_ok=True)
    (OUT / "hero.svg").write_text(hero(d))
    by_repo = {h["repo"]: h for h in d.get("holdings", [])}
    (OUT / "work" / "head.svg").write_text(index_head(len(WORK)))
    for i, item in enumerate(WORK):
        (OUT / "work" / f"{i + 1:02d}.svg").write_text(index_row(i, item, by_repo.get(item[0])))
    (OUT / "signal.svg").write_text(signal(d))
    (OUT / "colophon.svg").write_text(colophon(d))
    for sub in ("rows", "tombs"):
        try:
            (OUT / sub).rmdir()
        except OSError:
            pass
    sizes = {p.relative_to(OUT).as_posix(): p.stat().st_size for p in sorted(OUT.rglob("*.svg"))}
    print(sizes)


if __name__ == "__main__":
    main()
