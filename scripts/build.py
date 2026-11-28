#!/usr/bin/env python3
"""
Builds every image on the profile README.

  python scripts/build.py            # uses live GitHub data if GITHUB_TOKEN is set,
                                     # otherwise the cached scripts/data.json

All visuals are hand-written SVG with CSS / SMIL animation (no JavaScript, no
third-party image services). Fonts are subset per image and embedded as data
URIs, so every viewer sees the same typography.
"""
from __future__ import annotations

import base64
import datetime as dt
import io
import json
import math
import os
import random
import re
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"
OUT = ROOT / "assets"
DATA = ROOT / "scripts" / "data.json"
USER = "IshanGite"

# ── palette ──────────────────────────────────────────────────────────────────
BG = "#05060a"
PANEL = "#0a0c13"
PANEL2 = "#0e111a"
LINE = "#1a1e2b"
LINE2 = "#262b3b"
FG = "#eef0f6"
DIM = "#8a90a3"
FAINT = "#4a5064"
ORANGE = "#ff6a2b"
AMBER = "#ffb23d"
CYAN = "#4fe3ff"
VIOLET = "#a58bff"
LIME = "#b6f24a"
PINK = "#ff4f8b"

# ── data ─────────────────────────────────────────────────────────────────────
def gh(path: str, token: str, body: dict | None = None):
    url = path if path.startswith("http") else f"https://api.github.com{path}"
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "profile-builder")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


NOT_LANGS = {"HTML", "CSS", "SCSS", "Makefile", "CMake", "Dockerfile", "Shell", "Batchfile", "PowerShell",
             "Jupyter Notebook", "M4", "Vim Script", "Procfile", "Roff", "TeX", "ShaderLab", "HLSL", "GLSL"}


def fetch_data() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        return json.loads(DATA.read_text())
    q = """{ user(login:"%s"){ createdAt followers{totalCount}
            repositories(ownerAffiliations:OWNER, privacy:PUBLIC){totalCount}
            contributionsCollection{ contributionCalendar{ totalContributions } } } }""" % USER
    u = gh("https://api.github.com/graphql", token, {"query": q})["data"]["user"]
    repos = gh(f"/users/{USER}/repos?per_page=100&type=owner", token)
    langs: dict[str, int] = {}
    for r in repos:
        if r["fork"] or r["name"] == USER:
            continue
        lb = gh(r["languages_url"], token)
        total = sum(lb.values()) or 1
        for k, v in lb.items():
            if k in NOT_LANGS:
                continue
            if v / total >= 0.05:  # count a language when it's a real part of the repo
                langs[k] = langs.get(k, 0) + 1
    data = {
        "created": u["createdAt"][:10],
        "repos": u["repositories"]["totalCount"],
        "followers": u["followers"]["totalCount"],
        "contributions": u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "languages": dict(sorted(langs.items(), key=lambda kv: -kv[1])),
        "updated": dt.date.today().isoformat(),
    }
    DATA.write_text(json.dumps(data, indent=2) + "\n")
    return data


# ── fonts ────────────────────────────────────────────────────────────────────
FONT_FILES = {
    ("U", 400): "unbounded-latin-400-normal.woff2",
    ("U", 700): "unbounded-latin-700-normal.woff2",
    ("U", 800): "unbounded-latin-800-normal.woff2",
    ("M", 400): "jetbrains-mono-latin-400-normal.woff2",
    ("M", 700): "jetbrains-mono-latin-700-normal.woff2",
}


def font_face(family: str, weight: int, chars: str) -> str:
    raw = (FONTS / FONT_FILES[(family, weight)]).read_bytes()
    try:  # subset to the glyphs this image actually uses
        from fontTools import subset
        from fontTools.ttLib import TTFont

        f = TTFont(io.BytesIO(raw))
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["kern", "liga", "calt"]
        s = subset.Subsetter(opts)
        s.populate(text=chars + " ")
        s.subset(f)
        buf = io.BytesIO()
        f.save(buf)
        raw = buf.getvalue()
    except ImportError:
        pass
    b64 = base64.b64encode(raw).decode()
    return f"@font-face{{font-family:{family};font-weight:{weight};src:url(data:font/woff2;base64,{b64}) format('woff2')}}"


def svg(w: int, h: int, body: str, css: str = "", fonts=(("U", 800), ("M", 400), ("M", 700)), title: str = "") -> str:
    text = "".join(re.findall(r">([^<>]+)<", body))
    text = (
        text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&#x27;", "'")
    )
    faces = "".join(font_face(f, wgt, text) for f, wgt in fonts)
    base = f"""
    .u{{font-family:U,'Arial Black',sans-serif}} .m{{font-family:M,ui-monospace,Menlo,Consolas,monospace}}
    @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
    """
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title><style>{faces}{base}{css}</style>{body}</svg>"
    )


def T(x, y, s, cls="m", size=16, fill=FG, weight=None, anchor=None, ls=None, extra=""):
    a = f' text-anchor="{anchor}"' if anchor else ""
    w = f' font-weight="{weight}"' if weight else ""
    l = f' letter-spacing="{ls}"' if ls is not None else ""
    return f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" fill="{fill}"{w}{a}{l} {extra}>{escape(s)}</text>'


def rng(seed):
    return random.Random(seed)


def stars(w, h, n, seed, twinkle=True):
    r = rng(seed)
    out = []
    for i in range(n):
        x, y = r.uniform(0, w), r.uniform(0, h)
        rad = r.choice([0.6, 0.8, 0.8, 1.0, 1.3, 1.6])
        op = r.uniform(0.25, 0.9)
        anim = f' style="animation:tw {r.uniform(2.5, 6):.1f}s ease-in-out {-r.uniform(0, 6):.1f}s infinite"' if twinkle and i % 2 == 0 else ""
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="#fff" opacity="{op:.2f}"{anim}/>')
    return "".join(out)


TW = "@keyframes tw{0%,100%{opacity:.15}50%{opacity:.95}}"

# ═════════════════════════════════════════════════════════════════════════════
# HERO
# ═════════════════════════════════════════════════════════════════════════════
ORBIT_PROJECTS = [
    # (label, rx, ry, period s, phase)
    ("STRATA", 150, 50, 22, 0.00),
    ("TUNGSTEN-CC", 150, 50, 22, 0.50),
    ("RAGNAROK", 215, 74, 34, 0.15),
    ("KAVACH", 215, 74, 34, 0.48),
    ("DEPTHCORE", 215, 74, 34, 0.80),
    ("QUASAR", 280, 98, 48, 0.30),
    ("EYESUP", 280, 98, 48, 0.62),
    ("B+TREE", 280, 98, 48, 0.95),
]


