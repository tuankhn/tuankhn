#!/usr/bin/env python3
"""
Cinematic Editorial Profile SVG Generator for @tuankhn (Nguyen Tuan Khang).
Focus: Data Engineering & AI Engineering.
Zero external dependencies; generates dual-theme (dark & light) adaptive SVGs.
"""

from __future__ import annotations

import math
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#0B0E14",
        "surface": "#111620",
        "elevated": "#161D2A",
        "grid": "#182030",
        "border": "#222B3C",
        "border_strong": "#32405A",
        "text": "#F4F2EC",
        "text_sub": "#9AA5B8",
        "text_muted": "#5E6B82",
        "copper": "#E5855E",
        "gold": "#F2B66D",
        "copper_soft": "#2B1C18",
        "cyan": "#58B9F7",
        "mint": "#67E2B8",
        "cyan_soft": "#132638",
    },
    "light": {
        "bg": "#FAF8F4",
        "surface": "#FFFFFF",
        "elevated": "#F2EFE8",
        "grid": "#ECE8DF",
        "border": "#E0DBD0",
        "border_strong": "#C8C1B2",
        "text": "#151514",
        "text_sub": "#54534E",
        "text_muted": "#858279",
        "copper": "#C65D38",
        "gold": "#D97706",
        "copper_soft": "#FBECE6",
        "cyan": "#0284C7",
        "mint": "#0D9488",
        "cyan_soft": "#E6F4FE",
    },
}

SANS = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
SERIF = 'Georgia, "Times New Roman", serif'
MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, monospace'


def build_degree_ticks(cx: float, cy: float, radius: float, color: str) -> str:
    lines: list[str] = []
    for deg in range(0, 360, 15):
        rad = math.radians(deg)
        inner = radius - (7 if deg % 45 == 0 else 3.5)
        x1 = cx + inner * math.cos(rad)
        y1 = cy + inner * math.sin(rad)
        x2 = cx + radius * math.cos(rad)
        y2 = cy + radius * math.sin(rad)
        op = "0.65" if deg % 45 == 0 else "0.28"
        lines.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="1.1"/>'
        )
    return "\n      ".join(lines)


