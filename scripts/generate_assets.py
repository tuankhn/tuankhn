#!/usr/bin/env python3
"""
Profile Telemetry SVG Generator for @tuankhn (Nguyen Tuan Khang).
Zero external dependencies; generates dual-theme (dark & light) adaptive SVGs
from live GitHub public metrics.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("GITHUB_USERNAME", "tuankhn")
ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#0D1017",
        "surface": "#141923",
        "elevated": "#1A202D",
        "grid": "#1F2636",
        "border": "#2A3346",
        "border_strong": "#3B4761",
        "text": "#F3F4F6",
        "text_sub": "#A4AEBE",
        "text_muted": "#6E788C",
        "terracotta": "#DF8263",
        "terracotta_soft": "#34221C",
        "cobalt": "#63A4FF",
        "cobalt_soft": "#192840",
        "emerald": "#56D39A",
        "emerald_soft": "#153226",
        "amber": "#F0B95B",
    },
    "light": {
        "bg": "#FAF9F5",
        "surface": "#FFFFFF",
        "elevated": "#F3F1E9",
        "grid": "#EAE7DC",
        "border": "#DEDAD0",
        "border_strong": "#C7C2B4",
        "text": "#141413",
        "text_sub": "#52514D",
        "text_muted": "#7C7970",
        "terracotta": "#C6613F",
        "terracotta_soft": "#F8E8E2",
        "cobalt": "#2563EB",
        "cobalt_soft": "#E8F0FE",
        "emerald": "#237A50",
        "emerald_soft": "#E5F4EC",
        "amber": "#B45309",
    },
}

SANS = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
SERIF = 'Georgia, "Times New Roman", serif'
MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, monospace'


def fetch_json(url: str, token: str = "") -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-telemetry",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=12) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect_metrics(username: str) -> dict[str, Any]:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    metrics = {
        "name": "Nguyen Tuan Khang",
        "login": username,
        "public_repos": 254,
        "python_repos": 135,
        "ts_js_repos": 3,
        "stars": 1,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
    }
    try:
        user = fetch_json(f"https://api.github.com/users/{username}", token)
        if user.get("name"):
            metrics["name"] = str(user["name"])
        if isinstance(user.get("public_repos"), int):
            metrics["public_repos"] = user["public_repos"]

        repos: list[dict[str, Any]] = []
        for page in range(1, 5):
            batch = fetch_json(
                f"https://api.github.com/users/{username}/repos?per_page=100&type=owner&page={page}",
                token,
            )
            if not isinstance(batch, list) or not batch:
                break
            repos.extend(batch)
            if len(batch) < 100:
                break

        if repos:
            owned = [r for r in repos if not r.get("fork")]
            metrics["public_repos"] = max(metrics["public_repos"], len(owned))
            metrics["python_repos"] = sum(1 for r in owned if r.get("language") == "Python")
            metrics["ts_js_repos"] = sum(
                1 for r in owned if r.get("language") in {"TypeScript", "JavaScript", "HTML"}
            )
            metrics["stars"] = sum(int(r.get("stargazers_count") or 0) for r in owned)
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as exc:
        print(f"[telemetry] Using cached fallback metrics ({exc})")

    return metrics


def render_hero_svg(theme_name: str, m: dict[str, Any]) -> str:
    c = THEMES[theme_name]
    esc_name = html.escape(m["name"])
    repo_count = m["public_repos"]
    py_count = m["python_repos"]
    updated = html.escape(m["updated_utc"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="348" viewBox="0 0 920 348" fill="none" role="img" aria-label="Nguyen Tuan Khang - Data Engineer, AI Engineer, DSAI">
  <style>
    .pulse {{ animation: pulseDot 2.4s ease-in-out infinite; }}
    .dash-flow {{ stroke-dasharray: 5 5; animation: dashMove 18s linear infinite; }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes dashMove {{
      to {{ stroke-dashoffset: -120; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .pulse, .dash-flow {{ animation: none; }}
    }}
  </style>
  <defs>
    <pattern id="grid-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" stroke="{c['grid']}" stroke-width="0.8"/>
    </pattern>
    <linearGradient id="accentGrad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{c['terracotta']}"/>
      <stop offset="50%" stop-color="{c['cobalt']}"/>
      <stop offset="100%" stop-color="{c['emerald']}"/>
    </linearGradient>
    <linearGradient id="curveFill-{theme_name}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{c['emerald']}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{c['emerald']}" stop-opacity="0.0"/>
    </linearGradient>
  </defs>

  <!-- Outer Frame -->
  <rect x="1" y="1" width="918" height="346" rx="16" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1.5"/>
  <rect x="1" y="1" width="918" height="346" rx="16" fill="url(#grid-{theme_name})" opacity="0.65"/>

  <!-- Top Spectrum Accent Hairline -->
  <rect x="28" y="1" width="864" height="2.5" rx="1.25" fill="url(#accentGrad-{theme_name})"/>

  <!-- Corner Calibration Marks -->
  <path d="M 16 12 V 20 M 12 16 H 20" stroke="{c['border_strong']}" stroke-width="1.2"/>
  <path d="M 904 12 V 20 M 900 16 H 908" stroke="{c['border_strong']}" stroke-width="1.2"/>
  <path d="M 16 328 V 336 M 12 332 H 20" stroke="{c['border_strong']}" stroke-width="1.2"/>
  <path d="M 904 328 V 336 M 900 332 H 908" stroke="{c['border_strong']}" stroke-width="1.2"/>

  <!-- Top Telemetry Header -->
  <circle cx="42" cy="36" r="4.5" fill="{c['emerald']}" class="pulse"/>
  <text x="55" y="40" fill="{c['text_muted']}" font-family='{MONO}' font-size="11" font-weight="600" letter-spacing="0.8">SYSTEMS ONLINE · HO CHI MINH CITY (UTC+7) · KS25-CNTT6</text>

  <rect x="708" y="24" width="184" height="23" rx="11.5" fill="{c['emerald_soft']}" stroke="{c['emerald']}" stroke-opacity="0.45"/>
  <text x="800" y="39" text-anchor="middle" fill="{c['emerald']}" font-family='{MONO}' font-size="10.5" font-weight="700" letter-spacing="0.5">OPEN TO DE / AI / DSAI</text>

  <!-- Left Identity Column -->
  <g transform="translate(38, 66)">
    <!-- Geometric Monogram Emblem -->
    <rect x="0" y="2" width="40" height="40" rx="10" fill="{c['surface']}" stroke="{c['border_strong']}" stroke-width="1.2"/>
    <circle cx="13" cy="14" r="3" fill="{c['terracotta']}"/>
    <circle cx="27" cy="14" r="3" fill="{c['cobalt']}"/>
    <circle cx="20" cy="29" r="3" fill="{c['emerald']}"/>
    <path d="M 13 14 L 27 14 L 20 29 Z" stroke="{c['text_muted']}" stroke-width="1.2" fill="none"/>

    <text x="54" y="26" fill="{c['text']}" font-family='{SERIF}' font-size="30" font-weight="700">{esc_name}</text>
    <text x="55" y="45" fill="{c['terracotta']}" font-family='{MONO}' font-size="12.5" font-weight="600">@tuankhn  ·  Data Engineer  ·  AI Engineer  ·  DSAI</text>
  </g>

  <!-- Mission Statement -->
  <text x="38" y="147" fill="{c['text_sub']}" font-family='{SANS}' font-size="14.5">
    Architecting fault-tolerant data pipelines, FastAPI backends,
  </text>
  <text x="38" y="168" fill="{c['text_sub']}" font-family='{SANS}' font-size="14.5">
    and self-verifying LLM agent systems in Python &amp; TypeScript.
  </text>

  <!-- Track Chips Row -->
  <g transform="translate(38, 188)">
    <rect x="0" y="0" width="128" height="26" rx="6" fill="{c['terracotta_soft']}" stroke="{c['terracotta']}" stroke-opacity="0.5"/>
    <text x="64" y="17" text-anchor="middle" fill="{c['terracotta']}" font-family='{MONO}' font-size="11" font-weight="700">ETL &amp; PIPELINES</text>

    <rect x="138" y="0" width="134" height="26" rx="6" fill="{c['cobalt_soft']}" stroke="{c['cobalt']}" stroke-opacity="0.5"/>
    <text x="205" y="17" text-anchor="middle" fill="{c['cobalt']}" font-family='{MONO}' font-size="11" font-weight="700">APPLIED ML / DSAI</text>

    <rect x="282" y="0" width="150" height="26" rx="6" fill="{c['emerald_soft']}" stroke="{c['emerald']}" stroke-opacity="0.5"/>
    <text x="357" y="17" text-anchor="middle" fill="{c['emerald']}" font-family='{MONO}' font-size="11" font-weight="700">LLM AGENTS &amp; EVALS</text>
  </g>

  <!-- Bottom Left KPI Strip (3 Real Verified Cards) -->
  <g transform="translate(38, 236)">
    <rect x="0" y="0" width="136" height="66" rx="10" fill="{c['surface']}" stroke="{c['border']}"/>
    <text x="14" y="25" fill="{c['text']}" font-family='{MONO}' font-size="22" font-weight="700">{repo_count}</text>
    <text x="14" y="42" fill="{c['text_muted']}" font-family='{MONO}' font-size="10.5" font-weight="600">PUBLIC REPOS</text>
    <text x="14" y="56" fill="{c['terracotta']}" font-family='{MONO}' font-size="9.5">ACTIVE SHIP LOG</text>

    <rect x="148" y="0" width="136" height="66" rx="10" fill="{c['surface']}" stroke="{c['border']}"/>
    <text x="162" y="25" fill="{c['text']}" font-family='{MONO}' font-size="22" font-weight="700">{py_count}+</text>
    <text x="162" y="42" fill="{c['text_muted']}" font-family='{MONO}' font-size="10.5" font-weight="600">PYTHON MODULES</text>
    <text x="162" y="56" fill="{c['cobalt']}" font-family='{MONO}' font-size="9.5">DSA · API · DATA</text>

    <rect x="296" y="0" width="136" height="66" rx="10" fill="{c['surface']}" stroke="{c['border']}"/>
    <text x="310" y="25" fill="{c['text']}" font-family='{MONO}' font-size="22" font-weight="700">2-PASS</text>
    <text x="310" y="42" fill="{c['text_muted']}" font-family='{MONO}' font-size="10.5" font-weight="600">AI VERIFICATION</text>
    <text x="310" y="56" fill="{c['emerald']}" font-family='{MONO}' font-size="9.5">TRACE + AUDIT</text>
  </g>

  <!-- Right Column: Live Data-to-AI Telemetry DAG Console -->
  <g transform="translate(504, 66)">
    <rect x="0" y="0" width="388" height="236" rx="12" fill="{c['surface']}" stroke="{c['border_strong']}"/>
    <!-- Console Header -->
    <rect x="0" y="0" width="388" height="30" rx="12" fill="{c['elevated']}"/>
    <rect x="0" y="18" width="388" height="12" fill="{c['elevated']}"/>
    <line x1="0" y1="30" x2="388" y2="30" stroke="{c['border']}"/>
    <circle cx="16" cy="15" r="4" fill="{c['terracotta']}"/>
    <circle cx="30" cy="15" r="4" fill="{c['amber']}"/>
    <circle cx="44" cy="15" r="4" fill="{c['emerald']}"/>
    <text x="64" y="19" fill="{c['text_sub']}" font-family='{MONO}' font-size="10.5" font-weight="600">STREAM // DATA -&gt; EMBED -&gt; AGENT</text>

    <!-- DAG Paths (01 -> 02 -> 03 -> 04 closed telemetry loop) -->
    <path d="M 146 74 C 170 74, 184 74, 208 74" stroke="{c['border_strong']}" stroke-width="1.6" fill="none"/>
    <path d="M 340 74 C 368 74, 368 128, 340 128" stroke="{c['border_strong']}" stroke-width="1.6" fill="none"/>
    <path d="M 208 128 C 184 128, 170 128, 146 128" stroke="{c['border_strong']}" stroke-width="1.6" fill="none"/>
    <path d="M 146 74 C 170 74, 184 74, 208 74" stroke="{c['terracotta']}" stroke-opacity="0.55" stroke-width="1.5" class="dash-flow" fill="none"/>
    <path d="M 340 74 C 368 74, 368 128, 340 128" stroke="{c['cobalt']}" stroke-opacity="0.55" stroke-width="1.5" class="dash-flow" fill="none"/>
    <path d="M 208 128 C 184 128, 170 128, 146 128" stroke="{c['emerald']}" stroke-opacity="0.55" stroke-width="1.5" class="dash-flow" fill="none"/>

    <!-- Animated Signal Packets (opacity=0 at rest avoids static (0,0) dot; fades smoothly along path in browsers) -->
    <circle r="3.2" fill="{c['terracotta']}" opacity="0">
      <animateMotion dur="2.2s" begin="-0.5s" repeatCount="indefinite" path="M 146 74 C 170 74, 184 74, 208 74"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.12;0.88;1" dur="2.2s" begin="-0.5s" repeatCount="indefinite"/>
    </circle>
    <circle r="3.2" fill="{c['cobalt']}" opacity="0">
      <animateMotion dur="2.2s" begin="-1.1s" repeatCount="indefinite" path="M 340 74 C 368 74, 368 128, 340 128"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.12;0.88;1" dur="2.2s" begin="-1.1s" repeatCount="indefinite"/>
    </circle>
    <circle r="3.2" fill="{c['emerald']}" opacity="0">
      <animateMotion dur="2.2s" begin="-1.6s" repeatCount="indefinite" path="M 208 128 C 184 128, 170 128, 146 128"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.12;0.88;1" dur="2.2s" begin="-1.6s" repeatCount="indefinite"/>
    </circle>

    <!-- Node 01: INGEST -->
    <rect x="18" y="52" width="128" height="44" rx="8" fill="{c['elevated']}" stroke="{c['terracotta']}" stroke-opacity="0.78"/>
    <circle cx="146" cy="74" r="2.6" fill="{c['terracotta']}"/>
    <text x="29" y="70" fill="{c['terracotta']}" font-family='{MONO}' font-size="10" font-weight="700">01 · INGEST</text>
    <text x="29" y="86" fill="{c['text_sub']}" font-family='{MONO}' font-size="9.5">SQL · API · Raw</text>

    <!-- Node 02: TRANSFORM -->
    <rect x="208" y="52" width="132" height="44" rx="8" fill="{c['elevated']}" stroke="{c['cobalt']}" stroke-opacity="0.78"/>
    <circle cx="208" cy="74" r="2.6" fill="{c['cobalt']}"/>
    <circle cx="340" cy="74" r="2.6" fill="{c['cobalt']}"/>
    <text x="219" y="70" fill="{c['cobalt']}" font-family='{MONO}' font-size="10" font-weight="700">02 · TRANSFORM</text>
    <text x="219" y="86" fill="{c['text_sub']}" font-family='{MONO}' font-size="9.5">ETL · Features</text>

    <!-- Node 03: REASON -->
    <rect x="208" y="106" width="132" height="44" rx="8" fill="{c['elevated']}" stroke="{c['cobalt']}" stroke-opacity="0.78"/>
    <circle cx="340" cy="128" r="2.6" fill="{c['cobalt']}"/>
    <circle cx="208" cy="128" r="2.6" fill="{c['cobalt']}"/>
    <text x="219" y="124" fill="{c['cobalt']}" font-family='{MONO}' font-size="10" font-weight="700">03 · REASON</text>
    <text x="219" y="140" fill="{c['text_sub']}" font-family='{MONO}' font-size="9.5">Gemini · Groq</text>

    <!-- Node 04: EVALUATE -->
    <rect x="18" y="106" width="128" height="44" rx="8" fill="{c['elevated']}" stroke="{c['emerald']}" stroke-opacity="0.78"/>
    <circle cx="146" cy="128" r="2.6" fill="{c['emerald']}"/>
    <text x="29" y="124" fill="{c['emerald']}" font-family='{MONO}' font-size="10" font-weight="700">04 · EVALUATE</text>
    <text x="29" y="140" fill="{c['text_sub']}" font-family='{MONO}' font-size="9.5">2-Pass Audit</text>

    <!-- Throughput / Eval Convergence Mini-Chart -->
    <rect x="18" y="164" width="352" height="56" rx="8" fill="{c['bg']}" stroke="{c['border']}"/>
    <text x="28" y="180" fill="{c['text_muted']}" font-family='{MONO}' font-size="9.5">EVAL PRECISION / HEDGED FAILOVER</text>
    <text x="358" y="180" text-anchor="end" fill="{c['emerald']}" font-family='{MONO}' font-size="9.5" font-weight="700">LATENCY &lt; 5s GUARD</text>
    <path d="M 28 212 C 66 210, 92 199, 130 202 C 168 205, 198 190, 236 192 C 274 194, 308 184, 356 184 L 356 214 L 28 214 Z" fill="url(#curveFill-{theme_name})"/>
    <path d="M 28 212 C 66 210, 92 199, 130 202 C 168 205, 198 190, 236 192 C 274 194, 308 184, 356 184" stroke="{c['emerald']}" stroke-width="1.8" fill="none"/>
    <circle cx="356" cy="184" r="3" fill="{c['emerald']}" class="pulse"/>
  </g>

  <!-- Bottom Status Footnote -->
  <text x="38" y="328" fill="{c['text_muted']}" font-family='{MONO}' font-size="10">BUILD TARGETS: DATA PIPELINES · MACHINE LEARNING · MULTI-AGENT LLM TOOLS</text>
  <text x="890" y="328" text-anchor="end" fill="{c['text_muted']}" font-family='{MONO}' font-size="10">SYNCED {updated}</text>
</svg>
'''


def render_tracks_svg(theme_name: str) -> str:
    c = THEMES[theme_name]
    cards = [
        {
            "x": 16,
            "num": "01 / DATA ENGINEERING",
            "title": "Pipelines &amp; Storage",
            "accent": c["terracotta"],
            "soft": c["terracotta_soft"],
            "chips": [("Python", 58), ("SQL", 42), ("MySQL", 54), ("FastAPI", 62)],
            "lines": [
                "• Schema design &amp; relational modeling",
                "• Automated ingestion &amp; data cleaning",
                "• REST APIs, CLI tools &amp; workflow ETL",
            ],
            "progress": 0.78,
            "stage": "STAGE: BUILDING &amp; SHIPPING",
        },
        {
            "x": 316,
            "num": "02 / DSAI &amp; APPLIED ML",
            "title": "Algorithms &amp; Modeling",
            "accent": c["cobalt"],
            "soft": c["cobalt_soft"],
            "chips": [("DSA", 42), ("NumPy", 54), ("Pandas", 58), ("Analytics", 72)],
            "lines": [
                "• Data structures &amp; complexity tuning",
                "• Exploratory analysis &amp; validation",
                "• Feature pipelines &amp; metric evals",
            ],
            "progress": 0.72,
            "stage": "STAGE: CORE FOUNDATIONS",
        },
        {
            "x": 616,
            "num": "03 / AI ENGINEERING",
            "title": "LLM Agents &amp; Systems",
            "accent": c["emerald"],
            "soft": c["emerald_soft"],
            "chips": [("Gemini", 58), ("Groq", 46), ("RAG", 42), ("TypeScript", 76)],
            "lines": [
                "• Multi-key routing &amp; 5s hedged racing",
                "• 2-Pass Trace &amp; Audit verification",
                "• Shadow DOM &amp; browser automation",
            ],
            "progress": 0.84,
            "stage": "STAGE: PRODUCTION AGENTS",
        },
    ]

    card_blocks: list[str] = []
    for card in cards:
        x = card["x"]
        acc = card["accent"]
        soft = card["soft"]

        chip_svg: list[str] = []
        cx = x + 20
        for label, w in card["chips"]:
            chip_svg.append(
                f'<rect x="{cx}" y="94" width="{w}" height="22" rx="5" fill="{soft}" stroke="{acc}" stroke-opacity="0.38"/>'
                f'<text x="{cx + w / 2:.1f}" y="109" text-anchor="middle" fill="{acc}" font-family=\'{MONO}\' font-size="10.5" font-weight="700">{label}</text>'
            )
            cx += w + 8

        line_svg: list[str] = []
        ly = 144
        for text_line in card["lines"]:
            line_svg.append(
                f'<text x="{x + 20}" y="{ly}" fill="{c["text_sub"]}" font-family=\'{SANS}\' font-size="12.5">{text_line}</text>'
            )
            ly += 22

        bar_w = 248
        fill_w = round(bar_w * card["progress"])
        card_blocks.append(f'''  <g>
    <rect x="{x}" y="8" width="288" height="248" rx="12" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1.3"/>
    <rect x="{x}" y="8" width="288" height="3.5" rx="1.75" fill="{acc}"/>
    <text x="{x + 20}" y="38" fill="{acc}" font-family='{MONO}' font-size="10.5" font-weight="700" letter-spacing="0.6">{card['num']}</text>
    <text x="{x + 20}" y="66" fill="{c['text']}" font-family='{SANS}' font-size="19" font-weight="700">{card['title']}</text>
    <line x1="{x + 20}" y1="78" x2="{x + 268}" y2="78" stroke="{c['border']}"/>
    {''.join(chip_svg)}
    {''.join(line_svg)}
    <text x="{x + 20}" y="220" fill="{c['text_muted']}" font-family='{MONO}' font-size="9.5" font-weight="600">{card['stage']}</text>
    <rect x="{x + 20}" y="228" width="{bar_w}" height="6" rx="3" fill="{c['elevated']}"/>
    <rect x="{x + 20}" y="228" width="{fill_w}" height="6" rx="3" fill="{acc}"/>
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="264" viewBox="0 0 920 264" fill="none" role="img" aria-label="Three-Pillar Engineering Focus: Data Engineering, DSAI, AI Engineering">
{chr(10).join(card_blocks)}
</svg>
'''


def render_terminal_svg(theme_name: str) -> str:
    c = THEMES[theme_name]
    rows = [
        (26, 54, c["text_muted"], "# tuankhn/manifest.py — runtime profile specification"),
        (26, 76, c["cobalt"], "from dataclasses import dataclass, field"),
        (26, 100, c["terracotta"], "@dataclass(frozen=True)"),
        (26, 120, c["text"], "class EngineerProfile:"),
        (54, 140, c["text_sub"], 'handle: str = "@tuankhn"  # Nguyen Tuan Khang · HCM City'),
        (54, 160, c["text_sub"], 'tracks: tuple[str, ...] = ("Data Engineer", "AI Engineer", "DSAI")'),
        (54, 180, c["text_sub"], 'core_stack: list[str] = field(default_factory=lambda: ["Python", "SQL", "FastAPI", "LLM Evals"])'),
        (54, 200, c["emerald"], 'principle: str = "Measure latency, verify reasoning, ship reliable systems."'),
    ]
    row_svg = "\n".join(
        f'  <text x="{x}" y="{y}" fill="{color}" font-family=\'{MONO}\' font-size="11.5">{html.escape(txt)}</text>'
        for x, y, color, txt in rows
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="244" viewBox="0 0 920 244" fill="none" role="img" aria-label="Engineer Profile Manifest Code Snippet">
  <style>
    .cursor {{ animation: blink 1.1s steps(1, end) infinite; }}
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .cursor {{ animation: none; }} }}
  </style>
  <rect x="1" y="1" width="918" height="242" rx="12" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1.3"/>
  <rect x="1" y="1" width="918" height="30" rx="12" fill="{c['elevated']}"/>
  <rect x="1" y="19" width="918" height="12" fill="{c['elevated']}"/>
  <line x1="1" y1="31" x2="919" y2="31" stroke="{c['border']}"/>
  <circle cx="18" cy="16" r="4.5" fill="{c['terracotta']}"/>
  <circle cx="34" cy="16" r="4.5" fill="{c['amber']}"/>
  <circle cx="50" cy="16" r="4.5" fill="{c['emerald']}"/>
  <text x="460" y="20" text-anchor="middle" fill="{c['text_muted']}" font-family='{MONO}' font-size="11" font-weight="600">tuankhn@workstation: ~/manifest.py</text>
{row_svg}
  <text x="26" y="224" fill="{c['terracotta']}" font-family='{MONO}' font-size="11.5" font-weight="700">$&gt; python3 -m tuankhn.pipeline --verify</text>
  <rect x="302" y="213" width="7" height="13" rx="1" fill="{c['terracotta']}" class="cursor"/>
</svg>
'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    metrics = collect_metrics(USERNAME)
    print(f"[telemetry] Collected metrics for @{USERNAME}: {json.dumps(metrics)}")

    for theme in ("dark", "light"):
        (ASSETS_DIR / f"hero-{theme}.svg").write_text(render_hero_svg(theme, metrics), encoding="utf-8")
        (ASSETS_DIR / f"tracks-{theme}.svg").write_text(render_tracks_svg(theme), encoding="utf-8")
        (ASSETS_DIR / f"terminal-{theme}.svg").write_text(render_terminal_svg(theme), encoding="utf-8")

    print(f"[telemetry] Generated 6 dual-theme SVGs in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