def hero(d: dict) -> str:
    W, H = 1280, 600
    cx, cy = 960, 300
    phrases = [
        "databases, compilers & on-device AI. from scratch.",
        "distributed systems that refuse to crash.",
        "fintech where precision isn't optional.",
        "software built for places you can't debug.",
    ]
    cycle = 4 * len(phrases)  # 4s per phrase
    css = f"""
    {TW}
    @keyframes wipe{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
    @keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
    @keyframes blink{{50%{{opacity:0}}}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    @keyframes spinr{{to{{transform:rotate(-360deg)}}}}
    @keyframes pulse{{0%{{r:46;opacity:.55}}100%{{r:120;opacity:0}}}}
    @keyframes scan{{from{{transform:translateY(-40px)}}to{{transform:translateY(640px)}}}}
    @keyframes type{{0%{{width:0}}35%,70%{{width:640px}}85%,100%{{width:0}}}}
    @keyframes show{{0%,{100/len(phrases)-0.01:.2f}%{{opacity:1}}{100/len(phrases):.2f}%,100%{{opacity:0}}}}
    @keyframes flick{{0%,100%{{opacity:1}}92%{{opacity:1}}93%{{opacity:.3}}94%{{opacity:1}}96%{{opacity:.5}}97%{{opacity:1}}}}
    .reveal{{transform-box:fill-box;transform-origin:left;animation:wipe 1.1s cubic-bezier(.7,0,.2,1) .25s both}}
    .r1{{animation:rise .8s cubic-bezier(.2,.8,.2,1) .9s both}}
    .r2{{animation:rise .8s cubic-bezier(.2,.8,.2,1) 1.15s both}}
    .r3{{animation:rise .8s cubic-bezier(.2,.8,.2,1) 1.4s both}}
    .cur{{animation:blink 1s steps(1) infinite}}
    .name{{animation:flick 7s linear 2s infinite}}
    .ring1{{transform-origin:{cx}px {cy}px;animation:spin 60s linear infinite}}
    .ring2{{transform-origin:{cx}px {cy}px;animation:spinr 90s linear infinite}}
    .scan{{animation:scan 7s linear infinite}}
    """
    b = []
    b.append(f'<defs>'
             f'<radialGradient id="sky" cx="75%" cy="50%" r="80%"><stop offset="0" stop-color="#121628"/><stop offset=".55" stop-color="#07080f"/><stop offset="1" stop-color="{BG}"/></radialGradient>'
             f'<radialGradient id="core" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#ffd2b8"/><stop offset=".35" stop-color="{ORANGE}"/><stop offset="1" stop-color="#5a1606"/></radialGradient>'
             f'<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{ORANGE}" stop-opacity=".45"/><stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></radialGradient>'
             f'<linearGradient id="nameg" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#ffe2d3"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>'
             f'<linearGradient id="gitg" x1="0" x2="1"><stop offset="0" stop-color="{ORANGE}"/><stop offset="1" stop-color="{AMBER}"/></linearGradient>'
             f'<linearGradient id="scanl" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".07"/></linearGradient>'
             f'<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".035"/></pattern>'
             f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
             f'<clipPath id="front"><rect x="0" y="{cy}" width="{W}" height="{H}"/></clipPath>'
             f'</defs>')
    b.append(f'<g clip-path="url(#frame)">')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>')
    b.append(stars(W, H, 140, 7))
    # orbital system ------------------------------------------------------------
    b.append(f'<circle cx="{cx}" cy="{cy}" r="190" fill="url(#glow)"/>')
    for rx, ry in [(150, 50), (215, 74), (280, 98)]:
        b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{LINE2}" stroke-width="1"/>')
    b.append(f'<g class="ring1"><circle cx="{cx}" cy="{cy}" r="330" fill="none" stroke="{FAINT}" stroke-opacity=".35" stroke-dasharray="2 10"/></g>')
    b.append(f'<g class="ring2"><circle cx="{cx}" cy="{cy}" r="352" fill="none" stroke="{ORANGE}" stroke-opacity=".25" stroke-dasharray="40 300 8 60"/></g>')

    def sats(front: bool):
        out = []
        for i, (label, rx, ry, period, ph) in enumerate(ORBIT_PROJECTS):
            path = f"M{cx - rx},{cy} a{rx},{ry} 0 1,0 {2 * rx},0 a{rx},{ry} 0 1,0 {-2 * rx},0"
            col = [CYAN, ORANGE, VIOLET, LIME][i % 4]
            begin = -ph * period
            out.append(
                f'<g><animateMotion dur="{period}s" begin="{begin:.2f}s" repeatCount="indefinite" path="{path}"/>'
                f'<circle r="5" fill="{col}"/><circle r="10" fill="{col}" opacity=".18"/>'
                f'<text class="m" x="12" y="-8" font-size="12" fill="{DIM}" letter-spacing="1.5">{escape(label)}</text></g>'
            )
        return "".join(out)

    b.append(sats(False))  # behind the core
    b.append(f'<circle cx="{cx}" cy="{cy}" r="46" fill="{ORANGE}" opacity=".5"><animate attributeName="r" values="46;120" dur="3.2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".45;0" dur="3.2s" repeatCount="indefinite"/></circle>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="46" fill="url(#core)"/>')
    b.append(f'<text class="u" x="{cx}" y="{cy + 9}" font-size="24" font-weight="800" fill="#1a0803" text-anchor="middle">IG</text>')
    b.append(f'<g clip-path="url(#front)">{sats(True)}</g>')  # front half passes over the core

    # left: identity --------------------------------------------------------------
    x0 = 72
    b.append(T(x0, 92, "// IG-01 · SYSTEMS ONLINE", cls="m r1", size=14, fill=ORANGE, ls=4))
    b.append(f'<circle cx="{x0 + 336}" cy="87" r="4" fill="{LIME}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    b.append(f'<g class="reveal name">'
             f'<text class="u" x="{x0 - 4}" y="210" font-size="112" font-weight="800" fill="url(#nameg)" letter-spacing="-3">ISHAN</text>'
             f'<text class="u" x="{x0 - 4}" y="322" font-size="112" font-weight="800" fill="url(#gitg)" letter-spacing="-3">GITE</text>'
             f'</g>')
    b.append(f'<rect class="cur" x="{x0 + 362}" y="243" width="26" height="80" fill="{ORANGE}"/>')
    # rotating typed line
    b.append(f'<g class="r2"><text class="m" x="{x0}" y="384" font-size="20" fill="{ORANGE}">&gt;</text>')
    n = len(phrases)
    for i, p in enumerate(phrases):
        cid = f"tc{i}"
        b.append(
            f'<clipPath id="{cid}"><rect x="{x0 + 24}" y="360" height="34" width="0">'
            f'<animate attributeName="width" values="0;0;640;640;0;0" keyTimes="0;{i/n:.4f};{(i+0.45)/n:.4f};{(i+0.8)/n:.4f};{(i+0.95)/n:.4f};1" dur="{cycle}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text class="m" x="{x0 + 24}" y="384" font-size="20" fill="{FG}" clip-path="url(#{cid})">{escape(p)}</text>'
        )
    b.append("</g>")
    # tagline
    b.append(f'<g class="r3">')
    b.append(T(x0, 436, "systems engineer · fintech · medtech · spacetech", size=15, fill=DIM, ls=0.5))
    b.append(T(x0, 462, "i build the parts most people import.", size=15, fill=DIM, ls=0.5))
    b.append("</g>")

    # telemetry bar -------------------------------------------------------------------
    since = d["created"][:4]
    tele = [
        ("PUBLIC REPOS", str(d["repos"])),
        ("CONTRIB · 12MO", str(d["contributions"])),
        ("LANGUAGES", str(len(d["languages"]))),
        ("SHIPPING SINCE", since),
        ("STATUS", "BUILDING"),
    ]
    y = 520
    b.append(f'<line x1="0" x2="{W}" y1="{y - 22}" y2="{y - 22}" stroke="{LINE2}"/>')
    b.append(f'<rect x="0" y="{y - 22}" width="{W}" height="{H - y + 22}" fill="#000" opacity=".35"/>')
    colw = (W - 2 * x0) / len(tele)
    for i, (k, v) in enumerate(tele):
        tx = x0 + i * colw
        b.append(T(tx, y + 8, k, size=11, fill=FAINT, ls=2.5))
        col = LIME if k == "STATUS" else FG
        b.append(T(tx, y + 44, v, cls="u", size=26, fill=col, weight=800))
        if i:
            b.append(f'<line x1="{tx - 24}" x2="{tx - 24}" y1="{y - 4}" y2="{y + 50}" stroke="{LINE2}"/>')
    b.append(f'<circle cx="{x0 + 4 * colw + 152}" cy="{y + 33}" r="5" fill="{LIME}"><animate attributeName="opacity" values="1;.15;1" dur="1.2s" repeatCount="indefinite"/></circle>')
    # scanline + frame
    b.append(f'<rect class="scan" x="0" y="0" width="{W}" height="40" fill="url(#scanl)"/>')
    b.append("</g>")
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{LINE2}"/>')
    for (x, y_, dx, dy) in [(18, 18, 1, 1), (W - 18, 18, -1, 1), (18, H - 18, 1, -1), (W - 18, H - 18, -1, -1)]:
        b.append(f'<path d="M{x},{y_ + 16 * dy} V{y_} H{x + 16 * dx}" fill="none" stroke="{ORANGE}" stroke-width="2"/>')
    return svg(W, H, "".join(b), css, fonts=(("U", 800), ("M", 400)), title="Ishan Gite — systems engineer")


