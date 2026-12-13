"""Generate the cover and map SVGs for The New Communion.

Usage: python3 tools/gen_art.py   (writes design/svg/cover.svg and design/svg/map.svg)
Then:  node tools/render_art.js cover map
Deterministic: the same seed always gives the same city.
"""
import math
import random
from pathlib import Path

SVG_DIR = Path(__file__).resolve().parent.parent / "design" / "svg"
COPPER = "#c98a4b"
INK = "#3b2a1a"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- cover
def cover():
    rnd = random.Random(7)
    W, H = 1600, 2560
    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    a("""<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#070910"/><stop offset="0.45" stop-color="#141327"/>
    <stop offset="0.72" stop-color="#2a1b2a"/><stop offset="1" stop-color="#1a1013"/>
  </linearGradient>
  <radialGradient id="moon" cx="50%" cy="38%" r="45%">
    <stop offset="0" stop-color="#d9c9a8" stop-opacity="0.32"/><stop offset="1" stop-color="#d9c9a8" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="lampglow" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#ff6a3d" stop-opacity="0.75"/><stop offset="0.35" stop-color="#a8322a" stop-opacity="0.45"/>
    <stop offset="1" stop-color="#a8322a" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1b1a28"/><stop offset="1" stop-color="#07080d"/>
  </linearGradient>
  <linearGradient id="copper" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#f3cf8e"/><stop offset="0.5" stop-color="#c98a4b"/><stop offset="1" stop-color="#7d4a22"/>
  </linearGradient>
  <linearGradient id="fog" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#b9a9c9" stop-opacity="0"/><stop offset="0.5" stop-color="#b9a9c9" stop-opacity="0.16"/>
    <stop offset="1" stop-color="#b9a9c9" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="vignette" cx="50%" cy="50%" r="75%">
    <stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.75"/>
  </radialGradient>
  <filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
  <filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>
  <filter id="shadow" x="-10%" y="-10%" width="120%" height="140%">
    <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity="0.85"/>
  </filter>
</defs>""")
    a(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    a(f'<rect width="{W}" height="{H}" fill="url(#moon)"/>')
    # stars
    for _ in range(140):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 1050)
        a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(0.8, 2.4):.1f}" fill="#efe6d0" opacity="{rnd.uniform(0.2, 0.8):.2f}"/>')

    # the Crescent: hill and palaces at the back
    a('<path d="M0 1330 C 260 1250, 420 1120, 620 1060 C 760 1020, 860 1015, 980 1050 C 1180 1110, 1340 1220, 1600 1300 L1600 1500 L0 1500 Z" fill="#1d1a2c"/>')
    for cx, w, h, dome in [(520, 120, 90, False), (660, 170, 130, True), (820, 220, 170, True),
                           (1000, 160, 120, False), (1130, 130, 100, True), (420, 90, 60, False), (1250, 110, 70, False)]:
        base = 1090 + abs(cx - 820) * 0.22
        a(f'<rect x="{cx - w / 2:.0f}" y="{base - h:.0f}" width="{w}" height="{h + 60}" fill="#2a2640"/>')
        for k in range(int(w // 22)):  # columns
            a(f'<rect x="{cx - w / 2 + 8 + k * 22:.0f}" y="{base - h + 26:.0f}" width="6" height="{h - 30}" fill="#22203a"/>')
        if dome:
            a(f'<path d="M{cx - w * 0.32:.0f} {base - h:.0f} A {w * 0.32:.0f} {w * 0.3:.0f} 0 0 1 {cx + w * 0.32:.0f} {base - h:.0f} Z" fill="#4c7a6a" opacity="0.85"/>')
            a(f'<rect x="{cx - 3}" y="{base - h - w * 0.3 - 26:.0f}" width="6" height="28" fill="#4c7a6a"/>')
        else:
            a(f'<path d="M{cx - w / 2 - 6:.0f} {base - h:.0f} L{cx:.0f} {base - h - 34:.0f} L{cx + w / 2 + 6:.0f} {base - h:.0f} Z" fill="#4c7a6a" opacity="0.75"/>')
        for _ in range(int(w // 30)):
            a(f'<rect x="{cx - w / 2 + rnd.uniform(10, w - 20):.0f}" y="{base - h + rnd.uniform(30, h - 10):.0f}" width="7" height="11" fill="#f1c27a" opacity="{rnd.uniform(0.4, 0.9):.2f}"/>')

    # merchant quarter, middle layer
    x = -20
    while x < W:
        w = rnd.uniform(60, 130)
        top = 1340 + rnd.uniform(-40, 50) + abs(x - 800) * 0.04
        a(f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{2000 - top:.0f}" fill="#191526"/>')
        if rnd.random() < 0.6:
            a(f'<path d="M{x:.0f} {top:.0f} L{x + w / 2:.0f} {top - rnd.uniform(20, 45):.0f} L{x + w:.0f} {top:.0f} Z" fill="#191526"/>')
        if rnd.random() < 0.4:
            a(f'<rect x="{x + w * 0.7:.0f}" y="{top - 70:.0f}" width="12" height="70" fill="#191526"/>')
        for _ in range(rnd.randint(1, 5)):
            a(f'<rect x="{x + rnd.uniform(8, w - 16):.0f}" y="{top + rnd.uniform(20, 200):.0f}" width="8" height="12" fill="#f0b35a" opacity="{rnd.uniform(0.35, 0.85):.2f}"/>')
        x += w + rnd.uniform(-6, 4)

    # the rail trestle with a train
    deck = 1418
    a(f'<rect x="0" y="{deck}" width="{W}" height="16" fill="#0f0c16"/>')
    a(f'<rect x="0" y="{deck - 6}" width="{W}" height="4" fill="#0f0c16"/>')
    for i in range(0, W + 120, 120):
        a(f'<path d="M{i} {deck + 16} L{i} 1640 L{i + 16} 1640 L{i + 16} {deck + 46} A 52 44 0 0 1 {i + 104} {deck + 46} L{i + 104} 1640 L{i + 120} 1640 L{i + 120} {deck + 16} Z" fill="#0f0c16"/>')
    tx = 980
    a(f'<rect x="{tx}" y="{deck - 46}" width="120" height="40" rx="4" fill="#0b0910"/>')
    a(f'<rect x="{tx + 20}" y="{deck - 76}" width="22" height="32" fill="#0b0910"/>')
    a(f'<rect x="{tx + 70}" y="{deck - 62}" width="44" height="18" fill="#0b0910"/>')
    for k in range(3):
        a(f'<rect x="{tx + 130 + k * 108}" y="{deck - 40}" width="98" height="34" rx="3" fill="#0b0910"/>')
        for j in range(4):
            a(f'<rect x="{tx + 140 + k * 108 + j * 22}" y="{deck - 32}" width="12" height="10" fill="#f0b35a" opacity="0.8"/>')
    for k in range(9):
        r = 26 + k * 12
        a(f'<circle cx="{tx + 31 - k * 46:.0f}" cy="{deck - 96 - k * 22:.0f}" r="{r}" fill="#cfc4d6" opacity="{0.20 - k * 0.018:.3f}" filter="url(#blur8)"/>')

    a(f'<rect x="0" y="1380" width="{W}" height="330" fill="url(#fog)"/>')

    # the Lowers, front layer
    roofs = []
    x = -30
    while x < W:
        w = rnd.uniform(70, 150)
        top = 1640 + rnd.uniform(-60, 70)
        roofs.append((x, w, top))
        a(f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{2010 - top:.0f}" fill="#0d0a10"/>')
        peak = top - rnd.uniform(30, 70)
        a(f'<path d="M{x - 6:.0f} {top:.0f} L{x + w / 2:.0f} {peak:.0f} L{x + w + 6:.0f} {top:.0f} Z" fill="#0d0a10"/>')
        if rnd.random() < 0.55:
            a(f'<rect x="{x + w * 0.22:.0f}" y="{peak - 10:.0f}" width="14" height="{top - peak:.0f}" fill="#0d0a10"/>')
        for _ in range(rnd.randint(1, 4)):
            a(f'<rect x="{x + rnd.uniform(10, w - 22):.0f}" y="{top + rnd.uniform(25, 260):.0f}" width="12" height="16" fill="#f0a64a" opacity="{rnd.uniform(0.45, 0.95):.2f}"/>')
        x += w + rnd.uniform(-8, 2)

    # Sable on a ridge
    sx, w0, top0 = roofs[4]
    rx, ry = sx + w0 / 2, top0 - 58
    a(f'<g transform="translate({rx - 20:.0f},{ry - 64:.0f}) scale(1.15)" fill="#0d0a10">'
      '<path d="M18 12 L22 0 L27 10 C 30 9, 33 9, 36 10 L41 0 L44 13 C 48 18, 48 26, 44 31 '
      'C 50 36, 54 44, 54 54 C 64 54, 70 50, 76 42 C 82 34, 90 32, 94 38 C 90 36, 85 38, 81 45 '
      'C 75 56, 66 62, 52 62 L14 62 C 12 50, 16 40, 22 33 C 16 28, 15 19, 18 12 Z"/>'
      '<circle cx="27" cy="20" r="1.8" fill="#f0b35a"/><circle cx="37" cy="20" r="1.8" fill="#f0b35a"/></g>')

    # the red lamp on its bracket
    lx, ly = 1290, 1560
    a(f'<circle cx="{lx}" cy="{ly + 90}" r="330" fill="url(#lampglow)"/>')
    a(f'<g stroke="#0d0a10" stroke-width="10" fill="none" stroke-linecap="round">'
      f'<path d="M{W} {ly - 60} L{lx} {ly - 60}"/><path d="M{W - 80} {ly - 60} C {W - 80} {ly + 20}, {lx + 140} {ly - 40}, {lx + 70} {ly - 60}"/>'
      f'<path d="M{lx} {ly - 60} L{lx} {ly + 10}"/></g>')
    a(f'<g fill="#0d0a10"><path d="M{lx - 46} {ly + 30} L{lx + 46} {ly + 30} L{lx + 26} {ly + 6} L{lx - 26} {ly + 6} Z"/>'
      f'<path d="M{lx - 56} {ly + 168} L{lx + 56} {ly + 168} L{lx + 40} {ly + 192} L{lx - 40} {ly + 192} Z"/></g>')
    a(f'<path d="M{lx - 38} {ly + 30} L{lx + 38} {ly + 30} L{lx + 46} {ly + 168} L{lx - 46} {ly + 168} Z" fill="#c2362b" stroke="#0d0a10" stroke-width="8"/>')
    a(f'<path d="M{lx} {ly + 30} L{lx} {ly + 168}" stroke="#0d0a10" stroke-width="5"/>')
    a(f'<path d="M{lx} {ly + 70} C {lx + 18} {ly + 96}, {lx + 22} {ly + 116}, {lx + 14} {ly + 132} C {lx + 8} {ly + 144}, {lx - 8} {ly + 144}, {lx - 14} {ly + 132} C {lx - 22} {ly + 116}, {lx - 18} {ly + 96}, {lx} {ly + 70} Z" fill="#ffd27a"/>')

    # harbour
    a(f'<rect x="0" y="2000" width="{W}" height="{H - 2000}" fill="url(#water)"/>')
    a(f'<rect x="0" y="1996" width="{W}" height="10" fill="#0d0a10"/>')
    for _ in range(170):
        x, y = rnd.uniform(0, W), rnd.uniform(2020, 2350)
        col = "#f0a64a" if rnd.random() < 0.8 else "#ff5a3a"
        a(f'<rect x="{x:.0f}" y="{y:.0f}" width="{rnd.uniform(10, 46):.0f}" height="3" fill="{col}" opacity="{rnd.uniform(0.08, 0.4):.2f}"/>')
    a(f'<rect x="{lx - 30}" y="2020" width="60" height="420" fill="#ff5a3a" opacity="0.12" filter="url(#blur8)"/>')
    # the Harren's Wake at her moorings
    a('<g fill="#0a080d"><path d="M70 1990 L470 1990 L430 2060 L120 2060 Z"/>'
      '<rect x="180" y="1560" width="10" height="430"/><rect x="330" y="1620" width="10" height="370"/>'
      '<rect x="130" y="1660" width="110" height="6"/><rect x="290" y="1700" width="90" height="6"/></g>')
    a('<g stroke="#0a080d" stroke-width="2.5" fill="none"><path d="M185 1565 L470 1990"/><path d="M185 1565 L70 1990"/>'
      '<path d="M335 1625 L470 1990"/><path d="M185 1600 L335 1640"/></g>')

    a(f'<rect width="{W}" height="{H}" fill="url(#vignette)"/>')

    # title block
    a('<g filter="url(#shadow)">')
    a(f'<text x="{W / 2}" y="360" text-anchor="middle" font-family="Cinzel" font-weight="700" font-size="104" letter-spacing="34" fill="url(#copper)">THE NEW</text>')
    a(f'<text x="{W / 2}" y="560" text-anchor="middle" font-family="Cinzel Decorative" font-weight="700" font-size="178" textLength="1400" lengthAdjust="spacingAndGlyphs" fill="url(#copper)">Communion</text>')
    a('</g>')
    fleuron = (SVG_DIR / "fleuron.svg").read_text(encoding="utf-8")
    inner = fleuron[fleuron.index(">", fleuron.index("<svg")) + 1: fleuron.rindex("</svg>")]
    inner = inner.replace("#8a5a2b", COPPER)
    a(f'<g transform="translate({W / 2 - 330},606) scale(1.1)">{inner}</g>')
    a(f'<text x="{W / 2}" y="790" text-anchor="middle" font-family="EB Garamond" font-style="italic" font-size="62" fill="#e8d9bd" opacity="0.92">Sovereignty for all. Allegedly.</text>')
    a(f'<text x="{W / 2}" y="2400" text-anchor="middle" font-family="Cinzel" font-weight="700" font-size="112" letter-spacing="40" fill="url(#copper)" filter="url(#shadow)">PATRICK</text>')
    a(f'<text x="{W / 2}" y="2478" text-anchor="middle" font-family="Cinzel" font-size="34" letter-spacing="14" fill="#cdb89a" opacity="0.85">A GASLAMP FANTASY</text>')
    a("</svg>")
    (SVG_DIR / "cover.svg").write_text("\n".join(o), encoding="utf-8")


# ---------------------------------------------------------------- map
def inside(pt, poly):
    x, y = pt
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi:
            c = not c
        j = i
    return c


def pts(poly):
    return " ".join(f"{x},{y}" for x, y in poly)


def mapsvg():
    rnd = random.Random(11)
    W, H = 2400, 1700
    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    a(f"""<defs>
  <filter id="paper" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="4" seed="3" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.55  0 0 0 0 0.42  0 0 0 0 0.25  0 0 0 0.22 0"/>
    <feComposite in2="SourceGraphic" operator="in"/>
  </filter>
  <filter id="hand" x="-2%" y="-2%" width="104%" height="104%">
    <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="9" result="t"/>
    <feDisplacementMap in="SourceGraphic" in2="t" scale="4"/>
  </filter>
  <radialGradient id="age" cx="50%" cy="50%" r="72%">
    <stop offset="0.55" stop-color="#7a5a32" stop-opacity="0"/><stop offset="1" stop-color="#5a3c1c" stop-opacity="0.55"/>
  </radialGradient>
  <pattern id="waves" width="60" height="26" patternUnits="userSpaceOnUse">
    <path d="M0 14 C 10 6, 20 6, 30 14 C 40 22, 50 22, 60 14" fill="none" stroke="{INK}" stroke-width="1.4" opacity="0.28"/>
  </pattern>
  <pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
    <line x1="0" y1="0" x2="0" y2="10" stroke="{INK}" stroke-width="1.2" opacity="0.35"/>
  </pattern>
</defs>""")
    a(f'<rect width="{W}" height="{H}" fill="#eadcbc"/>')
    a(f'<rect width="{W}" height="{H}" fill="#eadcbc" filter="url(#paper)"/>')

    coast = [(0, 1250), (180, 1235), (320, 1180), (420, 1210), (520, 1290), (640, 1320), (760, 1300),
             (900, 1270), (1060, 1262), (1220, 1268), (1380, 1285), (1500, 1300), (1560, 1280), (1640, 1240),
             (1780, 1250), (1900, 1300), (2060, 1320), (2240, 1290), (2400, 1300)]
    a('<g filter="url(#hand)">')
    sea = [(0, H)] + coast + [(W, H)]
    a(f'<polygon points="{pts(sea)}" fill="#c9cfc4"/>')
    a(f'<polygon points="{pts(sea)}" fill="url(#waves)"/>')
    a(f'<polyline points="{pts(coast)}" fill="none" stroke="{INK}" stroke-width="4"/>')
    for d in (18, 36):
        a(f'<polyline points="{pts([(x, y + d) for x, y in coast])}" fill="none" stroke="{INK}" stroke-width="1.3" opacity="{0.5 - d / 100:.2f}"/>')
    # Greystone headland
    head = [(180, 1235), (150, 1320), (120, 1400), (170, 1450), (250, 1430), (300, 1340), (320, 1180)]
    a(f'<polygon points="{pts(head)}" fill="#eadcbc" stroke="{INK}" stroke-width="4"/>')
    a(f'<polygon points="{pts(head)}" fill="url(#hatch)" opacity="0.6"/>')
    a(f'<rect x="188" y="1330" width="70" height="50" fill="none" stroke="{INK}" stroke-width="4"/>'
      f'<rect x="200" y="1310" width="16" height="20" fill="{INK}"/><rect x="230" y="1310" width="16" height="20" fill="{INK}"/>')
    # quays
    for qx in (980, 1110, 1240):
        a(f'<rect x="{qx}" y="1262" width="26" height="110" fill="#eadcbc" stroke="{INK}" stroke-width="3"/>')
    # river Sall
    river = [(2140, 0), (2100, 160), (2020, 340), (2040, 520), (1960, 700), (1880, 860), (1800, 1010), (1720, 1150), (1640, 1240)]
    path = "M" + " L".join(f"{x},{y}" for x, y in river)
    a(f'<path d="{path}" fill="none" stroke="#c9cfc4" stroke-width="46" stroke-linecap="round"/>')
    a(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="1 0" opacity="0.6" transform="translate(-23,0)"/>')
    a(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="2" opacity="0.6" transform="translate(23,0)"/>')

    # districts: tiers up the hill
    lowers = [(330, 1180), (520, 1060), (760, 1010), (1000, 990), (1260, 1000), (1520, 1010), (1720, 1060), (1720, 1150),
              (1640, 1240), (1500, 1300), (1380, 1285), (1220, 1268), (1060, 1262), (900, 1270), (760, 1300), (640, 1320), (520, 1290), (420, 1210)]
    merchant = [(420, 960), (600, 800), (860, 740), (1160, 720), (1460, 740), (1700, 800), (1860, 900), (1760, 1000),
                (1520, 1010), (1260, 1000), (1000, 990), (760, 1010), (520, 1060), (440, 1030)]
    crescent = [(620, 700), (780, 470), (1040, 380), (1300, 370), (1540, 440), (1700, 600), (1700, 800), (1460, 740),
                (1160, 720), (860, 740), (600, 800)]
    for poly, fill in ((crescent, "#e4d7b6"), (merchant, "#e6d8b6"), (lowers, "#e8d9b8")):
        a(f'<polygon points="{pts(poly)}" fill="{fill}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="14 8" opacity="0.95"/>')
    # contour lines for the hill
    for k, (cy, rx, ry) in enumerate([(560, 520, 200), (600, 640, 290), (650, 760, 380)]):
        a(f'<ellipse cx="1170" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="1.2" opacity="{0.35 - k * 0.08:.2f}"/>')

    # blocks of buildings
    def blocks(poly, n, wmin, wmax, fill, opacity):
        xs = [p[0] for p in poly]
        ys = [p[1] for p in poly]
        placed = 0
        tries = 0
        while placed < n and tries < n * 30:
            tries += 1
            x, y = rnd.uniform(min(xs), max(xs)), rnd.uniform(min(ys), max(ys))
            w, h = rnd.uniform(wmin, wmax), rnd.uniform(wmin * 0.6, wmax * 0.8)
            if all(inside(c, poly) for c in [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]):
                a(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{fill}" opacity="{opacity}" transform="rotate({rnd.uniform(-8, 8):.1f} {x:.0f} {y:.0f})"/>')
                placed += 1
    blocks(lowers, 520, 10, 22, INK, 0.55)
    blocks(merchant, 260, 16, 30, INK, 0.45)
    blocks(crescent, 70, 30, 60, INK, 0.30)

    # the Underbelly: old sewers under the Lowers
    sew = [(560, 1150), (760, 1120), (960, 1140), (1120, 1120), (1300, 1150), (1480, 1140), (1640, 1200)]
    a(f'<polyline points="{pts(sew)}" fill="none" stroke="#7a2a22" stroke-width="5" stroke-dasharray="4 10" stroke-linecap="round"/>')
    for bx, by, ex, ey in [(760, 1120, 720, 1040), (960, 1140, 980, 1060), (1300, 1150, 1330, 1080)]:
        a(f'<line x1="{bx}" y1="{by}" x2="{ex}" y2="{ey}" stroke="#7a2a22" stroke-width="4" stroke-dasharray="4 10" stroke-linecap="round"/>')
    a('<circle cx="860" cy="1132" r="30" fill="none" stroke="#7a2a22" stroke-width="5"/>')
    a('<circle cx="860" cy="1132" r="14" fill="#7a2a22" opacity="0.35"/>')

    # the elevated rail and the northern line
    rail = [(380, 980), (700, 900), (1000, 870), (1300, 860), (1600, 880), (1800, 820), (1930, 640), (2000, 420), (2050, 200), (2080, 0)]
    rpath = "M" + " L".join(f"{x},{y}" for x, y in rail)
    a(f'<path d="{rpath}" fill="none" stroke="{INK}" stroke-width="7"/>')
    a(f'<path d="{rpath}" fill="none" stroke="#eadcbc" stroke-width="3" stroke-dasharray="10 14"/>')

    a('</g>')  # end hand-drawn group

    # landmarks
    def mark(x, y, kind="dot"):
        if kind == "dot":
            a(f'<circle cx="{x}" cy="{y}" r="8" fill="#a8322a" stroke="{INK}" stroke-width="2.5"/>')
        elif kind == "lamp":
            a(f'<path d="M{x} {y - 16} C {x + 9} {y - 6}, {x + 10} {y + 2}, {x + 6} {y + 8} C {x + 3} {y + 12}, {x - 3} {y + 12}, {x - 6} {y + 8} C {x - 10} {y + 2}, {x - 9} {y - 6}, {x} {y - 16} Z" fill="#a8322a" stroke="{INK}" stroke-width="2"/>')
        elif kind == "big":
            a(f'<rect x="{x - 26}" y="{y - 18}" width="52" height="36" fill="#d9c49a" stroke="{INK}" stroke-width="4"/>'
              f'<path d="M{x - 30} {y - 18} L{x} {y - 40} L{x + 30} {y - 18} Z" fill="{INK}"/>')

    def label(x, y, text, size=30, style="italic", anchor="middle", family="EB Garamond", weight=400, spacing=0, fill=INK, halo=True):
        st = ' font-style="italic"' if style == "italic" else ""
        common = f'x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}"{st}'
        if halo:
            a(f'<text {common} fill="none" stroke="#eadcbc" stroke-width="7" stroke-linejoin="round">{esc(text)}</text>')
        a(f'<text {common} fill="{fill}">{esc(text)}</text>')

    label(1170, 560, "THE CRESCENT", 46, "", family="Cinzel", weight=700, spacing=10)
    label(1200, 975, "THE MERCHANT QUARTER", 30, "", family="Cinzel", weight=700, spacing=8)
    label(1230, 1238, "THE LOWERS", 42, "", family="Cinzel", weight=700, spacing=10)
    label(1180, 1500, "THE INNER HARBOUR", 44, "", family="Cinzel", spacing=12, halo=False)
    label(1900, 1560, "The Narrow Sea", 54, halo=False)
    label(1990, 860, "River Sall", 34)

    for (x, y, name, dx, dy, kind, anc) in [
        (1170, 440, "Ashburn Estate", 0, -32, "big", "middle"),
        (1420, 520, "The Lyceum", 0, -30, "dot", "middle"),
        (1240, 862, "Meridian Exchange", 0, -36, "big", "middle"),
        (980, 800, "Copper Walk", 0, -20, "dot", "middle"),
        (1560, 930, "Mercer Steps", 0, -20, "dot", "middle"),
        (740, 980, "Chandler's Row · Fell's Press", 0, -20, "dot", "middle"),
        (880, 1070, "Bent Street", -14, 6, "dot", "end"),
        (925, 1250, "Registry of Sovereignty", 90, 56, "big", "end"),
        (900, 1180, "The Kettle", -14, 8, "dot", "end"),
        (700, 1100, "Corvis St. Tannery", -14, 8, "dot", "end"),
        (1460, 1100, "Tallow Lane", 14, 8, "dot", "start"),
        (1560, 1180, "Furnace Lane", -14, 8, "dot", "end"),
        (1110, 1340, "Fenwick & Sallow", 20, 8, "dot", "start"),
        (1690, 1220, "Rowing Society Boathouse", 16, 30, "dot", "start"),
        (225, 1300, "The Greystone", 0, -12, None, "middle"),
    ]:
        if kind:
            mark(x, y, kind)
        label(x + dx, y + dy, name, 28, anchor=anc)
    label(860, 1186, "", 20)
    label(760, 1240, "The Underbelly", 30, family="EB Garamond", fill="#7a2a22")
    label(760, 1270, "(old sewers & cistern market)", 22, fill="#7a2a22")
    label(1760, 760, "Elevated Rail", 26)
    label(2010, 120, "The Northern Line", 30, anchor="end")

    # cartouche
    a(f'<g transform="translate(120,90)"><rect x="0" y="0" width="620" height="260" fill="#efe3c6" stroke="{INK}" stroke-width="5"/>'
      f'<rect x="12" y="12" width="596" height="236" fill="none" stroke="{INK}" stroke-width="2"/>')
    a(f'<text x="310" y="110" text-anchor="middle" font-family="Cinzel Decorative" font-weight="700" font-size="84" fill="{INK}">Veranesse</text>')
    a(f'<text x="310" y="160" text-anchor="middle" font-family="EB Garamond" font-style="italic" font-size="34" fill="{INK}">Port City of the New Communion</text>')
    fl = (SVG_DIR / "fleuron.svg").read_text(encoding="utf-8")
    inner = fl[fl.index(">", fl.index("<svg")) + 1: fl.rindex("</svg>")]
    a(f'<g transform="translate(130,180) scale(0.6)">{inner}</g></g>')

    # inset: the northern line
    a(f'<g transform="translate(1700,1360)"><rect x="0" y="0" width="620" height="280" fill="#efe3c6" stroke="{INK}" stroke-width="4"/>')
    a(f'<text x="310" y="46" text-anchor="middle" font-family="Cinzel" font-weight="700" font-size="30" letter-spacing="6" fill="{INK}">THE NORTHERN LINE</text>')
    stations = [(60, 220, "Veranesse"), (210, 170, "Switching Stn."), (380, 120, "Harrow Gap"), (540, 80, "Tamber")]
    a(f'<polyline points="{pts([(x, y) for x, y, _ in stations])}" fill="none" stroke="{INK}" stroke-width="5"/>')
    for x, y, n in stations:
        a(f'<circle cx="{x}" cy="{y}" r="9" fill="#eadcbc" stroke="{INK}" stroke-width="3"/>')
        a(f'<text x="{x}" y="{y + 38}" text-anchor="middle" font-family="EB Garamond" font-style="italic" font-size="24" fill="{INK}">{n}</text>')
    a(f'<text x="540" y="48" text-anchor="middle" font-family="EB Garamond" font-size="18" fill="{INK}" opacity="0">.</text>')
    a(f'<text x="560" y="150" text-anchor="end" font-family="EB Garamond" font-style="italic" font-size="20" fill="#7a2a22">colliery</text>')
    a(f'<text x="210" y="240" text-anchor="middle" font-family="EB Garamond" font-style="italic" font-size="18" fill="{INK}">12 miles</text></g>')

    # compass rose
    cx, cy = 2180, 300
    a(f'<g stroke="{INK}" stroke-width="2.5">')
    a(f'<circle cx="{cx}" cy="{cy}" r="110" fill="none"/><circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke-width="1.2"/>')
    for ang in range(0, 360, 45):
        r = 130 if ang % 90 == 0 else 80
        t = math.radians(ang - 90)
        tx, ty = cx + r * math.cos(t), cy + r * math.sin(t)
        lx, ly = cx + 16 * math.cos(t + math.pi / 2), cy + 16 * math.sin(t + math.pi / 2)
        rx2, ry2 = cx - 16 * math.cos(t + math.pi / 2), cy - 16 * math.sin(t + math.pi / 2)
        a(f'<polygon points="{tx:.0f},{ty:.0f} {lx:.0f},{ly:.0f} {cx},{cy}" fill="{INK}"/>')
        a(f'<polygon points="{tx:.0f},{ty:.0f} {rx2:.0f},{ry2:.0f} {cx},{cy}" fill="#efe3c6"/>')
    a("</g>")
    a(f'<text x="{cx}" y="{cy - 140}" text-anchor="middle" font-family="Cinzel" font-weight="700" font-size="40" fill="{INK}">N</text>')

    # scale bar
    a(f'<g transform="translate(140,1580)">')
    for i in range(4):
        a(f'<rect x="{i * 80}" y="0" width="80" height="14" fill="{INK if i % 2 == 0 else "#efe3c6"}" stroke="{INK}" stroke-width="2"/>')
    a(f'<text x="0" y="46" font-family="EB Garamond" font-size="24" fill="{INK}">0</text>'
      f'<text x="320" y="46" text-anchor="middle" font-family="EB Garamond" font-size="24" fill="{INK}">½ mile</text></g>')

    a(f'<rect width="{W}" height="{H}" fill="url(#age)"/>')
    a(f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" fill="none" stroke="{INK}" stroke-width="6"/>')
    a(f'<rect x="34" y="34" width="{W - 68}" height="{H - 68}" fill="none" stroke="{INK}" stroke-width="2"/>')
    a("</svg>")
    (SVG_DIR / "map.svg").write_text("\n".join(o), encoding="utf-8")


if __name__ == "__main__":
    cover()
    mapsvg()
    print("wrote cover.svg and map.svg")
