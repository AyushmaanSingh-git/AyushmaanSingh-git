#!/usr/bin/env python3
"""Generate cohesive GitHub profile SVGs for AyushmaanSingh-git.

Supports three distinct Doomsday visual directions:
  - avengers : Avengers: Doomsday (Latverian obsidian, gunmetal, Doom emerald, incursion red)
  - bunker   : Apocalyptic / Doomsday Bunker (espresso, mocha, beige, deep oxblood last-broadcast terminal)
  - mfdoom   : MF DOOM zine (pewter/iron mask, halftone comic grain, cream, olive gem, villain red)
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS_PATH = Path(__file__).resolve().parent / "stats_data.json"

MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, Menlo, Monaco, Consolas, 'Liberation Mono', monospace"
SANS = "'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES: dict[str, dict[str, str]] = {
    "avengers": {
        "bg": "#0c0f0d",
        "bg2": "#131815",
        "bg3": "#1a211d",
        "line": "#252e29",
        "line_hi": "#394a40",
        "ink": "#e4ebe6",
        "ink2": "#9faeA4",
        "ink3": "#6c7b72",
        "ink4": "#424f47",
        "accent": "#3d9970",       # Latverian emerald
        "accent_hi": "#5ec492",    # bright visor slit green
        "accent_soft": "#24543e",
        "secondary": "#a9b8ad",    # brushed titanium
        "warn": "#a32e2e",         # incursion crimson
        "warn_hi": "#cf4444",
        "ok": "#5ec492",
        "sec_prefix": "SECTOR",
        "frame_prefix": "DOSSIER",
        "lab_prefix": "ARCHIVE",
        "footer_text": "end of transmission  ·  earth-616 / dehradun",
        "hero_bg1": "#111714",
        "hero_bg2": "#0a0d0b",
        "hero_bg3": "#141c17",
        "palette_label": "PALETTE · LATVERIAN OBSIDIAN / EMERALD / STEEL",
        "swatches": "#e4ebe6,#5ec492,#2d6a4f,#a32e2e,#141815",
        "lang_colors": "#5ec492,#a9b8ad,#e4ebe6,#3d9970,#6c7b72,#a32e2e",
        "bar_night": "#5ec492",
        "bar_day": "#4c5c52",
        "night_label": "#5ec492",
        "radius": "10",
    },
    "bunker": {
        "bg": "#110e0c",
        "bg2": "#181310",
        "bg3": "#221b16",
        "line": "#302720",
        "line_hi": "#4a3b30",
        "ink": "#ebe2d3",          # aged bone parchment
        "ink2": "#b8a692",         # warm khaki beige
        "ink3": "#807060",         # dust ash
        "ink4": "#52453a",
        "accent": "#a32e2e",       # oxblood alert red
        "accent_hi": "#d44646",
        "accent_soft": "#6e2222",
        "secondary": "#c4a482",    # brass mocha
        "warn": "#785a44",         # rust walnut
        "warn_hi": "#c4a482",
        "ok": "#7c9470",
        "sec_prefix": "LOG",
        "frame_prefix": "SIGNAL",
        "lab_prefix": "VAULT",
        "footer_text": "end of broadcast  ·  sector dehradun  ·  no carrier",
        "hero_bg1": "#18120f",
        "hero_bg2": "#0f0c0a",
        "hero_bg3": "#1e1211",
        "palette_label": "PALETTE · CHARRED MOCHA / BONE / OXBLOOD",
        "swatches": "#ebe2d3,#c4a482,#785a44,#a32e2e,#181310",
        "lang_colors": "#c4a482,#d44646,#ebe2d3,#8f7a68,#6e5c4e,#a89888",
        "bar_night": "#d44646",
        "bar_day": "#c4a482",
        "night_label": "#d44646",
        "radius": "8",
    },
    "mfdoom": {
        "bg": "#12110f",
        "bg2": "#1a1714",
        "bg3": "#24201c",
        "line": "#36302a",
        "line_hi": "#52483e",
        "ink": "#f1e6d0",          # vintage comic cream
        "ink2": "#c0b29b",         # aged newsprint
        "ink3": "#847767",
        "ink4": "#52493f",
        "accent": "#6d8f62",       # Doom mask olive-emerald gem
        "accent_hi": "#8db87f",
        "accent_soft": "#405439",
        "secondary": "#a86b42",    # warm rust-copper
        "warn": "#a82c2c",         # villain crimson
        "warn_hi": "#d44a4a",
        "ok": "#8db87f",
        "sec_prefix": "ISSUE",
        "frame_prefix": "TRACK",
        "lab_prefix": "B-SIDE",
        "footer_text": "ALL CAPS  ·  DEHRADUN  ·  STAY TUNED",
        "hero_bg1": "#1b1815",
        "hero_bg2": "#11100e",
        "hero_bg3": "#1a1412",
        "palette_label": "PALETTE · IRON PEWTER / CREAM / OLIVE / RUST",
        "swatches": "#f1e6d0,#8db87f,#a86b42,#a82c2c,#1a1714",
        "lang_colors": "#8db87f,#a86b42,#f1e6d0,#d44a4a,#847767,#c0b29b",
        "bar_night": "#8db87f",
        "bar_day": "#a86b42",
        "night_label": "#8db87f",
        "radius": "6",
    },
}


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def write_svg(out_dir: Path, name: str, content: str) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / name).write_text(content.strip() + "\n", encoding="utf-8")


def section_header(t: dict[str, str], x: int, y: int, width: int, index: str, title: str, right_note: str) -> str:
    disp_title = title.upper() if t["sec_prefix"] == "ISSUE" else title
    return f"""
  <g>
    <text x="{x}" y="{y}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2" fill="{t['accent_hi']}">{esc(index)}</text>
    <text x="{x + 24}" y="{y}" font-family="{SANS}" font-size="14.5" font-weight="700" letter-spacing="{0.9 if t['sec_prefix'] == 'ISSUE' else 0.2}" fill="{t['ink']}">{esc(disp_title)}</text>
    <text x="{x + width}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="0.6" fill="{t['ink3']}">{esc(right_note)}</text>
    <line x1="{x}" y1="{y + 10}" x2="{x + width}" y2="{y + 10}" stroke="{t['line']}" stroke-width="1"/>
    <line x1="{x}" y1="{y + 10}" x2="{x + 76}" y2="{y + 10}" stroke="{t['accent'] if t['sec_prefix'] != 'LOG' else t['secondary']}" stroke-width="1.8"/>
  </g>"""


def build_hero_avengers(t: dict[str, str]) -> str:
    # Subtle hexagonal incursion grid background + geometric Latverian armored visor silhouette
    hex_lines = []
    for row in range(6):
        for col in range(13):
            cx = col * 74 + (37 if row % 2 else 0) - 20
            cy = row * 52 + 8
            pts = " ".join(
                f"{cx + 24 * dx:.1f},{cy + 24 * dy:.1f}"
                for dx, dy in [(0, -1), (0.866, -0.5), (0.866, 0.5), (0, 1), (-0.866, 0.5), (-0.866, -0.5)]
            )
            hex_lines.append(f'<polygon points="{pts}" fill="none" stroke="{t["accent"]}" stroke-width="0.6" stroke-opacity="0.075"/>')
    hex_svg = "\n    ".join(hex_lines)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="278" viewBox="0 0 880 278" role="img" aria-label="Ayushmaan Singh — Avengers: Doomsday Hero Banner">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['hero_bg1']}"/>
      <stop offset="50%" stop-color="{t['hero_bg2']}"/>
      <stop offset="100%" stop-color="{t['hero_bg3']}"/>
    </linearGradient>
    <radialGradient id="greenAura" cx="50%" cy="46%" r="48%">
      <stop offset="0%" stop-color="{t['accent_hi']}" stop-opacity="0.22"/>
      <stop offset="55%" stop-color="{t['accent']}" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="{t['hero_bg2']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="incursionRed" cx="92%" cy="88%" r="42%">
      <stop offset="0%" stop-color="{t['warn']}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{t['hero_bg2']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="clip"><rect x="0.5" y="0.5" width="879" height="277" rx="10"/></clipPath>
    <style>
      .pulse {{ animation: p 2.6s ease-in-out infinite; }}
      .slit {{ animation: s 3.8s ease-in-out infinite; }}
      .tag {{ opacity: 0; font-family: {MONO}; font-size: 12.5px; fill: {t['accent_hi']}; letter-spacing: 0.6px; }}
      .t1 {{ opacity: 1; animation: c1 16s ease-in-out infinite; }}
      .t2 {{ animation: c2 16s ease-in-out infinite; }}
      .t3 {{ animation: c3 16s ease-in-out infinite; }}
      .t4 {{ animation: c4 16s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @keyframes s {{ 0%, 100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}
      @keyframes c1 {{ 0%, 21% {{ opacity: 1; }} 25%, 96% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
      @keyframes c2 {{ 0%, 24% {{ opacity: 0; }} 28%, 46% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes c3 {{ 0%, 49% {{ opacity: 0; }} 53%, 71% {{ opacity: 1; }} 75%, 100% {{ opacity: 0; }} }}
      @keyframes c4 {{ 0%, 74% {{ opacity: 0; }} 78%, 96% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    </style>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="880" height="278" fill="url(#bg)"/>
    {hex_svg}
    <rect width="880" height="278" fill="url(#greenAura)"/>
    <rect width="880" height="278" fill="url(#incursionRed)"/>

    <!-- Abstract Latverian hood + armored faceplate geometry (centered watermark) -->
    <g transform="translate(440, 140)" opacity="0.28">
      <!-- Outer hood silhouette -->
      <path d="M 0,-118 L 76,-78 L 106,36 L 68,118 L 0,132 L -68,118 L -106,36 L -76,-78 Z" fill="#0d1410" stroke="{t['accent']}" stroke-width="1.4"/>
      <path d="M 0,-96 L 56,-62 L 64,28 L 42,92 L 0,104 L -42,92 L -64,28 L -56,-62 Z" fill="none" stroke="{t['secondary']}" stroke-width="1.1"/>
      <!-- Angular brow & center ridge -->
      <path d="M -52,-18 L -10,-6 L 0,-26 L 10,-6 L 52,-18" fill="none" stroke="{t['secondary']}" stroke-width="1.2"/>
      <line x1="0" y1="-96" x2="0" y2="104" stroke="{t['accent']}" stroke-width="0.9" stroke-opacity="0.6"/>
      <!-- Glowing emerald eye slits -->
      <polygon points="-44,-6 -16,0 -20,8 -42,3" fill="{t['accent_hi']}" class="slit"/>
      <polygon points="44,-6 16,0 20,8 42,3" fill="{t['accent_hi']}" class="slit"/>
      <!-- Steel jaw vents -->
      <g stroke="{t['secondary']}" stroke-width="1.1" stroke-opacity="0.75">
        <line x1="-22" y1="42" x2="-22" y2="76"/>
        <line x1="-11" y1="40" x2="-11" y2="82"/>
        <line x1="11" y1="40" x2="11" y2="82"/>
        <line x1="22" y1="42" x2="22" y2="76"/>
      </g>
    </g>

    <!-- Corner armored clasp brackets -->
    <g stroke="{t['accent']}" stroke-width="1.6" fill="none">
      <path d="M 18 46 L 18 24 L 30 14 L 54 14"/>
      <path d="M 826 14 L 850 14 L 862 24 L 862 46"/>
      <path d="M 18 232 L 18 254 L 30 264 L 54 264"/>
      <path d="M 826 264 L 850 264 L 862 254 L 862 232"/>
    </g>
    <!-- Clasp rivets -->
    <circle cx="32" cy="24" r="2" fill="{t['secondary']}" opacity="0.6"/>
    <circle cx="848" cy="24" r="2" fill="{t['secondary']}" opacity="0.6"/>
    <circle cx="32" cy="254" r="2" fill="{t['secondary']}" opacity="0.6"/>
    <circle cx="848" cy="254" r="2" fill="{t['secondary']}" opacity="0.6"/>

    <!-- Top HUD -->
    <g font-family="{MONO}" font-size="9.5" letter-spacing="1.2">
      <circle cx="56" cy="34" r="3.4" fill="{t['accent_hi']}" class="pulse"/>
      <text x="66" y="37.5" fill="{t['ink']}" font-weight="600">DOOMSDAY</text>
      <text x="148" y="37.5" fill="{t['ink3']}">EARTH-616 · LATVERIA PROTOCOL</text>
      <text x="824" y="37.5" text-anchor="end" fill="{t['warn_hi']}">INCURSION · NIGHT SHIFT</text>
    </g>

    <!-- Primary Title -->
    <text x="440" y="128" text-anchor="middle" font-family="{SANS}" font-size="48" font-weight="700" letter-spacing="2.2" fill="{t['ink']}">AYUSHMAAN SINGH</text>

    <!-- Dark translucent pill behind tagline so it reads with razor clarity over visor -->
    <rect x="242" y="148" width="396" height="28" rx="4" fill="#0b0f0d" fill-opacity="0.72" stroke="{t['accent_soft']}" stroke-width="0.9"/>
    <g text-anchor="middle">
      <text x="440" y="166" class="tag t1">builds native macOS tools in SwiftUI</text>
      <text x="440" y="166" class="tag t2">shoots vintage CCD compact cameras</text>
      <text x="440" y="166" class="tag t3">night-owl coding in C, Python &amp; Swift</text>
      <text x="440" y="166" class="tag t4">wrenches on bikes between commits</text>
    </g>

    <text x="440" y="205" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="1.6" fill="{t['ink2']}">B.TECH CSE · GRAPHIC ERA · DEHRADUN</text>

    <!-- Bottom armored telemetry bar -->
    <line x1="54" y1="234" x2="826" y2="234" stroke="{t['line_hi']}" stroke-width="0.9"/>
    <line x1="54" y1="234" x2="290" y2="234" stroke="{t['accent']}" stroke-width="2"/>
    <line x1="720" y1="234" x2="826" y2="234" stroke="{t['warn']}" stroke-width="2"/>
    <text x="56" y="252" font-family="{MONO}" font-size="9" letter-spacing="1.1" fill="{t['ink3']}">DSC-WX150 · APPLE SILICON · C / PYTHON / SWIFT</text>
    <text x="824" y="252" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="1.1" fill="{t['accent_hi']}">FILE 026 · ACTIVE</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="277" rx="10" fill="none" stroke="{t['line_hi']}" stroke-width="1"/>
</svg>"""


