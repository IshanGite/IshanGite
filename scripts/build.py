#!/usr/bin/env python3
"""Data and drawing helpers for the profile images. `art.py` does the drawing.

Fonts (Instrument Sans and IBM Plex Mono, both OFL) are cut down to the letters each
image uses and embedded in it.
"""
from __future__ import annotations

import base64
import datetime as dt
import io
import json
import os
import re
import time
import urllib.error
import urllib.request
from html import escape, unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"
OUT = ROOT / "assets"
DATA = ROOT / "scripts" / "data.json"
USER = "IshanGite"

NOT_LANGS = {"HTML", "CSS", "SCSS", "Makefile", "CMake", "Dockerfile", "Shell", "Batchfile", "PowerShell",
             "Jupyter Notebook", "M4", "Vim Script", "Procfile", "Roff", "TeX", "ShaderLab", "HLSL", "GLSL"}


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
    langs_count: dict[str, int] = {}
    for r in repos:
        if r["fork"] or r["name"] == USER:
            continue
        lb = gh(r["languages_url"], token) or {}
        total = sum(lb.values()) or 1
        for k, v in lb.items():
            if k not in NOT_LANGS and v / total >= 0.05:
                langs_count[k] = langs_count.get(k, 0) + 1

    feed = []
    for r in sorted((r for r in repos if not r["fork"] and r["name"] not in (USER, "til")), key=lambda r: r["pushed_at"], reverse=True)[:8]:
        kept = 0
        for c in gh(f"/repos/{USER}/{r['name']}/commits?per_page=10", token) or []:
            if (c.get("author") or {}).get("login") != USER or kept == 2:
                continue
            kept += 1
            feed.append({"repo": r["name"], "sha": c["sha"][:7], "date": c["commit"]["author"]["date"][:10],
                         "msg": c["commit"]["message"].splitlines()[0][:120]})
    feed.sort(key=lambda f: f["date"], reverse=True)

    data = {
        "feed": feed[:9],
        "created": u["createdAt"][:10],
        "repos": u["repositories"]["totalCount"],
        "followers": u["followers"]["totalCount"],
        "contributions": u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "days": [[d["date"], d["contributionCount"]] for d in days],
        "languages": dict(sorted(langs_count.items(), key=lambda kv: -kv[1])),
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


FONT_FILES = {
    ("A", 500): "instrument-sans-latin-500-normal.woff2",
    ("M", 400): "ibm-plex-mono-latin-400-normal.woff2",
}


def font_face(family: str, weight: int, chars: str) -> str:
    raw = (FONTS / FONT_FILES[(family, weight)]).read_bytes()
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
    return f"@font-face{{font-family:{family};font-weight:{weight};src:url(data:font/woff2;base64,{b64}) format('woff2')}}"


def svg(w, h, body, css="", title=""):
    text = unescape("".join(re.findall(r">([^<>]+)<", body)))
    faces = "".join(font_face(f, wgt, text) for f, wgt in FONT_FILES if f != "M" or 'class="m"' in body)
    base = """
    text{font-family:A,'Instrument Sans','Helvetica Neue',Arial,sans-serif;font-weight:500}
    .m{font-family:M,'IBM Plex Mono',ui-monospace,Menlo,Consolas,monospace;font-weight:400}
    @media (prefers-reduced-motion: reduce){*{animation:none!important}}
    """
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
            f"<title>{escape(title)}</title><style>{faces}{base}{css}</style>{body}</svg>")