# ═════════════════════════════════════════════════════════════════════════════
# PROJECT CARDS
# ═════════════════════════════════════════════════════════════════════════════
CW, CH = 640, 300
MX, MY = 505, 150  # motif centre


def motif_strata():
    nodes = [(MX + 78 * math.cos(a), MY + 78 * math.sin(a)) for a in [-math.pi / 2 + i * 2 * math.pi / 5 for i in range(5)]]
    r = rng(3)
    out = []
    for _ in range(26):  # embedding space
        out.append(f'<circle cx="{r.uniform(MX-110, MX+110):.1f}" cy="{r.uniform(MY-110, MY+110):.1f}" r="1.6" fill="{VIOLET}" opacity=".35"/>')
    lx, ly = nodes[0]
    for i, (x, y) in enumerate(nodes[1:], 1):
        out.append(f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE2}"/>')
        out.append(f'<circle r="3.2" fill="{ORANGE}"><animateMotion dur="1.8s" begin="{i * 0.12:.2f}s" repeatCount="indefinite" path="M{lx:.1f},{ly:.1f} L{x:.1f},{y:.1f}"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="1.8s" begin="{i * 0.12:.2f}s" repeatCount="indefinite"/></circle>')
    for i, (x, y) in enumerate(nodes):
        lead = i == 0
        col = ORANGE if lead else CYAN
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{15 if lead else 11}" fill="{PANEL2}" stroke="{col}" stroke-width="2"/>')
        if not lead:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{CYAN}"><animate attributeName="opacity" values=".25;1;.25" dur="1.8s" begin="{i * 0.12 + 1.4:.2f}s" repeatCount="indefinite"/></circle>')
    out.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="15" fill="none" stroke="{ORANGE}"><animate attributeName="r" values="15;34" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="1.8s" repeatCount="indefinite"/></circle>')
    out.append(T(lx, ly + 4, "L", size=12, fill=ORANGE, anchor="middle", weight=700))
    # query vector + nearest neighbours
    qx, qy = MX + 4, MY + 6
    for nx, ny in [(MX - 30, MY + 22), (MX + 36, MY - 14), (MX + 12, MY + 42)]:
        out.append(f'<line x1="{qx}" y1="{qy}" x2="{nx}" y2="{ny}" stroke="{VIOLET}" stroke-dasharray="3 3"><animate attributeName="stroke-dashoffset" values="12;0" dur=".8s" repeatCount="indefinite"/></line>')
        out.append(f'<circle cx="{nx}" cy="{ny}" r="3.5" fill="{VIOLET}"/>')
    out.append(f'<circle cx="{qx}" cy="{qy}" r="5" fill="{FG}"/>')
    out.append(T(MX, MY + 128, "RAFT · TERM 7 · ANN k=3", size=11, fill=FAINT, anchor="middle", ls=1.5))
    return "".join(out)


def motif_tungsten():
    stages = ["LEX", "PARSE", "TAC IR", "SSA", "REGALLOC", "AMD64"]
    x, y0, h, g = MX - 112, MY - 118, 30, 9
    out = []
    for i, s in enumerate(stages):
        y = y0 + i * (h + g)
        out.append(f'<rect x="{x}" y="{y}" width="104" height="{h}" rx="5" fill="{PANEL2}" stroke="{LINE2}"/>')
        out.append(T(x + 52, y + 20, s, size=12, fill=DIM, anchor="middle", ls=1))
        if i:
            out.append(f'<path d="M{x + 52},{y - g} v{g}" stroke="{LINE2}"/>')
    # active stage highlight walking down
    vals = ";".join(str(i * (h + g)) for i in range(len(stages))) + ";0"
    kt = ";".join(f"{i / len(stages):.3f}" for i in range(len(stages))) + ";1"
    out.append(f'<rect x="{x}" y="{y0}" width="104" height="{h}" rx="5" fill="{ORANGE}" fill-opacity=".14" stroke="{ORANGE}" stroke-width="1.5">'
               f'<animateTransform attributeName="transform" type="translate" calcMode="discrete" values="{";".join("0 " + v for v in vals.split(";"))}" keyTimes="{kt}" dur="4.2s" repeatCount="indefinite"/></rect>')
    # interference graph being coloured
    gx, gy = MX + 62, MY - 4
    pts = [(gx + 42 * math.cos(a), gy + 42 * math.sin(a)) for a in [i * 2 * math.pi / 6 for i in range(6)]] + [(gx, gy)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (6, 0), (6, 2), (6, 4), (1, 6)]
    for a, c in edges:
        out.append(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[c][0]:.1f}" y2="{pts[c][1]:.1f}" stroke="{LINE2}"/>')
    colors = [ORANGE, CYAN, VIOLET]
    final = [0, 1, 0, 1, 0, 2, 2]  # a valid 3-colouring
    for i, (px, py) in enumerate(pts):
        c = colors[final[i]]
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="{PANEL2}" stroke="{FAINT}" stroke-width="2">'
                   f'<animate attributeName="stroke" values="{FAINT};{FAINT};{c};{c};{FAINT}" keyTimes="0;{0.1 + i * 0.08:.2f};{0.14 + i * 0.08:.2f};.92;1" dur="4.2s" repeatCount="indefinite"/>'
                   f'<animate attributeName="fill" values="{PANEL2};{PANEL2};{c};{c};{PANEL2}" keyTimes="0;{0.1 + i * 0.08:.2f};{0.14 + i * 0.08:.2f};.92;1" dur="4.2s" repeatCount="indefinite"/></circle>')
    out.append(T(gx, gy + 76, "k = 3 colours", size=11, fill=FAINT, anchor="middle", ls=1))
    out.append(T(gx, gy + 92, "%rax %rbx %rcx", size=11, fill=FAINT, anchor="middle"))
    return "".join(out)


