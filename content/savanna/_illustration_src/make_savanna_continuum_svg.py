"""Generate the Savanna condition-continuum illustration (field view + satellite view).

Original illustration modelled on the SBAPP condition-continuum figure (Thicket photos);
all shapes are drawn here, no external imagery.
"""
import math
import random
import sys

W, H = 1280, 720
COLW, GAP, X0 = 280, 20, 70
FY, FH = 52, 240          # field-view row
SY, SH = 404, 240         # satellite-view row
HZ = 92                   # horizon (local y) in field panels
out = []


def a(s):
    out.append(s)


def colx(i):
    return X0 + i * (COLW + GAP)


# ---------------------------------------------------------------- helpers
def grass_tuft(x, y, h, col, w=1.4, n=5, spread=None):
    spread = spread if spread is not None else h * 0.35
    s = []
    for k in range(n):
        dx = (k - (n - 1) / 2) / max(1, (n - 1) / 2) * spread
        cx = x + dx * 0.4
        s.append(f'<path d="M{x:.1f},{y:.1f} Q{cx:.1f},{y - h * 0.6:.1f} {x + dx:.1f},{y - h:.1f}" '
                 f'stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')
    return "".join(s)


def umbrella_tree(x, y, s, crown="#3d6a2c", trunk="#5b4332"):
    """Flat-topped acacia-like tree; (x, y) = trunk base, s = scale."""
    t = (f'<path d="M{x:.1f},{y:.1f} L{x - 2 * s:.1f},{y - 26 * s:.1f} M{x:.1f},{y - 12 * s:.1f} '
         f'L{x + 9 * s:.1f},{y - 27 * s:.1f} M{x - 1 * s:.1f},{y - 18 * s:.1f} L{x - 11 * s:.1f},{y - 28 * s:.1f}" '
         f'stroke="{trunk}" stroke-width="{2.6 * s:.1f}" fill="none" stroke-linecap="round"/>')
    c = ""
    for dx, dy, rx, ry in [(-12, -31, 14, 6), (0, -34, 18, 7), (12, -31, 14, 6), (-4, -29, 20, 5), (7, -36, 10, 4)]:
        c += f'<ellipse cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" rx="{rx * s:.1f}" ry="{ry * s:.1f}" fill="{crown}"/>'
    return t + c


def round_tree(x, y, s, crown="#4a7a33", trunk="#5b4332"):
    t = (f'<rect x="{x - 1.5 * s:.1f}" y="{y - 18 * s:.1f}" width="{3 * s:.1f}" height="{18 * s:.1f}" fill="{trunk}"/>')
    c = (f'<circle cx="{x - 6 * s:.1f}" cy="{y - 24 * s:.1f}" r="{9 * s:.1f}" fill="{crown}"/>'
         f'<circle cx="{x + 6 * s:.1f}" cy="{y - 25 * s:.1f}" r="{10 * s:.1f}" fill="{crown}"/>'
         f'<circle cx="{x:.1f}" cy="{y - 32 * s:.1f}" r="{10 * s:.1f}" fill="{crown}"/>')
    return t + c


def shrub(x, y, s, col="#46542a", col2="#36421f"):
    c = ""
    for dx, dy, r in [(-5, -5, 6), (4, -6, 6.5), (0, -10, 6), (-1, -4, 5)]:
        c += f'<circle cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" r="{r * s:.1f}" fill="{col}"/>'
    c += f'<path d="M{x - 7 * s:.1f},{y - 8 * s:.1f} l-3,-3 M{x + 8 * s:.1f},{y - 9 * s:.1f} l3,-3" stroke="{col2}" stroke-width="1"/>'
    return c


def sky_and_hills(i):
    return (f'<rect x="0" y="0" width="{COLW}" height="{HZ + 4}" fill="url(#sky)"/>'
            f'<path d="M0,{HZ - 14} Q40,{HZ - 30} 90,{HZ - 18} T180,{HZ - 22} T{COLW},{HZ - 16} L{COLW},{HZ + 2} L0,{HZ + 2} Z" fill="#9fb3a2" opacity="0.8"/>')


def panel_open(x, y, h, cid):
    a(f'<clipPath id="{cid}"><rect x="0" y="0" width="{COLW}" height="{h}" rx="6"/></clipPath>')
    a(f'<g transform="translate({x},{y})"><g clip-path="url(#{cid})">')


