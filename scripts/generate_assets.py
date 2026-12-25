#!/usr/bin/env python3
"""Generate cohesive, classy Avengers: Doomsday SVGs for AyushmaanSingh-git.

Features:
  - Cross-platform baked Copperplate Light vector title with Doom forged-stroke,
    sweeping metallic/emerald sheen, rotating incursion sigil, visor scanner,
    rising energy embers, and subtle micro-slice incursion flicker.
  - Crisp vertical mechanical scroll-reel tagline ticker (zero fade ghosting).
  - Calm, editorial monospace typography system across every card.
  - Pure SVG + CSS keyframes (zero JS — compatible with GitHub's camo proxy).
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

from hero_title_data import TITLE_PATH, TITLE_WIDTH

ROOT = Path(__file__).resolve().parent.parent
STATS_PATH = Path(__file__).resolve().parent / "stats_data.json"

MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, Menlo, Monaco, Consolas, 'Liberation Mono', monospace"

THEMES: dict[str, dict[str, str]] = {
    "avengers": {
        "bg": "#0b0e0c",
        "bg2": "#111613",
        "bg3": "#171d19",
        "line": "#222b26",
        "line_hi": "#35443c",
        "ink": "#e3eae5",
        "ink2": "#9aa89f",
        "ink3": "#67766d",
        "ink4": "#3d4942",
        "accent": "#348a63",       # Latverian deep emerald
        "accent_hi": "#5ec492",    # visor slit emerald
        "accent_soft": "#1f4734",
        "secondary": "#a6b5aa",    # brushed titanium
        "warn": "#9e2e2e",         # incursion oxblood
        "warn_hi": "#cc4848",
        "ok": "#5ec492",
        "sec_prefix": "SECTOR",
        "frame_prefix": "dossier",
        "lab_prefix": "archive",
        "footer_text": "end of transmission  ·  earth-616 / dehradun",
        "hero_bg1": "#101613",
        "hero_bg2": "#090c0a",
        "hero_bg3": "#131a16",
        "palette_label": "palette · obsidian / emerald / titanium",
        "swatches": "#e3eae5,#5ec492,#285e45,#9e2e2e,#141916",
        "lang_colors": "#5ec492,#a6b5aa,#e3eae5,#348a63,#67766d,#9e2e2e",
        "bar_night": "#5ec492",
        "bar_day": "#47564d",
        "night_label": "#5ec492",
        "radius": "10",
    },
}


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def write_svg(out_dir: Path, name: str, content: str) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / name).write_text(content.strip() + "\n", encoding="utf-8")


def section_header(t: dict[str, str], x: int, y: int, width: int, index: str, title: str, right_note: str) -> str:
    return f"""
  <g>
    <text x="{x}" y="{y}" font-family="{MONO}" font-size="10.5" font-weight="500" letter-spacing="1.2" fill="{t['accent_hi']}">{esc(index)}</text>
    <text x="{x + 24}" y="{y}" font-family="{MONO}" font-size="13.5" font-weight="500" letter-spacing="0.4" fill="{t['ink']}">{esc(title.lower())}</text>
    <text x="{x + width}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="0.5" fill="{t['ink3']}">{esc(right_note)}</text>
    <line x1="{x}" y1="{y + 11}" x2="{x + width}" y2="{y + 11}" stroke="{t['line']}" stroke-width="1"/>
    <line x1="{x}" y1="{y + 11}" x2="{x + 68}" y2="{y + 11}" stroke="{t['accent']}" stroke-width="1.5"/>
  </g>"""


def build_hero_avengers(t: dict[str, str]) -> str:
    # Subtle hexagonal incursion background grid
    hex_lines = []
    for row in range(6):
        for col in range(13):
            cx = col * 74 + (37 if row % 2 else 0) - 20
            cy = row * 52 + 8
            pts = " ".join(
                f"{cx + 24 * dx:.1f},{cy + 24 * dy:.1f}"
                for dx, dy in [(0, -1), (0.866, -0.5), (0.866, 0.5), (0, 1), (-0.866, 0.5), (-0.866, -0.5)]
            )
            hex_lines.append(f'<polygon points="{pts}" fill="none" stroke="{t["accent"]}" stroke-width="0.55" stroke-opacity="0.065"/>')
    hex_svg = "\n    ".join(hex_lines)

    # Center coordinates for baked Copperplate Light vector title
    title_x = (880.0 - TITLE_WIDTH) / 2.0
    title_y = 132.0

    # Rising emerald embers (cx, start_y, r, dur, delay)
    embers = [
        (164, 260, 1.3, 6.2, 0.0),
        (258, 268, 1.0, 5.4, -1.8),
        (338, 256, 1.5, 7.1, -3.1),
        (410, 270, 1.0, 5.8, -0.7),
        (492, 262, 1.4, 6.6, -2.4),
        (566, 266, 1.1, 5.2, -4.0),
        (652, 258, 1.3, 6.9, -1.2),
        (728, 264, 1.0, 5.9, -2.9),
    ]
    ember_svg = "\n    ".join(
        f'<circle cx="{ex}" cy="{ey}" r="{er}" fill="{t["accent_hi"]}" opacity="0">'
        f'<animate attributeName="cy" values="{ey};{ey - 175}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;0.55;0.25;0" keyTimes="0;0.25;0.7;1" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
        f'</circle>'
        for ex, ey, er, dur, delay in embers
    )

    # Tagline vertical scroll reel (4 distinct lines + clone of line 1 for seamless mechanical loop)
    taglines = [
        "builds native macOS tools in SwiftUI",
        "shoots vintage CCD compact cameras",
        "night-owl coding in C, Python & Swift",
        "wrenches on bikes between commits",
        "builds native macOS tools in SwiftUI",
    ]
    reel_items = "\n        ".join(
        f'<text x="20" y="{19 + i * 30}" font-family="{MONO}" font-size="11.5" font-weight="400" letter-spacing="0.55" fill="{t["ink"]}">{esc(line)}</text>'
        for i, line in enumerate(taglines)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="284" viewBox="0 0 880 284" role="img" aria-label="Ayushmaan Singh — Avengers: Doomsday">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['hero_bg1']}"/>
      <stop offset="50%" stop-color="{t['hero_bg2']}"/>
      <stop offset="100%" stop-color="{t['hero_bg3']}"/>
    </linearGradient>

    <radialGradient id="greenAura" cx="50%" cy="46%" r="50%">
      <stop offset="0%" stop-color="{t['accent_hi']}" stop-opacity="0.22"/>
      <stop offset="52%" stop-color="{t['accent']}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{t['hero_bg2']}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="incursionRed" cx="92%" cy="90%" r="42%">
      <stop offset="0%" stop-color="{t['warn']}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{t['hero_bg2']}" stop-opacity="0"/>
    </radialGradient>

    <!-- Brushed titanium + sweeping Latverian emerald specular sheen -->
    <linearGradient id="doomMetal" x1="-35%" y1="0%" x2="10%" y2="0%" gradientUnits="objectBoundingBox">
      <stop offset="0%" stop-color="#9aa89f"/>
      <stop offset="32%" stop-color="#dbe4de"/>
      <stop offset="48%" stop-color="#5ec492"/>
      <stop offset="58%" stop-color="#f7fbf8"/>
      <stop offset="72%" stop-color="#b4c2b8"/>
      <stop offset="100%" stop-color="#8c9c92"/>
      <animate attributeName="x1" values="-80%;130%;130%" keyTimes="0;0.55;1" dur="4.8s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="-10%;200%;200%" keyTimes="0;0.55;1" dur="4.8s" repeatCount="indefinite"/>
    </linearGradient>

    <linearGradient id="scanBeam" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['accent_hi']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent_hi']}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{t['accent_hi']}" stop-opacity="0"/>
    </linearGradient>

    <!-- Vertical scroll-reel slot masks (soft physical roll-in / roll-out shadow) -->
    <linearGradient id="reelFadeTop" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0b0f0d" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#0b0f0d" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="reelFadeBot" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0b0f0d" stop-opacity="0"/>
      <stop offset="100%" stop-color="#0b0f0d" stop-opacity="0.95"/>
    </linearGradient>

    <filter id="doomGlow" x="-8%" y="-25%" width="116%" height="150%">
      <feGaussianBlur stdDeviation="3.2" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <path id="titleGlyphs" d="{TITLE_PATH}"/>

    <clipPath id="clip"><rect x="0.5" y="0.5" width="879" height="283" rx="10"/></clipPath>
    <clipPath id="reelClip"><rect x="0" y="0" width="388" height="30"/></clipPath>
    <clipPath id="sliceA"><rect x="{title_x - 10:.1f}" y="{title_y - 36:.1f}" width="{TITLE_WIDTH + 20:.1f}" height="10"/></clipPath>
    <clipPath id="sliceB"><rect x="{title_x - 10:.1f}" y="{title_y - 14:.1f}" width="{TITLE_WIDTH + 20:.1f}" height="9"/></clipPath>

    <style>
      .pulse {{ animation: p 2.4s ease-in-out infinite; }}
      .auraPulse {{ animation: ap 4.4s ease-in-out infinite; }}
      .slit {{ animation: sl 3.6s ease-in-out infinite; }}
      .sigil {{ transform-origin: 440px 142px; animation: rot 36s linear infinite; }}
      .sigilRev {{ transform-origin: 440px 142px; animation: rotRev 48s linear infinite; }}

      /* Forged steel stroke trace on load + gentle rim glow */
      .titleStroke {{
        stroke-dasharray: 240;
        stroke-dashoffset: 240;
        animation: forge 2.1s cubic-bezier(0.22, 1, 0.36, 1) forwards, rimBreath 4.8s ease-in-out 2.1s infinite;
      }}
      .titleFill {{
        opacity: 0;
        animation: solidify 1.4s ease-out 0.65s forwards;
      }}
      .glitchA {{
        opacity: 0;
        animation: gA 5.8s steps(1) infinite;
      }}
      .glitchB {{
        opacity: 0;
        animation: gB 5.8s steps(1) infinite;
      }}

      /* Silky vertical scroll reel (zero fading!) */
      .reel {{
        animation: scrollReel 13s cubic-bezier(0.76, 0, 0.24, 1) infinite;
      }}

      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.28; }} }}
      @keyframes ap {{ 0%, 100% {{ opacity: 0.68; }} 50% {{ opacity: 1; }} }}
      @keyframes sl {{ 0%, 100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
      @keyframes rot {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes rotRev {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes forge {{
        from {{ stroke-dashoffset: 240; opacity: 1; }}
        to {{ stroke-dashoffset: 0; opacity: 0.58; }}
      }}
      @keyframes rimBreath {{
        0%, 100% {{ opacity: 0.38; }}
        50% {{ opacity: 0.85; }}
      }}
      @keyframes solidify {{
        from {{ opacity: 0; }}
        to {{ opacity: 1; }}
      }}
      @keyframes gA {{
        0%, 88%, 92%, 95%, 100% {{ opacity: 0; transform: translateX(0); }}
        89% {{ opacity: 0.72; transform: translateX(-3px); }}
        90% {{ opacity: 0.5; transform: translateX(2.5px); }}
        93% {{ opacity: 0.62; transform: translateX(-1.5px); }}
      }}
      @keyframes gB {{
        0%, 88%, 91%, 94%, 100% {{ opacity: 0; transform: translateX(0); }}
        89.5% {{ opacity: 0.58; transform: translateX(3.5px); }}
        92.5% {{ opacity: 0.45; transform: translateX(-2px); }}
      }}
      @keyframes scrollReel {{
        0%, 19%   {{ transform: translateY(0px); }}
        25%, 44%  {{ transform: translateY(-30px); }}
        50%, 69%  {{ transform: translateY(-60px); }}
        75%, 94%  {{ transform: translateY(-90px); }}
        100%      {{ transform: translateY(-120px); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#clip)">
    <rect width="880" height="284" fill="url(#bg)"/>
    {hex_svg}
    <rect width="880" height="284" fill="url(#greenAura)" class="auraPulse"/>
    <rect width="880" height="284" fill="url(#incursionRed)"/>

    <!-- Slowly rotating multiverse incursion sigil rings -->
    <g class="sigil" opacity="0.22">
      <circle cx="440" cy="142" r="126" fill="none" stroke="{t['accent_hi']}" stroke-width="0.8" stroke-dasharray="14 8 3 8"/>
      <polygon points="440,20 546,81 546,203 440,264 334,203 334,81" fill="none" stroke="{t['accent']}" stroke-width="0.7"/>
    </g>
    <g class="sigilRev" opacity="0.18">
      <circle cx="440" cy="142" r="102" fill="none" stroke="{t['secondary']}" stroke-width="0.7" stroke-dasharray="2 7"/>
      <polygon points="440,46 523,94 523,190 440,238 357,190 357,94" fill="none" stroke="{t['warn_hi']}" stroke-width="0.55" stroke-dasharray="8 12"/>
    </g>

    <!-- Latverian armored hood + visor silhouette -->
    <g transform="translate(440, 144)" opacity="0.30">
      <path d="M 0,-116 L 74,-76 L 104,34 L 66,114 L 0,128 L -66,114 L -104,34 L -74,-76 Z" fill="#0b120e" stroke="{t['accent']}" stroke-width="1.2"/>
      <path d="M 0,-94 L 54,-60 L 62,26 L 40,88 L 0,100 L -40,88 L -62,26 L -54,-60 Z" fill="none" stroke="{t['secondary']}" stroke-width="0.95"/>
      <path d="M -50,-18 L -10,-6 L 0,-26 L 10,-6 L 50,-18" fill="none" stroke="{t['secondary']}" stroke-width="1.1"/>
      <line x1="0" y1="-94" x2="0" y2="100" stroke="{t['accent']}" stroke-width="0.8" stroke-opacity="0.55"/>
      <!-- Glowing emerald eye slits -->
      <polygon points="-44,-6 -15,0 -19,8 -42,3" fill="{t['accent_hi']}" class="slit"/>
      <polygon points="44,-6 15,0 19,8 42,3" fill="{t['accent_hi']}" class="slit"/>
      <!-- Steel jaw vents -->
      <g stroke="{t['secondary']}" stroke-width="1" stroke-opacity="0.72">
        <line x1="-22" y1="42" x2="-22" y2="74"/>
        <line x1="-11" y1="40" x2="-11" y2="80"/>
        <line x1="11" y1="40" x2="11" y2="80"/>
        <line x1="22" y1="42" x2="22" y2="74"/>
      </g>
    </g>

    <!-- Drifting emerald energy embers -->
    {ember_svg}

    <!-- Sweeping horizontal Latverian scanner beam -->
    <rect x="0" y="-20" width="880" height="14" fill="url(#scanBeam)" opacity="0.22">
      <animate attributeName="y" values="-18;290;290" keyTimes="0;0.7;1" dur="6.4s" repeatCount="indefinite"/>
    </rect>

    <!-- Corner armored clasp brackets -->
    <g stroke="{t['accent']}" stroke-width="1.4" fill="none" stroke-opacity="0.88">
      <path d="M 18 46 L 18 24 L 30 14 L 54 14"/>
      <path d="M 826 14 L 850 14 L 862 24 L 862 46"/>
      <path d="M 18 238 L 18 260 L 30 270 L 54 270"/>
      <path d="M 826 270 L 850 270 L 862 260 L 862 238"/>
    </g>
    <circle cx="32" cy="24" r="1.8" fill="{t['secondary']}" opacity="0.55"/>
    <circle cx="848" cy="24" r="1.8" fill="{t['secondary']}" opacity="0.55"/>
    <circle cx="32" cy="260" r="1.8" fill="{t['secondary']}" opacity="0.55"/>
    <circle cx="848" cy="260" r="1.8" fill="{t['secondary']}" opacity="0.55"/>

    <!-- Top HUD -->
    <g font-family="{MONO}" font-size="9.5" letter-spacing="1.2">
      <circle cx="56" cy="34" r="3.2" fill="{t['accent_hi']}" class="pulse"/>
      <text x="66" y="37.5" fill="{t['ink']}" font-weight="500">doomsday</text>
      <text x="148" y="37.5" fill="{t['ink3']}">earth-616 · latveria protocol</text>
      <text x="824" y="37.5" text-anchor="end" fill="{t['warn_hi']}">incursion · night shift</text>
    </g>

    <!-- Hero Title: Baked Copperplate Light vector glyphs with Doom forge + metallic sheen + micro-slice glitch -->
    <!-- Soft outer emerald halo -->
    <g transform="translate({title_x:.1f}, {title_y:.1f})" opacity="0.45" filter="url(#doomGlow)">
      <use href="#titleGlyphs" fill="none" stroke="{t['accent_hi']}" stroke-width="1.6"/>
    </g>
    <!-- Main brushed-titanium metallic fill with animated diagonal sheen -->
    <g transform="translate({title_x:.1f}, {title_y:.1f})" class="titleFill">
      <use href="#titleGlyphs" fill="url(#doomMetal)"/>
    </g>
    <!-- Forged-in emerald hairline stroke -->
    <g transform="translate({title_x:.1f}, {title_y:.1f})" class="titleStroke">
      <use href="#titleGlyphs" fill="none" stroke="{t['accent_hi']}" stroke-width="0.95" stroke-linejoin="round"/>
    </g>
    <!-- Brief incursion glitch slice echoes -->
    <g clip-path="url(#sliceA)" class="glitchA">
      <g transform="translate({title_x:.1f}, {title_y:.1f})">
        <use href="#titleGlyphs" fill="{t['accent_hi']}"/>
      </g>
    </g>
    <g clip-path="url(#sliceB)" class="glitchB">
      <g transform="translate({title_x:.1f}, {title_y:.1f})">
        <use href="#titleGlyphs" fill="{t['warn_hi']}"/>
      </g>
    </g>

    <!-- Vertical mechanical scroll-reel tagline ticker (zero fade!) -->
    <g transform="translate(246, 152)">
      <rect x="0" y="0" width="388" height="30" rx="4" fill="#0a0e0c" fill-opacity="0.86" stroke="{t['accent_soft']}" stroke-width="0.9"/>
      <!-- Tiny pinned emerald prompt caret -->
      <text x="9" y="19" font-family="{MONO}" font-size="11.5" fill="{t['accent_hi']}" opacity="0.9">›</text>
      <!-- Clipped vertical scrolling stack -->
      <g clip-path="url(#reelClip)">
        <g class="reel">
        {reel_items}
        </g>
      </g>
      <!-- Soft inner top & bottom shadows so lines roll cleanly in/out -->
      <rect x="1" y="1" width="386" height="5" fill="url(#reelFadeTop)"/>
      <rect x="1" y="24" width="386" height="5" fill="url(#reelFadeBot)"/>
      <!-- Tiny right-side reel indicator -->
      <rect x="378" y="8" width="2" height="14" rx="1" fill="{t['line_hi']}"/>
      <rect x="378" y="8" width="2" height="4" rx="1" fill="{t['accent_hi']}">
        <animate attributeName="y" values="8;11.3;14.6;18;8" keyTimes="0;0.25;0.5;0.75;1" dur="13s" repeatCount="indefinite"/>
      </rect>
    </g>

    <text x="440" y="209" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="1.6" fill="{t['ink2']}">b.tech cse  ·  graphic era  ·  dehradun</text>

    <!-- Bottom armored telemetry bar -->
    <line x1="54" y1="238" x2="826" y2="238" stroke="{t['line_hi']}" stroke-width="0.9"/>
    <line x1="54" y1="238" x2="290" y2="238" stroke="{t['accent']}" stroke-width="1.8"/>
    <line x1="720" y1="238" x2="826" y2="238" stroke="{t['warn']}" stroke-width="1.8"/>
    <text x="56" y="256" font-family="{MONO}" font-size="9" letter-spacing="1.0" fill="{t['ink3']}">dsc-wx150 · apple silicon · c / python / swift</text>
    <text x="824" y="256" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="1.0" fill="{t['accent_hi']}">file 026 · active</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="283" rx="10" fill="none" stroke="{t['line_hi']}" stroke-width="1"/>
</svg>"""