def motif_btree():
    out = []
    root = (MX - 66, MY - 104, 92)
    leaves = [(MX - 148, MY - 4), (MX - 56, MY - 4), (MX + 36, MY - 4)]
    keys = [["03", "11"], ["17", "24"], ["31", "42"]]
    rx, ry, rw = root
    out.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="34" rx="5" fill="{PANEL2}" stroke="{AMBER}" stroke-opacity=".7"/>')
    out.append(T(rx + 24, ry + 22, "17", size=14, fill="#f7dfae", anchor="middle"))
    out.append(T(rx + 68, ry + 22, "31", size=14, fill="#f7dfae", anchor="middle"))
    out.append(f'<line x1="{rx + 46}" y1="{ry + 6}" x2="{rx + 46}" y2="{ry + 28}" stroke="{LINE2}"/>')
    ports = [rx + 4, rx + 46, rx + 88]
    for i, (lx, ly) in enumerate(leaves):
        out.append(f'<path d="M{ports[i]},{ry + 34} C{ports[i]},{ry + 70} {lx + 40},{ly - 36} {lx + 40},{ly}" fill="none" stroke="{LINE2}" id="e{i}"/>')
        out.append(f'<rect x="{lx}" y="{ly}" width="80" height="34" rx="5" fill="{PANEL2}" stroke="#8ec5ff" stroke-opacity=".6"/>')
        for k, kv in enumerate(keys[i]):
            out.append(T(lx + 20 + k * 40, ly + 22, kv, size=14, fill=FG, anchor="middle"))
        if i < 2:
            out.append(f'<path d="M{lx + 82},{ly + 17} h8" stroke="#8ec5ff" stroke-opacity=".6" marker-end="url(#ar)"/>')
    # search for 24: root → leaf 1 → slot 1
    lx, ly = leaves[1]
    out.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="34" rx="5" fill="none" stroke="{ORANGE}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.08;.85;1" dur="3.6s" repeatCount="indefinite"/></rect>')
    out.append(f'<path d="M{ports[1]},{ry + 34} C{ports[1]},{ry + 70} {lx + 40},{ly - 36} {lx + 40},{ly}" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="120" stroke-dashoffset="120"><animate attributeName="stroke-dashoffset" values="120;120;0;0;120" keyTimes="0;.15;.35;.85;1" dur="3.6s" repeatCount="indefinite"/></path>')
    out.append(f'<rect x="{lx + 40}" y="{ly}" width="40" height="34" rx="5" fill="{ORANGE}" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.42;.5;.85;1" dur="3.6s" repeatCount="indefinite"/></rect>')
    out.append(f'<text class="m" x="{lx + 60}" y="{ly + 22}" font-size="14" fill="#1a0803" text-anchor="middle" opacity="0">24<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.42;.5;.85;1" dur="3.6s" repeatCount="indefinite"/></text>')
    out.append(f'<rect x="{lx + 40}" y="{ly}" width="40" height="34" rx="5" fill="none" stroke="{ORANGE}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.4;.48;.85;1" dur="3.6s" repeatCount="indefinite"/></rect>')
    # disk pages strip
    for i in range(12):
        x = MX - 128 + i * 21
        h = [10, 14, 8, 16, 12, 6, 15, 11, 9, 16, 13, 7][i]
        out.append(f'<rect x="{x}" y="{MY + 66}" width="17" height="20" rx="2" fill="{PANEL2}" stroke="{LINE2}"/>')
        out.append(f'<rect x="{x + 1}" y="{MY + 85 - h}" width="15" height="{h}" rx="1" fill="#8ec5ff" opacity=".45"/>')
    out.append(T(MX - 22, MY + 108, "tree.db · 4 KiB pages", size=11, fill=FAINT, anchor="middle", ls=1))
    return "".join(out)