def build_hero_bunker(t: dict[str, str]) -> str:
    # Diagonal hazard chevron ticks along top-left & bottom-right + radar sweep rings + CRT scanlines
    chev_top = "".join(
        f'<polygon points="{24 + i * 16},0 {32 + i * 16},0 {22 + i * 16},10 {14 + i * 16},10" fill="{t["accent"]}" fill-opacity="0.72"/>'
        for i in range(9)
    )
    chev_bot = "".join(
        f'<polygon points="{716 + i * 16},268 {724 + i * 16},268 {714 + i * 16},278 {706 + i * 16},278" fill="{t["secondary"]}" fill-opacity="0.52"/>'
        for i in range(9)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="278" viewBox="0 0 880 278" role="img" aria-label="Ayushmaan Singh — Doomsday Bunker Terminal Banner">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['hero_bg1']}"/>
      <stop offset="56%" stop-color="{t['hero_bg2']}"/>
      <stop offset="100%" stop-color="{t['hero_bg3']}"/>
    </linearGradient>
    <radialGradient id="oxGlow" cx="79%" cy="54%" r="44%">
      <stop offset="0%" stop-color="{t['accent_hi']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['hero_bg2']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="mochaGlow" cx="16%" cy="24%" r="44%">
      <stop offset="0%" stop-color="{t['secondary']}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{t['hero_bg2']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="4" y2="0" stroke="#ebe2d3" stroke-width="0.6" stroke-opacity="0.04"/>
    </pattern>
    <clipPath id="clip"><rect x="0.5" y="0.5" width="879" height="277" rx="8"/></clipPath>
    <style>
      .pulse {{ animation: p 1.8s ease-in-out infinite; }}
      .sweep {{ transform-origin: 735px 144px; animation: spin 7s linear infinite; }}
      .tag {{ opacity: 0; font-family: {MONO}; font-size: 12.5px; fill: {t['secondary']}; letter-spacing: 0.4px; }}
      .t1 {{ opacity: 1; animation: c1 16s ease-in-out infinite; }}
      .t2 {{ animation: c2 16s ease-in-out infinite; }}
      .t3 {{ animation: c3 16s ease-in-out infinite; }}
      .t4 {{ animation: c4 16s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.2; }} }}
      @keyframes spin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes c1 {{ 0%, 21% {{ opacity: 1; }} 25%, 96% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
      @keyframes c2 {{ 0%, 24% {{ opacity: 0; }} 28%, 46% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes c3 {{ 0%, 49% {{ opacity: 0; }} 53%, 71% {{ opacity: 1; }} 75%, 100% {{ opacity: 0; }} }}
      @keyframes c4 {{ 0%, 74% {{ opacity: 0; }} 78%, 96% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    </style>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="880" height="278" fill="url(#bg)"/>
    <rect width="880" height="278" fill="url(#mochaGlow)"/>
    <rect width="880" height="278" fill="url(#oxGlow)"/>
    <rect width="880" height="278" fill="url(#scan)"/>
    {chev_top}
    {chev_bot}

    <!-- Radar / Fallout Telemetry Scope (right side) -->
    <g>
      <circle cx="735" cy="144" r="108" fill="none" stroke="{t['line_hi']}" stroke-width="0.9"/>
      <circle cx="735" cy="144" r="76" fill="none" stroke="{t['line_hi']}" stroke-width="0.7" stroke-dasharray="3 5"/>
      <circle cx="735" cy="144" r="44" fill="none" stroke="{t['accent_soft']}" stroke-width="0.8"/>
      <line x1="620" y1="144" x2="850" y2="144" stroke="{t['line_hi']}" stroke-width="0.6"/>
      <line x1="735" y1="29" x2="735" y2="259" stroke="{t['line_hi']}" stroke-width="0.6"/>
      <g class="sweep">
        <path d="M 735 144 L 735 36 A 108 108 0 0 1 808 65 Z" fill="{t['accent']}" fill-opacity="0.14"/>
        <line x1="735" y1="144" x2="735" y2="36" stroke="{t['accent_hi']}" stroke-width="1.2" stroke-opacity="0.7"/>
      </g>
      <!-- Signal blips -->
      <circle cx="774" cy="112" r="3" fill="{t['accent_hi']}" class="pulse"/>
      <circle cx="696" cy="176" r="2.2" fill="{t['secondary']}" opacity="0.8"/>
    </g>

    <!-- Left-aligned bunker terminal typography -->
    <g font-family="{MONO}" font-size="9.5" letter-spacing="1.2">
      <circle cx="42" cy="40" r="3.4" fill="{t['accent_hi']}" class="pulse"/>
      <text x="53" y="43.5" fill="{t['accent_hi']}" font-weight="600">SIGNAL LOCKED</text>
      <text x="176" y="43.5" fill="{t['ink3']}">// FREQ 104.7 MHz · LAST BROADCAST</text>
    </g>

    <line x1="38" y1="58" x2="590" y2="58" stroke="{t['line_hi']}" stroke-width="0.9"/>

    <text x="38" y="122" font-family="{SANS}" font-size="47" font-weight="700" letter-spacing="-0.6" fill="{t['ink']}">Ayushmaan Singh</text>

    <g>
      <text x="38" y="156" fill="{t['accent_hi']}" font-family="{MONO}" font-size="12.5" font-weight="600">&gt;_</text>
      <text x="62" y="156" class="tag t1">builds native macOS tools in SwiftUI</text>
      <text x="62" y="156" class="tag t2">shoots vintage CCD compact cameras</text>
      <text x="62" y="156" class="tag t3">night-owl coding in C, Python &amp; Swift</text>
      <text x="62" y="156" class="tag t4">wrenches on bikes between commits</text>
    </g>

    <text x="38" y="186" font-family="{MONO}" font-size="10" letter-spacing="1.2" fill="{t['ink3']}">GRID 30.3165°N 78.0322°E  ·  DEHRADUN  ·  B.TECH CSE</text>

    <!-- Bottom status strip -->
    <rect x="38" y="216" width="540" height="32" rx="4" fill="{t['bg2']}" stroke="{t['line_hi']}" stroke-width="0.8"/>
    <text x="52" y="236" font-family="{MONO}" font-size="9.5" fill="{t['ink2']}">STATUS:</text>
    <text x="104" y="236" font-family="{MONO}" font-size="9.5" fill="{t['accent_hi']}">NIGHT SHIFT</text>
    <text x="200" y="236" font-family="{MONO}" font-size="9.5" fill="{t['ink3']}">|</text>
    <text x="218" y="236" font-family="{MONO}" font-size="9.5" fill="{t['ink2']}">OPTICS:</text>
    <text x="272" y="236" font-family="{MONO}" font-size="9.5" fill="{t['secondary']}">WX150 / W110</text>
    <text x="372" y="236" font-family="{MONO}" font-size="9.5" fill="{t['ink3']}">|</text>
    <text x="390" y="236" font-family="{MONO}" font-size="9.5" fill="{t['ink2']}">HOST:</text>
    <text x="432" y="236" font-family="{MONO}" font-size="9.5" fill="{t['ink']}">APPLE SILICON</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="277" rx="8" fill="none" stroke="{t['line_hi']}" stroke-width="1"/>
</svg>"""


def build_hero_mfdoom(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="278" viewBox="0 0 880 278" role="img" aria-label="Ayushmaan Singh — MF DOOM Zine Banner">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['hero_bg1']}"/>
      <stop offset="55%" stop-color="{t['hero_bg2']}"/>
      <stop offset="100%" stop-color="{t['hero_bg3']}"/>
    </linearGradient>
    <pattern id="halftone" width="10" height="10" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.15" fill="{t['ink']}" fill-opacity="0.06"/>
      <circle cx="7" cy="7" r="0.8" fill="{t['accent']}" fill-opacity="0.07"/>
    </pattern>
    <radialGradient id="oliveAura" cx="81%" cy="50%" r="36%">
      <stop offset="0%" stop-color="{t['accent_hi']}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t['hero_bg2']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="clip"><rect x="0.5" y="0.5" width="879" height="277" rx="6"/></clipPath>
    <style>
      .pulse {{ animation: p 2.2s ease-in-out infinite; }}
      .tag {{ opacity: 0; font-family: {MONO}; font-size: 12px; fill: {t['ink']}; letter-spacing: 0.7px; }}
      .t1 {{ opacity: 1; animation: c1 16s ease-in-out infinite; }}
      .t2 {{ animation: c2 16s ease-in-out infinite; }}
      .t3 {{ animation: c3 16s ease-in-out infinite; }}
      .t4 {{ animation: c4 16s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
      @keyframes c1 {{ 0%, 21% {{ opacity: 1; }} 25%, 96% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
      @keyframes c2 {{ 0%, 24% {{ opacity: 0; }} 28%, 46% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes c3 {{ 0%, 49% {{ opacity: 0; }} 53%, 71% {{ opacity: 1; }} 75%, 100% {{ opacity: 0; }} }}
      @keyframes c4 {{ 0%, 74% {{ opacity: 0; }} 78%, 96% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    </style>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="880" height="278" fill="url(#bg)"/>
    <rect width="880" height="278" fill="url(#halftone)"/>
    <rect width="880" height="278" fill="url(#oliveAura)"/>

    <!-- Comic double inner border -->
    <rect x="12" y="12" width="856" height="254" rx="3" fill="none" stroke="{t['ink']}" stroke-width="1" stroke-opacity="0.22"/>
    <rect x="16" y="16" width="848" height="246" rx="2" fill="none" stroke="{t['secondary']}" stroke-width="0.6" stroke-opacity="0.3"/>

    <!-- Top comic strip stamp bar -->
    <rect x="16" y="16" width="848" height="28" fill="{t['bg3']}" fill-opacity="0.85"/>
    <line x1="16" y1="44" x2="864" y2="44" stroke="{t['line_hi']}" stroke-width="1"/>
    <text x="32" y="34" font-family="{MONO}" font-size="9.5" font-weight="600" letter-spacing="1.4" fill="{t['accent_hi']}">SIDE A · ISSUE 026</text>
    <text x="440" y="34" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="1.6" fill="{t['ink2']}">ALL CAPS · NIGHT SHIFT</text>
    <text x="848" y="34" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1.2" fill="{t['warn_hi']}">DEHRADUN · 2026</text>

    <!-- Stylized original geometric gladiator metal mask (right feature) -->
    <g transform="translate(722, 152)">
      <circle r="86" fill="{t['bg2']}" stroke="{t['line_hi']}" stroke-width="1.2"/>
      <circle r="76" fill="none" stroke="{t['accent']}" stroke-width="0.9" stroke-dasharray="4 4" stroke-opacity="0.55"/>
      <!-- Dome brow + cheeks + angular nasal guard -->
      <path d="M -48,-18 Q -46,-62 0,-64 Q 46,-62 48,-18 L 44,18 Q 34,42 18,52 L 10,6 L 0,24 L -10,6 L -18,52 Q -34,42 -44,18 Z"
            fill="#6b645c" fill-opacity="0.28" stroke="{t['ink']}" stroke-width="1.5" stroke-linejoin="round"/>
      <!-- Forehead emerald gem -->
      <polygon points="0,-54 6,-44 0,-34 -6,-44" fill="{t['accent_hi']}" stroke="{t['bg']}" stroke-width="1"/>
      <!-- Curved cheek tusk-fins -->
      <path d="M -42,8 Q -28,24 -12,48" fill="none" stroke="{t['ink2']}" stroke-width="1.2"/>
      <path d="M 42,8 Q 28,24 12,48" fill="none" stroke="{t['ink2']}" stroke-width="1.2"/>
      <!-- Shadowed visor eye cutouts -->
      <path d="M -38,-14 Q -24,-22 -10,-12 Q -22,-2 -38,-8 Z" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="1.1"/>
      <path d="M 38,-14 Q 24,-22 10,-12 Q 22,-2 38,-8 Z" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="1.1"/>
      <!-- Metallic sheen line -->
      <path d="M -30,-42 Q 0,-56 30,-42" fill="none" stroke="{t['ink']}" stroke-width="0.9" stroke-opacity="0.45"/>
      <!-- Red side seal dot -->
      <circle cx="0" cy="64" r="2.8" fill="{t['warn_hi']}" class="pulse"/>
    </g>

    <!-- Left-aligned bold ALL-CAPS zine headline -->
    <g>
      <rect x="44" y="72" width="142" height="19" rx="2" fill="{t['warn']}"/>
      <text x="53" y="85" font-family="{MONO}" font-size="9" font-weight="600" letter-spacing="1.2" fill="{t['ink']}">FEAT. B.TECH CSE</text>

      <text x="44" y="142" font-family="{SANS}" font-size="48" font-weight="800" letter-spacing="1.2" fill="{t['ink']}">AYUSHMAAN</text>
      <text x="44" y="186" font-family="{SANS}" font-size="42" font-weight="800" letter-spacing="2.8" fill="{t['accent_hi']}">SINGH</text>

      <rect x="44" y="204" width="440" height="28" rx="3" fill="{t['bg3']}" stroke="{t['secondary']}" stroke-width="0.9"/>
      <g>
        <text x="58" y="222" class="tag t1">BUILDS NATIVE MACOS TOOLS IN SWIFTUI</text>
        <text x="58" y="222" class="tag t2">SHOOTS VINTAGE CCD COMPACT CAMERAS</text>
        <text x="58" y="222" class="tag t3">NIGHT-OWL CODING: C, PYTHON &amp; SWIFT</text>
        <text x="58" y="222" class="tag t4">WRENCHES ON BIKES BETWEEN COMMITS</text>
      </g>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="879" height="277" rx="6" fill="none" stroke="{t['ink']}" stroke-width="1.3" stroke-opacity="0.45"/>
</svg>"""


def build_link_pill(out_dir: Path, t: dict[str, str], filename: str, label: str, sub: str, icon_path: str, accent: bool = False) -> None:
    r = t["radius"]
    border = t["accent_soft"] if accent else t["line"]
    dot = f'<circle cx="192" cy="21" r="2.6" fill="{t["accent_hi"]}"/>' if accent else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="210" height="42" viewBox="0 0 210 42" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="209" height="41" rx="{r}" fill="{t['bg']}" stroke="{border}" stroke-width="1"/>
  <g transform="translate(17, 12.5)" stroke="{t['accent_hi'] if accent else t['secondary']}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" fill="none">
    {icon_path}
  </g>
  <text x="43" y="20" font-family="{SANS}" font-size="12" font-weight="600" fill="{t['ink']}">{esc(label)}</text>
  <text x="43" y="33" font-family="{MONO}" font-size="8.6" fill="{t['ink3']}">{esc(sub)}</text>
  {dot}
</svg>"""
    write_svg(out_dir, filename, svg)


def build_links(out_dir: Path, t: dict[str, str]) -> None:
    # Exact links confirmed by user: Email (shown), Instagram, Spotify, LinkedIn
    build_link_pill(
        out_dir, t, "link-email.svg",
        "Email",
        "singh.ayushmaan.2008",
        '<rect x="1" y="2.5" width="15" height="12" rx="2"/><path d="M1.5 3.5L8.5 9l7-5.5"/>',
        accent=True,
    )
    build_link_pill(
        out_dir, t, "link-instagram.svg",
        "Instagram",
        "@teen.spiritphase",
        f'<rect x="1.5" y="1.5" width="14" height="14" rx="4"/><circle cx="8.5" cy="8.5" r="3.2"/><circle cx="12.5" cy="4.5" r="0.8" fill="{t["secondary"]}" stroke="none"/>',
    )
    build_link_pill(
        out_dir, t, "link-spotify.svg",
        "Spotify",
        "on rotation",
        '<circle cx="8.5" cy="8.5" r="7"/><path d="M4.8 6.8c2.6-.7 5.3-.5 7.4.6M5.4 9.5c2.1-.5 4.2-.4 5.9.5M6.1 12c1.6-.4 3.2-.2 4.5.4"/>',
    )
    build_link_pill(
        out_dir, t, "link-linkedin.svg",
        "LinkedIn",
        "ayushmaan-singh",
        '<rect x="1.5" y="1.5" width="14" height="14" rx="2.5"/><path d="M5.2 7.2V12M5.2 4.8v.1M8.5 12V7.2M8.5 8.8c0-1.6 3.5-1.9 3.5.4V12"/>',
    )


def build_about(t: dict[str, str], stats: dict) -> str:
    r = t["radius"]
    sw = t["swatches"].split(",")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="236" viewBox="0 0 880 236" role="img" aria-label="About and Current Focus">
  <rect x="0.5" y="0.5" width="532" height="235" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="26" y="34" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2" fill="{t['accent_hi']}">// WHOAMI</text>
  <text x="506" y="34" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['ink3']}">est. may 2026</text>
  <line x1="26" y1="45" x2="506" y2="45" stroke="{t['line']}" stroke-width="1"/>

  <text x="26" y="75" font-family="{MONO}" font-size="12.5" fill="{t['ink']}">1st-year B.Tech CSE undergrad at Graphic Era, Dehradun.</text>
  <text x="26" y="100" font-family="{MONO}" font-size="12.5" fill="{t['ink2']}">I like building small, sharp tools that solve annoyances I</text>
  <text x="26" y="121" font-family="{MONO}" font-size="12.5" fill="{t['ink2']}">actually hit — from offloading 50p AVCHD clips off an old</text>
  <text x="26" y="142" font-family="{MONO}" font-size="12.5" fill="{t['ink2']}">Sony Cyber-shot on Apple Silicon to taming noisy college</text>
  <text x="26" y="163" font-family="{MONO}" font-size="12.5" fill="{t['ink2']}">WhatsApp groups with on-device Apple Intelligence.</text>

  <line x1="26" y1="186" x2="506" y2="186" stroke="{t['line']}" stroke-width="1" stroke-dasharray="3 4"/>
  <text x="26" y="211" font-family="{MONO}" font-size="10.5" fill="{t['ink3']}">core stack:</text>
  <text x="110" y="211" font-family="{MONO}" font-size="10.5" fill="{t['secondary']}">C  ·  Python  ·  SwiftUI  ·  FFmpeg  ·  ExifTool</text>
  <text x="506" y="211" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{t['accent_hi']}">night-owl: {stats['night_owl_pct']}%</text>

  <rect x="546.5" y="0.5" width="333" height="150" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="570" y="34" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2" fill="{t['accent_hi']}">// RIGHT NOW</text>
  <circle cx="854" cy="30" r="3" fill="{t['accent_hi']}"/>
  <line x1="570" y1="45" x2="856" y2="45" stroke="{t['line']}" stroke-width="1"/>

  <g font-family="{MONO}" font-size="11.5">
    <circle cx="574" cy="68" r="2.6" fill="{t['accent_hi']}"/>
    <text x="586" y="72" fill="{t['ink']}" font-weight="600">shipping</text>
    <text x="662" y="72" fill="{t['ink2']}">macOS apps &amp; web games</text>

    <circle cx="574" cy="96" r="2.6" fill="{t['secondary']}"/>
    <text x="586" y="100" fill="{t['ink']}" font-weight="600">learning</text>
    <text x="662" y="100" fill="{t['ink2']}">C systems, OOP &amp; Python</text>

    <circle cx="574" cy="124" r="2.6" fill="{t['warn_hi']}"/>
    <text x="586" y="128" fill="{t['ink']}" font-weight="600">tinkering</text>
    <text x="662" y="128" fill="{t['ink2']}">DIY electronics · CCD</text>
  </g>

  <rect x="546.5" y="164.5" width="333" height="71" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="570" y="189" font-family="{MONO}" font-size="8.4" letter-spacing="0.9" fill="{t['ink3']}">{esc(t['palette_label'])}</text>
  <g transform="translate(570, 200)">
    <rect x="0" y="0" width="48" height="20" rx="4" fill="{sw[0]}" stroke="{t['line']}" stroke-width="0.6"/>
    <rect x="56" y="0" width="48" height="20" rx="4" fill="{sw[1]}"/>
    <rect x="112" y="0" width="48" height="20" rx="4" fill="{sw[2]}"/>
    <rect x="168" y="0" width="48" height="20" rx="4" fill="{sw[3]}"/>
    <rect x="224" y="0" width="60" height="20" rx="4" fill="{sw[4]}" stroke="{t['line_hi']}" stroke-width="0.8"/>
  </g>
</svg>"""


def build_section_bar(out_dir: Path, t: dict[str, str], filename: str, index: str, title: str, right: str) -> None:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="36" viewBox="0 0 880 36" role="img" aria-label="{esc(title)}">
  {section_header(t, 2, 20, 876, index, title, right)}
</svg>"""
    write_svg(out_dir, filename, svg)


def project_card(
    out_dir: Path,
    t: dict[str, str],
    filename: str,
    frame_no: str,
    title: str,
    badge: str,
    tagline1: str,
    tagline2: str,
    stack: str,
    meta_right: str,
    preview_svg: str,
) -> None:
    r = t["radius"]
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="432" height="248" viewBox="0 0 432 248" role="img" aria-label="{esc(title)}">
  <rect x="0.5" y="0.5" width="431" height="247" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="18" y="24" font-family="{MONO}" font-size="9.5" letter-spacing="1" fill="{t['accent_hi']}">{esc(frame_no)}</text>
  <text x="414" y="24" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="0.8" fill="{t['ink3']}">{esc(badge)}</text>
  <g transform="translate(16, 34)">
    <rect x="0" y="0" width="400" height="114" rx="{max(4, int(r) - 2)}" fill="{t['bg2']}" stroke="{t['line']}" stroke-width="1"/>
    {preview_svg}
  </g>
  <text x="18" y="176" font-family="{SANS}" font-size="16" font-weight="600" fill="{t['ink']}">{esc(title)}</text>
  <text x="414" y="175" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['secondary']}">{esc(meta_right)}</text>
  <text x="18" y="198" font-family="{SANS}" font-size="11.5" fill="{t['ink2']}">{esc(tagline1)}</text>
  <text x="18" y="214" font-family="{SANS}" font-size="11.5" fill="{t['ink2']}">{esc(tagline2)}</text>
  <line x1="18" y1="226" x2="414" y2="226" stroke="{t['line']}" stroke-width="0.8"/>
  <text x="18" y="239" font-family="{MONO}" font-size="9.5" fill="{t['ink3']}">{esc(stack)}</text>
  <text x="414" y="239" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['accent_hi']}">open repo ↗</text>
</svg>"""
    write_svg(out_dir, filename, svg)


def build_projects(out_dir: Path, t: dict[str, str]) -> None:
    p = t["frame_prefix"]
    sony_preview = f"""
      <circle cx="14" cy="14" r="3" fill="{t['accent_hi']}"/><circle cx="25" cy="14" r="3" fill="{t['secondary']}"/><circle cx="36" cy="14" r="3" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['ink3']}">Sony Memories Mac · DSC-WX150</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="20" y="42" width="90" height="54" rx="5" fill="{t['bg3']}" stroke="{t['secondary']}" stroke-width="1"/>
      <path d="M90 42 L110 42 L110 54 Z" fill="{t['bg2']}"/>
      <text x="65" y="64" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t['ink']}">AVCHD</text>
      <text x="65" y="79" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{t['ink3']}">.MTS 50p · DCIM</text>
      <line x1="115" y1="69" x2="146" y2="69" stroke="{t['secondary']}" stroke-width="1.2"/>
      <polygon points="150,69 144,65.5 144,72.5" fill="{t['secondary']}"/>
      <rect x="155" y="42" width="92" height="54" rx="5" fill="{t['bg3']}" stroke="{t['accent_soft']}" stroke-width="1.1"/>
      <text x="201" y="64" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t['ink']}">-c:v copy</text>
      <text x="201" y="79" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{t['accent_hi']}">zero re-encode</text>
      <line x1="252" y1="69" x2="283" y2="69" stroke="{t['secondary']}" stroke-width="1.2"/>
      <polygon points="287,69 281,65.5 281,72.5" fill="{t['secondary']}"/>
      <rect x="292" y="42" width="88" height="54" rx="5" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="1"/>
      <text x="336" y="62" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="600" fill="{t['ink']}">2026-12-22/</text>
      <text x="336" y="77" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{t['ok']}">● .mp4  ready</text>
    """
    project_card(
        out_dir, t, "project-sony.svg", f"{p} 01", "Sony-Memories-Mac", "MACOS · SWIFTUI",
        "Lightweight PlayMemories Home replacement for Apple Silicon.",
        "Incremental SHA-256 imports, EXIF sorting & lossless 50p MP4.",
        "SwiftUI · FFmpeg · ExifTool", "Dec 2026", sony_preview,
    )

    wwut_preview = f"""
      <circle cx="14" cy="14" r="3" fill="{t['accent_hi']}"/><circle cx="25" cy="14" r="3" fill="{t['secondary']}"/><circle cx="36" cy="14" r="3" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['ink3']}">WhatWeUpTo! · Official + Unofficial</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="18" y="36" width="364" height="21" rx="4" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="0.7"/>
      <rect x="27" y="42" width="9" height="9" rx="2" fill="none" stroke="{t['accent_hi']}" stroke-width="1.2"/>
      <text x="44" y="50" font-family="{MONO}" font-size="8.6" fill="{t['ink']}">PCS154 quiz postponed to Friday 10:00</text>
      <text x="372" y="50" text-anchor="end" font-family="{MONO}" font-size="7.5" fill="{t['secondary']}">OFFICIAL</text>
      <rect x="18" y="61" width="364" height="21" rx="4" fill="{t['bg3']}" stroke="{t['line']}" stroke-width="0.7"/>
      <rect x="27" y="67" width="9" height="9" rx="2" fill="none" stroke="{t['secondary']}" stroke-width="1.2"/>
      <text x="44" y="75" font-family="{MONO}" font-size="8.6" fill="{t['ink']}">Lab 4 notes uploaded — Drive link found</text>
      <text x="372" y="75" text-anchor="end" font-family="{MONO}" font-size="7.5" fill="{t['ink3']}">UNOFF.</text>
      <rect x="18" y="86" width="364" height="19" rx="4" fill="{t['bg']}" stroke="{t['line']}" stroke-width="0.6" stroke-dasharray="3 3"/>
      <text x="27" y="99" font-family="{MONO}" font-size="8.2" fill="{t['ink3']}">BS filter dropped 47 noise msgs  ·  on-device AI</text>
      <text x="372" y="99" text-anchor="end" font-family="{MONO}" font-size="8" fill="{t['ok']}">● LOCAL</text>
    """
    project_card(
        out_dir, t, "project-whatweupto.svg", f"{p} 02", "WhatWeUpTo", "MACOS · PWA",
        "Turns noisy WhatsApp class groups into a read-to-clear list.",
        "2-stage BS filter with Apple Intelligence & optional Gemini.",
        "SwiftUI · FoundationModels · Glass UI", "Dec 2026", wwut_preview,
    )

    sb_preview = f"""
      <circle cx="14" cy="14" r="3" fill="{t['accent_hi']}"/><circle cx="25" cy="14" r="3" fill="{t['secondary']}"/><circle cx="36" cy="14" r="3" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['ink3']}">ROOM: X7K2 · ZERO-INSTALL LAN / WS</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="22" y="38" width="108" height="64" rx="5" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="0.9"/>
      <text x="76" y="57" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{t['ink3']}">PLAYER 01</text>
      <text x="76" y="75" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{t['ink']}">REAL PROMPT</text>
      <text x="76" y="91" text-anchor="middle" font-family="{MONO}" font-size="7.5" fill="{t['secondary']}">projection ok</text>
      <rect x="146" y="34" width="108" height="70" rx="5" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="1.3"/>
      <text x="200" y="54" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{t['accent_hi']}">● IMPOSTER</text>
      <text x="200" y="74" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{t['ink']}">FAKE PROMPT</text>
      <text x="200" y="91" text-anchor="middle" font-family="{MONO}" font-size="7.5" fill="{t['ink3']}">withheld on wire</text>
      <rect x="270" y="38" width="108" height="64" rx="5" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="0.9"/>
      <text x="324" y="57" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{t['ink3']}">PLAYER 03</text>
      <text x="324" y="75" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{t['ink']}">REAL PROMPT</text>
      <text x="324" y="91" text-anchor="middle" font-family="{MONO}" font-size="7.5" fill="{t['secondary']}">vote · 00:24</text>
    """
    project_card(
        out_dir, t, "project-sussybaka.svg", f"{p} 03", "SussyBaka", "NODE · WEBSOCKET",
        "Phone bluff & imposter party game — tap a link and play.",
        "Pure RFC 6455 WebSockets, server timers & custom JSON packs.",
        "JavaScript · Raw WS · Docker", "Dec 2026", sb_preview,
    )

    bars = [20, 31, 17, 41, 34, 47, 26]
    bar_els = []
    for i, h in enumerate(bars):
        bx = 216 + i * 23
        col = t["accent_hi"] if i == 5 else (t["secondary"] if i == 3 else t["line_hi"])
        bar_els.append(f'<rect x="{bx}" y="{99 - h}" width="14" height="{h}" rx="2" fill="{col}"/>')
    rms_preview = f"""
      <circle cx="14" cy="14" r="3" fill="{t['accent_hi']}"/><circle cx="25" cy="14" r="3" fill="{t['secondary']}"/><circle cx="36" cy="14" r="3" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['ink3']}">project.py · PCS154 PBL</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="18" y="36" width="176" height="68" rx="5" fill="{t['bg3']}" stroke="{t['line']}" stroke-width="0.8"/>
      <text x="28" y="52" font-family="{MONO}" font-size="8.2" fill="{t['secondary']}">$ python3 project.py</text>
      <text x="28" y="67" font-family="{MONO}" font-size="8" fill="{t['ink2']}">FoodItem -&gt; Main / Drink</text>
      <text x="28" y="81" font-family="{MONO}" font-size="8" fill="{t['ink2']}">saved  -&gt; orders.txt</text>
      <text x="28" y="95" font-family="{MONO}" font-size="8" fill="{t['ok']}">OOP · File I/O · Charts</text>
      <text x="216" y="42" font-family="{MONO}" font-size="7.5" letter-spacing="0.5" fill="{t['ink3']}">CATEGORY REVENUE</text>
      <line x1="212" y1="99" x2="380" y2="99" stroke="{t['line_hi']}" stroke-width="0.8"/>
      {''.join(bar_els)}
    """
    project_card(
        out_dir, t, "project-rms.svg", f"{p} 04", "restaurant-management-system", "PYTHON · OOP · ★ 1",
        "Menu categories, order billing & Matplotlib sales insights.",
        "Lead Dev for 1st-sem PBL course with persistent file storage.",
        "Python · OOP · Matplotlib", "Nov 2026", rms_preview,
    )

    lp = t["lab_prefix"]
    r = t["radius"]
    for fname, code, name, desc, lang in [
        ("archive-c.svg", f"{lp} 01", "First-Year-C", "pointers, structs & 1st-year C coursework", "C · gcc"),
        ("archive-python.svg", f"{lp} 02", "First-Year-Python", "scripting, fundamentals & lab exercises", "Python 3"),
    ]:
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="432" height="62" viewBox="0 0 432 62" role="img" aria-label="{esc(name)}">
  <rect x="0.5" y="0.5" width="431" height="61" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="18" y="25" font-family="{MONO}" font-size="8.6" letter-spacing="0.8" fill="{t['accent_hi']}">{esc(code)}</text>
  <text x="90" y="25" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{t['ink']}">{esc(name)}</text>
  <text x="414" y="25" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['ink3']}">{esc(lang)}</text>
  <text x="18" y="45" font-family="{MONO}" font-size="10.2" fill="{t['ink2']}">{esc(desc)}</text>
  <text x="414" y="45" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['accent_hi']}">↗</text>
</svg>"""
        write_svg(out_dir, fname, svg)


def chip_row(t: dict[str, str], x: int, y: int, labels: list[str], dot_color: str) -> str:
    out = []
    cx = x
    for lbl in labels:
        w = max(48, int(len(lbl) * 6.5) + 26)
        out.append(
            f'<rect x="{cx}" y="{y}" width="{w}" height="26" rx="{max(3, int(t["radius"]) - 4)}" fill="{t["bg2"]}" stroke="{t["line"]}" stroke-width="0.9"/>'
            f'<circle cx="{cx + 11}" cy="{y + 13}" r="2.2" fill="{dot_color}"/>'
            f'<text x="{cx + 20}" y="{y + 17}" font-family="{MONO}" font-size="10.5" fill="{t["ink"]}">{esc(lbl)}</text>'
        )
        cx += w + 8
    return "\n  ".join(out)


def build_toolkit(t: dict[str, str]) -> str:
    r = t["radius"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="222" viewBox="0 0 880 222" role="img" aria-label="Toolkit, Hardware and Setup">
  <rect x="0.5" y="0.5" width="292" height="221" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="20" y="30" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['secondary']}">CODE &amp; MEDIA PIPELINE</text>
  <line x1="20" y1="41" x2="272" y2="41" stroke="{t['line']}" stroke-width="1"/>
  {chip_row(t, 20, 56, ["C", "Python", "SwiftUI"], t["accent_hi"])}
  {chip_row(t, 20, 91, ["JavaScript", "HTML / CSS"], t["secondary"])}
  {chip_row(t, 20, 126, ["FFmpeg", "ExifTool"], t["warn_hi"])}
  {chip_row(t, 20, 161, ["Node.js", "RFC 6455"], t["ink3"])}

  <rect x="304.5" y="0.5" width="292" height="221" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="324" y="30" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['secondary']}">SETUP &amp; ENVIRONMENT</text>
  <line x1="324" y1="41" x2="576" y2="41" stroke="{t['line']}" stroke-width="1"/>
  {chip_row(t, 324, 56, ["Apple Silicon (macOS)"], t["accent_hi"])}
  {chip_row(t, 324, 91, ["Xcode", "VS Code"], t["secondary"])}
  {chip_row(t, 324, 126, ["JupyterLab", "Git"], t["warn_hi"])}
  {chip_row(t, 324, 161, ["CrossOver", "Whisky"], t["ink3"])}

  <rect x="608.5" y="0.5" width="271" height="221" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="628" y="30" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['secondary']}">GLASS &amp; BENCH</text>
  <line x1="628" y1="41" x2="859" y2="41" stroke="{t['line']}" stroke-width="1"/>
  {chip_row(t, 628, 56, ["Sony DSC-WX150"], t["accent_hi"])}
  {chip_row(t, 628, 91, ["Sony DSC-W110"], t["secondary"])}
  {chip_row(t, 628, 126, ["DIY Electronics"], t["warn_hi"])}
  {chip_row(t, 628, 161, ["AVCHD", "CCD"], t["ink3"])}
</svg>"""


def build_telemetry(t: dict[str, str], stats: dict) -> str:
    r = t["radius"]
    hourly = stats["hourly_ist"]
    max_h = max(hourly) if max(hourly) > 0 else 1
    bar_els = []
    chart_x0, chart_y_bot, chart_h = 24, 240, 102
    bar_w, gap = 14, 5.2
    for h in range(24):
        cnt = hourly[h]
        bh = max(2, int((cnt / max_h) * chart_h)) if cnt > 0 else 2
        bx = chart_x0 + h * (bar_w + gap)
        is_night = (h >= 22 or h < 5)
        fill = t["bar_night"] if (is_night and cnt > 0) else (t["bar_day"] if cnt > 0 else t["bg3"])
        bar_els.append(f'<rect x="{bx:.1f}" y="{chart_y_bot - bh}" width="{bar_w}" height="{bh}" rx="2" fill="{fill}" fill-opacity="0.95"/>')
        if h % 3 == 0 or h == 23:
            bar_els.append(f'<text x="{bx + bar_w/2:.1f}" y="256" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t["ink3"]}">{h:02d}</text>')

    night_bands = (
        f'<rect x="{chart_x0 - 2}" y="{chart_y_bot - chart_h - 6}" width="{5 * (bar_w + gap) - gap + 4:.1f}" height="{chart_h + 10}" rx="3" fill="{t["accent"]}" fill-opacity="0.07" stroke="{t["accent_soft"]}" stroke-width="0.6" stroke-dasharray="2 3"/>'
        f'<rect x="{chart_x0 + 22 * (bar_w + gap) - 2:.1f}" y="{chart_y_bot - chart_h - 6}" width="{2 * (bar_w + gap) - gap + 4:.1f}" height="{chart_h + 10}" rx="3" fill="{t["accent"]}" fill-opacity="0.07" stroke="{t["accent_soft"]}" stroke-width="0.6" stroke-dasharray="2 3"/>'
    )

    lcols = t["lang_colors"].split(",")
    lang_els = []
    ly = 148
    for idx, lang in enumerate(stats["languages"][:6]):
        lw = max(3, int((lang["pct"] / 100.0) * 308))
        lcol = lcols[idx % len(lcols)]
        lang_els.append(
            f'<text x="546" y="{ly}" font-family="{MONO}" font-size="10" fill="{t["ink"]}">{esc(lang["name"])}</text>'
            f'<text x="854" y="{ly}" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t["ink3"]}">{lang["pct"]:.1f}%</text>'
            f'<rect x="546" y="{ly + 7.5}" width="308" height="4.5" rx="2" fill="{t["bg3"]}"/>'
            f'<rect x="546" y="{ly + 7.5}" width="{lw}" height="4.5" rx="2" fill="{lcol}"/>'
        )
        ly += 21.8

    kpis = [
        (f"{stats['total_contributions']:,}", "contributions", "past 12 months", t["ink"]),
        (f"{stats['active_days']}", "active days", "public calendar", t["ink"]),
        (f"{stats['night_owl_pct']}%", "night-owl commits", "22:00 – 04:59 IST", t["accent_hi"]),
        (f"{stats['original_repos']}", "original repos", f"{stats['public_repos']} public · {stats['total_stars']}★", t["secondary"]),
    ]
    kpi_els = []
    kx = 0
    for val, lbl, sub, col in kpis:
        kpi_els.append(
            f'<rect x="{kx + 0.5}" y="0.5" width="210" height="90" rx="{r}" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1"/>'
            f'<text x="{kx + 20}" y="44" font-family="{SANS}" font-size="30" font-weight="700" letter-spacing="-0.8" fill="{col}">{esc(val)}</text>'
            f'<text x="{kx + 20}" y="64" font-family="{MONO}" font-size="10.5" fill="{t["ink2"]}">{esc(lbl)}</text>'
            f'<text x="{kx + 20}" y="79" font-family="{MONO}" font-size="9" fill="{t["ink3"]}">{esc(sub)}</text>'
        )
        kx += 223

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="282" viewBox="0 0 880 282" role="img" aria-label="GitHub Telemetry and Night-Owl Rhythm">
  {''.join(kpi_els)}
  <rect x="0.5" y="104.5" width="512" height="177" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="24" y="128" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['secondary']}">COMMIT RHYTHM BY HOUR (IST)</text>
  <text x="488" y="128" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t['night_label']}">■ 22:00 – 04:59 ({stats['night_owl_commits']}/{stats['total_commits']})</text>
  {night_bands}
  {''.join(bar_els)}
  <text x="24" y="272" font-family="{MONO}" font-size="8.5" fill="{t['ink3']}">auto-updated via GitHub Actions · {esc(stats['updated_at'])}</text>

  <rect x="524.5" y="104.5" width="355" height="177" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="546" y="128" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['secondary']}">LANGUAGES</text>
  <text x="854" y="128" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t['ink3']}">original repos</text>
  {''.join(lang_els)}