def build_link_pill(out_dir: Path, t: dict[str, str], filename: str, label: str, sub: str, icon_path: str, accent: bool = False) -> None:
    r = t["radius"]
    border = t["accent_soft"] if accent else t["line"]
    dot = (
        f'<circle cx="192" cy="21" r="2.6" fill="{t["accent_hi"]}">'
        f'<animate attributeName="opacity" values="1;0.28;1" dur="2.6s" repeatCount="indefinite"/></circle>'
        if accent else ""
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="210" height="42" viewBox="0 0 210 42" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="209" height="41" rx="{r}" fill="{t['bg']}" stroke="{border}" stroke-width="1"/>
  <g transform="translate(17, 12.5)" stroke="{t['accent_hi'] if accent else t['secondary']}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" fill="none">
    {icon_path}
  </g>
  <text x="43" y="19.5" font-family="{MONO}" font-size="11.2" font-weight="500" letter-spacing="0.2" fill="{t['ink']}">{esc(label.lower())}</text>
  <text x="43" y="32.5" font-family="{MONO}" font-size="8.4" fill="{t['ink3']}">{esc(sub)}</text>
  {dot}
</svg>"""
    write_svg(out_dir, filename, svg)


def build_links(out_dir: Path, t: dict[str, str]) -> None:
    build_link_pill(
        out_dir, t, "link-email.svg", "email", "singh.ayushmaan.2008",
        '<rect x="1" y="2.5" width="15" height="12" rx="2"/><path d="M1.5 3.5L8.5 9l7-5.5"/>',
        accent=True,
    )
    build_link_pill(
        out_dir, t, "link-instagram.svg", "instagram", "@teen.spiritphase",
        f'<rect x="1.5" y="1.5" width="14" height="14" rx="4"/><circle cx="8.5" cy="8.5" r="3.2"/><circle cx="12.5" cy="4.5" r="0.8" fill="{t["secondary"]}" stroke="none"/>',
    )
    build_link_pill(
        out_dir, t, "link-spotify.svg", "spotify", "on rotation",
        '<circle cx="8.5" cy="8.5" r="7"/><path d="M4.8 6.8c2.6-.7 5.3-.5 7.4.6M5.4 9.5c2.1-.5 4.2-.4 5.9.5M6.1 12c1.6-.4 3.2-.2 4.5.4"/>',
    )
    build_link_pill(
        out_dir, t, "link-linkedin.svg", "linkedin", "ayushmaan-singh",
        '<rect x="1.5" y="1.5" width="14" height="14" rx="2.5"/><path d="M5.2 7.2V12M5.2 4.8v.1M8.5 12V7.2M8.5 8.8c0-1.6 3.5-1.9 3.5.4V12"/>',
    )


def build_about(t: dict[str, str], stats: dict) -> str:
    r = t["radius"]
    sw = t["swatches"].split(",")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="236" viewBox="0 0 880 236" role="img" aria-label="About and Current Focus">
  <rect x="0.5" y="0.5" width="532" height="235" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="26" y="34" font-family="{MONO}" font-size="10.2" font-weight="500" letter-spacing="1.0" fill="{t['accent_hi']}">about</text>
  <text x="506" y="34" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['ink3']}">est. may 2026</text>
  <line x1="26" y1="45" x2="506" y2="45" stroke="{t['line']}" stroke-width="1"/>
  <line x1="26" y1="45" x2="96" y2="45" stroke="{t['accent']}" stroke-width="1.2">
    <animate attributeName="x1" values="26;436;26" dur="9s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="96;506;96" dur="9s" repeatCount="indefinite"/>
  </line>

  <text x="26" y="75" font-family="{MONO}" font-size="12" font-weight="400" fill="{t['ink']}">1st-year B.Tech CSE undergrad at Graphic Era, Dehradun.</text>
  <text x="26" y="100" font-family="{MONO}" font-size="11.5" fill="{t['ink2']}">I build small, sharp tools that solve annoyances I actually</text>
  <text x="26" y="121" font-family="{MONO}" font-size="11.5" fill="{t['ink2']}">hit — from offloading 50p AVCHD clips off an old Sony</text>
  <text x="26" y="142" font-family="{MONO}" font-size="11.5" fill="{t['ink2']}">Cyber-shot on Apple Silicon to taming noisy college WhatsApp</text>
  <text x="26" y="163" font-family="{MONO}" font-size="11.5" fill="{t['ink2']}">groups with on-device Apple Intelligence.</text>

  <line x1="26" y1="186" x2="506" y2="186" stroke="{t['line']}" stroke-width="1" stroke-dasharray="3 4"/>
  <text x="26" y="211" font-family="{MONO}" font-size="10" fill="{t['ink3']}">core:</text>
  <text x="72" y="211" font-family="{MONO}" font-size="10" fill="{t['secondary']}">C · Python · SwiftUI · FFmpeg · ExifTool</text>
  <text x="506" y="211" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t['accent_hi']}">night-owl: {stats['night_owl_pct']}%</text>

  <rect x="546.5" y="0.5" width="333" height="150" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="570" y="34" font-family="{MONO}" font-size="10.2" font-weight="500" letter-spacing="1.0" fill="{t['accent_hi']}">now</text>
  <circle cx="854" cy="30" r="3" fill="{t['accent_hi']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <line x1="570" y1="45" x2="856" y2="45" stroke="{t['line']}" stroke-width="1"/>

  <g font-family="{MONO}" font-size="11">
    <circle cx="574" cy="68" r="2.4" fill="{t['accent_hi']}"/>
    <text x="586" y="72" fill="{t['ink']}" font-weight="500">shipping</text>
    <text x="662" y="72" fill="{t['ink2']}">macOS apps &amp; web games</text>

    <circle cx="574" cy="96" r="2.4" fill="{t['secondary']}"/>
    <text x="586" y="100" fill="{t['ink']}" font-weight="500">learning</text>
    <text x="662" y="100" fill="{t['ink2']}">C systems, OOP &amp; Python</text>

    <circle cx="574" cy="124" r="2.4" fill="{t['warn_hi']}"/>
    <text x="586" y="128" fill="{t['ink']}" font-weight="500">tinkering</text>
    <text x="662" y="128" fill="{t['ink2']}">DIY electronics · CCD</text>
  </g>

  <rect x="546.5" y="164.5" width="333" height="71" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="570" y="189" font-family="{MONO}" font-size="8.6" letter-spacing="0.8" fill="{t['ink3']}">{esc(t['palette_label'])}</text>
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
  <text x="18" y="24" font-family="{MONO}" font-size="9.2" letter-spacing="0.9" fill="{t['accent_hi']}">{esc(frame_no)}</text>
  <text x="414" y="24" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="0.7" fill="{t['ink3']}">{esc(badge)}</text>
  <g transform="translate(16, 34)">
    <rect x="0" y="0" width="400" height="114" rx="8" fill="{t['bg2']}" stroke="{t['line']}" stroke-width="1"/>
    {preview_svg}
  </g>
  <text x="18" y="176" font-family="{MONO}" font-size="14" font-weight="500" letter-spacing="0.1" fill="{t['ink']}">{esc(title)}</text>
  <text x="414" y="175" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t['secondary']}">{esc(meta_right)}</text>
  <text x="18" y="198" font-family="{MONO}" font-size="10" fill="{t['ink2']}">{esc(tagline1)}</text>
  <text x="18" y="214" font-family="{MONO}" font-size="10" fill="{t['ink2']}">{esc(tagline2)}</text>
  <line x1="18" y1="226" x2="414" y2="226" stroke="{t['line']}" stroke-width="0.8"/>
  <text x="18" y="239" font-family="{MONO}" font-size="9" fill="{t['ink3']}">{esc(stack)}</text>
  <text x="414" y="239" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t['accent_hi']}">open repo ↗</text>
</svg>"""
    write_svg(out_dir, filename, svg)


def build_projects(out_dir: Path, t: dict[str, str]) -> None:
    p = t["frame_prefix"]
    sony_preview = f"""
      <circle cx="14" cy="14" r="2.8" fill="{t['accent_hi']}"/><circle cx="24" cy="14" r="2.8" fill="{t['secondary']}"/><circle cx="34" cy="14" r="2.8" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.4" fill="{t['ink3']}">sony memories mac · dsc-wx150</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="20" y="42" width="90" height="54" rx="5" fill="{t['bg3']}" stroke="{t['secondary']}" stroke-width="0.9"/>
      <path d="M90 42 L110 42 L110 54 Z" fill="{t['bg2']}"/>
      <text x="65" y="64" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="500" fill="{t['ink']}">AVCHD</text>
      <text x="65" y="79" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="{t['ink3']}">.MTS 50p · DCIM</text>
      <line x1="115" y1="69" x2="146" y2="69" stroke="{t['line_hi']}" stroke-width="1.2"/>
      <polygon points="150,69 144,65.5 144,72.5" fill="{t['secondary']}"/>
      <rect x="155" y="42" width="92" height="54" rx="5" fill="{t['bg3']}" stroke="{t['accent_soft']}" stroke-width="1.1"/>
      <text x="201" y="64" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="500" fill="{t['ink']}">-c:v copy</text>
      <text x="201" y="79" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="{t['accent_hi']}">zero re-encode</text>
      <line x1="252" y1="69" x2="283" y2="69" stroke="{t['line_hi']}" stroke-width="1.2"/>
      <polygon points="287,69 281,65.5 281,72.5" fill="{t['secondary']}"/>
      <rect x="292" y="42" width="88" height="54" rx="5" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="0.9"/>
      <text x="336" y="62" text-anchor="middle" font-family="{MONO}" font-size="8.8" font-weight="500" fill="{t['ink']}">2026-12-22/</text>
      <text x="336" y="77" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="{t['ok']}">● .mp4 ready</text>
      <!-- Animated data packet flowing through the pipeline -->
      <circle cx="115" cy="69" r="2.6" fill="{t['accent_hi']}">
        <animate attributeName="cx" values="114;147;147" keyTimes="0;0.45;1" dur="2.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.2;0.5" dur="2.8s" repeatCount="indefinite"/>
      </circle>
      <circle cx="252" cy="69" r="2.6" fill="{t['accent_hi']}">
        <animate attributeName="cx" values="251;284;284" keyTimes="0;0.45;1" dur="2.8s" begin="1.4s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.2;0.5" dur="2.8s" begin="1.4s" repeatCount="indefinite"/>
      </circle>
    """
    project_card(
        out_dir, t, "project-sony.svg", f"{p} 01", "Sony-Memories-Mac", "macos · swiftui",
        "PlayMemories Home replacement for Apple Silicon.",
        "SHA-256 imports, EXIF sorting & lossless 50p MP4.",
        "SwiftUI · FFmpeg · ExifTool", "dec 2026", sony_preview,
    )

    wwut_preview = f"""
      <circle cx="14" cy="14" r="2.8" fill="{t['accent_hi']}"/><circle cx="24" cy="14" r="2.8" fill="{t['secondary']}"/><circle cx="34" cy="14" r="2.8" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.4" fill="{t['ink3']}">whatweupto · official + unofficial</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="18" y="36" width="364" height="21" rx="4" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="0.7"/>
      <rect x="27" y="42" width="9" height="9" rx="2" fill="none" stroke="{t['accent_hi']}" stroke-width="1.1"/>
      <text x="44" y="50" font-family="{MONO}" font-size="8.4" fill="{t['ink']}">PCS154 quiz postponed to Friday 10:00</text>
      <text x="372" y="50" text-anchor="end" font-family="{MONO}" font-size="7.2" fill="{t['secondary']}">official</text>
      <rect x="18" y="61" width="364" height="21" rx="4" fill="{t['bg3']}" stroke="{t['line']}" stroke-width="0.7"/>
      <rect x="27" y="67" width="9" height="9" rx="2" fill="none" stroke="{t['secondary']}" stroke-width="1.1"/>
      <text x="44" y="75" font-family="{MONO}" font-size="8.4" fill="{t['ink']}">Lab 4 notes uploaded — Drive link found</text>
      <text x="372" y="75" text-anchor="end" font-family="{MONO}" font-size="7.2" fill="{t['ink3']}">unoff.</text>
      <rect x="18" y="86" width="364" height="19" rx="4" fill="{t['bg']}" stroke="{t['line']}" stroke-width="0.6" stroke-dasharray="3 3"/>
      <text x="27" y="99" font-family="{MONO}" font-size="8.1" fill="{t['ink3']}">bs filter dropped 47 noise msgs · on-device ai</text>
      <text x="372" y="99" text-anchor="end" font-family="{MONO}" font-size="7.8" fill="{t['ok']}"><tspan><animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>●</tspan> local</text>
    """
    project_card(
        out_dir, t, "project-whatweupto.svg", f"{p} 02", "WhatWeUpTo", "macos · pwa",
        "Noisy WhatsApp class groups into a clean checklist.",
        "2-stage BS filter with Apple Intelligence & Gemini.",
        "SwiftUI · FoundationModels · Glass UI", "dec 2026", wwut_preview,
    )

    sb_preview = f"""
      <circle cx="14" cy="14" r="2.8" fill="{t['accent_hi']}"/><circle cx="24" cy="14" r="2.8" fill="{t['secondary']}"/><circle cx="34" cy="14" r="2.8" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.4" fill="{t['ink3']}">room: x7k2 · zero-install lan / ws</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="22" y="38" width="108" height="64" rx="5" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="0.9"/>
      <text x="76" y="57" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="{t['ink3']}">player 01</text>
      <text x="76" y="75" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="500" fill="{t['ink']}">REAL PROMPT</text>
      <text x="76" y="91" text-anchor="middle" font-family="{MONO}" font-size="7.3" fill="{t['secondary']}">projection ok</text>
      <rect x="146" y="34" width="108" height="70" rx="5" fill="{t['bg']}" stroke="{t['accent_hi']}" stroke-width="1.2">
        <animate attributeName="stroke-opacity" values="0.45;1;0.45" dur="2.8s" repeatCount="indefinite"/>
      </rect>
      <text x="200" y="54" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="{t['accent_hi']}">● imposter</text>
      <text x="200" y="74" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="500" fill="{t['ink']}">FAKE PROMPT</text>
      <text x="200" y="91" text-anchor="middle" font-family="{MONO}" font-size="7.3" fill="{t['ink3']}">withheld on wire</text>
      <rect x="270" y="38" width="108" height="64" rx="5" fill="{t['bg3']}" stroke="{t['line_hi']}" stroke-width="0.9"/>
      <text x="324" y="57" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="{t['ink3']}">player 03</text>
      <text x="324" y="75" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="500" fill="{t['ink']}">REAL PROMPT</text>
      <text x="324" y="91" text-anchor="middle" font-family="{MONO}" font-size="7.3" fill="{t['secondary']}">vote · 00:24</text>
    """
    project_card(
        out_dir, t, "project-sussybaka.svg", f"{p} 03", "SussyBaka", "node · websocket",
        "Zero-install phone bluff & imposter party game.",
        "Raw RFC 6455 WebSockets, timers & custom packs.",
        "JavaScript · Raw WS · Docker", "dec 2026", sb_preview,
    )

    bars = [20, 31, 17, 41, 34, 47, 26]
    bar_els = []
    for i, h in enumerate(bars):
        bx = 216 + i * 23
        col = t["accent_hi"] if i == 5 else (t["secondary"] if i == 3 else t["line_hi"])
        bar_els.append(f'<rect x="{bx}" y="{99 - h}" width="14" height="{h}" rx="2" fill="{col}"/>')
    rms_preview = f"""
      <circle cx="14" cy="14" r="2.8" fill="{t['accent_hi']}"/><circle cx="24" cy="14" r="2.8" fill="{t['secondary']}"/><circle cx="34" cy="14" r="2.8" fill="{t['ink4']}"/>
      <text x="200" y="17" text-anchor="middle" font-family="{MONO}" font-size="8.4" fill="{t['ink3']}">project.py · pcs154 pbl</text>
      <line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}" stroke-width="0.8"/>
      <rect x="18" y="36" width="176" height="68" rx="5" fill="{t['bg3']}" stroke="{t['line']}" stroke-width="0.8"/>
      <text x="28" y="52" font-family="{MONO}" font-size="8.1" fill="{t['secondary']}">$ python3 project.py</text>
      <text x="28" y="67" font-family="{MONO}" font-size="7.9" fill="{t['ink2']}">FoodItem -&gt; Main / Drink</text>
      <text x="28" y="81" font-family="{MONO}" font-size="7.9" fill="{t['ink2']}">saved  -&gt; orders.txt</text>
      <text x="28" y="95" font-family="{MONO}" font-size="7.9" fill="{t['ok']}">OOP · File I/O · Charts</text>
      <text x="216" y="42" font-family="{MONO}" font-size="7.4" letter-spacing="0.5" fill="{t['ink3']}">category revenue</text>
      <line x1="212" y1="99" x2="380" y2="99" stroke="{t['line_hi']}" stroke-width="0.8"/>
      {''.join(bar_els)}
    """
    project_card(
        out_dir, t, "project-rms.svg", f"{p} 04", "restaurant-mgmt-system", "python · oop · ★ 1",
        "Menu categories, billing & Matplotlib sales charts.",
        "Lead Dev for 1st-sem PBL with persistent storage.",
        "Python · OOP · Matplotlib", "nov 2026", rms_preview,
    )

    lp = t["lab_prefix"]
    r = t["radius"]
    for fname, code, name, desc, lang in [
        ("archive-c.svg", f"{lp} 01", "First-Year-C", "pointers, structs & 1st-year C coursework", "C · gcc"),
        ("archive-python.svg", f"{lp} 02", "First-Year-Python", "scripting, fundamentals & lab exercises", "Python 3"),
    ]:
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="432" height="62" viewBox="0 0 432 62" role="img" aria-label="{esc(name)}">
  <rect x="0.5" y="0.5" width="431" height="61" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="18" y="25" font-family="{MONO}" font-size="8.6" letter-spacing="0.7" fill="{t['accent_hi']}">{esc(code)}</text>
  <text x="86" y="25" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{t['ink']}">{esc(name)}</text>
  <text x="414" y="25" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t['ink3']}">{esc(lang)}</text>
  <text x="18" y="45" font-family="{MONO}" font-size="9.8" fill="{t['ink2']}">{esc(desc)}</text>
  <text x="414" y="45" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['accent_hi']}">↗</text>