def render_hero_svg(theme_name: str) -> str:
    c = THEMES[theme_name]
    cx, cy = 716, 194
    ticks = build_degree_ticks(cx, cy, 138, c["border_strong"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="388" viewBox="0 0 920 388" fill="none" role="img" aria-label="Nguyen Tuan Khang — Data Engineering &amp; AI Engineering">
  <style>
    .pulse {{ animation: softPulse 2.8s ease-in-out infinite; }}
    .flow {{ stroke-dasharray: 4 6; animation: streamDash 16s linear infinite; }}
    @keyframes softPulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes streamDash {{
      to {{ stroke-dashoffset: -160; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .pulse, .flow {{ animation: none; }}
    }}
  </style>
  <defs>
    <pattern id="bgGrid-{theme_name}" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" stroke="{c['grid']}" stroke-width="0.75"/>
    </pattern>
    <linearGradient id="headlineGrad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{c['copper']}"/>
      <stop offset="55%" stop-color="{c['gold']}"/>
      <stop offset="100%" stop-color="{c['cyan']}"/>
    </linearGradient>
    <linearGradient id="ruleGrad-{theme_name}" gradientUnits="userSpaceOnUse" x1="46" y1="202" x2="466" y2="202">
      <stop offset="0%" stop-color="{c['copper']}" stop-opacity="0.85"/>
      <stop offset="55%" stop-color="{c['border_strong']}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{c['border']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="coreGlow-{theme_name}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{c['copper']}" stop-opacity="0.22"/>
      <stop offset="52%" stop-color="{c['cyan']}" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="{c['bg']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="streamCopper-{theme_name}" gradientUnits="userSpaceOnUse" x1="488" y1="194" x2="{cx}" y2="194">
      <stop offset="0%" stop-color="{c['copper']}" stop-opacity="0.05"/>
      <stop offset="50%" stop-color="{c['copper']}" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="{c['gold']}" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="streamCyan-{theme_name}" gradientUnits="userSpaceOnUse" x1="472" y1="194" x2="{cx}" y2="194">
      <stop offset="0%" stop-color="{c['cyan']}" stop-opacity="0.05"/>
      <stop offset="50%" stop-color="{c['cyan']}" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="{c['mint']}" stop-opacity="0.95"/>
    </linearGradient>
  </defs>

  <!-- Canvas & Architectural Grid -->
  <rect x="1" y="1" width="918" height="386" rx="18" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1.4"/>
  <rect x="1" y="1" width="918" height="386" rx="18" fill="url(#bgGrid-{theme_name})" opacity="0.65"/>

  <!-- Subtle Corner Crosshairs -->
  <path d="M 20 14 V 24 M 15 19 H 25" stroke="{c['border_strong']}" stroke-width="1.1"/>
  <path d="M 900 14 V 24 M 895 19 H 905" stroke="{c['border_strong']}" stroke-width="1.1"/>
  <path d="M 20 364 V 374 M 15 369 H 25" stroke="{c['border_strong']}" stroke-width="1.1"/>
  <path d="M 900 364 V 374 M 895 369 H 905" stroke="{c['border_strong']}" stroke-width="1.1"/>

  <!-- Right Generative Orbital Data-to-AI Engine -->
  <g>
    <circle cx="{cx}" cy="{cy}" r="172" fill="url(#coreGlow-{theme_name})"/>

    <!-- Incoming & Outgoing Data Filaments -->
    <path d="M 488 106 C 566 106, 610 162, {cx} {cy}" stroke="url(#streamCopper-{theme_name})" stroke-width="1.5" fill="none"/>
    <path d="M 472 194 C 556 194, 618 194, {cx} {cy}" stroke="url(#streamCyan-{theme_name})" stroke-width="1.5" class="flow" fill="none"/>
    <path d="M 488 282 C 566 282, 610 226, {cx} {cy}" stroke="url(#streamCopper-{theme_name})" stroke-width="1.5" fill="none"/>

    <!-- Animated Stream Pulses -->
    <circle r="3" fill="{c['gold']}" opacity="0">
      <animateMotion dur="3.0s" begin="-0.4s" repeatCount="indefinite" path="M 488 106 C 566 106, 610 162, {cx} {cy}"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="3.0s" begin="-0.4s" repeatCount="indefinite"/>
    </circle>
    <circle r="3" fill="{c['cyan']}" opacity="0">
      <animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M 472 194 C 556 194, 618 194, {cx} {cy}"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="2.6s" begin="-1.2s" repeatCount="indefinite"/>
    </circle>
    <circle r="3" fill="{c['copper']}" opacity="0">
      <animateMotion dur="3.2s" begin="-2.1s" repeatCount="indefinite" path="M 488 282 C 566 282, 610 226, {cx} {cy}"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="3.2s" begin="-2.1s" repeatCount="indefinite"/>
    </circle>

    <!-- Outer Calibrated Ring (Slow CW Rotation) -->
    <g>
      <circle cx="{cx}" cy="{cy}" r="138" stroke="{c['border']}" stroke-width="1"/>
      {ticks}
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="72s" repeatCount="indefinite"/>
    </g>

    <!-- Middle Telemetry Orbit (Slow CCW Rotation) -->
    <g>
      <circle cx="{cx}" cy="{cy}" r="100" stroke="{c['border_strong']}" stroke-width="1.1" stroke-dasharray="6 6"/>
      <circle cx="{cx}" cy="{cy - 100}" r="4.5" fill="{c['copper']}"/>
      <circle cx="{cx + 86.6:.1f}" cy="{cy + 50:.1f}" r="4.5" fill="{c['cyan']}"/>
      <circle cx="{cx - 86.6:.1f}" cy="{cy + 50:.1f}" r="4.5" fill="{c['mint']}"/>
      <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="44s" repeatCount="indefinite"/>
    </g>

    <!-- Inner Harmonic Ring -->
    <circle cx="{cx}" cy="{cy}" r="60" fill="{c['surface']}" fill-opacity="0.72" stroke="{c['border_strong']}" stroke-width="1.2"/>
    <polygon points="{cx},{cy - 34} {cx + 29.4:.1f},{cy + 17} {cx - 29.4:.1f},{cy + 17}" stroke="{c['cyan']}" stroke-opacity="0.55" stroke-width="1.2" fill="none"/>
    <polygon points="{cx},{cy + 34} {cx + 29.4:.1f},{cy - 17} {cx - 29.4:.1f},{cy - 17}" stroke="{c['copper']}" stroke-opacity="0.65" stroke-width="1.2" fill="none"/>

    <!-- Core Singularity -->
    <circle cx="{cx}" cy="{cy}" r="14" fill="{c['elevated']}" stroke="{c['gold']}" stroke-width="1.5"/>
    <circle cx="{cx}" cy="{cy}" r="4.5" fill="{c['gold']}" class="pulse"/>

    <!-- Subtle Floating Node Callouts -->
    <rect x="556" y="64" width="84" height="20" rx="4" fill="{c['surface']}" stroke="{c['border']}"/>
    <text x="598" y="78" text-anchor="middle" fill="{c['copper']}" font-family='{MONO}' font-size="9.5" font-weight="700">INGEST // ETL</text>

    <rect x="782" y="64" width="96" height="20" rx="4" fill="{c['surface']}" stroke="{c['border']}"/>
    <text x="830" y="78" text-anchor="middle" fill="{c['cyan']}" font-family='{MONO}' font-size="9.5" font-weight="700">VECTOR // RAG</text>

    <rect x="768" y="306" width="110" height="20" rx="4" fill="{c['surface']}" stroke="{c['border']}"/>
    <text x="823" y="320" text-anchor="middle" fill="{c['mint']}" font-family='{MONO}' font-size="9.5" font-weight="700">AGENT // INFER</text>
  </g>

  <!-- Left Editorial Identity -->
  <circle cx="52" cy="54" r="4" fill="{c['copper']}" class="pulse"/>
  <text x="65" y="58" fill="{c['text_muted']}" font-family='{MONO}' font-size="11" font-weight="600" letter-spacing="1.4">NGUYEN TUAN KHANG  ·  @TUANKHN</text>

  <text x="46" y="122" fill="{c['text']}" font-family='{SERIF}' font-size="44" font-weight="700" letter-spacing="-0.5">Data Engineering</text>
  <text x="46" y="174" fill="url(#headlineGrad-{theme_name})" font-family='{SERIF}' font-size="44" font-style="italic" font-weight="700" letter-spacing="-0.5">&amp; AI Engineering.</text>

  <line x1="46" y1="202" x2="466" y2="202" stroke="url(#ruleGrad-{theme_name})" stroke-width="1.4"/>

  <text x="46" y="234" fill="{c['text_sub']}" font-family='{SANS}' font-size="15">
    Building resilient data pipelines, backend services,
  </text>
  <text x="46" y="258" fill="{c['text_sub']}" font-family='{SANS}' font-size="15">
    and autonomous LLM systems from raw stream to inference.
  </text>

  <!-- Minimalist Dual Discipline Pills -->
  <g transform="translate(46, 286)">
    <rect x="0" y="0" width="212" height="28" rx="6" fill="{c['copper_soft']}" stroke="{c['copper']}" stroke-opacity="0.5"/>
    <text x="106" y="18" text-anchor="middle" fill="{c['copper']}" font-family='{MONO}' font-size="10.5" font-weight="700">PYTHON · SQL · FASTAPI · ETL</text>

    <rect x="224" y="0" width="214" height="28" rx="6" fill="{c['cyan_soft']}" stroke="{c['cyan']}" stroke-opacity="0.5"/>
    <text x="331" y="18" text-anchor="middle" fill="{c['cyan']}" font-family='{MONO}' font-size="10.5" font-weight="700">LLM AGENTS · RAG · PYTORCH</text>
  </g>

  <!-- Minimalist Coordinate Signature -->
  <text x="46" y="356" fill="{c['text_muted']}" font-family='{MONO}' font-size="10.5" letter-spacing="0.8">HO CHI MINH CITY, VIETNAM  //  10.82°N  106.63°E</text>
</svg>
'''


def render_bento_svg(theme_name: str) -> str:
    c = THEMES[theme_name]
    specs = [
        {
            "x": 2,
            "tag": "01 // DATA ENGINEERING",
            "title": "Pipelines, Storage &amp; Backend",
            "desc_1": "Relational schema design, batch &amp; stream ETL,",
            "desc_2": "typed ingestion APIs, and automated data validation.",
            "accent": c["copper"],
            "soft": c["copper_soft"],
            "chips": [("Python", 60), ("SQL", 44), ("PostgreSQL", 86), ("MySQL", 56), ("FastAPI", 64), ("Docker", 60)],
        },
        {
            "x": 468,
            "tag": "02 // AI ENGINEERING",
            "title": "Models, RAG &amp; Agentic Systems",
            "desc_1": "Multi-model routing, context retrieval pipelines,",
            "desc_2": "evaluation harnesses, and tool-using LLM agents.",
            "accent": c["cyan"],
            "soft": c["cyan_soft"],
            "chips": [("PyTorch", 64), ("LLM APIs", 70), ("RAG", 44), ("Pandas", 60), ("NumPy", 58), ("TypeScript", 80)],
        },
    ]

    blocks: list[str] = []
    for sp in specs:
        x = sp["x"]
        acc = sp["accent"]
        soft = sp["soft"]

        cx = x + 24
        chips_svg: list[str] = []
        for label, w in sp["chips"]:
            chips_svg.append(
                f'<rect x="{cx}" y="164" width="{w}" height="24" rx="5" fill="{soft}" stroke="{acc}" stroke-opacity="0.4"/>'
                f'<text x="{cx + w / 2:.1f}" y="180" text-anchor="middle" fill="{acc}" font-family=\'{MONO}\' font-size="10.5" font-weight="700">{label}</text>'
            )
            cx += w + 6

        blocks.append(f'''  <g>
    <rect x="{x}" y="2" width="450" height="212" rx="14" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1.3"/>
    <rect x="{x + 24}" y="2" width="88" height="2.5" rx="1.25" fill="{acc}"/>
    <text x="{x + 24}" y="38" fill="{acc}" font-family='{MONO}' font-size="10.5" font-weight="700" letter-spacing="1">{sp['tag']}</text>
    <text x="{x + 24}" y="72" fill="{c['text']}" font-family='{SANS}' font-size="21" font-weight="700">{sp['title']}</text>
    <text x="{x + 24}" y="104" fill="{c['text_sub']}" font-family='{SANS}' font-size="13.5">{sp['desc_1']}</text>
    <text x="{x + 24}" y="125" fill="{c['text_sub']}" font-family='{SANS}' font-size="13.5">{sp['desc_2']}</text>
    <line x1="{x + 24}" y1="146" x2="{x + 426}" y2="146" stroke="{c['border']}"/>
    {''.join(chips_svg)}
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="216" viewBox="0 0 920 216" fill="none" role="img" aria-label="Core Disciplines: Data Engineering and AI Engineering">
{chr(10).join(blocks)}
</svg>
'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for stale in ASSETS_DIR.glob("*.svg"):
        stale.unlink()

    for theme in ("dark", "light"):
        (ASSETS_DIR / f"hero-{theme}.svg").write_text(render_hero_svg(theme), encoding="utf-8")
        (ASSETS_DIR / f"bento-{theme}.svg").write_text(render_bento_svg(theme), encoding="utf-8")

    print(f"[profile] Generated clean 4-file SVG suite in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