def panel_close(h):
    a('</g>')
    a(f'<rect x="0.5" y="0.5" width="{COLW - 1}" height="{h - 1}" rx="6" fill="none" stroke="#ffffff" stroke-opacity="0.35"/>')
    a('</g>')


def tag(x, y, text, anchor="start", size=11):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="#ffffff" '
            f'stroke="#1a1a1a" stroke-width="3" paint-order="stroke" font-weight="600">{text}</text>')


# ---------------------------------------------------------------- document
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
  f'font-family="Poppins, \'Open Sans\', Arial, sans-serif" role="img" '
  f'aria-labelledby="t d">')
a('<title id="t">Continuum of ecosystem condition in Savanna</title>')
a('<desc id="d">Four savanna states from converted (orchards) to severely degraded (bare soil and dense thorny bush), '
  'moderately degraded (patchy grass, more shrubs) and intact (continuous grass layer with scattered trees), '
  'each shown as a field view and a satellite view, with a red-to-green arrow representing the condition continuum.</desc>')
a('<defs>'
  '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ccbef"/><stop offset="1" stop-color="#e6f4fb"/></linearGradient>'
  '<linearGradient id="arrow" x1="0" y1="0" x2="1" y2="0">'
  '<stop offset="0" stop-color="#c0271d"/><stop offset="0.22" stop-color="#e98a4a"/><stop offset="0.45" stop-color="#f7f08f"/>'
  '<stop offset="0.68" stop-color="#9fd27a"/><stop offset="1" stop-color="#2f7d22"/></linearGradient>'
  '<radialGradient id="pio" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e7c9a0"/><stop offset="0.6" stop-color="#d2a877"/><stop offset="1" stop-color="#b5835a" stop-opacity="0"/></radialGradient>'
  '</defs>')
a(f'<rect width="{W}" height="{H}" fill="#161616"/>')

# column headers
heads = ["Converted", "Severely degraded", "Moderately degraded", "Intact (natural reference state)"]
for i, hd in enumerate(heads):
    a(f'<text x="{colx(i) + COLW / 2}" y="38" font-size="17" font-weight="600" text-anchor="middle" fill="#ffffff">{hd}</text>')

# row labels (vertical)
a(f'<text transform="translate(40,{FY + FH / 2}) rotate(-90)" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="600">Field view</text>')
a(f'<text transform="translate(40,{SY + SH / 2}) rotate(-90)" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="600">Satellite view</text>')