def motif_ragnarok():
    out = []
    css_rot = lambda dur, rev: f'style="transform-origin:{MX}px {MY}px;animation:{"spinr" if rev else "spin"} {dur}s linear infinite"'
    out.append(f'<circle cx="{MX}" cy="{MY}" r="104" fill="none" stroke="{VIOLET}" stroke-opacity=".5" stroke-dasharray="3 7" {css_rot(40, False)}/>')
    out.append(f'<circle cx="{MX}" cy="{MY}" r="80" fill="none" stroke="{CYAN}" stroke-opacity=".5" stroke-dasharray="60 20 10 20" {css_rot(24, True)}/>')
    out.append(f'<circle cx="{MX}" cy="{MY}" r="56" fill="none" stroke="{ORANGE}" stroke-opacity=".6" stroke-dasharray="120 40" {css_rot(14, False)}/>')
    out.append(f'<circle cx="{MX}" cy="{MY}" r="34" fill="{PANEL2}" stroke="{LINE2}"/>')
    # lock
    out.append(f'<rect x="{MX - 13}" y="{MY - 4}" width="26" height="20" rx="3" fill="{ORANGE}"/>')
    out.append(f'<path d="M{MX - 8},{MY - 4} v-7 a8,8 0 0 1 16,0 v7" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    out.append(f'<circle cx="{MX}" cy="{MY + 6}" r="2.6" fill="#1a0803"/>')
    # egress attempts bouncing off the outer shell
    for i, ang in enumerate([20, 140, 250, 320]):
        a = math.radians(ang)
        x1, y1 = MX + 150 * math.cos(a), MY + 150 * math.sin(a)
        x2, y2 = MX + 108 * math.cos(a), MY + 108 * math.sin(a)
        out.append(f'<circle r="3" fill="{PINK}"><animateMotion dur="2.4s" begin="{i * 0.6}s" repeatCount="indefinite" path="M{x2:.1f},{y2:.1f} L{x1:.1f},{y1:.1f}" keyPoints="1;0;1" keyTimes="0;.5;1" calcMode="linear"/>'
                   f'<animate attributeName="opacity" values="0;1;.8;0" keyTimes="0;.2;.5;.8" dur="2.4s" begin="{i * 0.6}s" repeatCount="indefinite"/></circle>')
        out.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="7" fill="none" stroke="{PINK}" opacity="0"><animate attributeName="opacity" values="0;0;.9;0" keyTimes="0;.45;.5;.7" dur="2.4s" begin="{i * 0.6}s" repeatCount="indefinite"/></circle>')
    out.append(T(MX, MY + 132, "EGRESS: DENY · LOCAL MODELS", size=11, fill=FAINT, anchor="middle", ls=1.5))
    return "".join(out)


def motif_kavach():
    out = []
    px, py, pw, ph = MX - 66, MY - 118, 132, 236
    out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18" fill="{PANEL2}" stroke="{LINE2}" stroke-width="2"/>')
    out.append(f'<rect x="{MX - 18}" y="{py + 8}" width="36" height="5" rx="2.5" fill="{LINE2}"/>')
    # live call chip
    out.append(f'<rect x="{px + 14}" y="{py + 24}" width="{pw - 28}" height="22" rx="11" fill="{PINK}" fill-opacity=".14" stroke="{PINK}" stroke-opacity=".5"/>')
    out.append(f'<circle cx="{px + 28}" cy="{py + 35}" r="3.5" fill="{PINK}"><animate attributeName="opacity" values="1;.2;1" dur="1s" repeatCount="indefinite"/></circle>')
    out.append(T(px + 38, py + 39, "UNKNOWN CALL 04:12", size=9.5, fill=PINK, ls=.5))
    # risk gauge
    gx, gy, r = MX, py + 130, 44
    out.append(f'<path d="M{gx - r},{gy} A{r},{r} 0 0 1 {gx + r},{gy}" fill="none" stroke="{LINE2}" stroke-width="8" stroke-linecap="round"/>')
    for (a0, a1, c) in [(180, 240, LIME), (240, 300, AMBER), (300, 360, PINK)]:
        x0_, y0_ = gx + r * math.cos(math.radians(a0)), gy + r * math.sin(math.radians(a0))
        x1_, y1_ = gx + r * math.cos(math.radians(a1)), gy + r * math.sin(math.radians(a1))
        out.append(f'<path d="M{x0_:.1f},{y0_:.1f} A{r},{r} 0 0 1 {x1_:.1f},{y1_:.1f}" fill="none" stroke="{c}" stroke-width="8" opacity=".85"/>')
    out.append(f'<g><line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy - 36}" stroke="{FG}" stroke-width="3" stroke-linecap="round"/>'
               f'<animateTransform attributeName="transform" type="rotate" values="-80 {gx} {gy};-60 {gx} {gy};10 {gx} {gy};72 {gx} {gy};72 {gx} {gy};-80 {gx} {gy}" keyTimes="0;.15;.35;.5;.92;1" dur="5s" repeatCount="indefinite"/></g>')
    out.append(f'<circle cx="{gx}" cy="{gy}" r="5" fill="{FG}"/>')
    out.append(f'<text class="m" x="{gx}" y="{gy + 24}" font-size="10" fill="{DIM}" text-anchor="middle" letter-spacing="1">R = 0.6C + 0.4L</text>')
    # pause overlay
    out.append(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.5;.55;.92;1" dur="5s" repeatCount="indefinite"/>'
               f'<rect x="{px + 10}" y="{py + 176}" width="{pw - 20}" height="44" rx="8" fill="{ORANGE}"/>'
               f'<text class="m" x="{MX}" y="{py + 196}" font-size="12" fill="#1a0803" text-anchor="middle" font-weight="700" letter-spacing="2">PAUSE · 30s</text>'
               f'<text class="m" x="{MX}" y="{py + 211}" font-size="8.5" fill="#1a0803" text-anchor="middle">calling your guardian…</text></g>')
    return "".join(out)


def motif_depthcore():
    out = []
    N, R = 110, 92
    ga = math.pi * (3 - math.sqrt(5))
    period = 9.0
    for i in range(N):
        y = 1 - (i / (N - 1)) * 2
        rad = math.sqrt(1 - y * y)
        th = ga * i
        x, z = math.cos(th) * rad, math.sin(th) * rad
        A = R * math.hypot(x, z)
        phase = math.atan2(x, z)  # x' = A sin(wt + phase)
        sy = MY + y * R * 0.98
        delay = -(phase / (2 * math.pi)) * period
        c = CYAN if y > 0.35 else (VIOLET if y < -0.35 else FG)
        spl = "0.37 0 0.63 1;0.37 0 0.63 1"
        out.append(
            f'<circle cy="{sy:.1f}" r="1.9" fill="{c}">'
            f'<animate attributeName="cx" values="{MX - A:.1f};{MX + A:.1f};{MX - A:.1f}" dur="{period}s" begin="{delay - period/4:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines="{spl}"/>'
            f'<animate attributeName="opacity" values=".12;1;.12" dur="{period}s" begin="{delay - period/2:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines="{spl}"/></circle>'
        )
    out.append(f'<ellipse cx="{MX}" cy="{MY}" rx="{R + 14}" ry="22" fill="none" stroke="{ORANGE}" stroke-opacity=".5" stroke-dasharray="4 6"/>')
    out.append(f'<rect x="{MX - R - 14}" y="{MY - R - 14}" width="{2 * R + 28}" height="{2 * R + 28}" fill="none" stroke="{LINE2}" stroke-dasharray="2 6"/>')
    out.append(T(MX, MY + R + 34, "RGB-D → TSDF → MESH", size=11, fill=FAINT, anchor="middle", ls=1.5))
    return "".join(out)


def motif_quasar():
    out = []
    pr = 52
    rx, ry = 124, 40
    out.append(f'<defs><radialGradient id="pl" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#3a6bff"/><stop offset=".6" stop-color="#132056"/><stop offset="1" stop-color="#05070f"/></radialGradient>'
               f'<clipPath id="qfront"><rect x="{MX - 200}" y="{MY - 10}" width="400" height="200"/></clipPath></defs>')
    path = f"M{MX - rx},{MY} a{rx},{ry} 0 1,0 {2 * rx},0 a{rx},{ry} 0 1,0 {-2 * rx},0"
    out.append(f'<ellipse cx="{MX}" cy="{MY}" rx="{rx}" ry="{ry}" fill="none" stroke="{LINE2}" transform="rotate(-14 {MX} {MY})"/>')

    def sat(i):
        return (f'<g><animateMotion dur="9s" begin="{-i * 3}s" repeatCount="indefinite" path="{path}"/>'
                f'<rect x="-9" y="-2" width="18" height="4" fill="{CYAN}" opacity=".8"/><rect x="-3" y="-4" width="6" height="8" fill="{FG}"/></g>')

    out.append(f'<g transform="rotate(-14 {MX} {MY})">{"".join(sat(i) for i in range(3))}</g>')
    out.append(f'<circle cx="{MX}" cy="{MY}" r="{pr}" fill="url(#pl)"/>')
    out.append(f'<path d="M{MX + 10},{MY - pr + 1} A{pr},{pr} 0 0 1 {MX + 10},{MY + pr - 1} A{pr - 14},{pr} 0 0 0 {MX + 10},{MY - pr + 1}" fill="#000" opacity=".45"/>')
    out.append(f'<g transform="rotate(-14 {MX} {MY})" clip-path="url(#qfront)">{"".join(sat(i) for i in range(3))}</g>')
    # battery health bars
    for i, (lab, lvl, col) in enumerate([("SAT-1", .82, LIME), ("SAT-2", .64, AMBER), ("SAT-3", .91, LIME)]):
        x = MX - 112 + i * 80
        y = MY + 86
        out.append(T(x, y, lab, size=10, fill=FAINT, ls=1))
        out.append(f'<rect x="{x}" y="{y + 6}" width="62" height="8" rx="2" fill="none" stroke="{LINE2}"/>')
        out.append(f'<rect x="{x + 1.5}" y="{y + 7.5}" width="{59 * lvl:.1f}" height="5" rx="1" fill="{col}"><animate attributeName="width" values="{59 * lvl:.1f};{59 * (lvl - .12):.1f};{59 * lvl:.1f}" dur="{4 + i}s" repeatCount="indefinite"/></rect>')
    out.append(T(MX, MY - 92, "SoH-AWARE SCHEDULER · v3", size=11, fill=FAINT, anchor="middle", ls=1.5))
    return "".join(out)


def motif_eyesup():
    out = []
    offers = [("ZOMATO", "Rs 142 · 3.1 km", LIME, "TAKE"), ("SWIGGY", "Rs 64 · 6.8 km", PINK, "SKIP"), ("RAPIDO", "Rs 118 · 2.4 km", LIME, "TAKE")]
    for i, (app, deal, col, verdict) in enumerate(offers):
        y = MY - 112 + i * 52
        d = i * 1.2
        out.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.08;.85;1" dur="5.4s" begin="{d}s" repeatCount="indefinite"/>'
                   f'<animateTransform attributeName="transform" type="translate" values="30 0;0 0;0 0" keyTimes="0;.08;1" dur="5.4s" begin="{d}s" repeatCount="indefinite"/>'
                   f'<rect x="{MX - 118}" y="{y}" width="236" height="42" rx="9" fill="{PANEL2}" stroke="{LINE2}"/>'
                   f'<text class="m" x="{MX - 104}" y="{y + 17}" font-size="10" fill="{FAINT}" letter-spacing="1.5">{app}</text>'
                   f'<text class="m" x="{MX - 104}" y="{y + 33}" font-size="13" fill="{FG}">{escape(deal)}</text>'
                   f'<rect x="{MX + 52}" y="{y + 11}" width="54" height="20" rx="10" fill="{col}" fill-opacity=".16" stroke="{col}"/>'
                   f'<text class="m" x="{MX + 79}" y="{y + 25}" font-size="10.5" fill="{col}" text-anchor="middle" font-weight="700" letter-spacing="1">{verdict}</text></g>')
    # voice waveform
    for i in range(26):
        x = MX - 112 + i * 9
        h0 = 4 + (i * 7) % 22
        out.append(f'<rect x="{x}" y="{MY + 74}" width="5" height="{h0}" rx="2.5" fill="{ORANGE}" opacity=".85">'
                   f'<animate attributeName="height" values="{h0};{4 + (i * 13) % 34};{h0}" dur="{0.6 + (i % 5) * 0.13:.2f}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="y" values="{MY + 92 - h0 / 2};{MY + 92 - (4 + (i * 13) % 34) / 2};{MY + 92 - h0 / 2}" dur="{0.6 + (i % 5) * 0.13:.2f}s" repeatCount="indefinite"/></rect>')
    out.append(T(MX, MY + 128, "MR · HI · EN · 100% ON-DEVICE", size=11, fill=FAINT, anchor="middle", ls=1.5))
    return "".join(out)