</svg>"""
        write_svg(out_dir, fname, svg)


def chip_row(t: dict[str, str], x: int, y: int, labels: list[str], dot_color: str) -> str:
    out = []
    cx = x
    for lbl in labels:
        w = max(48, int(len(lbl) * 6.4) + 26)
        out.append(
            f'<rect x="{cx}" y="{y}" width="{w}" height="26" rx="6" fill="{t["bg2"]}" stroke="{t["line"]}" stroke-width="0.9"/>'
            f'<circle cx="{cx + 11}" cy="{y + 13}" r="2.1" fill="{dot_color}"/>'
            f'<text x="{cx + 20}" y="{y + 16.5}" font-family="{MONO}" font-size="10.2" font-weight="400" fill="{t["ink"]}">{esc(lbl)}</text>'
        )
        cx += w + 8
    return "\n  ".join(out)


def build_toolkit(t: dict[str, str]) -> str:
    r = t["radius"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="222" viewBox="0 0 880 222" role="img" aria-label="Toolkit, Hardware and Setup">
  <rect x="0.5" y="0.5" width="292" height="221" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="20" y="30" font-family="{MONO}" font-size="9.8" font-weight="500" letter-spacing="0.9" fill="{t['secondary']}">code &amp; media pipeline</text>
  <line x1="20" y1="41" x2="272" y2="41" stroke="{t['line']}" stroke-width="1"/>
  {chip_row(t, 20, 56, ["C", "Python", "SwiftUI"], t["accent_hi"])}
  {chip_row(t, 20, 91, ["JavaScript", "HTML / CSS"], t["secondary"])}
  {chip_row(t, 20, 126, ["FFmpeg", "ExifTool"], t["warn_hi"])}
  {chip_row(t, 20, 161, ["Node.js", "RFC 6455"], t["ink3"])}

  <rect x="304.5" y="0.5" width="292" height="221" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="324" y="30" font-family="{MONO}" font-size="9.8" font-weight="500" letter-spacing="0.9" fill="{t['secondary']}">setup &amp; environment</text>
  <line x1="324" y1="41" x2="576" y2="41" stroke="{t['line']}" stroke-width="1"/>
  {chip_row(t, 324, 56, ["Apple Silicon (macOS)"], t["accent_hi"])}
  {chip_row(t, 324, 91, ["Xcode", "VS Code"], t["secondary"])}
  {chip_row(t, 324, 126, ["JupyterLab", "Git"], t["warn_hi"])}
  {chip_row(t, 324, 161, ["CrossOver", "Whisky"], t["ink3"])}

  <rect x="608.5" y="0.5" width="271" height="221" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="628" y="30" font-family="{MONO}" font-size="9.8" font-weight="500" letter-spacing="0.9" fill="{t['secondary']}">glass &amp; bench</text>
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
    chart_x0, chart_y_bot, chart_h = 24, 260, 82
    bar_w, gap = 14, 5.2
    peak_indices = {h for h in range(24) if hourly[h] >= 12}
    for h in range(24):
        cnt = hourly[h]
        bh = max(2, int((cnt / max_h) * chart_h)) if cnt > 0 else 2
        bx = chart_x0 + h * (bar_w + gap)
        is_night = (h >= 22 or h < 5)
        fill = t["bar_night"] if (is_night and cnt > 0) else (t["bar_day"] if cnt > 0 else t["bg3"])
        bar_els.append(f'<rect x="{bx:.1f}" y="{chart_y_bot - bh}" width="{bar_w}" height="{bh}" rx="2" fill="{fill}" fill-opacity="0.95"/>')
        if h in peak_indices:
            lbl_col = t["accent_hi"] if is_night else t["secondary"]
            bar_els.append(f'<text x="{bx + bar_w/2:.1f}" y="{chart_y_bot - bh - 5}" text-anchor="middle" font-family="{MONO}" font-size="7.4" fill="{lbl_col}">{cnt}</text>')
        if h % 3 == 0 or h == 23:
            bar_els.append(f'<text x="{bx + bar_w/2:.1f}" y="275" text-anchor="middle" font-family="{MONO}" font-size="8.4" fill="{t["ink3"]}">{h:02d}</text>')

    night_bands = (
        f'<rect x="{chart_x0 - 2}" y="{chart_y_bot - chart_h - 14}" width="{5 * (bar_w + gap) - gap + 4:.1f}" height="{chart_h + 18}" rx="3" fill="{t["accent"]}" fill-opacity="0.07" stroke="{t["accent_soft"]}" stroke-width="0.6" stroke-dasharray="2 3">'
        f'<animate attributeName="fill-opacity" values="0.04;0.12;0.04" dur="3.8s" repeatCount="indefinite"/></rect>'
        f'<rect x="{chart_x0 + 22 * (bar_w + gap) - 2:.1f}" y="{chart_y_bot - chart_h - 14}" width="{2 * (bar_w + gap) - gap + 4:.1f}" height="{chart_h + 18}" rx="3" fill="{t["accent"]}" fill-opacity="0.07" stroke="{t["accent_soft"]}" stroke-width="0.6" stroke-dasharray="2 3">'
        f'<animate attributeName="fill-opacity" values="0.04;0.12;0.04" dur="3.8s" begin="1.2s" repeatCount="indefinite"/></rect>'
    )

    lcols = t["lang_colors"].split(",")
    lang_els = []
    ly = 166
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

    lines_added = stats.get("lines_added", 0)
    lines_deleted = stats.get("lines_deleted", 0)
    source_kb = round(stats.get("source_bytes", 0) / 1000)
    total_files = stats.get("total_files", 0)

    kpis = [
        (f"{lines_added:,}", "lines written", f"{lines_deleted:,} deleted · {total_files} files", t["ink"], t["accent_hi"]),
        (f"{source_kb:,} KB", "source code", f"{stats['original_repos']} original · {stats['public_repos']} public", t["ink"], t["secondary"]),
        (f"{stats['night_owl_pct']}%", "night-owl commits", f"22–04 IST · {stats['night_owl_commits']}/{stats['total_commits']}", t["accent_hi"], t["accent_hi"]),
        (f"{stats['total_contributions']:,}", "contributions", f"{stats['active_days']} active days · {stats['total_stars']}★", t["secondary"], t["warn"]),
    ]
    kpi_els = []
    kx = 0
    for val, lbl, sub, col, bar_col in kpis:
        kpi_els.append(
            f'<rect x="{kx + 0.5}" y="0.5" width="210" height="106" rx="{r}" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1"/>'
            f'<line x1="{kx + 18}" y1="1.2" x2="{kx + 72}" y2="1.2" stroke="{bar_col}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<text x="{kx + 20}" y="52" font-family="{MONO}" font-size="33" font-weight="500" letter-spacing="-1.2" fill="{col}">{esc(val)}</text>'
            f'<text x="{kx + 20}" y="75" font-family="{MONO}" font-size="10.2" fill="{t["ink2"]}">{esc(lbl)}</text>'
            f'<text x="{kx + 20}" y="92" font-family="{MONO}" font-size="8.6" fill="{t["ink3"]}">{esc(sub)}</text>'
        )
        kx += 223

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="300" viewBox="0 0 880 300" role="img" aria-label="GitHub Telemetry and Night-Owl Rhythm">
  {''.join(kpi_els)}
  <rect x="0.5" y="121.5" width="512" height="178" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="24" y="145" font-family="{MONO}" font-size="9.6" font-weight="500" letter-spacing="0.8" fill="{t['secondary']}">commit rhythm by hour (ist)</text>
  <text x="488" y="145" text-anchor="end" font-family="{MONO}" font-size="8.8" fill="{t['night_label']}">■ 22:00 – 04:59 ({stats['night_owl_commits']}/{stats['total_commits']})</text>
  {night_bands}
  {''.join(bar_els)}
  <text x="24" y="290" font-family="{MONO}" font-size="8.4" fill="{t['ink3']}">auto-updated via github actions · {esc(stats['updated_at'])}</text>

  <rect x="524.5" y="121.5" width="355" height="178" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <text x="546" y="145" font-family="{MONO}" font-size="9.6" font-weight="500" letter-spacing="0.8" fill="{t['secondary']}">languages</text>
  <text x="854" y="145" text-anchor="end" font-family="{MONO}" font-size="8.8" fill="{t['ink3']}">original repos</text>
  {''.join(lang_els)}
</svg>"""