# ================================================================ FIELD VIEW
# 1 Converted: orchard rows in perspective
random.seed(1)
panel_open(colx(0), FY, FH, "f0")
a(sky_and_hills(0))
a(f'<rect x="0" y="{HZ}" width="{COLW}" height="{FH - HZ}" fill="#a8744a"/>')
a(f'<path d="M{COLW / 2 - 4},{HZ} L{COLW / 2 + 4},{HZ} L{COLW / 2 + 60},{FH} L{COLW / 2 - 60},{FH} Z" fill="#c39467"/>')
vx = COLW / 2
for k in range(9, -1, -1):
    s = 1 / (1 + k * 0.6)
    y = HZ + (FH - HZ) * s
    for ox in (-1.05, -0.5, 0.5, 1.05):
        x = vx + ox * 230 * s
        r = 30 * s
        a(f'<rect x="{x - 2 * s:.1f}" y="{y - 10 * s:.1f}" width="{4 * s:.1f}" height="{10 * s:.1f}" fill="#5b4332"/>')
        a(f'<circle cx="{x:.1f}" cy="{y - 10 * s - r * 0.8:.1f}" r="{r:.1f}" fill="#2f7a31"/>')
        if s > 0.4:
            for _ in range(5):
                fx = x + random.uniform(-0.7, 0.7) * r
                fy = y - 10 * s - r * 0.8 + random.uniform(-0.6, 0.6) * r
                a(f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{2.6 * s:.1f}" fill="#f39a1e"/>')
a(tag(10, FH - 10, "Orchard replaces savanna"))
panel_close(FH)

# 2 Severe: bare red soil, gully, dense thorny bush
random.seed(2)
panel_open(colx(1), FY, FH, "f1")
a(sky_and_hills(1))
a(f'<rect x="0" y="{HZ}" width="{COLW}" height="{FH - HZ}" fill="#a9683f"/>')
for _ in range(14):
    a(f'<ellipse cx="{random.uniform(0, COLW):.1f}" cy="{random.uniform(HZ + 20, FH):.1f}" rx="{random.uniform(12, 34):.1f}" ry="{random.uniform(3, 8):.1f}" fill="#c48a5c" opacity="0.6"/>')
# dense encroaching thicket along the horizon and mid-ground
for _ in range(60):
    x = random.uniform(-10, COLW + 10)
    y = HZ + random.uniform(0, 26)
    a(shrub(x, y, random.uniform(0.7, 1.1), "#3f4d26"))
for _ in range(16):
    x = random.uniform(0, COLW)
    y = HZ + random.uniform(40, 120)
    a(shrub(x, y, random.uniform(1.1, 1.8), "#475629"))
# erosion gully
a(f'<path d="M150,{HZ + 34} C140,{HZ + 70} 175,{HZ + 95} 150,{FH} L196,{FH} C214,{HZ + 96} 166,{HZ + 72} 158,{HZ + 34} Z" fill="#6b3d22"/>')
a(f'<path d="M154,{HZ + 40} C150,{HZ + 75} 182,{HZ + 100} 168,{FH}" stroke="#4a2a17" stroke-width="2" fill="none"/>')
for _ in range(10):
    a(grass_tuft(random.uniform(0, COLW), random.uniform(HZ + 60, FH - 4), random.uniform(5, 9), "#c9b06b", 1.1, 4))
for _ in range(8):
    a(f'<ellipse cx="{random.uniform(0, COLW):.1f}" cy="{random.uniform(HZ + 50, FH):.1f}" rx="3.5" ry="2.2" fill="#8d8a84"/>')
a(tag(10, FH - 10, "Bare, eroding soil + dense thorny bush"))
panel_close(FH)

# 3 Moderate: patchy grass, more shrubs, few trees
random.seed(3)
panel_open(colx(2), FY, FH, "f2")
a(sky_and_hills(2))
a(f'<rect x="0" y="{HZ}" width="{COLW}" height="{FH - HZ}" fill="#b99c5c"/>')
for _ in range(10):
    a(f'<ellipse cx="{random.uniform(0, COLW):.1f}" cy="{random.uniform(HZ + 15, FH):.1f}" rx="{random.uniform(14, 32):.1f}" ry="{random.uniform(4, 9):.1f}" fill="#a8774d" opacity="0.75"/>')
a(umbrella_tree(70, HZ + 22, 1.15))
a(umbrella_tree(215, HZ + 14, 0.8))
for _ in range(14):
    a(shrub(random.uniform(0, COLW), HZ + random.uniform(10, 120), random.uniform(0.9, 1.5), "#4d5f2c"))
for _ in range(85):
    y = random.uniform(HZ + 8, FH)
    sc = 0.45 + (y - HZ) / (FH - HZ)
    a(grass_tuft(random.uniform(0, COLW), y, random.uniform(7, 14) * sc, random.choice(["#d6bc6c", "#b9a24f", "#c7ad5d"]), 1.2, 5))
a(tag(10, FH - 10, "Patchy grass, more shrubs"))
panel_close(FH)

# 4 Intact: continuous tall grass + scattered large trees
random.seed(4)
panel_open(colx(3), FY, FH, "f3")
a(sky_and_hills(3))
a(f'<rect x="0" y="{HZ}" width="{COLW}" height="{FH - HZ}" fill="#cdb35e"/>')
a(umbrella_tree(60, HZ + 30, 1.6))
a(umbrella_tree(205, HZ + 10, 0.9))
a(round_tree(150, HZ + 6, 0.8, "#4f7d35"))
a(umbrella_tree(255, HZ + 40, 1.3))
for _ in range(330):
    y = random.uniform(HZ + 2, FH + 6)
    sc = 0.4 + 1.1 * (y - HZ) / (FH - HZ)
    a(grass_tuft(random.uniform(-5, COLW + 5), y, random.uniform(10, 18) * sc,
                 random.choice(["#e3c66f", "#c9a94a", "#d9bb5c", "#b8983c", "#a5913d"]), 1.2, 5))
a(tag(10, FH - 10, "Tall grass layer, scattered trees"))
panel_close(FH)

# ================================================================ ARROW
ay, sh, hh, hw = 352, 54, 92, 70
x1, x2 = 22, W - 22
a(f'<path d="M{x1},{ay} L{x1 + hw},{ay - hh / 2} L{x1 + hw},{ay - sh / 2} L{x2 - hw},{ay - sh / 2} L{x2 - hw},{ay - hh / 2} '
  f'L{x2},{ay} L{x2 - hw},{ay + hh / 2} L{x2 - hw},{ay + sh / 2} L{x1 + hw},{ay + sh / 2} L{x1 + hw},{ay + hh / 2} Z" '
  f'fill="url(#arrow)" stroke="#0b0b0b" stroke-width="1.5"/>')
a(f'<text x="{W / 2}" y="{ay + 9}" font-size="25" text-anchor="middle" fill="#111111">Continuum of ecosystem condition in Savanna</text>')
a(f'<text x="{x1 + 52}" y="{ay + 6}" font-size="15" fill="#ffffff">100% collapsed</text>')
a(f'<text x="{x2 - 52}" y="{ay + 6}" font-size="15" text-anchor="end" fill="#ffffff">100% intact</text>')

# ================================================================ SATELLITE VIEW
# 1 Converted: orchard blocks from above
random.seed(11)
panel_open(colx(0), SY, SH, "s0")
a(f'<rect width="{COLW}" height="{SH}" fill="#8f6f50"/>')
a(f'<rect x="0" y="0" width="{COLW}" height="{SH}" fill="#7c8a4a" opacity="0.25"/>')
for bx, by, bw, bh in [(8, 8, 160, 100), (8, 126, 160, 106), (186, 8, 86, 224)]:
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#9a7552"/>')
    yy = by + 8
    while yy < by + bh - 4:
        xx = bx + 7
        while xx < bx + bw - 4:
            a(f'<circle cx="{xx + 1.5:.1f}" cy="{yy + 1.5:.1f}" r="4.6" fill="#22331b" opacity="0.5"/>')
            a(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="4.6" fill="#2e6f2f"/>')
            xx += 11
        yy += 12
a(f'<path d="M0,117 L{COLW},117 M177,0 L177,{SH}" stroke="#d9c7a6" stroke-width="6"/>')
a(tag(10, SH - 10, "Regular tree rows, roads"))
panel_close(SH)

# 2 Severe: bare soil, dense shrub dots, piosphere around a water point, gully
random.seed(12)
panel_open(colx(1), SY, SH, "s1")
a(f'<rect width="{COLW}" height="{SH}" fill="#b5835a"/>')
for _ in range(40):
    a(f'<ellipse cx="{random.uniform(0, COLW):.1f}" cy="{random.uniform(0, SH):.1f}" rx="{random.uniform(6, 22):.1f}" ry="{random.uniform(4, 14):.1f}" fill="{random.choice(["#c99a6c", "#a8754c"])}" opacity="0.35"/>')
wx, wy = 92, 128
a(f'<circle cx="{wx}" cy="{wy}" r="70" fill="url(#pio)"/>')
for ang in range(0, 360, 24):
    r0 = 8
    r1 = random.uniform(90, 160)
    x_a, y_a = wx + r0 * math.cos(math.radians(ang)), wy + r0 * math.sin(math.radians(ang))
    x_b, y_b = wx + r1 * math.cos(math.radians(ang + random.uniform(-8, 8))), wy + r1 * math.sin(math.radians(ang + random.uniform(-8, 8)))
    a(f'<path d="M{x_a:.1f},{y_a:.1f} L{x_b:.1f},{y_b:.1f}" stroke="#e2c49b" stroke-width="1.3" opacity="0.8"/>')
for _ in range(900):
    x, y = random.uniform(0, COLW), random.uniform(0, SH)
    d = math.hypot(x - wx, y - wy)
    if d < 55 or random.random() < 0.25:
        continue
    r = random.uniform(1.6, 3.6)
    a(f'<circle cx="{x + 1:.1f}" cy="{y + 1:.1f}" r="{r:.1f}" fill="#1e2614" opacity="0.45"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#3a4a22"/>')
a(f'<circle cx="{wx}" cy="{wy}" r="5" fill="#3d8fd6" stroke="#e8e8e8" stroke-width="1.2"/>')
a(f'<path d="M190,0 C205,40 180,80 210,120 C235,155 215,200 238,{SH}" stroke="#5e341c" stroke-width="5" fill="none"/>')
a(tag(wx + 8, wy - 8, "water point"))
a(tag(214, 66, "gully", "start"))
a(tag(10, SH - 10, "Trampled zone, bush, bare soil"))
panel_close(SH)

# 3 Moderate: mottled grass with bare patches, moderate shrub density
random.seed(13)
panel_open(colx(2), SY, SH, "s2")
a(f'<rect width="{COLW}" height="{SH}" fill="#b8a466"/>')
for _ in range(26):
    a(f'<ellipse cx="{random.uniform(0, COLW):.1f}" cy="{random.uniform(0, SH):.1f}" rx="{random.uniform(8, 26):.1f}" ry="{random.uniform(6, 18):.1f}" fill="#b5835a" opacity="0.65"/>')
for _ in range(500):
    a(f'<circle cx="{random.uniform(0, COLW):.1f}" cy="{random.uniform(0, SH):.1f}" r="0.9" fill="{random.choice(["#d8c584", "#9c8b4c"])}" opacity="0.6"/>')
for _ in range(170):
    x, y, r = random.uniform(0, COLW), random.uniform(0, SH), random.uniform(1.8, 4)
    a(f'<circle cx="{x + 1:.1f}" cy="{y + 1:.1f}" r="{r:.1f}" fill="#1e2614" opacity="0.4"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#3f5326"/>')
for _ in range(7):
    x, y, r = random.uniform(10, COLW - 10), random.uniform(10, SH - 10), random.uniform(7, 10)
    a(f'<circle cx="{x + 3:.1f}" cy="{y + 3:.1f}" r="{r:.1f}" fill="#1e2614" opacity="0.45"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#365a28"/>')
a(tag(10, SH - 10, "Mottled grass, bare patches"))
panel_close(SH)

# 4 Intact: continuous grass texture, sparse large canopies, natural burn scar, drainage line
random.seed(14)
panel_open(colx(3), SY, SH, "s3")
a(f'<rect width="{COLW}" height="{SH}" fill="#c6b45f"/>')
for _ in range(900):
    a(f'<circle cx="{random.uniform(0, COLW):.1f}" cy="{random.uniform(0, SH):.1f}" r="{random.uniform(0.6, 1.4):.1f}" fill="{random.choice(["#d9c97a", "#a99a48", "#b9a754"])}" opacity="0.7"/>')
a('<path d="M150,0 C120,40 170,70 140,110 C120,140 150,170 175,180 C200,190 210,150 240,120 C260,100 280,70 280,0 Z" fill="#3b352c" opacity="0.78"/>')
a('<path d="M0,196 C60,180 110,214 170,200 C220,188 250,210 280,204" stroke="#2f5a26" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.9"/>')
for _ in range(13):
    x, y, r = random.uniform(10, COLW - 10), random.uniform(10, SH - 10), random.uniform(7, 12)
    a(f'<circle cx="{x + 3:.1f}" cy="{y + 3:.1f}" r="{r:.1f}" fill="#1e2614" opacity="0.45"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#2f5d2a"/>')
a(tag(170, 60, "recent burn"))
a(tag(170, 75, "(natural)", size=10))
a(tag(10, SH - 10, "Even grass cover, large trees"))
panel_close(SH)

# ================================================================ FOOTER
foot = [
    ["Habitat lost: orchards, crops, mines or", "houses replace natural vegetation.", "Already mapped from land cover."],
    ["Overgrazing and trampling remove grass;", "thorny shrubs thicken (bush encroachment);", "soil erodes. Recovery needs intervention."],
    ["Grass cover thins and gaps appear; young", "shrubs establish. Usually recoverable if", "the pressure is reduced."],
    ["Continuous grass that carries fire, a mix", "of tree sizes and native grazers; burnt and", "unburnt patches are a natural mosaic."],
]
for i, lines in enumerate(foot):
    for j, ln in enumerate(lines):
        a(f'<text x="{colx(i) + 4}" y="{SH + SY + 22 + j * 16}" font-size="12.5" fill="#d9d9d9">{ln}</text>')
a('</svg>')

with open(sys.argv[1], "w", encoding="utf-8") as fh:
    fh.write("\n".join(out))
print("written", sys.argv[1])