CARDS = [
    dict(slug="strata", n="01", cat="DISTRIBUTED DATABASE", title="Strata", repo="Strata",
         lines=["Vector database from scratch", "in Rust: Raft shards, DiskANN", "+ HNSW, cross-shard txns,", "TLA+ specs, chaos-tested."],
         chips=["RUST", "RAFT", "TLA+"], motif=motif_strata, accent=VIOLET),
    dict(slug="tungsten", n="02", cat="COMPILER", title="Tungsten-CC", repo="Tungsten-CC",
         lines=["A C compiler from the metal", "up: Pratt parser, TAC IR, SSA,", "graph-colouring regalloc,", "raw AMD64 out the other end."],
         chips=["C", "SSA", "AMD64"], motif=motif_tungsten, accent=ORANGE),
    dict(slug="ragnarok", n="03", cat="SOVEREIGN AI AGENT", title="Ragnarok", repo="Ragnarok",
         lines=["Personal AI agent that never", "leaves your machine. Encrypted", "memory, sandboxed skills,", "zero trust, 427 tests."],
         chips=["PYTHON", "LOCAL LLM", "SQLCIPHER"], motif=motif_ragnarok, accent=CYAN),
    dict(slug="kavach", n="04", cat="ANTI-SCAM · ON-DEVICE", title="Kavach", repo="Kavach",
         lines=["PINs prove who is paying,", "not why. Kavach reads the", "coercion around a payment", "and breaks the scammer's grip."],
         chips=["KOTLIN", "ANDROID", "LOCAL LLM"], motif=motif_kavach, accent=PINK),
    dict(slug="btree", n="05", cat="STORAGE ENGINE", title="B+Tree Store", repo="B-TreeStorageSystem",
         lines=["Disk-backed B+ tree engine,", "LRU buffer pool, SQL layer,", "live visualiser + integrity", "checker with fault injection."],
         chips=["C++20", "SQL", "REACT"], motif=motif_btree, accent=AMBER),
    dict(slug="depthcore", n="06", cat="VOLUMETRIC ENGINE", title="DepthCore", repo="DepthCore",
         lines=["C++17 RGB-D reconstruction", "and point-cloud engine with", "PyBind11 bindings and a", "WebGL viewer for millions of pts."],
         chips=["C++17", "PYBIND11", "THREE.JS"], motif=motif_depthcore, accent=CYAN),
    dict(slug="quasar", n="07", cat="ORBITAL COMPUTE", title="Quasar", repo="Quasar-Compute",
         lines=["LEO constellation simulator.", "Battery ageing from first", "principles + a scheduler that", "pre-cools satellites."],
         chips=["PYTHON", "SGP4", "PHYSICS"], motif=motif_quasar, accent=LIME),
    dict(slug="eyesup", n="08", cat="VOICE COPILOT", title="EyesUp", repo="EyesUp",
         lines=["Gig-driver copilot: reads", "every live offer across apps,", "scores it, and speaks a verdict.", "Nothing leaves the phone."],
         chips=["KOTLIN", "ON-DEVICE NLU", "TTS"], motif=motif_eyesup, accent=ORANGE),
]


