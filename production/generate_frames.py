"""Generate original motion-graphic frames for the IMD PICKS commercial.

Run from the repository root. Frames are scratch intermediates; final exports are
listed in README.md. Report wording is taken from the verified public artifact.
"""

from __future__ import annotations

import math
from pathlib import Path
from html import escape

ROOT = Path("test/scratch/frames")
GREEN = "#39e0ad"
WHITE = "#f6f9ff"
MUTED = "#a9b9cf"
FONT = "DejaVu Sans"


def txt(x, y, value, size=48, color=WHITE, weight=500, extra=""):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" '
            f'font-size="{size}" font-weight="{weight}" {extra}>{escape(value)}</text>')


def logo(x, y, size=78):
    scale = size / 64
    return (f'<g transform="translate({x} {y}) scale({scale})">'
            '<rect x="2" y="2" width="60" height="60" rx="18" fill="#111c2c"/>'
            '<path d="M14 46 C24 46 26 30 34 30 S44 22 50 14" fill="none" '
            'stroke="#40e5ac" stroke-width="6" stroke-linecap="round"/>'
            '<circle cx="50" cy="14" r="6" fill="#fff"/>'
            '<path d="M14 52h22" stroke="#40e5ac" stroke-opacity=".45" '
            'stroke-width="4" stroke-linecap="round"/></g>')


def base():
    return ['<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">',
            '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
            '<stop stop-color="#050b16"/><stop offset=".6" stop-color="#0a1728"/>'
            '<stop offset="1" stop-color="#10253a"/></linearGradient>'
            '<radialGradient id="glow"><stop stop-color="#39e0ad" stop-opacity=".27"/>'
            '<stop offset="1" stop-color="#39e0ad" stop-opacity="0"/></radialGradient>'
            '</defs><rect width="1920" height="1080" fill="url(#bg)"/>',
            '<circle cx="1460" cy="470" r="760" fill="url(#glow)"/>',
            '<g stroke="#6e9fc0" stroke-opacity=".075" stroke-width="1">'] + [
            f'<path d="M{x} 0V1080"/>' for x in range(0, 1921, 120)] + [
            f'<path d="M0 {y}H1920"/>' for y in range(0, 1081, 120)] + ['</g>']


def write(name, idx, parts):
    d = ROOT / name
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{idx:04d}.svg").write_text("".join(parts) + "</svg>")


def swarm():
    labels = ["FORM", "INJURIES", "MATCHUPS", "HISTORY", "ODDS", "RISK", "SOURCES", "REVIEW"]
    for frame in range(225):
        t = frame / 15
        p = base()
        p += [logo(105, 76, 80), txt(210, 135, "IMD PICKS", 48, GREEN, 700),
              txt(107, 322, "THE", 78, WHITE, 700),
              txt(105, 427, "IMD SWARM", 104, WHITE, 800),
              txt(109, 502, "Independent perspectives.", 38, MUTED),
              txt(109, 557, "One connected analysis.", 38, MUTED),
              '<path d="M110 613 H620" stroke="#39e0ad" stroke-width="4"/>',
              txt(110, 683, "RESEARCH  /  MODEL  /  CHALLENGE  /  REVIEW", 24, GREEN, 700),
              txt(110, 995, "AI RESEARCH  •  NO CERTAINTY CLAIMED", 22, MUTED, 500)]
        cx, cy = 1325, 550
        positions = []
        for i in range(8):
            ang = 2*math.pi*i/8 + .08*math.sin(t*.8+i)
            radius = 280 + 18*math.sin(t*1.1+i*.7)
            x = cx + radius*math.cos(ang)
            y = cy + radius*.78*math.sin(ang)
            positions.append((x, y))
        p += ['<g fill="none" stroke="#39e0ad" stroke-width="2">']
        for i, (x, y) in enumerate(positions):
            opacity = .22 + .25*(1+math.sin(t*2.4+i*.8))/2
            p.append(f'<path d="M{cx} {cy} L{x:.1f} {y:.1f}" opacity="{opacity:.2f}"/>')
            nx, ny = positions[(i+1)%8]
            p.append(f'<path d="M{x:.1f} {y:.1f} L{nx:.1f} {ny:.1f}" opacity=".20"/>')
        p.append('</g>')
        for i, (x, y) in enumerate(positions):
            pulse = .35 + .35*(1+math.sin(t*3+i))/2
            p += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="44" fill="url(#glow)"/>',
                  f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#39e0ad" opacity="{pulse:.2f}"/>',
                  f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="none" stroke="#39e0ad" stroke-opacity=".7"/>',
                  txt(x, y-38, labels[i], 20, WHITE, 700, 'text-anchor="middle"')]
        for ring in [82, 125, 172]:
            p.append(f'<circle cx="{cx}" cy="{cy}" r="{ring}" fill="none" stroke="#39e0ad" stroke-opacity=".18" stroke-width="2"/>')
        p += [f'<circle cx="{cx}" cy="{cy}" r="64" fill="#133047" stroke="#39e0ad" stroke-width="3"/>',
              txt(cx, cy+10, "IMD", 34, WHITE, 800, 'text-anchor="middle"'),
              f'<circle cx="{cx}" cy="{cy}" r="{190+13*math.sin(t*2):.1f}" fill="none" stroke="#39e0ad" stroke-opacity=".18"/>']
        phase = ["COLLECTING SIGNALS", "CHALLENGING ASSUMPTIONS", "CONNECTING EVIDENCE"][min(2, int(t/5))]
        p += [txt(111, 818, phase, 34, GREEN, 700),
              txt(110, 872, "Statistics  •  availability  •  recent form  •  context", 29, MUTED)]
        write("swarm", frame, p)