</svg>"""


def build_logbook(t: dict[str, str]) -> str:
    r = t["radius"]
    milestones = [
        ("2026.05", "Joined GitHub", "Started account", "from Dehradun", False),
        ("2026.08", "First-Year Labs", "C & Python", "core coursework", False),
        ("2026.10", "PBL Lead Dev", "Restaurant system", "OOP & analytics", False),
        ("2026.12", "Native SwiftUI", "Sony Memories Mac", "& WhatWeUpTo!", True),
        ("2026.12", "Multiplayer", "SussyBaka", "raw WebSockets", True),
    ]
    nodes = []
    xs = [90, 265, 440, 615, 790]
    for (date, title, l1, l2, active), x in zip(milestones, xs):
        dot_fill = t["accent_hi"] if active else t["secondary"]
        ring = f'<circle cx="{x}" cy="44" r="9" fill="{t["accent"]}" fill-opacity="0.22"/>' if active else ""
        nodes.append(
            f'{ring}'
            f'<circle cx="{x}" cy="44" r="4.5" fill="{dot_fill}" stroke="{t["bg"]}" stroke-width="1.5"/>'
            f'<text x="{x}" y="27" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{t["accent_hi"] if active else t["ink3"]}">{date}</text>'
            f'<text x="{x}" y="70" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="600" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text x="{x}" y="87" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{t["ink2"]}">{esc(l1)}</text>'
            f'<text x="{x}" y="101" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{t["ink3"]}">{esc(l2)}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="122" viewBox="0 0 880 122" role="img" aria-label="2026 Build Logbook Timeline">
  <rect x="0.5" y="0.5" width="879" height="121" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <line x1="60" y1="44" x2="820" y2="44" stroke="{t['line_hi']}" stroke-width="1.2"/>
  <line x1="615" y1="44" x2="820" y2="44" stroke="{t['accent']}" stroke-width="1.6" stroke-opacity="0.8"/>
  {''.join(nodes)}
</svg>"""


