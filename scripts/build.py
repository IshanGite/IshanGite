#!/usr/bin/env python3
"""
Builds every image on the profile README: a trading-terminal / pitch-book
design where every number is real GitHub data.

  python scripts/build.py      # live data if GITHUB_TOKEN is set, else scripts/data.json

Hand-written SVG with CSS / SMIL animation only. Fonts (IBM Plex Mono,
Instrument Serif, both OFL) are subset per image and embedded as data URIs.
"""
from __future__ import annotations

import base64
import datetime as dt
import io
import json
import math
import os
import re
import time
import urllib.error
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"
OUT = ROOT / "assets"
DATA = ROOT / "scripts" / "data.json"
USER = "IshanGite"

# ── palette: terminal ────────────────────────────────────────────────────────
K0 = "#000000"
K1 = "#06080b"
K2 = "#0b0e13"
GRID = "#1a1f28"
GRID2 = "#262c38"
AMB = "#ffa028"
WHT = "#f3f4f6"
GRY = "#8d94a3"
GRY2 = "#5a6170"
UP = "#2bd576"
DN = "#ff4d4f"
BLU = "#5ea8ff"
VIO = "#b38cff"
# ── palette: paper ───────────────────────────────────────────────────────────
PAPER = "#f3efe6"
PAPER2 = "#e9e3d6"
INK = "#121212"
INK2 = "#55524b"
NAVY = "#0f1f3d"
GOLD = "#a8701c"

# ── portfolio (public repos) ─────────────────────────────────────────────────
HOLDINGS = [
    # ticker, repo, display, sector, one-liner
    ("STRT", "Strata", "Strata", "DATABASES", "distributed vector DB in Rust · Raft · DiskANN · TLA+"),
    ("TUNG", "Tungsten-CC", "Tungsten-CC", "COMPILERS", "WIP C compiler · lexer · parser · IR · SSA scaffolded"),
    ("RGNK", "Ragnarok", "Ragnarok", "AI SECURITY", "sovereign local AI agent · zero trust · 427 tests"),
    ("KVCH", "Kavach", "Kavach", "FINTECH RISK", "on-device guardian against coerced payments"),
    ("VCTR", "Vectra", "Vectra", "FINTECH", "graph-native ledger reconciliation · SHAP"),
    ("BTRE", "B-TreeStorageSystem", "B+Tree Store", "STORAGE", "disk B+ tree · LRU pool · SQL · live visualiser"),
    ("DPTH", "DepthCore", "DepthCore", "GRAPHICS", "early-stage C++ geometry + WebGL point-cloud viewer"),
    ("QSAR", "Quasar-Compute", "Quasar", "SPACE", "LEO compute scheduler · battery-ageing physics"),
    ("EYUP", "EyesUp", "EyesUp", "EDGE AI", "voice copilot for gig drivers · on-device NLU"),
    ("AXFM", "Axiom-FSM", "Axiom-FSM", "COMPILERS", "state-machine compiler + visual automata debugger"),
    ("TMRS", "Spatio-Temporal-Tumour-Detection", "Tumour-ST", "MEDTECH", "tumour progression as a spatio-temporal trajectory"),
]

TAPE = [  # facts from the public repos themselves
    ("STRT", "RUST · RAFT · TLA+ SPECS"),
    ("TUNG", "LEXER · PARSER · IR · WIP"),
    ("RGNK", "427 TESTS · ZERO TRUST"),
    ("KVCH", "230+ TESTS · 61 SCAM EVALS"),
    ("BTRE", "4 KiB PAGES · 64-FRAME LRU"),
    ("QSAR", "√t SEI · RAINFLOW · ARRHENIUS"),
    ("VCTR", "SHAP-EXPLAINED MATCHING"),
    ("EYUP", "100% ON-DEVICE · MR/HI/EN"),
    ]

SECTORS = [  # public repos by sector
    ("Infrastructure", ["Strata", "B-TreeStorageSystem", "Tungsten-CC", "Axiom-FSM", "DepthCore"], AMB),
    ("AI security & agents", ["Ragnarok", "LLM--HARNESS", "Tokeniser", "SETTLD"], BLU),
    ("On-device AI", ["EyesUp", "Clutch", "VITality"], VIO),
    ("Fintech", ["Vectra", "Kavach"], UP),
    ("Health & vision", ["Spatio-Temporal-Tumour-Detection", "Chronos"], "#ff7a59"),
    ("Space", ["Quasar-Compute"], "#5ce1e6"),
]

LANG_COLORS = {
    "Python": "#5ea8ff", "TypeScript": "#3fd0ff", "C++": "#ffa028", "C": "#ffc266", "Rust": "#ff6b4a",
    "Kotlin": "#b38cff", "JavaScript": "#f5dc4a", "Dart": "#5ce1e6", "Ragel": "#d78bff", "Go": "#5ce1e6",
}
NOT_LANGS = {"HTML", "CSS", "SCSS", "Makefile", "CMake", "Dockerfile", "Shell", "Batchfile", "PowerShell",
             "Jupyter Notebook", "M4", "Vim Script", "Procfile", "Roff", "TeX", "ShaderLab", "HLSL", "GLSL"}


# ═════════════════════════════════════════════════════════════════════════════
# data
# ═════════════════════════════════════════════════════════════════════════════
def gh(path: str, token: str, body: dict | None = None, retries: int = 6):
    url = path if path.startswith("http") else f"https://api.github.com{path}"
    for attempt in range(retries):
        req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None)
        req.add_header("Authorization", f"Bearer {token}")
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("User-Agent", "profile-builder")
        with urllib.request.urlopen(req, timeout=30) as r:
            if r.status == 202:  # GitHub is still computing repo stats
                time.sleep(2 + attempt * 2)
                continue
            raw = r.read()
            return json.loads(raw) if raw else None
    return None