def build_logbook(t: dict[str, str]) -> str:
    r = t["radius"]
    milestones = [
        ("2026.05", "joined github", "started account", "from dehradun", False),
        ("2026.08", "first-year labs", "c & python", "core coursework", False),
        ("2026.10", "pbl lead dev", "restaurant system", "oop & analytics", False),
        ("2026.12", "native swiftui", "sony memories mac", "& whatweupto!", True),
        ("2026.12", "multiplayer", "sussybaka", "raw websockets", True),
    ]
    nodes = []
    xs = [90, 265, 440, 615, 790]
    for (date, title, l1, l2, active), x in zip(milestones, xs):
        dot_fill = t["accent_hi"] if active else t["secondary"]
        ring = f'<circle cx="{x}" cy="44" r="9" fill="{t["accent"]}" fill-opacity="0.22"/>' if active else ""
        nodes.append(
            f'{ring}'
            f'<circle cx="{x}" cy="44" r="4.2" fill="{dot_fill}" stroke="{t["bg"]}" stroke-width="1.5"/>'
            f'<text x="{x}" y="27" text-anchor="middle" font-family="{MONO}" font-size="9.2" fill="{t["accent_hi"] if active else t["ink3"]}">{date}</text>'
            f'<text x="{x}" y="70" text-anchor="middle" font-family="{MONO}" font-size="10.8" font-weight="500" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text x="{x}" y="87" text-anchor="middle" font-family="{MONO}" font-size="9.2" fill="{t["ink2"]}">{esc(l1)}</text>'
            f'<text x="{x}" y="101" text-anchor="middle" font-family="{MONO}" font-size="9.2" fill="{t["ink3"]}">{esc(l2)}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="122" viewBox="0 0 880 122" role="img" aria-label="2026 Build Logbook Timeline">
  <rect x="0.5" y="0.5" width="879" height="121" rx="{r}" fill="{t['bg']}" stroke="{t['line']}" stroke-width="1"/>
  <line x1="60" y1="44" x2="820" y2="44" stroke="{t['line_hi']}" stroke-width="1.2"/>
  <line x1="615" y1="44" x2="820" y2="44" stroke="{t['accent']}" stroke-width="1.6" stroke-opacity="0.8"/>
  <!-- Traveling energy pulse along timeline track -->
  <circle cx="60" cy="44" r="3" fill="{t['accent_hi']}" opacity="0.9">
    <animate attributeName="cx" values="60;820" dur="5.5s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0.95;0.95;0" keyTimes="0;0.08;0.9;1" dur="5.5s" repeatCount="indefinite"/>
  </circle>
  {''.join(nodes)}
</svg>"""


def build_afterhours(t: dict[str, str]) -> str:
    r = t["radius"]
    cards = [
        (0, 0, "01", "on rotation", "alt · indie · rap",
         ["Radiohead · Arctic Monkeys · Nirvana", "Lana Del Rey · Laufey · Olivia Dean", "Chaar Diwari · Arpit Bala · Gini · Pritam"]),
        (1, 0, "02", "cinema", "psych & surreal",
         ["Fight Club · Whiplash", "Taxi Driver · Being John Malkovich", "dark pacing, sharp cuts, late viewings"]),
        (2, 0, "03", "garage & scale", "bikes · die-cast",
         ["Activa 6G · CB350RS", "Classic 350 · XSR155", "Hot Wheels · die-cast · RC drift cars"]),
        (0, 1, "04", "story games", "single-player",
         ["GTA IV & V · Subnautica: Below Zero", "LiS 2 · Heavy Rain · Tomb Raider", "DDLC · DBZ: Kakarot · NFS MW '12"]),
        (1, 1, "05", "competitive", "online queue",
         ["Valorant · FIFA · PUBG", "Dragon Ball FighterZ · Phasmophobia", "macOS gaming via CrossOver / Whisky"]),
        (2, 1, "06", "iron & fuel", "gym · sports",
         ["Gym · PPL / Upper split", "Football · arm wrestling", "High-protein cooking & nutrition"]),
    ]
    els = []
    cw, ch = 285, 118
    for col, row, num, title, sub, lines in cards:
        x = col * (cw + 12.5)
        y = row * (ch + 12)
        text_els = "".join(
            f'<text x="{x + 18}" y="{y + 62 + idx * 19}" font-family="{MONO}" font-size="9.2" fill="{t["ink2"] if idx < 2 else t["ink3"]}">{esc(line)}</text>'
            for idx, line in enumerate(lines)
        )
        els.append(
            f'<rect x="{x + 0.5:.1f}" y="{y + 0.5:.1f}" width="{cw}" height="{ch}" rx="{r}" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1"/>'
            f'<text x="{x + 18}" y="{y + 26}" font-family="{MONO}" font-size="9.2" font-weight="500" fill="{t["accent_hi"]}">{num}</text>'
            f'<text x="{x + 38}" y="{y + 26}" font-family="{MONO}" font-size="11.5" font-weight="500" letter-spacing="0.4" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text x="{x + cw - 16}" y="{y + 25.5}" text-anchor="end" font-family="{MONO}" font-size="8.2" fill="{t["ink3"]}">{esc(sub)}</text>'
            f'<line x1="{x + 18}" y1="{y + 37}" x2="{x + cw - 16}" y2="{y + 37}" stroke="{t["line"]}" stroke-width="0.9"/>'
            + text_els
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="249" viewBox="0 0 880 249" role="img" aria-label="After Hours">
  {''.join(els)}
</svg>"""


def build_footer(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="52" viewBox="0 0 880 52" role="img" aria-label="Footer">
  <defs>
    <style>
      .blink {{ animation: b 1.5s steps(1) infinite; }}
      @keyframes b {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.2; }} }}
    </style>
  </defs>
  <line x1="20" y1="12" x2="860" y2="12" stroke="{t['line']}" stroke-width="1" stroke-dasharray="3 5"/>
  <text x="440" y="37.5" text-anchor="middle" font-family="{MONO}" font-size="10.2" letter-spacing="0.8" fill="{t['ink3']}"><tspan fill="{t['accent_hi']}" class="blink">●</tspan>  {esc(t['footer_text'])}  <tspan fill="{t['secondary']}" class="blink">_</tspan></text>
</svg>"""


def generate(theme_name: str, out_dir: Path) -> None:
    t = THEMES[theme_name]
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    write_svg(out_dir, "hero.svg", build_hero_avengers(t))
    build_links(out_dir, t)
    write_svg(out_dir, "about.svg", build_about(t, stats))
    build_section_bar(out_dir, t, "sec-projects.svg", "01", "selected work", "6 original repos · tap any card")
    build_projects(out_dir, t)
    build_section_bar(out_dir, t, "sec-toolkit.svg", "02", "toolkit & rig", "languages, mac setup & cameras")
    write_svg(out_dir, "toolkit.svg", build_toolkit(t))
    build_section_bar(out_dir, t, "sec-telemetry.svg", "03", "telemetry", "public activity · refreshed daily")
    write_svg(out_dir, "telemetry.svg", build_telemetry(t, stats))
    build_section_bar(out_dir, t, "sec-logbook.svg", "04", "logbook", "2026 milestones")
    write_svg(out_dir, "logbook.svg", build_logbook(t))
    build_section_bar(out_dir, t, "sec-afterhours.svg", "05", "after hours", "music · film · games · garage · iron")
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