def card(c: dict) -> str:
    css = f"""
    {TW}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    @keyframes spinr{{to{{transform:rotate(-360deg)}}}}
    @keyframes sweep{{from{{transform:translateX(-200px)}}to{{transform:translateX({CW + 200}px)}}}}
    .sweep{{animation:sweep 6s cubic-bezier(.6,0,.4,1) infinite}}
    """
    a = c["accent"]
    b = [f'<defs><linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}" stop-opacity=".9"/><stop offset=".35" stop-color="{LINE2}"/><stop offset="1" stop-color="{LINE2}"/></linearGradient>'
         f'<radialGradient id="cg" cx="80%" cy="50%" r="60%"><stop offset="0" stop-color="{a}" stop-opacity=".10"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".045"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#8ec5ff" opacity=".6"/></marker>'
         f'<clipPath id="cc"><rect width="{CW}" height="{CH}" rx="18"/></clipPath></defs>']
    b.append(f'<g clip-path="url(#cc)"><rect width="{CW}" height="{CH}" fill="{PANEL}"/><rect width="{CW}" height="{CH}" fill="url(#cg)"/>')
    b.append(stars(CW, CH, 26, sum(map(ord, c["slug"]))))
    b.append(f'<rect class="sweep" x="0" y="0" width="160" height="{CH}" fill="url(#sw)" transform="skewX(-20)"/>')
    b.append(c["motif"]())
    b.append("</g>")
    b.append(f'<rect x="1" y="1" width="{CW - 2}" height="{CH - 2}" rx="17" fill="none" stroke="url(#bd)" stroke-width="1.5"/>')
    x = 34
    b.append(T(x, 50, c["n"], size=13, fill=FAINT, weight=700))
    b.append(T(x + 30, 50, c["cat"], size=12, fill=a, ls=2.4))
    b.append(T(x - 2, 104, c["title"], cls="u", size=36, fill=FG, weight=800, ls=-1))
    for i, ln in enumerate(c["lines"]):
        b.append(T(x, 142 + i * 22, ln, size=14.5, fill=DIM))
    cx_ = x
    for ch in c["chips"]:
        w = len(ch) * 8.4 + 20
        b.append(f'<rect x="{cx_}" y="{CH - 52}" width="{w:.0f}" height="24" rx="12" fill="none" stroke="{LINE2}"/>')
        b.append(T(cx_ + w / 2, CH - 35.5, ch, size=11.5, fill=FG, anchor="middle", ls=1))
        cx_ += w + 8
    b.append(T(CW - 28, CH - 26, "↗", size=18, fill=FAINT, anchor="end"))
    return svg(CW, CH, "".join(b), css, fonts=(("U", 800), ("M", 400), ("M", 700)), title=f'{c["title"]} — {" ".join(c["lines"])}')


# ═════════════════════════════════════════════════════════════════════════════
# SECTION HEADERS (dark + light variants)
# ═════════════════════════════════════════════════════════════════════════════
def header(n: str, label: str, sub: str, light: bool) -> str:
    W, H = 1280, 120
    fg = "#14161c" if light else FG
    dim = "#6b7080" if light else DIM
    ln = "#d9dbe2" if light else LINE2
    css = """
    @keyframes run{from{transform:translateX(0)}to{transform:translateX(1040px)}}
    .dot{animation:run 5s cubic-bezier(.65,0,.35,1) infinite alternate}
    """
    b = []
    b.append(T(4, 34, f"◢ {n}", size=14, fill=ORANGE, weight=700, ls=3))
    b.append(T(70, 34, sub.upper(), size=13, fill=dim, ls=3))
    b.append(T(0, 92, label, cls="u", size=46, fill=fg, weight=800, ls=-1.5))
    b.append(f'<line x1="0" x2="{W}" y1="112" y2="112" stroke="{ln}"/>')
    b.append(f'<rect class="dot" x="0" y="110" width="240" height="4" rx="2" fill="{ORANGE}"/>')
    return svg(W, H, "".join(b), css, fonts=(("U", 800), ("M", 400), ("M", 700)), title=label)


# ═════════════════════════════════════════════════════════════════════════════
# ~/.ishanrc  (obsessions)
# ═════════════════════════════════════════════════════════════════════════════
RC = [
    ("fintech", "systems that reconcile money faster than humans can panic. bugs have lawyers."),
    ("healthcare", "models that notice the problem before it becomes an emergency."),
    ("spacetech", "where debugging is impossible and failure is extremely public."),
    ("cars", "high-speed physics experiments in metal. horsepower is a perf metric."),
    ("training", "progressive overload. consistent execution. no skipped reps."),
    ("coffee", "not a beverage. an operational requirement."),
    ("philosophy", "reliability over cleverness. execution over intention."),
]


def ishanrc() -> str:
    W = 1280
    top, row = 118, 46
    H = top + row * len(RC) + 70
    css = f"""
    @keyframes blink{{50%{{opacity:0}}}}
    .cur{{animation:blink 1s steps(1) infinite}}
    """
    b = [f'<rect width="{W}" height="{H}" rx="18" fill="{PANEL}"/>',
         f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{LINE2}"/>',
         f'<path d="M0,18 a18,18 0 0 1 18,-18 H{W - 18} a18,18 0 0 1 18,18 V52 H0z" fill="{PANEL2}"/>',
         f'<line x1="0" x2="{W}" y1="52" y2="52" stroke="{LINE2}"/>']
    for i, c in enumerate([PINK, AMBER, LIME]):
        b.append(f'<circle cx="{28 + i * 22}" cy="26" r="6" fill="{c}" opacity=".85"/>')
    b.append(T(W / 2, 31, "ishan@gite: ~ — zsh", size=13, fill=FAINT, anchor="middle", ls=1))
    b.append(f'<text class="m" x="40" y="92" font-size="17"><tspan fill="{LIME}">➜</tspan><tspan fill="{CYAN}">  ~</tspan><tspan fill="{FG}">  cat .ishanrc</tspan></text>')
    t0 = 0.6
    for i, (k, v) in enumerate(RC):
        y = top + 14 + i * row
        delay = t0 + i * 0.55
        cid = f"rc{i}"
        full = len(v) * 10.3 + 30
        b.append(f'<clipPath id="{cid}"><rect x="250" y="{y - 22}" height="32" width="0"><animate attributeName="width" from="0" to="{full:.0f}" begin="{delay:.2f}s" dur="{0.4 + len(v) * 0.012:.2f}s" fill="freeze"/></rect></clipPath>')
        b.append(f'<text class="m" x="40" y="{y}" font-size="17" fill="{ORANGE}" opacity="0">export<animate attributeName="opacity" to="1" begin="{delay - 0.15:.2f}s" dur=".2s" fill="freeze"/></text>')
        b.append(f'<text class="m" x="112" y="{y}" font-size="17" fill="{FG}" font-weight="700" opacity="0">{k.upper()}=<animate attributeName="opacity" to="1" begin="{delay - 0.1:.2f}s" dur=".2s" fill="freeze"/></text>')
        b.append(f'<text class="m" x="250" y="{y}" font-size="17" fill="{DIM}" clip-path="url(#{cid})">"{escape(v)}"</text>')
    yl = top + 14 + len(RC) * row
    b.append(f'<text class="m" x="40" y="{yl}" font-size="17"><tspan fill="{LIME}">➜</tspan><tspan fill="{CYAN}">  ~</tspan></text>')
    b.append(f'<rect class="cur" x="92" y="{yl - 16}" width="10" height="20" fill="{ORANGE}"/>')
    return svg(W, H, "".join(b), css, fonts=(("M", 400), ("M", 700)), title="~/.ishanrc — fintech, healthcare, spacetech, cars, training, coffee")