def build_afterhours(t: dict[str, str]) -> str:
    r = t["radius"]
    cards = [
        (0, 0, "01", "ON ROTATION", "alt · indie · hip-hop",
         ["Radiohead · Arctic Monkeys · Nirvana", "Lana Del Rey · Laufey · Olivia Dean", "Chaar Diwari · Arpit Bala · Gini · Pritam"]),
        (1, 0, "02", "CINEMA", "psychological & surreal",
         ["Fight Club  ·  Whiplash", "Taxi Driver  ·  Being John Malkovich", "dark pacing, sharp cuts, late viewings"]),
        (2, 0, "03", "GARAGE & SCALE", "bikes · die-cast",
         ["Activa 6G · CB350RS", "Classic 350 · XSR155", "Hot Wheels · die-cast · RC drift cars"]),
        (0, 1, "04", "STORY GAMES", "single-player",
         ["GTA IV & V · Subnautica: Below Zero", "LiS 2 · Heavy Rain · Tomb Raider", "DDLC · DBZ: Kakarot · NFS MW '12"]),
        (1, 1, "05", "COMPETITIVE", "online queue",
         ["Valorant  ·  FIFA  ·  PUBG", "Dragon Ball FighterZ · Phasmophobia", "macOS gaming via CrossOver / Whisky"]),
        (2, 1, "06", "IRON & FUEL", "gym · sports",
         ["Gym · PPL / Upper split", "Football  ·  arm wrestling", "High-protein cooking & nutrition"]),
    ]
    els = []
    cw, ch = 285, 118
    for col, row, num, title, sub, lines in cards:
        x = col * (cw + 12.5)
        y = row * (ch + 12)
        text_els = "".join(
            f'<text x="{x + 18}" y="{y + 62 + idx * 19}" font-family="{MONO}" font-size="9.5" fill="{t["ink2"] if idx < 2 else t["ink3"]}">{esc(line)}</text>'
            for idx, line in enumerate(lines)
        )
        els.append(
            f'<rect x="{x + 0.5:.1f}" y="{y + 0.5:.1f}" width="{cw}" height="{ch}" rx="{r}" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1"/>'
            f'<text x="{x + 18}" y="{y + 26}" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t["accent_hi"]}">{num}</text>'
            f'<text x="{x + 38}" y="{y + 26}" font-family="{SANS}" font-size="12.5" font-weight="700" letter-spacing="0.4" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text x="{x + cw - 16}" y="{y + 25.5}" text-anchor="end" font-family="{MONO}" font-size="8.2" fill="{t["ink3"]}">{esc(sub)}</text>'
            f'<line x1="{x + 18}" y1="{y + 37}" x2="{x + cw - 16}" y2="{y + 37}" stroke="{t["line"]}" stroke-width="0.9"/>'
            + text_els
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="249" viewBox="0 0 880 249" role="img" aria-label="After Hours: Music, Cinema, Games, Garage and Training">
  {''.join(els)}
</svg>"""


def build_footer(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="52" viewBox="0 0 880 52" role="img" aria-label="Footer">
  <defs>
    <style>
      .blink {{ animation: b 1.6s steps(1) infinite; }}
      @keyframes b {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.2; }} }}
    </style>
  </defs>
  <line x1="20" y1="12" x2="860" y2="12" stroke="{t['line']}" stroke-width="1" stroke-dasharray="3 5"/>
  <text x="440" y="37.5" text-anchor="middle" font-family="{MONO}" font-size="10.2" letter-spacing="0.9" fill="{t['ink3']}"><tspan fill="{t['accent_hi']}" class="blink">●</tspan>  {esc(t['footer_text'])}  <tspan fill="{t['secondary']}" class="blink">_</tspan></text>
</svg>"""


def generate(theme_name: str, out_dir: Path) -> None:
    t = THEMES[theme_name]
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    if theme_name == "avengers":
        hero = build_hero_avengers(t)
    elif theme_name == "bunker":
        hero = build_hero_bunker(t)
    else:
        hero = build_hero_mfdoom(t)

    write_svg(out_dir, "hero.svg", hero)
    build_links(out_dir, t)
    write_svg(out_dir, "about.svg", build_about(t, stats))
    build_section_bar(out_dir, t, "sec-projects.svg", "01", "Selected Work", "6 original repos · tap any card")
    build_projects(out_dir, t)
    build_section_bar(out_dir, t, "sec-toolkit.svg", "02", "Toolkit & Rig", "languages, mac setup & cameras")
    write_svg(out_dir, "toolkit.svg", build_toolkit(t))
    build_section_bar(out_dir, t, "sec-telemetry.svg", "03", "Telemetry", "public activity · refreshed daily")
    write_svg(out_dir, "telemetry.svg", build_telemetry(t, stats))
    build_section_bar(out_dir, t, "sec-logbook.svg", "04", "Logbook", "2026 milestones")
    write_svg(out_dir, "logbook.svg", build_logbook(t))
    build_section_bar(out_dir, t, "sec-afterhours.svg", "05", "After Hours", "music · film · games · garage · iron")
    write_svg(out_dir, "afterhours.svg", build_afterhours(t))
    write_svg(out_dir, "footer.svg", build_footer(t))
    print(f"Generated [{theme_name}] SVGs in {out_dir}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--theme", choices=sorted(THEMES.keys()), default="avengers")
    parser.add_argument("--out", type=Path, default=ROOT / "assets")
    args = parser.parse_args()
    generate(args.theme, args.out)


if __name__ == "__main__":
    main()
