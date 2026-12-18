#!/usr/bin/env python3
"""
Generate dual-theme (dark & light) animated Studio 3.0 SVG assets
for the LordMoMA GitHub Profile README, aligned with leestack.dev.
"""

from pathlib import Path
import html

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "profile"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0c0b0a",
        "bg_elev": "#151311",
        "surface": "#1c1916",
        "surface_soft": "#26211d",
        "border": "#2f2924",
        "border_strong": "#4c392a",
        "text": "#f7f0e7",
        "muted": "#b9aea2",
        "subtle": "#84796e",
        "accent": "#ff8a3d",
        "accent2": "#ffd166",
        "accent_bg": "#2b1c12",
        "accent_border": "#6b3d1e",
        "accent_fg": "#120f0c",
        "info": "#7dd3fc",
        "info_bg": "#11222c",
        "success": "#86efac",
        "success_bg": "#11241a",
        "success_border": "#1f4d34",
        "danger": "#fca5a5",
        "danger_bg": "#2b1517",
        "violet": "#c4b5fd",
        "violet_bg": "#221a33",
        "grid_dot": "#ffffff",
        "grid_opacity": "0.06",
        "glow_opacity": "0.18",
        "cool_glow_opacity": "0.09",
        "canvas_bg": "#110f0d",
        "shadow_color": "#000000",
    },
    "light": {
        "bg": "#fbf6ee",
        "bg_elev": "#fffaf3",
        "surface": "#ffffff",
        "surface_soft": "#f3eadf",
        "border": "#e3d6c6",
        "border_strong": "#d4ad91",
        "text": "#211b16",
        "muted": "#62564b",
        "subtle": "#8a7b6e",
        "accent": "#c65316",
        "accent2": "#9a6300",
        "accent_bg": "#fce9db",
        "accent_border": "#e2a279",
        "accent_fg": "#fffaf3",
        "info": "#0369a1",
        "info_bg": "#e4f2fb",
        "success": "#047857",
        "success_bg": "#e2f7ee",
        "success_border": "#9ad8be",
        "danger": "#b42318",
        "danger_bg": "#fde8e8",
        "violet": "#6d28d9",
        "violet_bg": "#f1ebfe",
        "grid_dot": "#211b16",
        "grid_opacity": "0.07",
        "glow_opacity": "0.16",
        "cool_glow_opacity": "0.08",
        "canvas_bg": "#f7efe4",
        "shadow_color": "#5c4028",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
FONT_SERIF = "Georgia, 'New York', 'Times New Roman', serif"
FONT_MONO = "'SFMono-Regular', ui-monospace, 'JetBrains Mono', Menlo, Monaco, Consolas, monospace"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def write_svg(name: str, content: str) -> None:
    path = OUT_DIR / name
    path.write_text(content.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# 1. STUDIO 3.0 HERO BANNER (1200 x 396)
# ---------------------------------------------------------------------------
def build_hero(theme_name: str, t: dict) -> str:
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="396" viewBox="0 0 1200 396" role="img" aria-label="LeeStack Labs — Learn by running the machine. 41 interactive browser-native systems engineering labs by David Lee.">
  <defs>
    <pattern id="hero-grid-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t['grid_dot']}" opacity="{t['grid_opacity']}" />
    </pattern>
    <radialGradient id="hero-glow-warm-{theme_name}" cx="78%" cy="18%" r="55%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{t['glow_opacity']}" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="hero-glow-cool-{theme_name}" cx="15%" cy="88%" r="48%">
      <stop offset="0%" stop-color="{t['info']}" stop-opacity="{t['cool_glow_opacity']}" />
      <stop offset="100%" stop-color="{t['info']}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="accent-grad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" />
      <stop offset="100%" stop-color="{t['accent2']}" />
    </linearGradient>
    <linearGradient id="wave-fill-{theme_name}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.34" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0.02" />
    </linearGradient>
    <clipPath id="hero-clip-{theme_name}">
      <rect x="1" y="1" width="1198" height="394" rx="22" />
    </clipPath>
  </defs>

  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes pulseLed {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.38; }}
    }}
    @keyframes ringExpand {{
      0% {{ r: 4; opacity: 0.75; }}
      100% {{ r: 13; opacity: 0; }}
    }}
    @keyframes flowDash {{
      from {{ stroke-dashoffset: 36; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes cellPulseA {{
      0%, 100% {{ opacity: 0.28; }}
      50% {{ opacity: 0.95; }}
    }}
    @keyframes cellPulseB {{
      0%, 100% {{ opacity: 0.85; }}
      50% {{ opacity: 0.25; }}
    }}
    @keyframes waveShift {{
      0% {{ transform: translateX(0px); }}
      100% {{ transform: translateX(-96px); }}
    }}
    .led-dot {{ animation: pulseLed 2.2s ease-in-out infinite; }}
    .led-ring {{ animation: ringExpand 2.2s ease-out infinite; }}
    .dash-flow {{ stroke-dasharray: 5 4; animation: flowDash 1.6s linear infinite; }}
    .c-a {{ animation: cellPulseA 2.8s ease-in-out infinite; }}
    .c-b {{ animation: cellPulseB 3.1s ease-in-out infinite; }}
    .c-c {{ animation: cellPulseA 2.3s ease-in-out 0.6s infinite; }}
    .wave-line {{ animation: waveShift 3.6s linear infinite; }}
  </style>

  <!-- Outer Frame -->
  <g clip-path="url(#hero-clip-{theme_name})">
    <rect x="0" y="0" width="1200" height="396" fill="{t['bg']}" />
    <rect x="0" y="0" width="1200" height="396" fill="url(#hero-grid-{theme_name})" />
    <rect x="0" y="0" width="1200" height="396" fill="url(#hero-glow-warm-{theme_name})" />
    <rect x="0" y="0" width="1200" height="396" fill="url(#hero-glow-cool-{theme_name})" />

    <!-- Subtle top highlight line -->
    <rect x="0" y="0" width="1200" height="2" fill="url(#accent-grad-{theme_name})" opacity="0.65" />

    <!-- LEFT COLUMN: Editorial Hero Copy -->
    <!-- Kicker Pill -->
    <rect x="44" y="34" width="386" height="28" rx="14" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
    <circle cx="62" cy="48" r="4" fill="{t['success']}" class="led-dot" />
    <circle cx="62" cy="48" r="4" fill="none" stroke="{t['success']}" stroke-width="1.2" class="led-ring" />
    <text x="76" y="52" class="mono" font-size="11" font-weight="700" letter-spacing="1.2" fill="{t['text']}">LEESTACK LABS</text>
    <text x="184" y="52" class="mono" font-size="11" fill="{t['subtle']}">/</text>
    <text x="198" y="52" class="mono" font-size="11" font-weight="600" letter-spacing="0.8" fill="{t['muted']}">BROWSER-NATIVE SIMULATORS</text>

    <!-- Headline -->
    <text x="44" y="122" class="sans" font-size="52" font-weight="800" letter-spacing="-1.6" fill="{t['text']}">Learn by running</text>
    <text x="44" y="176" class="serif" font-size="56" font-style="italic" font-weight="700" letter-spacing="-0.8" fill="url(#accent-grad-{theme_name})">the machine.</text>

    <!-- Subheadline -->
    <text x="44" y="212" class="sans" font-size="15.5" fill="{t['muted']}">Classic systems textbooks &amp; frontier AI architecture rebuilt as tactile instruments.</text>
    <text x="44" y="234" class="sans" font-size="15.5" fill="{t['muted']}">Poke the memory, break the quorum, forge the token — <tspan fill="{t['text']}" font-weight="600">live in your browser.</tspan></text>

    <!-- Spec Telemetry Strip (4 cells) -->
    <g transform="translate(44, 256)">
      <rect x="0" y="0" width="152" height="58" rx="11" fill="{t['bg_elev']}" stroke="{t['border']}" stroke-width="1" />
      <text x="14" y="21" class="mono" font-size="10" font-weight="700" letter-spacing="1" fill="{t['subtle']}">LIVE LABS</text>
      <text x="14" y="45" class="mono" font-size="22" font-weight="800" fill="{t['text']}">41</text>
      <text x="48" y="44" class="mono" font-size="10.5" fill="{t['accent']}">7 tracks</text>

      <rect x="164" y="0" width="166" height="58" rx="11" fill="{t['bg_elev']}" stroke="{t['border']}" stroke-width="1" />
      <text x="178" y="21" class="mono" font-size="10" font-weight="700" letter-spacing="1" fill="{t['subtle']}">FREE FOREVER</text>
      <text x="178" y="45" class="mono" font-size="22" font-weight="800" fill="{t['success']}">33</text>
      <text x="212" y="44" class="mono" font-size="10.5" fill="{t['muted']}">no sign-in</text>

      <rect x="342" y="0" width="162" height="58" rx="11" fill="{t['bg_elev']}" stroke="{t['border']}" stroke-width="1" />
      <text x="356" y="21" class="mono" font-size="10" font-weight="700" letter-spacing="1" fill="{t['subtle']}">PRO CAPSTONES</text>
      <text x="356" y="45" class="mono" font-size="22" font-weight="800" fill="{t['accent2']}">8</text>
      <text x="378" y="44" class="mono" font-size="10.5" fill="{t['muted']}">graded Part II</text>

      <rect x="516" y="0" width="168" height="58" rx="11" fill="{t['bg_elev']}" stroke="{t['border']}" stroke-width="1" />
      <text x="530" y="21" class="mono" font-size="10" font-weight="700" letter-spacing="1" fill="{t['subtle']}">BUSINESS VAULT</text>
      <text x="530" y="45" class="mono" font-size="22" font-weight="800" fill="{t['info']}">7</text>
      <text x="552" y="44" class="mono" font-size="10.5" fill="{t['muted']}">CFO/CEO sims</text>
    </g>

    <!-- Primary CTA + Author Tag -->
    <g transform="translate(44, 330)">
      <rect x="0" y="0" width="244" height="40" rx="20" fill="url(#accent-grad-{theme_name})" />
      <text x="22" y="25" class="mono" font-size="12.5" font-weight="800" letter-spacing="0.6" fill="{t['accent_fg']}">&#9654;  LAUNCH LABS STUDIO  &#8594;</text>

      <rect x="256" y="0" width="194" height="40" rx="20" fill="{t['surface']}" stroke="{t['border_strong']}" stroke-width="1" />
      <text x="274" y="25" class="mono" font-size="12" font-weight="700" fill="{t['text']}">leestack.dev/labs</text>
      <circle cx="432" cy="20" r="3.5" fill="{t['accent']}" class="led-dot" />

      <text x="468" y="24" class="mono" font-size="11" fill="{t['subtle']}">BY DAVID LEE · @LORDMOMA</text>
    </g>

    <!-- RIGHT COLUMN: Live Studio 3.0 Telemetry Workbench Bezel -->
    <g transform="translate(766, 30)">
      <rect x="0" y="0" width="392" height="338" rx="18" fill="{t['bg_elev']}" stroke="{t['border_strong']}" stroke-width="1.2" />
      <!-- Window Header -->
      <path d="M18,0 H374 A18,18 0 0 1 392,18 V38 H0 V18 A18,18 0 0 1 18,0 Z" fill="{t['surface']}" />
      <line x1="0" y1="38" x2="392" y2="38" stroke="{t['border']}" stroke-width="1" />
      <circle cx="20" cy="19" r="4.5" fill="{t['danger']}" opacity="0.85" />
      <circle cx="35" cy="19" r="4.5" fill="{t['accent2']}" opacity="0.85" />
      <circle cx="50" cy="19" r="4.5" fill="{t['success']}" opacity="0.85" />
      <text x="68" y="23" class="mono" font-size="10.5" font-weight="700" letter-spacing="1" fill="{t['muted']}">STUDIO 3.0 · LIVE ENGINE</text>
      <rect x="314" y="10" width="62" height="18" rx="9" fill="{t['success_bg']}" stroke="{t['success_border']}" stroke-width="1" />
      <circle cx="326" cy="19" r="3" fill="{t['success']}" class="led-dot" />
      <text x="335" y="22.5" class="mono" font-size="9.5" font-weight="800" fill="{t['success']}">ONLINE</text>

      <!-- Module 1: Transformer Attention Matrix -->
      <g transform="translate(18, 52)">
        <rect x="0" y="0" width="356" height="74" rx="11" fill="{t['canvas_bg']}" stroke="{t['border']}" stroke-width="1" />
        <text x="14" y="20" class="mono" font-size="10" font-weight="700" letter-spacing="0.8" fill="{t['accent']}">01 · TRANSFORMER ATTENTION</text>
        <text x="274" y="20" class="mono" font-size="10" fill="{t['subtle']}">HEAD 4/8</text>
        <!-- Animated 8x2 Attention Heatmap -->
        <g transform="translate(14, 30)">
          <rect x="0"   y="0" width="24" height="13" rx="3" fill="{t['accent']}" opacity="0.92" />
          <rect x="28"  y="0" width="24" height="13" rx="3" fill="{t['accent']}" class="c-a" />
          <rect x="56"  y="0" width="24" height="13" rx="3" fill="{t['accent2']}" class="c-b" />
          <rect x="84"  y="0" width="24" height="13" rx="3" fill="{t['accent']}" opacity="0.25" />
          <rect x="112" y="0" width="24" height="13" rx="3" fill="{t['accent']}" class="c-c" />
          <rect x="140" y="0" width="24" height="13" rx="3" fill="{t['info']}" class="c-a" />
          <rect x="168" y="0" width="24" height="13" rx="3" fill="{t['accent2']}" opacity="0.72" />
          <rect x="196" y="0" width="24" height="13" rx="3" fill="{t['accent']}" class="c-b" />

          <rect x="0"   y="17" width="24" height="13" rx="3" fill="{t['accent']}" class="c-b" />
          <rect x="28"  y="17" width="24" height="13" rx="3" fill="{t['accent2']}" opacity="0.85" />
          <rect x="56"  y="17" width="24" height="13" rx="3" fill="{t['info']}" class="c-c" />
          <rect x="84"  y="17" width="24" height="13" rx="3" fill="{t['accent']}" opacity="0.95" />
          <rect x="112" y="17" width="24" height="13" rx="3" fill="{t['accent']}" opacity="0.32" />
          <rect x="140" y="17" width="24" height="13" rx="3" fill="{t['accent2']}" class="c-a" />
          <rect x="168" y="17" width="24" height="13" rx="3" fill="{t['accent']}" class="c-c" />
          <rect x="196" y="17" width="24" height="13" rx="3" fill="{t['info']}" opacity="0.65" />
        </g>
        <text x="252" y="45" class="mono" font-size="11" font-weight="700" fill="{t['text']}">p=0.91</text>
        <text x="252" y="60" class="mono" font-size="9.5" fill="{t['muted']}">softmax(QK&#7488;)</text>
      </g>

      <!-- Module 2: Raft Consensus Heartbeat -->
      <g transform="translate(18, 136)">
        <rect x="0" y="0" width="356" height="78" rx="11" fill="{t['canvas_bg']}" stroke="{t['border']}" stroke-width="1" />
        <text x="14" y="20" class="mono" font-size="10" font-weight="700" letter-spacing="0.8" fill="{t['info']}">14 · RAFT CONSENSUS</text>
        <text x="250" y="20" class="mono" font-size="10" fill="{t['success']}">QUORUM 3/3</text>

        <!-- Edges -->
        <line x1="56" y1="48" x2="150" y2="38" stroke="{t['info']}" stroke-width="1.6" class="dash-flow" />
        <line x1="56" y1="48" x2="150" y2="60" stroke="{t['info']}" stroke-width="1.6" class="dash-flow" />
        <line x1="150" y1="38" x2="226" y2="48" stroke="{t['border_strong']}" stroke-width="1.2" stroke-dasharray="3 3" />

        <!-- Traveling packet -->
        <circle r="3.5" fill="{t['accent2']}">
          <animateMotion dur="1.7s" repeatCount="indefinite" path="M 56 48 L 150 38" />
        </circle>
        <circle r="3.5" fill="{t['info']}">
          <animateMotion dur="2.1s" repeatCount="indefinite" path="M 56 48 L 150 60" />
        </circle>

        <!-- Leader Node -->
        <circle cx="56" cy="48" r="14" fill="{t['accent_bg']}" stroke="{t['accent']}" stroke-width="1.8" />
        <text x="56" y="52" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="{t['accent']}">LDR</text>

        <!-- Follower Nodes -->
        <circle cx="150" cy="38" r="11" fill="{t['info_bg']}" stroke="{t['info']}" stroke-width="1.4" />
        <text x="150" y="41.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="700" fill="{t['info']}">F1</text>

        <circle cx="150" cy="60" r="11" fill="{t['info_bg']}" stroke="{t['info']}" stroke-width="1.4" />
        <text x="150" y="63.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="700" fill="{t['info']}">F2</text>

        <circle cx="226" cy="48" r="11" fill="{t['surface']}" stroke="{t['subtle']}" stroke-width="1.2" stroke-dasharray="2 2" />
        <text x="226" y="51.5" text-anchor="middle" class="mono" font-size="8.5" fill="{t['subtle']}">F3</text>

        <text x="254" y="46" class="mono" font-size="11" font-weight="700" fill="{t['text']}">TERM 14</text>
        <text x="254" y="61" class="mono" font-size="9.5" fill="{t['muted']}">commitIdx 409</text>
      </g>

      <!-- Module 3: HBM Throughput Oscilloscope -->
      <g transform="translate(18, 224)">
        <rect x="0" y="0" width="356" height="96" rx="11" fill="{t['canvas_bg']}" stroke="{t['border']}" stroke-width="1" />
        <text x="14" y="20" class="mono" font-size="10" font-weight="700" letter-spacing="0.8" fill="{t['success']}">24 · vLLM KV-CACHE &amp; GPU</text>
        <text x="242" y="20" class="mono" font-size="10" fill="{t['muted']}">1,024 tok/s</text>

        <!-- Clipped Oscilloscope Wave -->
        <clipPath id="wave-clip-{theme_name}">
          <rect x="12" y="28" width="332" height="44" rx="6" />
        </clipPath>
        <g clip-path="url(#wave-clip-{theme_name})">
          <line x1="12" y1="50" x2="344" y2="50" stroke="{t['border']}" stroke-width="1" stroke-dasharray="3 3" />
          <g class="wave-line">
            <path d="M 0 54 C 16 38, 32 38, 48 52 C 64 64, 80 62, 96 46 C 112 32, 128 36, 144 50 C 160 62, 176 58, 192 44 C 208 32, 224 38, 240 52 C 256 64, 272 60, 288 46 C 304 34, 320 38, 336 52 C 352 64, 368 60, 384 46 C 400 34, 416 38, 432 52 L 432 74 L 0 74 Z" fill="url(#wave-fill-{theme_name})" />
            <path d="M 0 54 C 16 38, 32 38, 48 52 C 64 64, 80 62, 96 46 C 112 32, 128 36, 144 50 C 160 62, 176 58, 192 44 C 208 32, 224 38, 240 52 C 256 64, 272 60, 288 46 C 304 34, 320 38, 336 52 C 352 64, 368 60, 384 46 C 400 34, 416 38, 432 52" fill="none" stroke="{t['accent']}" stroke-width="2" />
          </g>
        </g>

        <text x="14" y="86" class="mono" font-size="9.5" fill="{t['subtle']}">HBM UTIL 94.2%</text>
        <text x="132" y="86" class="mono" font-size="9.5" fill="{t['subtle']}">p99 11.4ms</text>
        <text x="234" y="86" class="mono" font-size="9.5" font-weight="700" fill="{t['success']}">0% FRAG</text>
      </g>
    </g>
  </g>

  <!-- Crisp Outer Border -->
  <rect x="1" y="1" width="1198" height="394" rx="22" fill="none" stroke="{t['border_strong']}" stroke-width="1.2" />
</svg>
"""


# ---------------------------------------------------------------------------
# 2. CLICKABLE ACTION PILLS (height 40)
# ---------------------------------------------------------------------------
def build_pill(theme_name: str, t: dict, label: str, icon: str, width: int, variant: str = "ghost") -> str:
    if variant == "primary":
        bg = f"url(#pill-grad-{theme_name})"
        stroke = t["accent"]
        fg = t["accent_fg"]
        icon_fg = t["accent_fg"]
    elif variant == "pro":
        bg = t["accent_bg"]
        stroke = t["accent_border"]
        fg = t["accent2"] if theme_name == "dark" else t["accent"]
        icon_fg = t["accent"]
    elif variant == "emerald":
        bg = f"url(#pill-em-{theme_name})"
        stroke = "#34d399" if theme_name == "dark" else "#059669"
        fg = "#071612" if theme_name == "dark" else "#ffffff"
        icon_fg = fg
    elif variant == "youtube":
        bg = "#261416" if theme_name == "dark" else "#fef2f2"
        stroke = "#7f2d34" if theme_name == "dark" else "#f5b5b5"
        fg = t["text"]
        icon_fg = "#ff4d4f" if theme_name == "dark" else "#dc2626"
    else:
        bg = t["surface"]
        stroke = t["border"]
        fg = t["text"]
        icon_fg = t["accent"]

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="40" viewBox="0 0 {width} 40" role="img" aria-label="{esc(label)}">
  <defs>
    <linearGradient id="pill-grad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" />
      <stop offset="100%" stop-color="{t['accent2']}" />
    </linearGradient>
    <linearGradient id="pill-em-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{'#34d399' if theme_name == 'dark' else '#059669'}" />
      <stop offset="100%" stop-color="{'#2dd4bf' if theme_name == 'dark' else '#0d9488'}" />
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{width - 2}" height="38" rx="19" fill="{bg}" stroke="{stroke}" stroke-width="1.2" />
  <text x="{width / 2}" y="24.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="0.4" fill="{fg}">
    <tspan fill="{icon_fg}">{icon}</tspan>  {esc(label)}
  </text>
</svg>
"""


# ---------------------------------------------------------------------------
# 3. SIX FLAGSHIP ANIMATED SIMULATOR LAB CARDS (580 x 272 each)
# ---------------------------------------------------------------------------
def card_shell(
    theme_name: str,
    t: dict,
    cid: str,
    lab_num: str,
    track: str,
    diff: str,
    title: str,
    desc: str,
    accent_color: str,
    canvas_svg: str,
    extra_css: str = "",
) -> str:
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="580" height="272" viewBox="0 0 580 272" role="img" aria-label="{esc(lab_num)} — {esc(title)}">
  <defs>
    <radialGradient id="cglow-{cid}-{theme_name}" cx="92%" cy="10%" r="58%">
      <stop offset="0%" stop-color="{accent_color}" stop-opacity="0.16" />
      <stop offset="100%" stop-color="{accent_color}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="cclip-{cid}-{theme_name}">
      <rect x="1" y="1" width="578" height="270" rx="18" />
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes cPulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes cFlow {{ from {{ stroke-dashoffset: 32; }} to {{ stroke-dashoffset: 0; }} }}
    .c-pulse {{ animation: cPulse 2.2s ease-in-out infinite; }}
    .c-flow {{ stroke-dasharray: 4 4; animation: cFlow 1.5s linear infinite; }}
    {extra_css}
  </style>

  <g clip-path="url(#cclip-{cid}-{theme_name})">
    <rect x="0" y="0" width="580" height="272" fill="{t['bg_elev']}" />
    <rect x="0" y="0" width="580" height="272" fill="url(#cglow-{cid}-{theme_name})" />

    <!-- Top Metadata Header -->
    <circle cx="24" cy="25" r="3.5" fill="{accent_color}" class="c-pulse" />
    <text x="35" y="29" class="mono" font-size="10.5" font-weight="800" letter-spacing="0.9" fill="{accent_color}">{esc(lab_num)} · {esc(track)}</text>

    <!-- FREE Badge + Difficulty -->
    <rect x="444" y="14" width="52" height="20" rx="10" fill="{t['success_bg']}" stroke="{t['success_border']}" stroke-width="1" />
    <text x="470" y="27.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="{t['success']}">FREE</text>
    <rect x="502" y="14" width="60" height="20" rx="10" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
    <text x="532" y="27.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">{esc(diff)}</text>

    <!-- Embedded Live Animated Simulator Canvas (x=18, y=44, w=544, h=132) -->
    <rect x="18" y="44" width="544" height="132" rx="12" fill="{t['canvas_bg']}" stroke="{t['border']}" stroke-width="1" />
    <g transform="translate(18, 44)">
      {canvas_svg}
    </g>

    <!-- Bottom Card Editorial Footer -->
    <text x="20" y="206" class="sans" font-size="19" font-weight="800" letter-spacing="-0.3" fill="{t['text']}">{esc(title)}</text>
    <text x="20" y="229" class="sans" font-size="13" fill="{t['muted']}">{esc(desc)}</text>

    <!-- Launch Action Footer -->
    <line x1="20" y1="242" x2="560" y2="242" stroke="{t['border']}" stroke-width="1" opacity="0.65" />
    <text x="20" y="259" class="mono" font-size="10.5" fill="{t['subtle']}">BROWSER-NATIVE SIMULATOR · INTERACTIVE</text>
    <text x="560" y="259" text-anchor="end" class="mono" font-size="11" font-weight="800" fill="{accent_color}">LAUNCH LAB &#8594;</text>
  </g>

  <rect x="1" y="1" width="578" height="270" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.2" />
</svg>
"""


def build_card_transformer(theme_name: str, t: dict) -> str:
    tokens = ["The", "cat", "sat", "on", "mat"]
    weights = [
        [0.85, 0.22, 0.14, 0.10, 0.18],
        [0.30, 0.92, 0.45, 0.16, 0.65],
        [0.14, 0.78, 0.88, 0.42, 0.35],
        [0.12, 0.25, 0.56, 0.74, 0.86],
        [0.20, 0.72, 0.40, 0.55, 0.96],
    ]
    cells = []
    for r in range(5):
        for c in range(5):
            w = weights[r][c]
            cls = "attn-hi" if (r, c) in {(1, 4), (2, 1), (4, 1), (3, 4)} else ""
            fill = t["accent"] if w > 0.5 else t["accent2"]
            cells.append(
                f'<rect x="{44 + c * 30}" y="{18 + r * 20}" width="26" height="16" rx="4" fill="{fill}" opacity="{w:.2f}" class="{cls}" />'
            )
    labels_y = "".join(
        f'<text x="36" y="{30 + i * 20}" text-anchor="end" class="mono" font-size="9.5" fill="{t["muted"]}">{tok}</text>'
        for i, tok in enumerate(tokens)
    )
    canvas = f"""
      {labels_y}
      {''.join(cells)}
      <!-- Query-Key Attention Arcs on right half -->
      <text x="234" y="24" class="mono" font-size="10" font-weight="700" fill="{t['accent']}">MULTI-HEAD SELF-ATTENTION</text>
      <text x="234" y="40" class="mono" font-size="9.5" fill="{t['subtle']}">softmax(Q &#183; K&#7488; / &#8730;d_k) &#183; V</text>

      <!-- Token Pills -->
      <g transform="translate(234, 88)">
        <rect x="0"   y="0" width="48" height="24" rx="6" fill="{t['surface']}" stroke="{t['border']}" />
        <text x="24"  y="15.5" text-anchor="middle" class="mono" font-size="10" fill="{t['muted']}">The</text>
        <rect x="58"  y="0" width="48" height="24" rx="6" fill="{t['accent_bg']}" stroke="{t['accent']}" stroke-width="1.4" />
        <text x="82"  y="15.5" text-anchor="middle" class="mono" font-size="10" font-weight="800" fill="{t['accent']}">cat</text>
        <rect x="116" y="0" width="48" height="24" rx="6" fill="{t['surface']}" stroke="{t['border']}" />
        <text x="140" y="15.5" text-anchor="middle" class="mono" font-size="10" fill="{t['muted']}">sat</text>
        <rect x="174" y="0" width="48" height="24" rx="6" fill="{t['surface']}" stroke="{t['border']}" />
        <text x="198" y="15.5" text-anchor="middle" class="mono" font-size="10" fill="{t['muted']}">on</text>
        <rect x="232" y="0" width="52" height="24" rx="6" fill="{t['accent_bg']}" stroke="{t['accent2']}" stroke-width="1.4" />
        <text x="258" y="15.5" text-anchor="middle" class="mono" font-size="10" font-weight="800" fill="{t['accent2']}">mat</text>

        <!-- Curved Attention Arcs -->
        <path d="M 258 0 C 258 -36, 82 -36, 82 0" fill="none" stroke="{t['accent']}" stroke-width="2" class="c-flow" />
        <path d="M 258 0 C 258 -22, 198 -22, 198 0" fill="none" stroke="{t['accent2']}" stroke-width="1.5" opacity="0.8" class="c-flow" />
        <path d="M 140 0 C 140 -20, 82 -20, 82 0" fill="none" stroke="{t['info']}" stroke-width="1.4" opacity="0.7" />
        <circle r="3.2" fill="{t['accent2']}">
          <animateMotion dur="2s" repeatCount="indefinite" path="M 258 0 C 258 -36, 82 -36, 82 0" />
        </circle>
      </g>
    """
    extra_css = "@keyframes attnBeat { 0%,100%{opacity:.95;} 50%{opacity:.32;} } .attn-hi { animation: attnBeat 2.4s ease-in-out infinite; }"
    return card_shell(
        theme_name, t, "transformer", "LAB 01", "AI & ML", "BEGINNER",
        "How a Transformer Works",
        "Step token-by-token through embeddings, attention heads, and next-token sampling.",
        t["accent"], canvas, extra_css
    )


def build_card_kvcache(theme_name: str, t: dict) -> str:
    canvas = f"""
      <!-- Left: Logical Token Blocks -->
      <text x="18" y="22" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">LOGICAL KV BLOCKS</text>
      <rect x="18" y="32" width="112" height="24" rx="6" fill="{t['accent_bg']}" stroke="{t['accent']}" stroke-width="1.2" />
      <text x="74" y="47.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['accent']}">Sys Prompt [0]</text>
      <rect x="18" y="62" width="112" height="24" rx="6" fill="{t['info_bg']}" stroke="{t['info']}" stroke-width="1.2" />
      <text x="74" y="77.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['info']}">Req A · Tok 1-16</text>
      <rect x="18" y="92" width="112" height="24" rx="6" fill="{t['violet_bg']}" stroke="{t['violet']}" stroke-width="1.2" />
      <text x="74" y="107.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['violet']}">Req B · Tok 1-16</text>

      <!-- PagedAttention Pointer Arcs -->
      <path d="M 130 44 C 175 44, 185 44, 224 44" fill="none" stroke="{t['accent']}" stroke-width="1.6" class="c-flow" />
      <path d="M 130 74 C 175 74, 185 102, 224 102" fill="none" stroke="{t['info']}" stroke-width="1.6" class="c-flow" />
      <path d="M 130 104 C 175 104, 185 74, 224 74" fill="none" stroke="{t['violet']}" stroke-width="1.6" class="c-flow" />
      <circle r="3" fill="{t['accent']}"><animateMotion dur="1.8s" repeatCount="indefinite" path="M 130 44 C 175 44, 185 44, 224 44" /></circle>
      <circle r="3" fill="{t['info']}"><animateMotion dur="2.2s" repeatCount="indefinite" path="M 130 74 C 175 74, 185 102, 224 102" /></circle>

      <!-- Right: Physical GPU HBM Pages -->
      <text x="224" y="22" class="mono" font-size="9.5" font-weight="700" fill="{t['success']}">PHYSICAL GPU HBM PAGES (PAGEDATTENTION)</text>
      <g transform="translate(224, 32)">
        <rect x="0"   y="0"  width="70" height="24" rx="5" fill="{t['accent_bg']}" stroke="{t['accent']}" />
        <text x="35"  y="15.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" fill="{t['accent']}">P0 SHARED</text>
        <rect x="78"  y="0"  width="70" height="24" rx="5" fill="{t['info_bg']}" stroke="{t['info']}" />
        <text x="113" y="15.5" text-anchor="middle" class="mono" font-size="9" fill="{t['info']}">P1 REQ-A</text>
        <rect x="156" y="0"  width="70" height="24" rx="5" fill="{t['surface']}" stroke="{t['border']}" stroke-dasharray="3 2" />
        <text x="191" y="15.5" text-anchor="middle" class="mono" font-size="9" fill="{t['subtle']}">P2 FREE</text>
        <rect x="234" y="0"  width="70" height="24" rx="5" fill="{t['violet_bg']}" stroke="{t['violet']}" />
        <text x="269" y="15.5" text-anchor="middle" class="mono" font-size="9" fill="{t['violet']}">P3 REQ-B</text>

        <rect x="0"   y="30" width="70" height="24" rx="5" fill="{t['violet_bg']}" stroke="{t['violet']}" />
        <text x="35"  y="45.5" text-anchor="middle" class="mono" font-size="9" fill="{t['violet']}">P4 REQ-B</text>
        <rect x="78"  y="30" width="70" height="24" rx="5" fill="{t['accent_bg']}" stroke="{t['accent2']}" class="c-pulse" />
        <text x="113" y="45.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" fill="{t['accent2']}">P5 ALLOC+</text>
        <rect x="156" y="30" width="70" height="24" rx="5" fill="{t['info_bg']}" stroke="{t['info']}" />
        <text x="191" y="45.5" text-anchor="middle" class="mono" font-size="9" fill="{t['info']}">P6 REQ-A</text>
        <rect x="234" y="30" width="70" height="24" rx="5" fill="{t['success_bg']}" stroke="{t['success']}" />
        <text x="269" y="45.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" fill="{t['success']}">P7 PREFIX</text>

        <!-- Utilization Bar -->
        <rect x="0" y="64" width="304" height="18" rx="6" fill="{t['surface']}" stroke="{t['border']}" />
        <rect x="2" y="66" width="278" height="14" rx="5" fill="{t['success']}" opacity="0.28" />
        <rect x="2" y="66" width="256" height="14" rx="5" fill="{t['success']}" opacity="0.82">
          <animate attributeName="width" values="236;282;236" dur="3.4s" repeatCount="indefinite" />
        </rect>
        <text x="10" y="76.5" class="mono" font-size="9" font-weight="800" fill="{t['bg']}">HBM UTIL 94% · ZERO FRAGMENTATION</text>
      </g>
    """
    return card_shell(
        theme_name, t, "kvcache", "LAB 24", "AI & ML", "ADVANCED",
        "KV Cache, PagedAttention & vLLM",
        "Watch non-contiguous GPU pages eliminate memory waste and unlock 10x batching.",
        t["violet"], canvas
    )


def build_card_raft(theme_name: str, t: dict) -> str:
    canvas = f"""
      <!-- Left: 5-node cluster -->
      <!-- Heartbeat lines -->
      <line x1="94" y1="66" x2="188" y2="28" stroke="{t['info']}" stroke-width="1.8" class="c-flow" />
      <line x1="94" y1="66" x2="188" y2="104" stroke="{t['info']}" stroke-width="1.8" class="c-flow" />
      <line x1="94" y1="66" x2="252" y2="66" stroke="{t['info']}" stroke-width="1.8" class="c-flow" />
      <!-- Partition wall -->
      <line x1="296" y1="16" x2="296" y2="116" stroke="{t['danger']}" stroke-width="2" stroke-dasharray="5 4" />
      <rect x="269" y="56" width="54" height="18" rx="5" fill="{t['danger_bg']}" stroke="{t['danger']}" stroke-width="1" />
      <text x="296" y="68.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="800" fill="{t['danger']}">SPLIT</text>

      <!-- Traveling heartbeats -->
      <circle r="3.5" fill="{t['accent2']}"><animateMotion dur="1.6s" repeatCount="indefinite" path="M 94 66 L 188 28" /></circle>
      <circle r="3.5" fill="{t['accent2']}"><animateMotion dur="1.9s" repeatCount="indefinite" path="M 94 66 L 188 104" /></circle>
      <circle r="3.5" fill="{t['info']}"><animateMotion dur="1.4s" repeatCount="indefinite" path="M 94 66 L 252 66" /></circle>

      <!-- Leader pulse ring -->
      <circle cx="94" cy="66" r="22" fill="none" stroke="{t['accent']}" stroke-width="1.4" opacity="0.5">
        <animate attributeName="r" values="20;34" dur="2s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0.7;0" dur="2s" repeatCount="indefinite" />
      </circle>
      <circle cx="94" cy="66" r="20" fill="{t['accent_bg']}" stroke="{t['accent']}" stroke-width="2" />
      <text x="94" y="64" text-anchor="middle" class="mono" font-size="10" font-weight="800" fill="{t['accent']}">N1</text>
      <text x="94" y="75" text-anchor="middle" class="mono" font-size="7.5" font-weight="700" fill="{t['accent2']}">LEADER</text>

      <circle cx="188" cy="28" r="15" fill="{t['info_bg']}" stroke="{t['info']}" stroke-width="1.6" />
      <text x="188" y="32" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['info']}">N2</text>

      <circle cx="188" cy="104" r="15" fill="{t['info_bg']}" stroke="{t['info']}" stroke-width="1.6" />
      <text x="188" y="108" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['info']}">N3</text>

      <circle cx="252" cy="66" r="15" fill="{t['info_bg']}" stroke="{t['info']}" stroke-width="1.6" />
      <text x="252" y="70" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['info']}">N4</text>

      <!-- Partitioned node -->
      <circle cx="348" cy="66" r="16" fill="{t['danger_bg']}" stroke="{t['danger']}" stroke-width="1.6" stroke-dasharray="3 2" class="c-pulse" />
      <text x="348" y="70" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['danger']}">N5</text>

      <!-- Right: Replicated Log Inspector -->
      <rect x="386" y="16" width="142" height="100" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
      <text x="398" y="34" class="mono" font-size="9" font-weight="800" fill="{t['info']}">REPLICATED LOG</text>
      <rect x="398" y="42" width="118" height="18" rx="4" fill="{t['success_bg']}" stroke="{t['success_border']}" />
      <text x="405" y="54" class="mono" font-size="8.5" fill="{t['success']}">#41 SET x=9  &#10003;</text>
      <rect x="398" y="64" width="118" height="18" rx="4" fill="{t['success_bg']}" stroke="{t['success_border']}" />
      <text x="405" y="76" class="mono" font-size="8.5" fill="{t['success']}">#42 SET y=3  &#10003;</text>
      <rect x="398" y="86" width="118" height="18" rx="4" fill="{t['accent_bg']}" stroke="{t['accent']}" class="c-pulse" />
      <text x="405" y="98" class="mono" font-size="8.5" fill="{t['accent']}">#43 APPEND...</text>
    """
    return card_shell(
        theme_name, t, "raft", "LAB 14", "DISTRIBUTED", "MEDIUM",
        "Raft Consensus",
        "Trigger leader elections, split-brain partitions, and log replication live.",
        t["info"], canvas
    )


def build_card_cpucache(theme_name: str, t: dict) -> str:
    stages = ["IF", "ID", "EX", "MEM", "WB"]
    colors = [t["info"], t["violet"], t["accent"], t["accent2"], t["success"]]
    rows = []
    instrs = ["LD  r1,[a]", "ADD r2,r1", "BR  loop", "ST  r2,[b]"]
    for r, ins in enumerate(instrs):
        rows.append(f'<text x="16" y="{42 + r * 22}" class="mono" font-size="9.5" fill="{t["muted"]}">{ins}</text>')
        for s in range(5):
            x = 96 + (r + s) * 34
            if x + 30 > 372:
                continue
            rows.append(
                f'<rect x="{x}" y="{28 + r * 22}" width="30" height="17" rx="4" fill="{colors[s]}" opacity="0.22" stroke="{colors[s]}" stroke-width="1" />'
                f'<text x="{x + 15}" y="{40 + r * 22}" text-anchor="middle" class="mono" font-size="8.5" font-weight="800" fill="{colors[s]}">{stages[s]}</text>'
            )
    canvas = f"""
      <text x="16" y="19" class="mono" font-size="9.5" font-weight="700" fill="{t['accent2']}">5-STAGE SUPERSCALAR PIPELINE</text>
      {''.join(rows)}
      <!-- Sweeping Clock Cycle Cursor -->
      <rect x="96" y="24" width="30" height="94" rx="4" fill="{t['accent']}" opacity="0.16" stroke="{t['accent']}" stroke-width="1.2">
        <animate attributeName="x" values="96;130;164;198;232;266;300;96" dur="4.2s" repeatCount="indefinite" />
      </rect>

      <!-- Right: L1 / L2 / DRAM Hierarchy -->
      <rect x="388" y="14" width="140" height="104" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
      <text x="400" y="32" class="mono" font-size="9" font-weight="800" fill="{t['text']}">CACHE HIERARCHY</text>

      <text x="400" y="50" class="mono" font-size="8.5" fill="{t['success']}">L1d · 1ns</text>
      <text x="516" y="50" text-anchor="end" class="mono" font-size="8.5" font-weight="700" fill="{t['success']}">97%</text>
      <rect x="400" y="54" width="116" height="6" rx="3" fill="{t['bg']}" />
      <rect x="400" y="54" width="112" height="6" rx="3" fill="{t['success']}" />

      <text x="400" y="75" class="mono" font-size="8.5" fill="{t['info']}">L2  · 4ns</text>
      <text x="516" y="75" text-anchor="end" class="mono" font-size="8.5" font-weight="700" fill="{t['info']}">84%</text>
      <rect x="400" y="79" width="116" height="6" rx="3" fill="{t['bg']}" />
      <rect x="400" y="79" width="96" height="6" rx="3" fill="{t['info']}" />

      <text x="400" y="100" class="mono" font-size="8.5" fill="{t['accent']}">IPC 3.24</text>
      <text x="516" y="100" text-anchor="end" class="mono" font-size="8.5" fill="{t['muted']}">0 STALLS</text>
    """
    return card_shell(
        theme_name, t, "cpucache", "LAB 22", "CPU & OS", "MEDIUM",
        "CPU Caches, Pipelines & Speculation",
        "See cache-line thrashing, branch misprediction flushes, and out-of-order execution.",
        t["accent2"], canvas
    )


def build_card_jwt(theme_name: str, t: dict) -> str:
    canvas = f"""
      <!-- Top: 3-part JWT Token Wire -->
      <text x="18" y="21" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">TOKEN WIRE INSPECTION</text>
      <rect x="18"  y="30" width="144" height="32" rx="7" fill="{t['danger_bg']}" stroke="{t['danger']}" stroke-width="1.2" />
      <text x="90"  y="43" text-anchor="middle" class="mono" font-size="8.5" font-weight="800" fill="{t['danger']}">HEADER</text>
      <text x="90"  y="55" text-anchor="middle" class="mono" font-size="8.5" fill="{t['muted']}">eyJhbGciOiJSUzI1NiJ9</text>

      <circle cx="171" cy="46" r="2.5" fill="{t['subtle']}" />

      <rect x="180" y="30" width="166" height="32" rx="7" fill="{t['violet_bg']}" stroke="{t['violet']}" stroke-width="1.2" />
      <text x="263" y="43" text-anchor="middle" class="mono" font-size="8.5" font-weight="800" fill="{t['violet']}">PAYLOAD</text>
      <text x="263" y="55" text-anchor="middle" class="mono" font-size="8.5" fill="{t['muted']}">sub:usr_9 · role:admin</text>

      <circle cx="355" cy="46" r="2.5" fill="{t['subtle']}" />

      <rect x="364" y="30" width="162" height="32" rx="7" fill="{t['info_bg']}" stroke="{t['info']}" stroke-width="1.2" />
      <text x="445" y="43" text-anchor="middle" class="mono" font-size="8.5" font-weight="800" fill="{t['info']}">SIGNATURE</text>
      <text x="445" y="55" text-anchor="middle" class="mono" font-size="8.5" fill="{t['muted']}">HMAC / RSA-SHA256</text>

      <!-- Bottom: Live Verification Gate vs Attack Probe -->
      <rect x="18" y="76" width="248" height="42" rx="8" fill="{t['success_bg']}" stroke="{t['success_border']}" stroke-width="1.2" />
      <circle cx="34" cy="97" r="4.5" fill="{t['success']}" class="c-pulse" />
      <text x="47" y="94" class="mono" font-size="10" font-weight="800" fill="{t['success']}">RS256 KEY VERIFIED &#10003;</text>
      <text x="47" y="109" class="mono" font-size="8.5" fill="{t['muted']}">kid pinned · exp valid · aud matched</text>

      <rect x="278" y="76" width="248" height="42" rx="8" fill="{t['danger_bg']}" stroke="{t['danger']}" stroke-width="1.2" />
      <circle cx="294" cy="97" r="4.5" fill="{t['danger']}" class="c-pulse" />
      <text x="307" y="94" class="mono" font-size="10" font-weight="800" fill="{t['danger']}">alg:none FORGERY &#10007;</text>
      <text x="307" y="109" class="mono" font-size="8.5" fill="{t['muted']}">key-confusion exploit rejected in 0.2ms</text>

      <!-- Animated Scanner Beam across token wire -->
      <rect x="18" y="28" width="16" height="36" rx="4" fill="{t['accent']}" opacity="0.22">
        <animate attributeName="x" values="18;510;18" dur="3.6s" repeatCount="indefinite" />
      </rect>
    """
    return card_shell(
        theme_name, t, "jwt", "LAB 21", "SECURITY", "MEDIUM",
        "JWT, OAuth & Auth Attacks",
        "Forge tokens, test alg:none & RS256→HS256 key confusion, then patch the verifier.",
        t["danger"], canvas
    )


def build_card_distsql(theme_name: str, t: dict) -> str:
    canvas = f"""
      <!-- Left: HNSW Two-Layer Vector Graph -->
      <text x="18" y="20" class="mono" font-size="9.5" font-weight="700" fill="{t['success']}">HNSW MULTI-LAYER VECTOR SEARCH</text>

      <!-- Layer 1 (Express) -->
      <polygon points="36,48 310,32 346,56 72,72" fill="{t['surface']}" opacity="0.65" stroke="{t['border']}" />
      <text x="24" y="45" class="mono" font-size="8.5" fill="{t['subtle']}">L1</text>
      <line x1="86" y1="54" x2="210" y2="44" stroke="{t['info']}" stroke-width="1.6" class="c-flow" />
      <line x1="210" y1="44" x2="294" y2="50" stroke="{t['border_strong']}" stroke-width="1.2" />
      <circle cx="86" cy="54" r="6" fill="{t['info']}" />
      <circle cx="210" cy="44" r="6.5" fill="{t['accent']}" />
      <circle cx="294" cy="50" r="5" fill="{t['subtle']}" />

      <!-- Vertical Drop to Layer 0 -->
      <line x1="210" y1="50" x2="210" y2="96" stroke="{t['accent']}" stroke-width="1.6" stroke-dasharray="3 3" />

      <!-- Layer 0 (Dense) -->
      <polygon points="36,96 310,80 346,108 72,122" fill="{t['surface']}" opacity="0.85" stroke="{t['border']}" />
      <text x="24" y="102" class="mono" font-size="8.5" fill="{t['subtle']}">L0</text>
      <line x1="100" y1="106" x2="164" y2="100" stroke="{t['border_strong']}" stroke-width="1.2" />
      <line x1="164" y1="100" x2="210" y2="96" stroke="{t['border_strong']}" stroke-width="1.2" />
      <line x1="210" y1="96" x2="274" y2="102" stroke="{t['success']}" stroke-width="2" class="c-flow" />
      <line x1="274" y1="102" x2="314" y2="94" stroke="{t['border_strong']}" stroke-width="1.2" />

      <circle cx="100" cy="106" r="4.5" fill="{t['subtle']}" />
      <circle cx="164" cy="100" r="4.5" fill="{t['subtle']}" />
      <circle cx="210" cy="96"  r="6"   fill="{t['accent']}" />
      <circle cx="274" cy="102" r="8"   fill="{t['success_bg']}" stroke="{t['success']}" stroke-width="2" class="c-pulse" />
      <circle cx="314" cy="94"  r="4.5" fill="{t['subtle']}" />

      <!-- Hopping Query Vector Dot -->
      <circle r="4" fill="{t['accent2']}">
        <animateMotion dur="2.6s" repeatCount="indefinite" path="M 86 54 L 210 44 L 210 96 L 274 102" />
      </circle>

      <!-- Right: Hybrid Telemetry -->
      <rect x="372" y="16" width="156" height="100" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
      <text x="384" y="34" class="mono" font-size="9" font-weight="800" fill="{t['success']}">HYBRID SQL + k-NN</text>
      <text x="384" y="54" class="mono" font-size="9.5" fill="{t['muted']}">recall@10</text>
      <text x="516" y="54" text-anchor="end" class="mono" font-size="11" font-weight="800" fill="{t['success']}">98.4%</text>
      <text x="384" y="74" class="mono" font-size="9.5" fill="{t['muted']}">query p99</text>
      <text x="516" y="74" text-anchor="end" class="mono" font-size="11" font-weight="800" fill="{t['text']}">1.8 ms</text>
      <text x="384" y="94" class="mono" font-size="9.5" fill="{t['muted']}">shards</text>
      <text x="516" y="94" text-anchor="end" class="mono" font-size="11" font-weight="800" fill="{t['info']}">3-REG</text>
      <rect x="384" y="102" width="132" height="5" rx="2.5" fill="{t['success']}" opacity="0.7" />
    """
    return card_shell(
        theme_name, t, "distsql", "LAB 31", "DATABASES", "ADVANCED",
        "Distributed SQL & Vector Indexes",
        "Range-shard globally, compare IVF vs HNSW recall curves, and tune latency under load.",
        t["success"], canvas
    )


# ---------------------------------------------------------------------------
# 4. LEESTACK PRO + BUSINESS STRATEGY VAULT CONVERSION CONSOLE (1200 x 366)
# ---------------------------------------------------------------------------
def build_pro_console(theme_name: str, t: dict) -> str:
    pro_labs = [
        ("Transformer II", "70B GPU cluster & ZeRO"),
        ("Raft II", "Split-brain & Figure 8 trap"),
        ("LLM Serving II", "1,000 req/s & FP8 KV-cache"),
        ("Databases II", "B-Tree vs LSM & MVCC bloat"),
        ("Security II", "Red vs Blue SSRF/JWT breach"),
        ("System Design II", "Multi-region failover & CRDTs"),
        ("Diffusion II & Capstone Pack I", "Full 48h launch day"),
    ]
    biz_cases = [
        ("01 · Computing Pendulum", "FREE", True),
        ("02 · Platform Shifts & CUDA Moat", "PRO", False),
        ("03 · Fabless, Foundries & TSMC Yield", "PRO", False),
        ("04 · Bundling & AI Agent Margins", "PRO", False),
        ("05 · Hyperscaler CapEx & Silicon", "PRO", False),
        ("06 · Open-Core & Standards Wars", "PRO", False),
        ("07 · Memory Wall & Token Margins", "PRO", False),
    ]

    pro_rows = []
    for idx, (name, sub) in enumerate(pro_labs):
        y = 114 + idx * 31
        pro_rows.append(
            f'<text x="38" y="{y}" class="mono" font-size="11" font-weight="800" fill="{t["accent"]}">&#9670;</text>'
            f'<text x="54" y="{y}" class="sans" font-size="13" font-weight="700" fill="{t["text"]}">{esc(name)}</text>'
            f'<text x="54" y="{y + 13}" class="mono" font-size="9.5" fill="{t["subtle"]}">{esc(sub)}</text>'
        )

    biz_rows = []
    for idx, (name, tag, is_free) in enumerate(biz_cases):
        y = 116 + idx * 31
        b_bg = t["success_bg"] if is_free else t["accent_bg"]
        b_fg = t["success"] if is_free else t["accent"]
        b_bd = t["success_border"] if is_free else t["accent_border"]
        biz_rows.append(
            f'<rect x="444" y="{y - 13}" width="368" height="24" rx="7" fill="{t["canvas_bg"]}" stroke="{t["border"]}" stroke-width="0.9" />'
            f'<text x="456" y="{y + 3}" class="sans" font-size="12" font-weight="600" fill="{t["text"]}">{esc(name)}</text>'
            f'<rect x="762" y="{y - 10}" width="42" height="18" rx="9" fill="{b_bg}" stroke="{b_bd}" stroke-width="0.9" />'
            f'<text x="783" y="{y + 2}" text-anchor="middle" class="mono" font-size="8.5" font-weight="800" fill="{b_fg}">{tag}</text>'
        )

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="366" viewBox="0 0 1200 366" role="img" aria-label="LeeStack PRO — Unlock 8 Graded Part II Capstones and 7 Interactive Business Strategy Cases starting at $9/month.">
  <defs>
    <radialGradient id="pro-glow-{theme_name}" cx="95%" cy="6%" r="55%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.20" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="pro-grad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" />
      <stop offset="100%" stop-color="{t['accent2']}" />
    </linearGradient>
    <clipPath id="pro-clip-{theme_name}">
      <rect x="1" y="1" width="1198" height="364" rx="22" />
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes proPulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    .p-led {{ animation: proPulse 2s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#pro-clip-{theme_name})">
    <rect x="0" y="0" width="1200" height="366" fill="{t['bg_elev']}" />
    <rect x="0" y="0" width="1200" height="366" fill="url(#pro-glow-{theme_name})" />

    <!-- Top Console Bar -->
    <rect x="0" y="0" width="1200" height="42" fill="{t['surface']}" />
    <line x1="0" y1="42" x2="1200" y2="42" stroke="{t['border']}" stroke-width="1" />
    <circle cx="28" cy="21" r="4.5" fill="{t['accent']}" class="p-led" />
    <text x="44" y="25" class="mono" font-size="11" font-weight="800" letter-spacing="1.2" fill="{t['text']}">UNLOCK FULL STUDIO 3.0 WORKBENCH  ·  LEESTACK PRO</text>
    <text x="1166" y="25" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{t['muted']}">ONE MEMBERSHIP · SYSTEMS CAPSTONES + BUSINESS VAULT + WAVE 3</text>

    <!-- Column 1 Header: PRO Labs -->
    <text x="38" y="74" class="mono" font-size="10.5" font-weight="800" letter-spacing="1" fill="{t['accent']}">01 / 8 GRADED PART II CAPSTONES</text>
    <text x="38" y="92" class="sans" font-size="12.5" fill="{t['muted']}">Production incident gauntlets &amp; architecture scorecards</text>
    {''.join(pro_rows)}

    <!-- Vertical Divider 1 -->
    <line x1="422" y1="62" x2="422" y2="338" stroke="{t['border']}" stroke-width="1" />

    <!-- Column 2 Header: Business Vault -->
    <text x="444" y="74" class="mono" font-size="10.5" font-weight="800" letter-spacing="1" fill="{t['info']}">02 / 7 INTERACTIVE BUSINESS CASES</text>
    <text x="444" y="92" class="sans" font-size="12.5" fill="{t['muted']}">50 years of silicon, cloud &amp; AI unit-economics sims</text>
    {''.join(biz_rows)}

    <!-- Vertical Divider 2 -->
    <line x1="834" y1="62" x2="834" y2="338" stroke="{t['border']}" stroke-width="1" />

    <!-- Column 3: Transparent Pricing Console -->
    <text x="856" y="74" class="mono" font-size="10.5" font-weight="800" letter-spacing="1" fill="{t['accent2']}">03 / SIMPLE MEMBERSHIP</text>
    <text x="856" y="92" class="sans" font-size="12.5" fill="{t['muted']}">33 free labs &amp; Case 01 stay free forever</text>

    <!-- Plan 1: Monthly -->
    <rect x="856" y="106" width="310" height="48" rx="11" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
    <text x="872" y="128" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">Monthly</text>
    <text x="872" y="144" class="mono" font-size="10" fill="{t['subtle']}">Cancel anytime</text>
    <text x="1150" y="135" text-anchor="end" class="mono" font-size="15" font-weight="800" fill="{t['text']}">$9 <tspan font-size="10.5" font-weight="600" fill="{t['muted']}">/ mo</tspan></text>

    <!-- Plan 2: Yearly (Best Value) -->
    <rect x="856" y="162" width="310" height="56" rx="11" fill="{t['accent_bg']}" stroke="{t['accent']}" stroke-width="1.6" />
    <text x="872" y="185" class="sans" font-size="14" font-weight="800" fill="{t['text']}">Yearly</text>
    <rect x="932" y="172" width="76" height="17" rx="8.5" fill="url(#pro-grad-{theme_name})" />
    <text x="970" y="183.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="800" fill="{t['accent_fg']}">BEST VALUE</text>
    <text x="872" y="204" class="mono" font-size="10" fill="{t['muted']}">&#8776; $4.90 / month · billed yearly</text>
    <text x="1150" y="195" text-anchor="end" class="mono" font-size="16" font-weight="800" fill="{t['accent']}">$59 <tspan font-size="10.5" font-weight="600" fill="{t['muted']}">/ yr</tspan></text>

    <!-- Plan 3: Founding -->
    <rect x="856" y="226" width="310" height="48" rx="11" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
    <text x="872" y="248" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">Founding</text>
    <text x="872" y="264" class="mono" font-size="10" fill="{t['subtle']}">One payment · all future PRO waves</text>
    <text x="1150" y="255" text-anchor="end" class="mono" font-size="15" font-weight="800" fill="{t['accent2']}">$149 <tspan font-size="10.5" font-weight="600" fill="{t['muted']}">once</tspan></text>

    <!-- CTA Button -->
    <rect x="856" y="288" width="310" height="40" rx="20" fill="url(#pro-grad-{theme_name})" />
    <text x="1011" y="313" text-anchor="middle" class="mono" font-size="12.5" font-weight="800" letter-spacing="0.6" fill="{t['accent_fg']}">&#9670;  UNLOCK LEESTACK PRO  &#8594;</text>

    <text x="1011" y="346" text-anchor="middle" class="mono" font-size="9.5" fill="{t['subtle']}">Stripe Checkout · Instant Unlock · D1 Progress Sync</text>
  </g>

  <rect x="1" y="1" width="1198" height="364" rx="22" fill="none" stroke="{t['accent_border']}" stroke-width="1.3" />
</svg>
"""


# ---------------------------------------------------------------------------
# 5. THREE ECOSYSTEM CARDS (384 x 192 each)
# ---------------------------------------------------------------------------
def build_eco_card(
    theme_name: str,
    t: dict,
    eid: str,
    kicker: str,
    stat: str,
    title: str,
    line1: str,
    line2: str,
    cta: str,
    accent: str,
    mini_art: str,
) -> str:
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="384" height="192" viewBox="0 0 384 192" role="img" aria-label="{esc(title)} — {esc(line1)}">
  <defs>
    <radialGradient id="eglow-{eid}-{theme_name}" cx="92%" cy="15%" r="55%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.16" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="eclip-{eid}-{theme_name}">
      <rect x="1" y="1" width="382" height="190" rx="16" />
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes ePulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    .e-pulse {{ animation: ePulse 2.3s ease-in-out infinite; }}
  </style>
  <g clip-path="url(#eclip-{eid}-{theme_name})">
    <rect x="0" y="0" width="384" height="192" fill="{t['bg_elev']}" />
    <rect x="0" y="0" width="384" height="192" fill="url(#eglow-{eid}-{theme_name})" />

    <circle cx="22" cy="24" r="3.5" fill="{accent}" class="e-pulse" />
    <text x="33" y="28" class="mono" font-size="10" font-weight="800" letter-spacing="0.9" fill="{accent}">{esc(kicker)}</text>

    <rect x="272" y="13" width="94" height="22" rx="11" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="319" y="27.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['text']}">{esc(stat)}</text>

    <!-- Mini decorative vector art -->
    <g transform="translate(274, 48)">
      {mini_art}
    </g>

    <text x="20" y="68" class="sans" font-size="20" font-weight="800" letter-spacing="-0.3" fill="{t['text']}">{esc(title)}</text>
    <text x="20" y="96" class="sans" font-size="12.5" fill="{t['muted']}">{esc(line1)}</text>
    <text x="20" y="116" class="sans" font-size="12.5" fill="{t['muted']}">{esc(line2)}</text>

    <line x1="20" y1="146" x2="364" y2="146" stroke="{t['border']}" stroke-width="1" opacity="0.65" />
    <text x="20" y="172" class="mono" font-size="11" font-weight="800" fill="{accent}">{esc(cta)} &#8594;</text>
  </g>
  <rect x="1" y="1" width="382" height="190" rx="16" fill="none" stroke="{t['border']}" stroke-width="1.2" />
</svg>
"""


# ---------------------------------------------------------------------------
# 5B. FEATURED LAUNCH: CRIMEWATCH AI FULL-WIDTH STRIP (1200 x 124)
# ---------------------------------------------------------------------------
def build_crimewatch_strip(theme_name: str, t: dict) -> str:
    is_dark = theme_name == "dark"
    em = "#34d399" if is_dark else "#059669"
    em2 = "#2dd4bf" if is_dark else "#0d9488"
    em_bg = "#0e2620" if is_dark else "#e3f7f0"
    em_bd = "#1f5a4a" if is_dark else "#8ad7be"
    em_fg = "#061511" if is_dark else "#ffffff"
    outer_bd = "#244a40" if is_dark else "#b9dfd2"

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="124" viewBox="0 0 1200 124" role="img" aria-label="CrimeWatch AI — Know your city. Block by block. 228+ cities in 43 countries. Open crimewatches.com.">
  <defs>
    <pattern id="cws-grid-{theme_name}" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="0.9" fill="{t['grid_dot']}" opacity="{t['grid_opacity']}" />
    </pattern>
    <radialGradient id="cws-glow-{theme_name}" cx="90%" cy="20%" r="48%">
      <stop offset="0%" stop-color="{em}" stop-opacity="{'0.20' if is_dark else '0.14'}" />
      <stop offset="100%" stop-color="{em}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="cws-grad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{em}" />
      <stop offset="100%" stop-color="{em2}" />
    </linearGradient>
    <clipPath id="cws-clip-{theme_name}">
      <rect x="1" y="1" width="1198" height="122" rx="18" />
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @keyframes cwsPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes cwsRing {{ 0% {{ r: 3; opacity: 0.75; }} 100% {{ r: 9; opacity: 0; }} }}
    .cws-led {{ animation: cwsPulse 2.2s ease-in-out infinite; }}
    .cws-ring {{ animation: cwsRing 2.2s ease-out infinite; }}
  </style>

  <g clip-path="url(#cws-clip-{theme_name})">
    <rect x="0" y="0" width="1200" height="124" fill="{t['bg_elev']}" />
    <rect x="0" y="0" width="1200" height="124" fill="url(#cws-grid-{theme_name})" />
    <rect x="0" y="0" width="1200" height="124" fill="url(#cws-glow-{theme_name})" />
    <rect x="0" y="0" width="1200" height="2.2" fill="url(#cws-grad-{theme_name})" opacity="0.85" />

    <!-- Left: Shield + Brand + Tagline -->
    <g transform="translate(28, 24)">
      <path d="M16 1.5 L30 7.2 V17.2 C30 26.2 23.9 33.4 16 36.2 C8.1 33.4 2 26.2 2 17.2 V7.2 Z" fill="{em_bg}" stroke="{em}" stroke-width="2.1" stroke-linejoin="round" />
      <path d="M7.5 18.8 H12.2 L14.5 13.0 L17.6 24.4 L20.1 17.0 L21.7 18.8 H24.6" fill="none" stroke="{em}" stroke-width="2.0" stroke-linecap="round" stroke-linejoin="round" />

      <text x="44" y="25" class="sans" font-size="25" font-weight="800" letter-spacing="-0.6" fill="{t['text']}">Crime<tspan fill="{em}">Watch</tspan> <tspan font-size="18" font-weight="700" fill="{t['muted']}">AI</tspan></text>

      <!-- Live Pill -->
      <rect x="236" y="5" width="70" height="22" rx="11" fill="{em_bg}" stroke="{em_bd}" stroke-width="1" />
      <circle cx="250" cy="16" r="3" fill="{em}" class="cws-led" />
      <circle cx="250" cy="16" r="3" fill="none" stroke="{em}" stroke-width="1.1" class="cws-ring" />
      <text x="260" y="19.5" class="mono" font-size="9.5" font-weight="800" letter-spacing="0.9" fill="{em}">LIVE</text>

      <!-- Tagline -->
      <text x="0" y="61" class="sans" font-size="16" font-weight="700" letter-spacing="-0.3" fill="{t['text']}">Know your city. <tspan class="serif" font-style="italic" font-size="17.5" fill="url(#cws-grad-{theme_name})">Block by block.</tspan></text>
      <text x="0" y="81" class="sans" font-size="12.5" fill="{t['muted']}">GPU-accelerated H3 heatmaps, City Lens activity adjustments &amp; Ask Mycroft AI.</text>
    </g>

    <!-- Center-Right: Two Telemetry Cells -->
    <g transform="translate(566, 28)">
      <rect x="0" y="0" width="166" height="68" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
      <text x="16" y="21" class="mono" font-size="9.5" font-weight="700" letter-spacing="0.9" fill="{t['subtle']}">COVERAGE</text>
      <text x="16" y="45" class="mono" font-size="22" font-weight="800" fill="{em}">228+</text>
      <text x="16" y="60" class="mono" font-size="10.5" fill="{t['muted']}">cities · 43 countries</text>

      <rect x="178" y="0" width="174" height="68" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
      <text x="194" y="21" class="mono" font-size="9.5" font-weight="700" letter-spacing="0.9" fill="{t['subtle']}">METRO ARCHIVES</text>
      <text x="194" y="45" class="mono" font-size="22" font-weight="800" fill="{t['text']}">5.28M+</text>
      <text x="194" y="60" class="mono" font-size="10.5" fill="{t['muted']}">incidents · 12 metros</text>
    </g>

    <!-- Far Right: Primary CTA -->
    <g transform="translate(940, 32)">
      <rect x="0" y="0" width="232" height="44" rx="22" fill="url(#cws-grad-{theme_name})" />
      <text x="116" y="26.5" text-anchor="middle" class="mono" font-size="12" font-weight="800" letter-spacing="0.6" fill="{em_fg}">OPEN CRIMEWATCH  &#8594;</text>
      <text x="116" y="62" text-anchor="middle" class="mono" font-size="10" fill="{t['subtle']}">crimewatches.com</text>
    </g>
  </g>

  <rect x="1" y="1" width="1198" height="122" rx="18" fill="none" stroke="{outer_bd}" stroke-width="1.3" />
</svg>
"""


def main() -> None:
    for theme_name, t in THEMES.items():
        # 1. Hero
        write_svg(f"hero-{theme_name}.svg", build_hero(theme_name, t))

        # 2. Action Pills (sized so all 5 sit on one crisp row in GitHub's 896px README)
        pills = [
            ("pill-labs", "Try 33 Free Labs", "&#9654;", 176, "primary"),
            ("pill-transformer", "Lab 01: Transformer", "&#9889;", 190, "ghost"),
            ("pill-pro", "LeeStack PRO ($9/mo)", "&#9670;", 198, "pro"),
            ("pill-business", "Business Vault (7)", "&#9672;", 180, "ghost"),
            ("pill-writing", "Systems Essays", "&#10022;", 158, "ghost"),
            ("pill-cw-watch", "Watch on YouTube (HD)", "&#9654;", 218, "youtube"),
            ("pill-cw-site", "Open crimewatches.com", "&#8599;", 220, "emerald"),
            ("pill-cw-lens", "Try Toronto City Lens", "&#9678;", 216, "ghost"),
        ]
        for pid, label, icon, width, variant in pills:
            write_svg(f"{pid}-{theme_name}.svg", build_pill(theme_name, t, label, icon, width, variant))

        # 3. 6 Flagship Simulator Cards
        write_svg(f"card-transformer-{theme_name}.svg", build_card_transformer(theme_name, t))
        write_svg(f"card-kvcache-{theme_name}.svg", build_card_kvcache(theme_name, t))
        write_svg(f"card-raft-{theme_name}.svg", build_card_raft(theme_name, t))
        write_svg(f"card-cpucache-{theme_name}.svg", build_card_cpucache(theme_name, t))
        write_svg(f"card-jwt-{theme_name}.svg", build_card_jwt(theme_name, t))
        write_svg(f"card-distsql-{theme_name}.svg", build_card_distsql(theme_name, t))

        # 4. PRO + Business Vault Console
        write_svg(f"pro-console-{theme_name}.svg", build_pro_console(theme_name, t))

        # 5B. Featured Launch: CrimeWatch AI Strip
        write_svg(f"crimewatch-strip-{theme_name}.svg", build_crimewatch_strip(theme_name, t))

        # 5. Ecosystem Cards
        radar_art = f"""
          <circle cx="44" cy="40" r="32" fill="none" stroke="{t['border']}" stroke-width="1" />
          <circle cx="44" cy="40" r="20" fill="none" stroke="{t['border']}" stroke-width="1" />
          <circle cx="44" cy="40" r="8" fill="none" stroke="{t['info']}" stroke-width="1.2" opacity="0.6" />
          <circle cx="44" cy="40" r="3" fill="{t['info']}" />
          <circle cx="58" cy="28" r="3" fill="{t['accent']}" class="e-pulse" />
          <circle cx="30" cy="52" r="2.5" fill="{t['success']}" class="e-pulse" />
          <line x1="44" y1="40" x2="72" y2="26" stroke="{t['info']}" stroke-width="1.5" opacity="0.8">
            <animateTransform attributeName="transform" type="rotate" from="0 44 40" to="360 44 40" dur="5s" repeatCount="indefinite" />
          </line>
        """
        write_svg(
            f"eco-crimewatch-{theme_name}.svg",
            build_eco_card(
                theme_name, t, "crimewatch", "LIVE PRODUCT", "228+ CITIES",
                "CrimeWatch AI",
                "Global crime-data platform across 43",
                "countries, with AI safety briefings.",
                "VISIT CRIMEWATCHES.COM", t["info"], radar_art,
            ),
        )

        essay_art = f"""
          <rect x="10" y="8" width="68" height="64" rx="8" fill="{t['canvas_bg']}" stroke="{t['border']}" />
          <rect x="20" y="20" width="48" height="5" rx="2.5" fill="{t['accent']}" />
          <rect x="20" y="31" width="42" height="4" rx="2" fill="{t['muted']}" opacity="0.55" />
          <rect x="20" y="40" width="46" height="4" rx="2" fill="{t['muted']}" opacity="0.45" />
          <rect x="20" y="49" width="32" height="4" rx="2" fill="{t['muted']}" opacity="0.35" />
          <rect x="20" y="59" width="22" height="5" rx="2.5" fill="{t['success']}" class="e-pulse" />
        """
        write_svg(
            f"eco-writing-{theme_name}.svg",
            build_eco_card(
                theme_name, t, "writing", "ENGINEERING ESSAYS", "9 DEEP DIVES",
                "Systems Writing",
                "Exploit latency, SQLite vs Postgres,",
                "Go heap retention & failure modes.",
                "READ AT LEESTACK.DEV/WRITING", t["accent"], essay_art,
            ),
        )

        stack_art = f"""
          <rect x="8" y="8" width="74" height="64" rx="8" fill="{t['canvas_bg']}" stroke="{t['border']}" />
          <text x="18" y="28" class="mono" font-size="9.5" font-weight="800" fill="{t['success']}">$ rustc</text>
          <text x="18" y="44" class="mono" font-size="9.5" font-weight="800" fill="{t['info']}">$ go run</text>
          <text x="18" y="60" class="mono" font-size="9.5" font-weight="700" fill="{t['accent']}">&gt; ship()</text>
          <rect x="65" y="51" width="6" height="10" fill="{t['accent']}" class="e-pulse" />
        """
        write_svg(
            f"eco-advisory-{theme_name}.svg",
            build_eco_card(
                theme_name, t, "advisory", "ADVISORY & CRAFT", "RUST · GO",
                "David Lee",
                "Security-first backend & distributed",
                "systems consulting. Toronto, CA.",
                "EMAIL DAVID@LEESTACK.DEV", t["success"], stack_art,
            ),
        )

    print(f"Generated {len(list(OUT_DIR.glob('*.svg')))} SVG files in {OUT_DIR}")


if __name__ == "__main__":
    main()