# ═════════════════════════════════════════════════════════════════════════════
# TOOLCHAIN (live language spectrum + stack)
# ═════════════════════════════════════════════════════════════════════════════
LANG_COLORS = {
    "Python": "#4f8cff", "TypeScript": "#3fb6ff", "C++": "#ff6a2b", "C": "#ffb23d", "Rust": "#ff4f8b",
    "Kotlin": "#a58bff", "JavaScript": "#f5dc4a", "Dart": "#4fe3ff", "HTML": "#ff8a65", "CSS": "#b6f24a",
    "Shell": "#7ee787", "CMake": "#9aa4b8", "Makefile": "#6b7280", "Go": "#5ce1e6", "Ragel": "#d78bff",
}

STACK = [
    ("SYSTEMS", ["C", "C++", "Rust", "CMake", "POSIX"]),
    ("ML / VISION", ["PyTorch", "scikit-learn", "OpenCV", "YOLO", "SHAP"]),
    ("BACKEND & DATA", ["FastAPI", "Node", "Postgres", "Redis", "Kafka", "Neo4j"]),
    ("MOBILE / EDGE", ["Kotlin", "Android", "Flutter", "Ollama", "whisper.cpp"]),
    ("WEB", ["TypeScript", "React", "Next.js", "Three.js", "Vite"]),
    ("INFRA & PROOF", ["Docker", "Kubernetes", "AWS", "Linux", "TLA+"]),
]


def toolchain(d: dict) -> str:
    W, H = 1280, 470
    langs = list(d["languages"].items())[:9]
    total = sum(v for _, v in langs) or 1
    css = """
    @keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
    .bar{transform-box:fill-box;transform-origin:left;animation:grow 1.4s cubic-bezier(.7,0,.2,1) .2s both}
    """
    b = [f'<rect width="{W}" height="{H}" rx="18" fill="{PANEL}"/>', f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{LINE2}"/>']
    b.append(T(40, 52, "LANGUAGE SPECTRUM", size=12, fill=ORANGE, ls=3, weight=700))
    b.append(T(W - 40, 52, f"live · repos using each language · updated {d['updated']}", size=12, fill=FAINT, anchor="end", ls=.5))
    x, y, w, h = 40, 72, W - 80, 26
    b.append(f'<g class="bar"><clipPath id="bc"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#bc)">')
    cx_ = x
    for name, v in langs:
        seg = w * v / total
        b.append(f'<rect x="{cx_:.1f}" y="{y}" width="{seg:.1f}" height="{h}" fill="{LANG_COLORS.get(name, DIM)}"/>')
        cx_ += seg
    b.append("</g></g>")
    lx, ly = 40, 132
    for i, (name, v) in enumerate(langs):
        col = LANG_COLORS.get(name, DIM)
        px = lx + (i % 5) * 240
        py = ly + (i // 5) * 28
        b.append(f'<circle cx="{px + 6}" cy="{py - 5}" r="5" fill="{col}"/>')
        b.append(f'<text class="m" x="{px + 20}" y="{py}" font-size="15"><tspan fill="{FG}">{escape(name)}</tspan><tspan fill="{FAINT}">  ×{v}</tspan></text>')
    sy = 208
    b.append(f'<line x1="40" x2="{W - 40}" y1="{sy}" y2="{sy}" stroke="{LINE2}"/>')
    colw = (W - 80) / 3
    for i, (grp, items) in enumerate(STACK):
        gx = 40 + (i % 3) * colw
        gy = sy + 44 + (i // 3) * 112
        b.append(T(gx, gy, grp, size=12, fill=ORANGE, ls=3, weight=700))
        line1, line2 = items[:3], items[3:]
        b.append(T(gx, gy + 34, "  ".join(line1), cls="u", size=19, fill=FG, weight=800, ls=-.3))
        if line2:
            b.append(T(gx, gy + 64, "  ".join(line2), cls="u", size=19, fill=DIM, weight=800, ls=-.3))
    return svg(W, H, "".join(b), css, fonts=(("U", 800), ("M", 400), ("M", 700)), title="Toolchain and language spectrum")


# ═════════════════════════════════════════════════════════════════════════════
# FOOTER
# ═════════════════════════════════════════════════════════════════════════════
def footer() -> str:
    W, H = 1280, 260
    css = f"""
    {TW}
    @keyframes blink{{50%{{opacity:0}}}}
    .cur{{animation:blink 1s steps(1) infinite}}
    """
    msg = "the next system starts tomorrow."
    b = [f'<defs><radialGradient id="hz" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="{ORANGE}" stop-opacity=".55"/><stop offset=".35" stop-color="{ORANGE}" stop-opacity=".12"/><stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="fc"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
         f'<clipPath id="ty"><rect x="0" y="80" height="60" width="0"><animate attributeName="width" from="0" to="{W}" begin=".4s" dur="1.8s" fill="freeze"/></rect></clipPath></defs>',
         f'<g clip-path="url(#fc)"><rect width="{W}" height="{H}" fill="{BG}"/>', stars(W, H, 60, 99),
         f'<rect width="{W}" height="{H}" fill="url(#hz)"/>',
         f'<ellipse cx="{W / 2}" cy="{H + 520}" rx="1100" ry="600" fill="{BG}" stroke="{ORANGE}" stroke-opacity=".7" stroke-width="1.5"/>']
    b.append(f'<g clip-path="url(#ty)">{T(W / 2, 122, msg, cls="u", size=38, fill=FG, weight=800, anchor="middle", ls=-1)}</g>')
    b.append(f'<rect class="cur" x="{W / 2 + 392}" y="92" width="16" height="36" fill="{ORANGE}"/>')
    b.append(T(W / 2, 172, "— ishan gite · systems engineer", size=14, fill=DIM, anchor="middle", ls=2))
    b.append("</g>")
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{LINE2}"/>')
    return svg(W, H, "".join(b), css, fonts=(("U", 800), ("M", 400)), title="the next system starts tomorrow.")


# ═════════════════════════════════════════════════════════════════════════════
def main():
    d = fetch_data()
    OUT.mkdir(exist_ok=True)
    (OUT / "cards").mkdir(exist_ok=True)
    (OUT / "hero.svg").write_text(hero(d))
    for c in CARDS:
        (OUT / "cards" / f'{c["slug"]}.svg').write_text(card(c))
    heads = [
        ("01", "systems i've built", "flagship · click any module", "systems"),
        ("02", "also in the lab", "more experiments", "lab"),
        ("03", "operating system", "how i run", "os"),
        ("04", "toolchain", "what i build with", "toolchain"),
        ("05", "contribution telemetry", "live · regenerated daily", "telemetry"),
    ]
    for n, label, sub, slug in heads:
        (OUT / f"h-{slug}-dark.svg").write_text(header(n, label, sub, False))
        (OUT / f"h-{slug}-light.svg").write_text(header(n, label, sub, True))
    (OUT / "ishanrc.svg").write_text(ishanrc())
    (OUT / "toolchain.svg").write_text(toolchain(d))
    (OUT / "footer.svg").write_text(footer())
    sizes = {p.relative_to(OUT).as_posix(): p.stat().st_size for p in OUT.rglob("*.svg")}
    print(json.dumps({"data": d, "bytes": sizes}, indent=1))


if __name__ == "__main__":
    main()