def pricing():
    tiers = [("01—04", "1 IMD", "ONE TO FOUR EVENTS"),
             ("05—09", "1.5 IMD", "FIVE TO NINE EVENTS"),
             ("10—14", "2 IMD", "TEN TO FOURTEEN EVENTS")]
    for frame in range(100):
        t = frame/10
        p = base()
        p += [logo(106, 71, 74), txt(204, 124, "IMD PICKS", 44, GREEN, 700),
              txt(104, 246, "ONE REQUEST. THE DEPTH YOU CHOOSE.", 57, WHITE, 800),
              txt(107, 300, "Transparent pricing for a Swarm analysis", 32, MUTED)]
        for i, (a, price, label) in enumerate(tiers):
            x = 106+i*575
            y = 390 + max(0, (i*2.1-t))*54
            opacity = max(.16, min(1, (t-i*1.4+1)*1.3))
            fill = "#173e42" if i==0 else "#14263a"
            p += [f'<g opacity="{opacity:.2f}"><rect x="{x}" y="{y:.1f}" width="538" height="380" rx="28" fill="{fill}" stroke="#39e0ad" stroke-opacity=".45" stroke-width="2"/>',
                  f'<rect x="{x+31}" y="{y+30:.1f}" width="100" height="5" rx="2" fill="#39e0ad"/>',
                  txt(x+32, y+117, a, 62, WHITE, 800),
                  txt(x+32, y+177, label, 23, MUTED, 700),
                  txt(x+32, y+293, price, 76, GREEN, 800),
                  '</g>']
        p += [txt(108, 914, "UP TO 14 EVENTS. MULTIPLE SPORTS. ONE ANALYSIS.", 31, WHITE, 700),
              txt(110, 987, "Ethereum network gas is additional. Predictions are informational.", 24, MUTED)]
        write("pricing", frame, p)