def fetch_data() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    cached = json.loads(DATA.read_text()) if DATA.exists() else {}
    if not token:
        return cached
    q = """{ user(login:"%s"){ createdAt followers{totalCount}
            repositories(ownerAffiliations:OWNER, privacy:PUBLIC){totalCount}
            contributionsCollection{ contributionCalendar{ totalContributions
              weeks{ contributionDays{ date contributionCount } } } } } }""" % USER
    u = gh("https://api.github.com/graphql", token, {"query": q})["data"]["user"]
    days = [d for w in u["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]]

    repos = gh(f"/users/{USER}/repos?per_page=100&type=owner", token)
    by_name = {r["name"]: r for r in repos}
    langs_count: dict[str, int] = {}
    for r in repos:
        if r["fork"] or r["name"] == USER:
            continue
        lb = gh(r["languages_url"], token) or {}
        total = sum(lb.values()) or 1
        for k, v in lb.items():
            if k not in NOT_LANGS and v / total >= 0.05:
                langs_count[k] = langs_count.get(k, 0) + 1

    old = {h["repo"]: h for h in cached.get("holdings", [])}
    holdings = []
    for tick, repo, *_ in HOLDINGS:
        r = by_name.get(repo)
        if not r:
            continue
        lb = gh(f"/repos/{USER}/{repo}/languages", token) or {}
        lb = {k: v for k, v in lb.items() if k not in NOT_LANGS}
        part = None
        try:
            part = gh(f"/repos/{USER}/{repo}/stats/participation", token)
        except urllib.error.HTTPError:
            pass
        commits = sum(part["all"]) if part and "all" in part else old.get(repo, {}).get("commits52w", 0)
        holdings.append({
            "repo": repo,
            "size_kb": r["size"],
            "pushed": r["pushed_at"][:10],
            "stars": r["stargazers_count"],
            "languages": dict(sorted(lb.items(), key=lambda kv: -kv[1])[:5]),
            "commits52w": commits,
        })

    snippet = cached.get("snippet", [])
    try:
        src = gh(f"/repos/{USER}/Strata/contents/strata-index/src/hnsw.rs", token)
        lines = base64.b64decode(src["content"]).decode().splitlines()
        start = next(i for i, l in enumerate(lines) if "fn select_neighbours_heuristic" in l)
        snippet = lines[start:start + 26]
    except Exception:
        pass
    feed = []
    for r in sorted((r for r in repos if not r["fork"] and r["name"] not in (USER, "til")), key=lambda r: r["pushed_at"], reverse=True)[:8]:
        kept = 0
        for c in gh(f"/repos/{USER}/{r['name']}/commits?per_page=10", token) or []:
            if (c.get("author") or {}).get("login") != USER or kept == 3:
                continue
            kept += 1
            feed.append({"repo": r["name"], "sha": c["sha"][:7], "date": c["commit"]["author"]["date"][:10],
                         "msg": c["commit"]["message"].splitlines()[0][:64]})
    feed.sort(key=lambda f: f["date"], reverse=True)

    data = {
        "snippet": snippet,
        "feed": feed[:9],
        "created": u["createdAt"][:10],
        "repos": u["repositories"]["totalCount"],
        "followers": u["followers"]["totalCount"],
        "contributions": u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "days": [[d["date"], d["contributionCount"]] for d in days],
        "languages": dict(sorted(langs_count.items(), key=lambda kv: -kv[1])),
        "holdings": holdings,
        "updated": dt.date.today().isoformat(),
    }
    DATA.write_text(json.dumps(data, indent=1) + "\n")
    return data


def activity_stats(days: list) -> dict:
    counts = [c for _, c in days]
    weeks = [sum(counts[i:i + 7]) for i in range(0, len(counts), 7)]
    longest = cur = 0
    for c in counts:
        cur = cur + 1 if c > 0 else 0
        longest = max(longest, cur)
    streak = 0
    for i, c in enumerate(reversed(counts)):
        if c > 0:
            streak += 1
        elif i == 0:
            continue  # today may not have activity yet
        else:
            break
    best_day = max(days, key=lambda d: d[1]) if days else ["", 0]
    return {
        "total": sum(counts),
        "weeks": weeks,
        "best_week": max(weeks) if weeks else 0,
        "best_day": best_day,
        "active_days": sum(1 for c in counts if c > 0),
        "longest": longest,
        "streak": streak,
    }


# ═════════════════════════════════════════════════════════════════════════════
# svg helpers
# ═════════════════════════════════════════════════════════════════════════════
FONT_FILES = {
    ("M", "normal", 400): "ibm-plex-mono-latin-400-normal.woff2",
    ("M", "normal", 600): "ibm-plex-mono-latin-600-normal.woff2",
    ("S", "normal", 400): "instrument-serif-latin-400-normal.woff2",
    ("S", "italic", 400): "instrument-serif-latin-400-italic.woff2",
}


def font_face(family: str, style: str, weight: int, chars: str) -> str:
    raw = (FONTS / FONT_FILES[(family, style, weight)]).read_bytes()
    try:  # subset to the glyphs this image uses
        from fontTools import subset
        from fontTools.ttLib import TTFont

        f = TTFont(io.BytesIO(raw))
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["kern", "liga", "calt", "tnum"]
        s = subset.Subsetter(opts)
        s.populate(text=chars + " ")
        s.subset(f)
        buf = io.BytesIO()
        f.save(buf)
        raw = buf.getvalue()
    except ImportError:
        pass
    b64 = base64.b64encode(raw).decode()
    return f"@font-face{{font-family:{family};font-style:{style};font-weight:{weight};src:url(data:font/woff2;base64,{b64}) format('woff2')}}"


ALL_FONTS = (("M", "normal", 400), ("M", "normal", 600), ("S", "normal", 400), ("S", "italic", 400))
MONO = (("M", "normal", 400), ("M", "normal", 600))


def svg(w, h, body, css="", fonts=ALL_FONTS, title=""):
    text = "".join(re.findall(r">([^<>]+)<", body))
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#x27;", "'")):
        text = text.replace(a, b)
    faces = "".join(font_face(f, s, wgt, text) for f, s, wgt in fonts)
    base = """
    .m{font-family:M,'IBM Plex Mono',ui-monospace,Menlo,Consolas,monospace;font-variant-numeric:tabular-nums}
    .s{font-family:S,'Instrument Serif',Georgia,'Times New Roman',serif}
    .i{font-style:italic}
    @media (prefers-reduced-motion: reduce){*{animation:none!important}}
    """
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
            f"<title>{escape(title)}</title><style>{faces}{base}{css}</style>{body}</svg>")


def T(x, y, s, cls="m", size=14, fill=WHT, weight=None, anchor=None, ls=None, extra=""):
    a = f' text-anchor="{anchor}"' if anchor else ""
    w = f' font-weight="{weight}"' if weight else ""
    l = f' letter-spacing="{ls}"' if ls is not None else ""
    return f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" fill="{fill}"{w}{a}{l} {extra}>{escape(str(s))}</text>'


def fbar(x, y, w, title, right="", h=30):
    """Amber function bar, terminal style."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{AMB}"/>'
            + T(x + 14, y + h / 2 + 5, title, size=13, fill=K0, weight=600, ls=1.2)
            + (T(x + w - 14, y + h / 2 + 5, right, size=12, fill=K0, anchor="end", ls=1) if right else ""))


def frame(w, h, rx=10):
    return f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="none" stroke="{GRID2}"/>'


def odometer(x, y, text, size=30, fill=WHT, delay=0.0, uid="o"):
    """Rolling-digit counter: each digit spins a full turn, then lands on its value."""
    cw = size * 0.6
    out = ["<g>"]
    for i, ch in enumerate(text):
        cx = x + i * cw
        if not ch.isdigit():
            out.append(T(cx, y, ch, size=size, fill=fill, weight=600))
            continue
        n = int(ch) + 10
        cid = f"{uid}{i}"
        col = "".join(T(cx, y + k * size * 1.2, str(k % 10), size=size, fill=fill, weight=600) for k in range(n + 1))
        out.append(f'<clipPath id="{cid}"><rect x="{cx - 1:.1f}" y="{y - size * 0.95:.1f}" width="{cw + 2:.1f}" height="{size * 1.2:.1f}"/></clipPath>'
                   f'<g clip-path="url(#{cid})"><g style="animation:odo{n} {1.6 + i * .18:.2f}s cubic-bezier(.15,.85,.25,1) {delay + i * .06:.2f}s both">{col}</g></g>')
    out.append("</g>")
    return "".join(out)


def odo_css(size):
    return "".join(f"@keyframes odo{n}{{from{{transform:translateY(0)}}to{{transform:translateY(-{n * size * 1.2:.1f}px)}}}}" for n in range(10, 20))


def money(n: float) -> str:
    return f"{n:,.0f}"


# ═════════════════════════════════════════════════════════════════════════════
# 1. TERMINAL HERO
# ═════════════════════════════════════════════════════════════════════════════
def terminal(d: dict) -> str:
    W, H = 1280, 760
    st = activity_stats(d["days"])
    css = """
    @keyframes tape{from{transform:translateX(0)}to{transform:translateX(-50%)}}
    @keyframes draw{from{stroke-dashoffset:3000}to{stroke-dashoffset:0}}
    @keyframes fade{from{opacity:0}to{opacity:1}}
    @keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
    @keyframes blink{50%{opacity:0}}
    @keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
    .tape{animation:tape 40s linear infinite}
    .line{stroke-dasharray:3000;animation:draw 2.6s cubic-bezier(.6,0,.2,1) 2.7s both}
    .area{animation:fade 1.2s ease 4.2s both}
    .vol{transform-box:fill-box;transform-origin:bottom;animation:grow .9s cubic-bezier(.2,.8,.2,1) both}
    .r1{animation:rise .7s ease 2.5s both}.r2{animation:rise .7s ease 2.75s both}.r3{animation:rise .7s ease 3s both}.r4{animation:rise .7s ease 3.25s both}
    @keyframes boot{0%,88%{opacity:1}100%{opacity:0;visibility:hidden}}
    .boot{animation:boot 2.6s linear both}
    @keyframes ln{from{opacity:0}to{opacity:1}}
    .bl{animation:ln .01s linear both}
    .cur{animation:blink 1s steps(1) infinite}
    @keyframes gR{0%,93%,100%{opacity:0;transform:none}94%{opacity:.9;transform:translate(-7px,2px)}95.5%{opacity:.7;transform:translate(5px,-1px)}97%{opacity:.85;transform:translate(-3px,0)}}
    @keyframes gC{0%,93%,100%{opacity:0;transform:none}94%{opacity:.9;transform:translate(7px,-2px)}95.5%{opacity:.7;transform:translate(-5px,1px)}97%{opacity:.85;transform:translate(3px,0)}}
    @keyframes sl{0%,93.5%,97.5%,100%{opacity:0;transform:none}94%{opacity:1;transform:translateX(26px)}95%{opacity:1;transform:translateX(-18px)}96.5%{opacity:1;transform:translateX(9px)}}
    .gR{animation:gR 6s steps(1) 4s infinite;mix-blend-mode:screen}.gC{animation:gC 6s steps(1) 4s infinite;mix-blend-mode:screen}
    .sl1{animation:sl 6s steps(1) 4s infinite}.sl2{animation:sl 6s steps(1) 4.07s infinite reverse}
    """ + odo_css(30)
    b = [f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
         f'<linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{UP}" stop-opacity=".35"/><stop offset="1" stop-color="{UP}" stop-opacity="0"/></linearGradient>'
         f'<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".018"/></pattern></defs>'
         f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{K0}"/>']

    # top function bar
    b.append(f'<rect width="{W}" height="34" fill="{AMB}"/>')
    b.append(T(16, 22, "IGTE", size=14, fill=K0, weight=600, ls=1))
    b.append(f'<rect x="62" y="9" width="70" height="16" fill="{K0}"/>' + T(97, 21, "EQUITY", size=10.5, fill=AMB, anchor="middle", ls=1.5, weight=600))
    b.append(T(146, 22, "ISHAN GITE · FINTECH · AI · INFRASTRUCTURE", size=13, fill=K0, ls=1))
    fx = W - 16
    for code in reversed(["DES", "GP", "HOLD", "MEMO", "ALLO", "ACTV"]):
        w_ = len(code) * 8.4 + 16
        fx -= w_ + 6
        b.append(f'<rect x="{fx}" y="8" width="{w_}" height="18" fill="none" stroke="{K0}" stroke-width="1.2"/>' + T(fx + w_ / 2, 21, code, size=11, fill=K0, anchor="middle", weight=600))
    # ticker tape
    b.append(f'<rect y="34" width="{W}" height="30" fill="{K2}"/><line x1="0" x2="{W}" y1="64" y2="64" stroke="{GRID2}"/>')
    items = [("IGTE", f"{st['total']} CONTRIB 52W"), ("REPOS", f"{d['repos']} PUBLIC"), ("LANG", f"{len(d['languages'])} LANGUAGES")] + TAPE
    tape, x = [], 0
    for _ in range(2):
        for sym, txt in items:
            tape.append(T(x, 54, sym, size=13, fill=AMB, weight=600, ls=.5))
            x += len(sym) * 7.8 + 10
            tape.append(T(x, 54, "▲", size=10, fill=UP))
            x += 16
            tape.append(T(x, 54, txt, size=13, fill=WHT, ls=.3))
            x += len(txt) * 7.8 + 34
            tape.append(T(x - 20, 54, "│", size=13, fill=GRY2))
    b.append(f'<g class="tape">{"".join(tape)}</g>')

    # left: initiating coverage
    x0 = 44
    b.append(f'<g class="r1">{T(x0, 112, "EQUITY RESEARCH  ·  INITIATING COVERAGE", size=12.5, fill=AMB, ls=2.5)}</g>')
    nm = lambda f1, f2: f'{T(x0 - 6, 238, "Ishan", cls="s", size=150, fill=f1, ls=-3)}{T(x0 - 6, 372, "Gite.", cls="s i", size=150, fill=f2, ls=-3)}'
    b.append('<defs><clipPath id="band1"><rect x="0" y="150" width="640" height="26"/></clipPath><clipPath id="band2"><rect x="0" y="300" width="640" height="34"/></clipPath></defs>')
    b.append(f'<g class="r2">'
             f'<g class="gR">{nm("#ff2a55", "#ff2a55")}</g><g class="gC">{nm("#00e5ff", "#00e5ff")}</g>'
             f'{nm(WHT, AMB)}'
             f'<g clip-path="url(#band1)"><g class="sl1"><rect x="0" y="150" width="640" height="26" fill="{K0}"/>{nm(WHT, AMB)}</g></g>'
             f'<g clip-path="url(#band2)"><g class="sl2"><rect x="0" y="300" width="640" height="34" fill="{K0}"/>{nm("#00e5ff", AMB)}</g></g>'
             f'</g>')
    b.append('<g class="r3">')
    b.append(T(x0, 420, "builds the layer everyone else imports:", size=15.5, fill=GRY))
    b.append(T(x0, 444, "databases, compilers, risk engines, on-device AI.", size=15.5, fill=WHT))
    b.append("</g>")
    rows = [("RATING", "OVERWEIGHT", UP), ("SECTOR", "FINTECH · AI · INFRA", WHT), ("COVERAGE", f"SINCE {d['created'][:4]}", WHT), ("HORIZON", "LONG TERM", WHT)]
    b.append('<g class="r4">')
    for i, (k, v, col) in enumerate(rows):
        y = 494 + i * 30
        b.append(f'<line x1="{x0}" x2="{x0 + 520}" y1="{y + 10}" y2="{y + 10}" stroke="{GRID}"/>')
        b.append(T(x0, y, k, size=12, fill=GRY2, ls=2))
        b.append(T(x0 + 150, y, v, size=14, fill=col, weight=600, ls=1))
    b.append(f'<rect x="{x0 + 140}" y="{494 - 16}" width="118" height="22" fill="{UP}" fill-opacity=".12" stroke="{UP}" stroke-opacity=".6"/>')
    b.append("</g>")

    # right: equity curve of cumulative contributions
    cx0, cy0, cw, chh = 640, 92, 596, 330
    vy0, vh = cy0 + chh + 18, 92
    b.append(f'<rect x="{cx0}" y="{cy0 - 4}" width="{cw}" height="{chh + vh + 40}" fill="{K1}" stroke="{GRID}"/>')
    b.append(T(cx0 + 14, cy0 + 18, "IGTE  ·  CUMULATIVE CONTRIBUTIONS  ·  52W", size=12, fill=AMB, ls=1.5, weight=600))
    b.append(T(cx0 + cw - 14, cy0 + 18, "GP <GO>", size=12, fill=GRY2, anchor="end", ls=1))
    weeks = st["weeks"]
    cum, s_ = [], 0
    for w_ in weeks:
        s_ += w_
        cum.append(s_)
    cum = cum or [0]
    n = max(1, len(cum) - 1)
    top = max(cum + [1])
    px0, px1 = cx0 + 16, cx0 + cw - 72
    py0, py1 = cy0 + 40, cy0 + chh - 10
    X = lambda i: px0 + (px1 - px0) * i / n
    Y = lambda v: py1 - (py1 - py0) * v / (top * 1.08)
    for k in range(5):
        v = top * 1.08 * k / 4
        y = Y(v)
        b.append(f'<line x1="{px0}" x2="{px1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-dasharray="2 4"/>')
        b.append(T(px1 + 10, y + 4, money(v), size=11, fill=GRY2))
    for i, (date, _) in enumerate(d["days"][::7]):
        if date[8:10] <= "07":
            b.append(f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{py0}" y2="{py1}" stroke="{GRID}" opacity=".6"/>')
            b.append(T(X(i) + 3, py1 + 14, dt.date.fromisoformat(date).strftime("%b").upper(), size=10, fill=GRY2, ls=1))
    pts = [(X(0), Y(cum[0]))]
    for i in range(1, len(cum)):
        pts += [(X(i), Y(cum[i - 1])), (X(i), Y(cum[i]))]
    line = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = line + f" L{X(len(cum) - 1):.1f},{py1} L{X(0):.1f},{py1} Z"
    b.append(f'<path class="area" d="{area}" fill="url(#ar)"/>')
    b.append(f'<path class="line" d="{line}" fill="none" stroke="{UP}" stroke-width="2.2" stroke-linejoin="round"/>')
    b.append(f'<defs><clipPath id="plot"><rect x="{px0}" y="{py0 - 10}" width="{px1 - px0}" height="{py1 - py0 + 10}"/></clipPath></defs>'
             f'<g clip-path="url(#plot)"><g opacity="0"><animate attributeName="opacity" values="0;1" begin="5.4s" dur=".3s" fill="freeze"/>'
             f'<animateMotion dur="7s" begin="5.4s" repeatCount="indefinite" path="{line}" calcMode="paced"/>'
             f'<line x1="0" x2="0" y1="-400" y2="400" stroke="{AMB}" stroke-opacity=".55" stroke-dasharray="2 3"/>'
             f'<line x1="-700" x2="700" y1="0" y2="0" stroke="{AMB}" stroke-opacity=".35" stroke-dasharray="2 3"/>'
             f'<circle r="5" fill="{K0}" stroke="{AMB}" stroke-width="2"/></g></g>')
    lx, ly = X(len(cum) - 1), Y(cum[-1])
    b.append(f'<line x1="{px0}" x2="{px1}" y1="{ly:.1f}" y2="{ly:.1f}" stroke="{UP}" stroke-opacity=".5" stroke-dasharray="3 3"/>')
    b.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" fill="{UP}"/><circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" fill="none" stroke="{UP}">'
             f'<animate attributeName="r" values="4;16" dur="1.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.6s" repeatCount="indefinite"/></circle>')
    b.append(f'<rect x="{px1 + 4}" y="{ly - 11:.1f}" width="62" height="22" fill="{UP}"/>' + T(px1 + 35, ly + 4.5, money(cum[-1]), size=12.5, fill=K0, anchor="middle", weight=600))
    vmax = max(weeks + [1])
    bw = (px1 - px0) / max(1, len(weeks)) * 0.7
    b.append(T(cx0 + 14, vy0 + 6, "VOLUME · CONTRIBUTIONS / WEEK", size=10.5, fill=GRY2, ls=1.5))
    for i, w_ in enumerate(weeks):
        if w_ <= 0:
            continue
        h_ = max(2, (vh - 18) * w_ / vmax)
        col = UP if i == 0 or w_ >= weeks[i - 1] else DN
        b.append(f'<rect class="vol" style="animation-delay:{3.1 + i * 0.02:.2f}s" x="{X(i) - bw / 2:.1f}" y="{vy0 + vh - h_:.1f}" width="{bw:.1f}" height="{h_:.1f}" fill="{col}" opacity=".85"/>')
    b.append(f'<line x1="{px0}" x2="{px1}" y1="{vy0 + vh}" y2="{vy0 + vh}" stroke="{GRID2}"/>')

    # DES strip
    sy = 616
    b.append(f'<rect x="0" y="{sy}" width="{W}" height="{H - sy}" fill="{K1}"/><line x1="0" x2="{W}" y1="{sy}" y2="{sy}" stroke="{GRID2}"/>')
    stats = [
        ("CONTRIB 52W", money(st["total"]), UP),
        ("BEST WEEK", money(st["best_week"]), WHT),
        ("BEST DAY", f"{st['best_day'][1]}", WHT),
        ("ACTIVE DAYS", f"{st['active_days']}", WHT),
        ("LONGEST STREAK", f"{st['longest']}D", WHT),
        ("PUBLIC REPOS", f"{d['repos']}", WHT),
        ("LANGUAGES", f"{len(d['languages'])}", WHT),
    ]
    cw_ = (W - 88) / len(stats)
    for i, (k, v, col) in enumerate(stats):
        x = 44 + i * cw_
        b.append(T(x, sy + 34, k, size=11, fill=GRY2, ls=1.8))
        b.append(odometer(x, sy + 72, v, size=30, fill=col, delay=3.0 + i * .12, uid=f"s{i}_"))
        if i:
            b.append(f'<line x1="{x - 18}" x2="{x - 18}" y1="{sy + 20}" y2="{sy + 82}" stroke="{GRID}"/>')
    # command line
    b.append(f'<rect x="0" y="{H - 44}" width="{W}" height="44" fill="{K0}"/><line x1="0" x2="{W}" y1="{H - 44}" y2="{H - 44}" stroke="{GRID2}"/>')
    b.append(T(20, H - 16, "IGTE US", size=14, fill=AMB, weight=600) + T(92, H - 16, "<EQUITY> DES", size=14, fill=WHT))
    b.append(f'<rect x="212" y="{H - 31}" width="44" height="20" fill="{AMB}"/>' + T(234, H - 16, "GO", size=12, fill=K0, anchor="middle", weight=600))
    b.append(f'<rect class="cur" x="266" y="{H - 31}" width="9" height="20" fill="{AMB}"/>')
    b.append(T(W - 20, H - 16, f"DATA AS OF {d['updated']} · SOURCE: GITHUB API · REFRESHED DAILY", size=11, fill=GRY2, anchor="end", ls=1))

    # boot sequence overlay (fades out after ~2.4s)
    lines = [("IGTE TERMINAL  v" + d["updated"].replace("-", "."), WHT), ("AUTHENTICATING ............................ OK", UP),
             ("CONNECTING FEED  api.github.com ............ OK", UP), (f"LOADING 52W SERIES ........................ {len(d['days'])} PTS", UP),
             (f"LOADING BOOK ............................... {len(d['holdings'])} POSITIONS", UP), ("STREAMING ▸", AMB)]
    ov = [f'<g class="boot"><rect width="{W}" height="{H}" fill="{K0}"/>']
    for i, (ln, col) in enumerate(lines):
        ov.append(f'<g class="bl" style="animation-delay:{.15 + i * .32:.2f}s">{T(60, 260 + i * 34, ln, size=17, fill=col, ls=.5)}</g>')
    ov.append(f'<rect class="cur" x="196" y="{260 + 5 * 34 - 15}" width="10" height="20" fill="{AMB}"/></g>')
    b.append("".join(ov))
    b.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    b.append("</g>" + frame(W, H))
    return svg(W, H, "".join(b), css, title="Ishan Gite: fintech, AI and infrastructure")


# ═════════════════════════════════════════════════════════════════════════════
# 2. HOLDINGS BLOTTER  (one clickable SVG per row)
# ═════════════════════════════════════════════════════════════════════════════
def holdings_head(d) -> str:
    W, H = 1280, 86
    total_kb = sum(h["size_kb"] for h in d["holdings"])
    b = [f'<rect width="{W}" height="{H}" fill="{K0}"/>',
         fbar(0, 0, W, f"HOLD <GO>   PORTFOLIO HOLDINGS  ·  {len(d['holdings'])} POSITIONS",
              f"GROSS {total_kb / 1024:,.1f} MB OF SOURCE  ·  CLICK A ROW TO OPEN", h=36),
         f'<rect y="36" width="{W}" height="{H - 36}" fill="{K2}"/>']
    for name, x, anchor in [("TICKER", 20, None), ("POSITION", 104, None), ("SECTOR", 548, None), ("CODE MIX", 688, None),
                            ("SIZE", 952, "end"), ("COMMITS 52W", 1070, "end"), ("LAST PUSH", 1090, None)]:
        b.append(T(x, 68, name, size=11.5, fill=GRY, ls=1.8, anchor=anchor))
    b.append(f'<line x1="0" x2="{W}" y1="{H - .5}" y2="{H - .5}" stroke="{AMB}" stroke-opacity=".6"/>')
    return svg(W, H, "".join(b), fonts=MONO, title="Portfolio holdings")


def holdings_row(i: int, meta: tuple, h: dict) -> str:
    W, H = 1280, 74
    tick, repo, name, sector, line = meta
    css = """
    @keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
    .mix{transform-box:fill-box;transform-origin:left;animation:grow 1.1s cubic-bezier(.7,0,.2,1) both}
    @keyframes blink{50%{opacity:.2}}
    .live{animation:blink 1.4s ease-in-out infinite}
    """
    bg = K1 if i % 2 == 0 else K2
    b = [f'<rect width="{W}" height="{H}" fill="{bg}"/>', f'<line x1="0" x2="{W}" y1="{H - .5}" y2="{H - .5}" stroke="{GRID}"/>']
    b.append(f'<rect x="0" y="0" width="3" height="{H}" fill="{AMB}" opacity=".9"/>')
    b.append(T(20, 44, tick, size=17, fill=AMB, weight=600, ls=1))
    b.append(T(104, 34, name, cls="s", size=27, fill=WHT))
    b.append(T(104, 57, line, size=12.5, fill=GRY))
    b.append(f'<rect x="548" y="27" width="{len(sector) * 7.6 + 18:.0f}" height="22" fill="none" stroke="{GRID2}"/>' + T(557, 42, sector, size=11.5, fill=WHT, ls=1))
    langs = h["languages"]
    tot = sum(langs.values()) or 1
    x, bw = 688, 176
    b.append(f'<g class="mix" style="animation-delay:{0.15 + i * 0.07:.2f}s">')
    for k, v in langs.items():
        seg = bw * v / tot
        if seg < 1:
            continue
        b.append(f'<rect x="{x:.1f}" y="27" width="{seg:.1f}" height="10" fill="{LANG_COLORS.get(k, GRY)}"/>')
        x += seg
    b.append("</g>")
    top = list(langs.items())[:2]
    b.append(T(688, 56, "  ".join(f"{k} {100 * v / tot:.0f}%" for k, v in top), size=11, fill=GRY2))
    mb = h["size_kb"] / 1024
    b.append(T(952, 44, f"{mb:,.1f} MB" if mb >= 1 else f"{h['size_kb']:,} KB", size=15, fill=WHT, anchor="end"))
    b.append(T(1070, 44, f"{h['commits52w']:,}", size=15, fill=UP if h["commits52w"] else GRY2, anchor="end", weight=600))
    pushed = dt.date.fromisoformat(h["pushed"])
    b.append(T(1090, 44, pushed.strftime("%d %b %y").upper(), size=14, fill=WHT))
    if (dt.date.today() - pushed).days <= 30:
        b.append(f'<circle class="live" cx="1232" cy="39" r="5" fill="{UP}"/>')
    b.append(T(1262, 45, "↗", size=16, fill=GRY2, anchor="end"))
    return svg(W, H, "".join(b), css, fonts=(("M", "normal", 400), ("M", "normal", 600), ("S", "normal", 400)), title=f"{tick} {name}: {line}")


# ═════════════════════════════════════════════════════════════════════════════
# 3. CONFIDENTIAL INFORMATION MEMORANDUM (paper)
# ═════════════════════════════════════════════════════════════════════════════
def memo(d) -> str:
    W, H = 1280, 820
    st = activity_stats(d["days"])
    css = """
    @keyframes ink{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
    .k{animation:ink .8s ease both}
    @keyframes stamp{0%{opacity:0;transform:scale(1.6)}60%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:scale(1)}}
    .stamp{transform-box:fill-box;transform-origin:center;animation:stamp .5s cubic-bezier(.2,.8,.2,1) 1.6s both}
    """
    b = [f'<defs><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .06 0"/></filter>'
         f'<clipPath id="pc"><rect width="{W}" height="{H}" rx="6"/></clipPath></defs><g clip-path="url(#pc)">',
         f'<rect width="{W}" height="{H}" fill="{PAPER}"/>', f'<rect width="{W}" height="{H}" filter="url(#grain)"/>']
    b.append(f'<text class="s i" x="{W / 2}" y="{H / 2 + 90}" font-size="230" fill="{INK}" opacity=".035" text-anchor="middle" transform="rotate(-18 {W / 2} {H / 2})">Confidential</text>')
    b.append(f'<rect x="0" y="0" width="{W}" height="8" fill="{NAVY}"/>')
    b.append(T(64, 58, "STRICTLY PRIVATE & CONFIDENTIAL", size=12, fill=INK2, ls=3))
    b.append(T(W - 64, 58, "PROJECT IGTE  ·  MEMO <GO>", size=12, fill=INK2, ls=3, anchor="end"))
    b.append(f'<line x1="64" x2="{W - 64}" y1="76" y2="76" stroke="{INK}" stroke-width="1.5"/>')
    b.append(f'<g class="k" style="animation-delay:.1s">{T(64, 128, "Confidential Information Memorandum", cls="s i", size=26, fill=GOLD)}</g>')
    b.append(f'<g class="k" style="animation-delay:.25s">{T(62, 206, "The opportunity.", cls="s", size=78, fill=INK, ls=-1.5)}</g>')

    hl = [
        ("Builds the layer others import.", ["A vector database, a storage engine, a sovereign AI agent", "and an orbital compute simulator, from first principles."]),
        ("Works where errors are expensive.", ["Ledger reconciliation, payment-fraud defence, medical", "imaging and orbital compute: domains with real consequences."]),
        ("Verification is the default.", ["TLA+ specifications, 400+ test suites, integrity checkers", "and deliberate fault injection to prove they work."]),
        ("Ships at both speeds.", ["One-hour hackathon builds and long, documented", "production-grade engagements."]),
    ]
    y = 278
    b.append(T(64, y - 26, "INVESTMENT HIGHLIGHTS", size=12, fill=NAVY, ls=3, weight=600))
    for i, (head, lines) in enumerate(hl):
        g = [f'<g class="k" style="animation-delay:{.45 + i * .15:.2f}s">']
        g.append(T(64, y + 8, f"0{i + 1}", cls="s i", size=34, fill=GOLD))
        g.append(T(120, y, head, cls="s", size=27, fill=INK))
        for j, ln in enumerate(lines):
            g.append(T(120, y + 26 + j * 20, ln, size=13.2, fill=INK2))
        g.append("</g>")
        b.append("".join(g))
        y += 104

    rx = 760
    b.append(f'<line x1="{rx - 34}" x2="{rx - 34}" y1="236" y2="{H - 110}" stroke="{PAPER2}" stroke-width="2"/>')
    b.append(T(rx, 252, "THESIS", size=12, fill=NAVY, ls=3, weight=600))
    thesis = ["In finance, precision is not optional,", "latency is expensive, and bugs have", "lawyers. The aim: systems auditors trust", "and engineers sleep peacefully with."]
    for j, ln in enumerate(thesis):
        b.append(f'<g class="k" style="animation-delay:{.6 + j * .08:.2f}s">{T(rx, 290 + j * 32, ln, cls="s", size=25, fill=INK)}</g>')
    ty = 452
    b.append(T(rx, ty, "OPERATING METRICS  (LTM)", size=12, fill=NAVY, ls=3, weight=600))
    metrics = [("Contributions, last 12 months", money(st["total"])), ("Active days", str(st["active_days"])),
               ("Public repositories", str(d["repos"])), ("Languages in active use", str(len(d["languages"])))]
    for j, (k, v) in enumerate(metrics):
        yy = ty + 32 + j * 30
        b.append(f'<line x1="{rx}" x2="{W - 64}" y1="{yy + 9}" y2="{yy + 9}" stroke="{INK}" stroke-opacity=".15"/>')
        b.append(T(rx, yy, k, size=13.5, fill=INK2))
        b.append(T(W - 64, yy, v, size=15, fill=INK, weight=600, anchor="end"))
    ky = 620
    b.append(T(rx, ky, "KEY RISKS", size=12, fill=DN, ls=3, weight=600))
    risks = ["Chronic under-caffeination.", "Gravitates to problems people call impossible.", "Will rebuild your database to understand it."]
    for j, r in enumerate(risks):
        b.append(T(rx, ky + 30 + j * 26, f"— {r}", cls="s i", size=20, fill=INK2))
    b.append(f'<g transform="rotate(-10 {W - 182} 160)"><g class="stamp"><rect x="{W - 300}" y="128" width="236" height="64" rx="4" fill="none" stroke="{DN}" stroke-width="3" opacity=".8"/>'
             f'<text class="m" x="{W - 182}" y="170" font-size="22" font-weight="600" fill="{DN}" text-anchor="middle" letter-spacing="4" opacity=".85">OVERWEIGHT</text></g></g>')
    b.append(f'<line x1="64" x2="{W - 64}" y1="{H - 70}" y2="{H - 70}" stroke="{INK}" stroke-width="1"/>')
    b.append(T(64, H - 40, "Past commits are not indicative of future commits. Not investment advice.", cls="s i", size=17, fill=INK2))
    b.append(T(W - 64, H - 40, "3", cls="s", size=20, fill=INK, anchor="end"))
    b.append("</g>")
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="6" fill="none" stroke="#cfc7b6"/>')
    return svg(W, H, "".join(b), css, title="Confidential information memorandum: highlights, thesis, metrics, key risks")


# ═════════════════════════════════════════════════════════════════════════════
# 4. ALLOCATION (sector donut + language exposure)
# ═════════════════════════════════════════════════════════════════════════════
def allocation(d) -> str:
    W, H = 1280, 470
    css = """
    @keyframes seg{from{opacity:0;stroke-width:4}to{opacity:1;stroke-width:34}}
    .seg{animation:seg .9s cubic-bezier(.2,.8,.2,1) both}
    @keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
    .bar{transform-box:fill-box;transform-origin:left;animation:grow 1s cubic-bezier(.7,0,.2,1) both}
    """
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{K0}"/>', fbar(0, 0, W, "ALLO <GO>   PORTFOLIO ALLOCATION", "PUBLIC REPOSITORIES", h=36)]
    cx, cy, r = 230, 258, 128
    total = sum(len(rs) for _, rs, _ in SECTORS)
    C = 2 * math.pi * r
    acc = 0.0
    for i, (name, repos, col) in enumerate(SECTORS):
        frac = len(repos) / total
        L = C * frac - 3
        b.append(f'<circle class="seg" style="animation-delay:{.2 + i * .15:.2f}s" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="34" '
                 f'stroke-dasharray="{L:.1f} {C:.1f}" transform="rotate({-90 + 360 * acc:.2f} {cx} {cy})"/>')
        acc += frac
    b.append(T(cx, cy + 14, str(total), cls="s", size=68, fill=WHT, anchor="middle"))
    b.append(T(cx, cy + 42, "POSITIONS", size=12, fill=GRY, anchor="middle", ls=3))
    lx, ly = 420, 96
    b.append(T(lx, ly, "SECTOR", size=11.5, fill=GRY2, ls=2) + T(lx + 330, ly, "WEIGHT", size=11.5, fill=GRY2, ls=2, anchor="end"))
    for i, (name, repos, col) in enumerate(SECTORS):
        y = ly + 34 + i * 50
        b.append(f'<rect x="{lx}" y="{y - 12}" width="12" height="12" fill="{col}"/>')
        b.append(T(lx + 24, y, name, cls="s", size=24, fill=WHT))
        b.append(T(lx + 330, y, f"{100 * len(repos) / total:.0f}%", size=16, fill=WHT, anchor="end", weight=600))
        short = {"B-TreeStorageSystem": "B+Tree", "Spatio-Temporal-Tumour-Detection": "Tumour-ST", "LLM--HARNESS": "LLM-Harness", "Quasar-Compute": "Quasar"}
        b.append(T(lx + 24, y + 19, " · ".join(short.get(r, r) for r in repos)[:56], size=10.5, fill=GRY2))
    ex = 820
    b.append(f'<line x1="{ex - 30}" x2="{ex - 30}" y1="70" y2="{H - 30}" stroke="{GRID}"/>')
    b.append(T(ex, ly, "LANGUAGE EXPOSURE", size=11.5, fill=GRY2, ls=2) + T(W - 40, ly, "REPOS", size=11.5, fill=GRY2, ls=2, anchor="end"))
    langs = list(d["languages"].items())[:8]
    mx = max([v for _, v in langs] + [1])
    for i, (k, v) in enumerate(langs):
        y = ly + 40 + i * 40
        b.append(T(ex, y, k, size=14, fill=WHT))
        bw = 250 * v / mx
        b.append(f'<rect class="bar" style="animation-delay:{.3 + i * .08:.2f}s" x="{ex + 120}" y="{y - 12}" width="{bw:.1f}" height="14" fill="{LANG_COLORS.get(k, GRY)}"/>')
        b.append(T(W - 40, y, str(v), size=14, fill=WHT, anchor="end", weight=600))
    b.append(frame(W, H))
    return svg(W, H, "".join(b), css, title="Portfolio allocation by sector and language exposure")


# ═════════════════════════════════════════════════════════════════════════════
# 5. ACTIVITY HEATMAP
# ═════════════════════════════════════════════════════════════════════════════
def activity(d) -> str:
    W, H = 1280, 330
    st = activity_stats(d["days"])
    days = d["days"]
    css = """
    @keyframes pop{from{opacity:0}to{opacity:1}}
    .cell{animation:pop .5s ease both}
    @keyframes scan{from{transform:translateX(0)}to{transform:translateX(1062px)}}
    .scan{animation:scan 6s linear infinite}
    """
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{K0}"/>',
         fbar(0, 0, W, "ACTV <GO>   TRADING ACTIVITY  ·  DAILY CONTRIBUTIONS", f"{st['total']} TOTAL  ·  {st['active_days']} ACTIVE DAYS", h=36)]
    x0, y0, cs, gap = 104, 84, 17, 3.2
    mx = max([c for _, c in days] + [1])
    levels = ["#10141b", "#0d3b22", "#13643a", "#1e9e57", UP]
    first = dt.date.fromisoformat(days[0][0]) if days else dt.date.today()
    first_sunday = first - dt.timedelta(days=(first.weekday() + 1) % 7)
    for date, c in days:
        dd = dt.date.fromisoformat(date)
        col_i = (dd - first_sunday).days // 7
        row = (dd.weekday() + 1) % 7
        lvl = 0 if c == 0 else min(4, 1 + int(3 * math.log1p(c) / math.log1p(mx) + .5))
        x = x0 + col_i * (cs + gap)
        y = y0 + row * (cs + gap)
        b.append(f'<rect class="cell" style="animation-delay:{col_i * .018:.2f}s" x="{x:.1f}" y="{y:.1f}" width="{cs}" height="{cs}" rx="2.5" fill="{levels[lvl]}"><title>{date}: {c}</title></rect>')
        if dd.day <= 7 and row == 0:
            b.append(T(x, y0 - 10, dd.strftime("%b").upper(), size=10.5, fill=GRY2, ls=1))
    for row, lab in [(1, "MON"), (3, "WED"), (5, "FRI")]:
        b.append(T(x0 - 14, y0 + row * (cs + gap) + 13, lab, size=10.5, fill=GRY2, anchor="end", ls=1))
    b.append(f'<rect class="scan" x="{x0 - 4}" y="{y0 - 4}" width="3" height="{7 * (cs + gap) + 4}" fill="{AMB}" opacity=".7"/>')
    sy = 262
    bd = st["best_day"]
    items = [("CONTRIBUTIONS", money(st["total"])),
             ("BEST DAY", f"{bd[1]}  ·  {dt.date.fromisoformat(bd[0]).strftime('%d %b').upper() if bd[0] else '—'}"),
             ("BEST WEEK", money(st["best_week"])), ("LONGEST STREAK", f"{st['longest']} DAYS"), ("CURRENT STREAK", f"{st['streak']} DAYS")]
    cw = (W - 330) / len(items)
    for i, (k, v) in enumerate(items):
        x = x0 + i * cw
        b.append(T(x, sy, k, size=10.5, fill=GRY2, ls=2))
        b.append(T(x, sy + 30, v, size=19, fill=WHT, weight=600))
    lx = W - 170
    b.append(T(lx - 10, sy + 26, "LESS", size=10, fill=GRY2, anchor="end"))
    for i, c in enumerate(levels):
        b.append(f'<rect x="{lx + i * 20}" y="{sy + 14}" width="14" height="14" rx="2" fill="{c}"/>')
    b.append(T(lx + 104, sy + 26, "MORE", size=10, fill=GRY2))
    b.append(frame(W, H))
    return svg(W, H, "".join(b), css, fonts=MONO, title="Daily contribution heatmap")


# ═════════════════════════════════════════════════════════════════════════════
# 6. FOOTER
# ═════════════════════════════════════════════════════════════════════════════
def footer(d) -> str:
    W, H = 1280, 150
    css = """
    @keyframes blink{50%{opacity:0}}
    .cur{animation:blink 1s steps(1) infinite}
    """
    msg = "the next system starts tomorrow."
    b = [f'<defs><clipPath id="ty"><rect x="40" y="30" height="70" width="0"><animate attributeName="width" from="0" to="900" begin=".3s" dur="1.6s" fill="freeze"/></rect></clipPath></defs>',
         f'<rect width="{W}" height="{H}" rx="10" fill="{K0}"/>',
         f'<g clip-path="url(#ty)">{T(44, 80, ">", size=26, fill=AMB)}{T(76, 84, msg, cls="s i", size=44, fill=WHT)}</g>',
         f'<rect class="cur" x="640" y="54" width="14" height="34" fill="{AMB}"/>',
         f'<line x1="0" x2="{W}" y1="{H - 40}" y2="{H - 40}" stroke="{GRID2}"/>',
         T(20, H - 15, "IGTE US", size=13, fill=AMB, weight=600) + T(88, H - 15, "<EQUITY>", size=13, fill=WHT),
         T(W - 20, H - 15, "PAST COMMITS ARE NOT INDICATIVE OF FUTURE COMMITS", size=11, fill=GRY2, anchor="end", ls=1.5),
         frame(W, H)]
    return svg(W, H, "".join(b), css, title="the next system starts tomorrow.")



# ═════════════════════════════════════════════════════════════════════════════
# 7. 3D ISOMETRIC ACTIVITY SURFACE
# ═════════════════════════════════════════════════════════════════════════════
def skyline(d) -> str:
    W, H = 1280, 640
    st = activity_stats(d["days"])
    days = d["days"]
    css = """
    @keyframes rise{from{transform:scaleY(.02);opacity:.2}to{transform:scaleY(1);opacity:1}}
    .bar{transform-box:fill-box;transform-origin:50% 100%;animation:rise .9s cubic-bezier(.2,.9,.2,1) both}
    @keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
    .peak{animation:pulse 1.6s ease-in-out infinite}
    @keyframes sweep{from{transform:translateX(-300px)}to{transform:translateX(1500px)}}
    .sweep{animation:sweep 7s cubic-bezier(.6,0,.4,1) 2s infinite}
    """
    a, bb = 18.5, 9.2          # isometric half-width / half-height of a tile
    ox, oy = 262, 196          # origin of week 0, Sunday
    maxh = 210
    mx = max([c for _, c in days] + [1])
    first = dt.date.fromisoformat(days[0][0]) if days else dt.date.today()
    sunday = first - dt.timedelta(days=(first.weekday() + 1) % 7)
    cells = []
    for date, c in days:
        dd = dt.date.fromisoformat(date)
        cells.append(((dd - sunday).days // 7, (dd.weekday() + 1) % 7, c, date))
    cells.sort(key=lambda t: (t[0] + t[1], t[1]))  # painter's order: back to front

    def shade(hexc, f):
        r, g, b_ = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
        return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b_ * f))

    b = [f'<defs><clipPath id="sc"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
         f'<radialGradient id="floor" cx="50%" cy="55%" r="60%"><stop offset="0" stop-color="#0d1a12"/><stop offset="1" stop-color="{K0}"/></radialGradient>'
         f'<linearGradient id="sw2" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
         f'<g clip-path="url(#sc)"><rect width="{W}" height="{H}" fill="url(#floor)"/>',
         fbar(0, 0, W, "SURF <GO>   3D ACTIVITY SURFACE  ·  DAILY CONTRIBUTIONS  ·  52W",
              f"{st['total']} TOTAL  ·  PEAK {st['best_day'][1]}", h=36)]
    # floor grid (diamond outline)
    ncol = max(c[0] for c in cells) + 1 if cells else 53
    corners = [(0, 0), (ncol, 0), (ncol, 7), (0, 7)]
    P = lambda col, row: (ox + (col - row) * a + row * 0, oy + (col + row) * bb)
    # use a skewed projection: weeks run right-down, weekdays run left-down
    def proj(col, row):
        return ox + col * a - row * a * 0.9 + 30, oy + col * bb * 0.62 + row * bb * 1.55
    pts = " ".join(f"{proj(c, r)[0]:.1f},{proj(c, r)[1]:.1f}" for c, r in corners)
    b.append(f'<polygon points="{pts}" fill="#070b09" stroke="{GRID2}"/>')
    for c in range(0, ncol + 1, 4):
        x1, y1 = proj(c, 0)
        x2, y2 = proj(c, 7)
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GRID}" />')
    peak = st["best_day"]
    for col, row, c, date in cells:
        x, y = proj(col, row)
        # tile corners (top face at height h)
        dx1, dy1 = a, bb * 0.62           # +1 week
        dx2, dy2 = -a * 0.9, bb * 1.55     # +1 weekday
        h = 0 if c == 0 else 6 + (maxh - 6) * math.log1p(c) / math.log1p(mx)
        if c == 0:
            col_top = "#141b17"
        else:
            t = math.log1p(c) / math.log1p(mx)
            col_top = AMB if t > .82 else (UP if t > .45 else "#1f9e57")
        g = 0.86
        p0 = (x, y)
        p1 = (x + dx1 * g, y + dy1 * g)
        p3 = (x + dx2 * g, y + dy2 * g)
        p2 = (x + (dx1 + dx2) * g, y + (dy1 + dy2) * g)
        top = [(px, py - h) for px, py in (p0, p1, p2, p3)]
        poly = lambda ps: " ".join(f"{px:.1f},{py:.1f}" for px, py in ps)
        if h == 0:
            b.append(f'<polygon points="{poly(top)}" fill="{col_top}"/>')
            continue
        left = [p3, p2, (p2[0], p2[1] - h), (p3[0], p3[1] - h)]
        right = [p2, p1, (p1[0], p1[1] - h), (p2[0], p2[1] - h)]
        delay = 0.3 + col * 0.03
        b.append(f'<g class="bar" style="animation-delay:{delay:.2f}s"><title>{date}: {c}</title>'
                 f'<polygon points="{poly(left)}" fill="{shade(col_top, .45)}"/>'
                 f'<polygon points="{poly(right)}" fill="{shade(col_top, .7)}"/>'
                 f'<polygon points="{poly(top)}" fill="{col_top}"/></g>')
        if date == peak[0]:
            tx, ty = top[0][0] + 6, top[0][1] - 18
            b.append(f'<g class="peak"><line x1="{tx - 6:.1f}" y1="{ty + 12:.1f}" x2="{tx - 50:.1f}" y2="{ty - 30:.1f}" stroke="{AMB}"/>'
                     f'<rect x="{tx - 220:.1f}" y="{ty - 48:.1f}" width="170" height="26" fill="{K0}" stroke="{AMB}"/></g>'
                     + T(tx - 135, ty - 30, f"PEAK {c} · {dt.date.fromisoformat(date).strftime('%d %b').upper()}", size=12, fill=AMB, weight=600, anchor="middle"))
    # month labels along the front edge
    for col_i in range(ncol):
        dd = sunday + dt.timedelta(days=col_i * 7)
        if dd.day <= 7:
            x, y = proj(col_i, 7)
            b.append(T(x - 6, y + 22, dd.strftime("%b").upper(), size=10.5, fill=GRY2, ls=1))
    b.append(f'<rect class="sweep" x="0" y="36" width="260" height="{H}" fill="url(#sw2)" transform="skewX(-18)"/>')
    # stats
    items = [("CONTRIBUTIONS", money(st["total"]), UP), ("ACTIVE DAYS", str(st["active_days"]), WHT),
             ("BEST WEEK", money(st["best_week"]), WHT), ("LONGEST STREAK", f"{st['longest']}D", WHT), ("CURRENT STREAK", f"{st['streak']}D", WHT)]
    for i, (k, v, col) in enumerate(items):
        x = 44
        y = 96 + i * 58
        b.append(T(x, y, k, size=10.5, fill=GRY2, ls=2) + T(x, y + 28, v, size=24, fill=col, weight=600))
    b.append("</g>" + frame(W, H))
    return svg(W, H, "".join(b), css, fonts=MONO, title="3D isometric surface of daily contributions")


# ═════════════════════════════════════════════════════════════════════════════
# 8. DEAL TOMBSTONES (lucite blocks, one clickable SVG each)
# ═════════════════════════════════════════════════════════════════════════════
TOMBS = [
    ("STRT", "Strata", "Distributed vector database", "Rust · Raft · DiskANN · TLA+", "databases"),
    ("BTRE", "B+Tree Store", "Disk-backed storage engine", "C++20 · LRU pool · SQL · visualiser", "databases"),
    ("RGNK", "Ragnarok", "Sovereign personal AI agent", "local LLMs · zero trust · SQLCipher", "agent"),
    ("KVCH", "Kavach", "Coerced-payment defence", "Kotlin · on-device LLM · risk fusion", "shield"),
    ("VCTR", "Vectra", "Ledger reconciliation engine", "graph ML · SHAP · FastAPI", "ledger"),
    ("QSAR", "Quasar", "Orbital compute scheduler", "SEI physics · rainflow · SGP4", "orbit"),
]


def emblem(kind, cx, cy, col):
    if kind == "databases":
        return "".join(f'<ellipse cx="{cx}" cy="{cy - 14 + i * 12}" rx="22" ry="7" fill="none" stroke="{col}" stroke-width="2"/>' for i in range(3)) + \
            f'<line x1="{cx - 22}" y1="{cy - 14}" x2="{cx - 22}" y2="{cy + 10}" stroke="{col}" stroke-width="2"/><line x1="{cx + 22}" y1="{cy - 14}" x2="{cx + 22}" y2="{cy + 10}" stroke="{col}" stroke-width="2"/>'
    if kind == "compiler":
        return f'<path d="M{cx - 24},{cy - 16} l-10,16 l10,16 M{cx + 24},{cy - 16} l10,16 l-10,16 M{cx + 8},{cy - 20} l-16,40" fill="none" stroke="{col}" stroke-width="2.4"/>'
    if kind == "agent":
        return f'<path d="M{cx},{cy - 26} l22,9 v14 c0,14 -10,22 -22,27 c-12,-5 -22,-13 -22,-27 v-14z" fill="none" stroke="{col}" stroke-width="2.2"/><circle cx="{cx}" cy="{cy}" r="6" fill="{col}"/>'
    if kind == "shield":
        return f'<circle cx="{cx}" cy="{cy}" r="24" fill="none" stroke="{col}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="10" fill="none" stroke="{col}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="3.5" fill="{col}"/>'
    if kind == "ledger":
        return "".join(f'<rect x="{cx - 24 + i * 17}" y="{cy + 18 - h}" width="11" height="{h}" fill="{col}" opacity="{.5 + i * .17}"/>' for i, h in enumerate([16, 28, 40])) + \
            f'<path d="M{cx - 28},{cy + 22} h56" stroke="{col}" stroke-width="2"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="10" fill="{col}"/><ellipse cx="{cx}" cy="{cy}" rx="30" ry="11" fill="none" stroke="{col}" stroke-width="2" transform="rotate(-20 {cx} {cy})"/>'


def tombstone(i, t, h: dict | None) -> str:
    W, H = 420, 520
    tick, name, what, stack, kind = t
    css = """
    @keyframes sheen{0%{transform:translateX(-260px) skewX(-20deg)}55%,100%{transform:translateX(620px) skewX(-20deg)}}
    .sheen{animation:sheen 5.5s cubic-bezier(.6,0,.3,1) infinite}
    @keyframes up{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
    .up{animation:up .9s cubic-bezier(.2,.8,.2,1) both}
    """
    size = f"{h['size_kb'] / 1024:,.1f} MB" if h and h["size_kb"] >= 1024 else (f"{h['size_kb']:,} KB" if h else "")
    when = dt.date.fromisoformat(h["pushed"]).strftime("%B %Y").upper() if h else ""
    b = [f'<defs><linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c2330"/><stop offset=".45" stop-color="#0b0f16"/><stop offset="1" stop-color="#05070a"/></linearGradient>'
         f'<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".55"/><stop offset=".3" stop-color="#ffffff" stop-opacity=".08"/><stop offset=".75" stop-color="{AMB}" stop-opacity=".18"/><stop offset="1" stop-color="#ffffff" stop-opacity=".35"/></linearGradient>'
         f'<linearGradient id="shn" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<clipPath id="tc"><rect x="14" y="14" width="{W - 28}" height="{H - 28}" rx="14"/></clipPath></defs>']
    # block with depth
    b.append(f'<rect x="20" y="22" width="{W - 28}" height="{H - 28}" rx="14" fill="#000" opacity=".6"/>')
    b.append(f'<rect x="14" y="14" width="{W - 28}" height="{H - 28}" rx="14" fill="url(#glass)"/>')
    b.append(f'<g clip-path="url(#tc)"><rect class="sheen" x="0" y="0" width="140" height="{H}" fill="url(#shn)"/>'
             f'<rect x="14" y="14" width="{W - 28}" height="70" fill="#ffffff" opacity=".025"/></g>')
    b.append(f'<rect x="14.5" y="14.5" width="{W - 29}" height="{H - 29}" rx="14" fill="none" stroke="url(#edge)" stroke-width="1.5"/>')
    b.append(f'<rect x="30" y="30" width="{W - 60}" height="{H - 60}" rx="8" fill="none" stroke="#ffffff" stroke-opacity=".06"/>')
    cx = W / 2
    g = [f'<g class="up" style="animation-delay:{.1 + i * .12:.2f}s">']
    g.append(T(cx, 66, "IGTE", size=13, fill=AMB, anchor="middle", weight=600, ls=5))
    g.append(T(cx, 86, "has completed the build of", cls="s i", size=17, fill=GRY, anchor="middle"))
    g.append(emblem(kind, cx, 150, AMB))
    g.append(T(cx, 236, name, cls="s", size=48, fill=WHT, anchor="middle", ls=-.5))
    g.append(T(cx, 266, what, size=13, fill=WHT, anchor="middle", ls=.5))
    g.append(T(cx, 288, stack, size=11.5, fill=GRY, anchor="middle"))
    g.append(f'<line x1="{cx - 60}" x2="{cx + 60}" y1="316" y2="316" stroke="{AMB}" stroke-opacity=".6"/>')
    g.append(T(cx, 356, size, cls="s", size=40, fill=AMB, anchor="middle"))
    g.append(T(cx, 380, "OF SOURCE", size=10.5, fill=GRY2, anchor="middle", ls=3))
    g.append(f'<line x1="44" x2="{W - 44}" y1="420" y2="420" stroke="#ffffff" stroke-opacity=".08"/>')
    g.append(T(cx, 446, f"{tick}  ·  {h['commits52w'] if h else 0} COMMITS 52W", size=11, fill=GRY, anchor="middle", ls=2))
    g.append(T(cx, 470, when, size=11.5, fill=WHT, anchor="middle", ls=3, weight=600))
    g.append("</g>")
    b.append("".join(g))
    return svg(W, H, "".join(b), css, title=f"Deal tombstone: {name}, {what}")


# ═════════════════════════════════════════════════════════════════════════════
# 9. LIVE BUILD  (real code typed out + real commit feed)
# ═════════════════════════════════════════════════════════════════════════════
RUST_KW = {"fn", "let", "mut", "for", "in", "if", "else", "match", "return", "break", "continue", "impl", "pub", "self", "Self", "None", "Some", "as", "where", "use", "struct"}
RUST_FN = {"l2_distance", "sort_by", "filter", "filter_map", "map", "collect", "get", "contains", "with_capacity", "iter", "all", "total_cmp", "push", "len", "new"}


def highlight_rust(line: str) -> str:
    out = []
    for t in re.findall(r"//.*|\"[^\"]*\"|[A-Za-z_][A-Za-z0-9_]*|\d+(?:\.\d+)?|\s+|.", line):
        e = escape(t)
        if t.startswith("//"):
            out.append(f'<tspan fill="{GRY2}" font-style="italic">{e}</tspan>')
        elif t in RUST_KW:
            out.append(f'<tspan fill="{VIO}">{e}</tspan>')
        elif re.fullmatch(r"[A-Z][A-Za-z0-9_]*", t):
            out.append(f'<tspan fill="{AMB}">{e}</tspan>')
        elif re.fullmatch(r"\d+(?:\.\d+)?", t):
            out.append(f'<tspan fill="{UP}">{e}</tspan>')
        elif t in RUST_FN:
            out.append(f'<tspan fill="{BLU}">{e}</tspan>')
        else:
            out.append(f'<tspan fill="{WHT}">{e}</tspan>')
    return "".join(out)


def livebuild(d) -> str:
    W, H = 1280, 640
    code = d.get("snippet") or []
    feed = d.get("feed") or []
    css = """
    @keyframes flow{from{transform:translateY(0)}to{transform:translateY(-50%)}}
    .feed{animation:flow 28s linear infinite}
    """
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{K0}"/>',
         fbar(0, 0, W, "BLD <GO>   LIVE BUILD  ·  REAL SOURCE  ·  STRATA / strata-index / src / hnsw.rs", "RUST", h=36)]
    ex, ey, ew = 0, 36, 820
    b.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="{H - ey}" fill="{K1}"/>')
    b.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="34" fill="{K2}"/>')
    b.append(f'<rect x="{ex + 16}" y="{ey + 6}" width="150" height="28" fill="{K1}" stroke="{GRID2}"/>' + T(ex + 28, ey + 25, "hnsw.rs", size=12.5, fill=WHT) + f'<circle cx="{ex + 150}" cy="{ey + 20}" r="3.5" fill="{AMB}"/>')
    lh = 20.5
    n = max(1, len(code))
    cycle, type_end = 16.0, 0.62
    first_line = 185
    for i, ln in enumerate(code):
        y = ey + 66 + i * lh
        t0, t1 = (i / n) * type_end, ((i + 1) / n) * type_end
        width = 14 + len(ln) * 8.15
        cid = f"cl{i}"
        b.append(f'<clipPath id="{cid}"><rect x="{ex + 56}" y="{y - 15}" height="{lh}" width="0">'
                 f'<animate attributeName="width" values="0;0;{width:.0f};{width:.0f};0" keyTimes="0;{t0:.3f};{t1:.3f};.94;1" dur="{cycle}s" repeatCount="indefinite"/></rect></clipPath>')
        b.append(T(ex + 42, y, str(first_line + i), size=12, fill=GRY2, anchor="end"))
        b.append(f'<text class="m" x="{ex + 56}" y="{y}" font-size="13.5" xml:space="preserve" clip-path="url(#{cid})">{highlight_rust(ln)}</text>')
    ys = ";".join(f"{ey + 66 + i * lh - 14:.1f}" for i in range(n))
    b.append(f'<rect x="{ex + 56}" width="8" height="17" fill="{AMB}" opacity=".9">'
             f'<animate attributeName="y" values="{ys};{ys.split(";")[-1]}" keyTimes="{";".join(f"{(i / n) * type_end:.3f}" for i in range(n))};1" dur="{cycle}s" calcMode="discrete" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    b.append(f'<rect x="{ex}" y="{H - 28}" width="{ew}" height="28" fill="{AMB}"/>')
    b.append(T(ex + 14, H - 10, "NORMAL", size=11.5, fill=K0, weight=600, ls=1) + T(ex + 96, H - 10, "strata-index · HNSW neighbour-selection heuristic", size=11.5, fill=K0))
    b.append(T(ex + ew - 14, H - 10, "rust · utf-8 · LF", size=11.5, fill=K0, anchor="end"))
    fx = ew
    b.append(f'<line x1="{fx}" x2="{fx}" y1="36" y2="{H}" stroke="{GRID2}"/>')
    b.append(T(fx + 22, 70, "COMMIT FEED", size=12, fill=AMB, ls=2.5, weight=600))
    b.append(f'<circle cx="{fx + 152}" cy="66" r="4" fill="{UP}"/><circle cx="{fx + 152}" cy="66" r="4" fill="none" stroke="{UP}">'
             f'<animate attributeName="r" values="4;14" dur="1.4s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.4s" repeatCount="indefinite"/></circle>')
    b.append(T(fx + 166, 70, "LIVE", size=11, fill=UP, ls=2))
    b.append(f'<defs><clipPath id="fd"><rect x="{fx}" y="88" width="{W - fx}" height="{H - 96}"/></clipPath>'
             f'<linearGradient id="fdm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{K0}"/><stop offset=".14" stop-color="{K0}" stop-opacity="0"/><stop offset=".86" stop-color="{K0}" stop-opacity="0"/><stop offset="1" stop-color="{K0}"/></linearGradient></defs>')
    rows = []
    for k in range(2):
        for j, f in enumerate(feed):
            y = 116 + (k * len(feed) + j) * 60
            msg = f["msg"][:44] + ("…" if len(f["msg"]) > 44 else "")
            rows.append(T(fx + 22, y, f["sha"], size=12, fill=AMB, weight=600) + T(fx + 94, y, f["repo"][:16], size=12, fill=BLU)
                        + T(W - 20, y, dt.date.fromisoformat(f["date"]).strftime("%d %b").upper(), size=11, fill=GRY2, anchor="end")
                        + T(fx + 22, y + 22, msg, size=12, fill=WHT))
    b.append(f'<g clip-path="url(#fd)"><g class="feed">{"".join(rows)}</g></g>')
    b.append(f'<rect x="{fx + 1}" y="88" width="{W - fx - 2}" height="{H - 96}" fill="url(#fdm)"/>')
    b.append(frame(W, H))
    return svg(W, H, "".join(b), css, fonts=MONO, title="Live build: real Strata source typed out, with a feed of recent commits")


# ═════════════════════════════════════════════════════════════════════════════
# 10. MARQUEE (dual direction)
# ═════════════════════════════════════════════════════════════════════════════
def marquee(d) -> str:
    W, H = 1280, 200
    row1 = ["Rust", "C++", "Python", "Kotlin", "TypeScript", "C", "Dart"]
    row2 = ["RAFT", "HNSW", "DISKANN", "TLA+", "SQLCIPHER", "ZERO TRUST", "SHAP", "PYBIND11", "SGP4", "ON-DEVICE LLMS", "B+ TREES", "LRU BUFFER POOLS", "GRAPH ML"]
    css = """
    @keyframes L{from{transform:translateX(0)}to{transform:translateX(-50%)}}
    @keyframes R{from{transform:translateX(-50%)}to{transform:translateX(0)}}
    .L{animation:L 30s linear infinite}.R{animation:R 40s linear infinite}
    """

    def row(items, y, cls, size, gap, star, fills, k_w):
        x, parts = 0, []
        for _ in range(2):
            for k, it in enumerate(items):
                parts.append(T(x, y, it, cls=cls, size=size, fill=fills[k % len(fills)], ls=(-1 if cls.startswith("s") else 2)))
                x += len(it) * size * k_w + gap
                parts.append(T(x - gap / 2, y - size * 0.28, star, size=size * 0.42, fill=AMB, anchor="middle"))
        return "".join(parts)

    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{K0}"/>',
         f'<defs><linearGradient id="ef" x1="0" x2="1"><stop offset="0" stop-color="{K0}"/><stop offset=".08" stop-color="{K0}" stop-opacity="0"/><stop offset=".92" stop-color="{K0}" stop-opacity="0"/><stop offset="1" stop-color="{K0}"/></linearGradient>'
         f'<clipPath id="mq"><rect width="{W}" height="{H}" rx="10"/></clipPath></defs><g clip-path="url(#mq)">',
         f'<g class="L">{row(row1 * 2, 98, "s i", 78, 70, "✦", [WHT, AMB], 0.42)}</g>',
         f'<line x1="0" x2="{W}" y1="126" y2="126" stroke="{GRID2}"/>',
         f'<g class="R">{row(row2, 168, "m", 20, 56, "◆", [GRY, WHT], 0.62)}</g>',
         f'<rect width="{W}" height="{H}" fill="url(#ef)"/></g>', frame(W, H)]
    return svg(W, H, "".join(b), css, title="Languages and techniques")


# ═════════════════════════════════════════════════════════════════════════════
def main():
    d = fetch_data()
    OUT.mkdir(exist_ok=True)
    (OUT / "rows").mkdir(exist_ok=True)
    (OUT / "terminal.svg").write_text(terminal(d))
    (OUT / "holdings.svg").write_text(holdings_head(d))
    by_repo = {h["repo"]: h for h in d["holdings"]}
    for i, meta in enumerate(HOLDINGS):
        if meta[1] in by_repo:
            (OUT / "rows" / f"{meta[0].lower()}.svg").write_text(holdings_row(i, meta, by_repo[meta[1]]))
    (OUT / "memo.svg").write_text(memo(d))
    (OUT / "allocation.svg").write_text(allocation(d))
    (OUT / "skyline.svg").write_text(skyline(d))
    (OUT / "livebuild.svg").write_text(livebuild(d))
    (OUT / "marquee.svg").write_text(marquee(d))
    (OUT / "tombs").mkdir(exist_ok=True)
    for p_ in (OUT / "tombs").glob("*.svg"):
        p_.unlink()
    for i, t in enumerate(TOMBS):
        repo = next((m[1] for m in HOLDINGS if m[0] == t[0]), t[1])
        (OUT / "tombs" / f"{t[0].lower()}.svg").write_text(tombstone(i, t, by_repo.get(repo)))
    (OUT / "footer.svg").write_text(footer(d))
    print(json.dumps({p.relative_to(OUT).as_posix(): p.stat().st_size for p in sorted(OUT.rglob("*.svg"))}, indent=1))


if __name__ == "__main__":
    main()