def report():
    for frame in range(130):
        t = frame/10
        stage = 0 if t < 4.2 else 1 if t < 8.5 else 2
        p = base()
        p += [logo(100, 65, 72), txt(196, 119, "IMD PICKS", 44, GREEN, 700),
              txt(109, 228, "GENUINE ARCHIVED REPORT", 62, WHITE, 800),
              txt(112, 279, "Public on-chain linked research  /  02 DEC 2026", 28, MUTED),
              '<rect x="106" y="330" width="1708" height="593" rx="30" fill="#101e30" stroke="#31546a" stroke-width="2"/>',
              '<path d="M153 402 H1764" stroke="#39e0ad" stroke-opacity=".55" stroke-width="3"/>']
        if stage == 0:
            p += [txt(153, 387, "PRIMARY FORECAST", 24, GREEN, 800),
                  txt(153, 492, "Pittsburgh Penguins at St. Louis Blues", 43, WHITE, 700),
                  txt(153, 574, "St. Louis Blues  ·  full-game moneyline", 34, MUTED),
                  txt(153, 705, "MODERATE", 54, GREEN, 800),
                  txt(153, 747, "evidence confidence", 25, MUTED),
                  txt(153, 842, "MODERATE–HIGH overall risk", 29, WHITE, 600),
                  '<circle cx="1540" cy="645" r="175" fill="none" stroke="#254753" stroke-width="27"/>',
                  '<path d="M1540 470 A175 175 0 1 1 1437 786" fill="none" stroke="#39e0ad" stroke-width="27" stroke-linecap="round"/>',
                  txt(1540, 644, "60%", 77, WHITE, 800, 'text-anchor="middle"'),
                  txt(1540, 693, "estimated p", 24, MUTED, 600, 'text-anchor="middle"')]
        elif stage == 1:
            p += [txt(153, 387, "ALTERNATIVES & SUPPORTING STATISTICS", 24, GREEN, 800),
                  txt(153, 490, "Alternative markets examined", 46, WHITE, 700),
                  txt(159, 575, "02  /  Draw no bet", 38, GREEN, 650),
                  txt(159, 646, "03  /  Regulation win", 38, GREEN, 650),
                  '<path d="M1130 455 V841" stroke="#31546a" stroke-width="2"/>',
                  txt(1185, 508, "RECENT FORM", 24, MUTED, 800),
                  txt(1185, 582, "PIT   3–7–0", 39, WHITE, 700),
                  txt(1185, 649, "STL   7–2–1", 39, WHITE, 700),
                  txt(1185, 739, "Negative shot balance", 25, MUTED),
                  txt(1185, 782, "limits conviction", 25, MUTED)]
        else:
            p += [txt(153, 387, "RISK, REASONING & SOURCES", 24, GREEN, 800),
                  txt(153, 490, "What informed the selection?", 45, WHITE, 700),
                  txt(156, 580, "Confirmed starters  ·  extra rest", 34, WHITE),
                  txt(156, 647, "Counterpoint: negative shot balance", 34, WHITE),
                  txt(156, 730, "Sources: public price tracker, StatMuse,", 29, MUTED),
                  txt(156, 778, "Daily Faceoff and the full source list", 29, MUTED),
                  txt(156, 860, "No prediction is guaranteed.", 29, GREEN, 700)]
        p += [txt(111, 1007, "ARCHIVED EXAMPLE  •  EXCERPT FROM VERIFIED RESEARCH FILE  •  NOT A LIVE WAGER", 22, MUTED, 600)]
        write("report", frame, p)


def endcard():
    for frame in range(40):
        p = base()
        p += ['<circle cx="960" cy="440" r="380" fill="url(#glow)"/>',
              logo(866, 170, 190),
              txt(960, 525, "IMD PICKS", 94, WHITE, 800, 'text-anchor="middle"'),
              txt(960, 608, "BEYOND THE ODDS.", 51, GREEN, 800, 'text-anchor="middle"'),
              txt(960, 679, "POWERED BY THE SWARM.", 29, WHITE, 700, 'text-anchor="middle"'),
              txt(960, 728, "STARTING AT 1 IMD.", 29, WHITE, 700, 'text-anchor="middle"'),
              txt(960, 807, "IMDPICKS.COM", 37, GREEN, 800, 'text-anchor="middle"'),
              txt(960, 884, "Experience the Swarm.", 27, WHITE, 600, 'text-anchor="middle"'),
              txt(960, 1018, "Predictions are informational. Results are not guaranteed. Bet responsibly.", 28, MUTED, 500, 'text-anchor="middle"')]
        write("endcard", frame, p)


if __name__ == "__main__":
    swarm()
    pricing()
    report()
    endcard()
    print("SVG frames generated", ROOT)
