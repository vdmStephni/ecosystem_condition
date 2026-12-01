"""Concept illustrations for the Key concepts page (plain SVG, light background)."""
import math
import random
import sys

outdir = sys.argv[1]
FONT = "Poppins, 'Open Sans', Arial, sans-serif"
INK, INK2, LINE = "#191919", "#555555", "#bdbdbd"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lines(x, y, txts, size=13, fill=INK, anchor="middle", weight="400", lh=1.3):
    s = f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">'
    for i, t in enumerate(txts):
        s += f'<tspan x="{x}" dy="{0 if i == 0 else size * lh:.1f}">{esc(t)}</tspan>'
    return s + "</text>"


# =============================================================== 1. pressure -> map chain
W, H = 1240, 492
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img" aria-labelledby="t d">',
     '<title id="t">From pressure to condition map</title>',
     '<desc id="d">Three worked examples showing how a pressure is translated, step by step, into an ecological change, an indicator, '
     'a satellite metric and finally a condition map.</desc>',
     f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
     '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0,0 L10,5 L0,10 z" fill="{INK2}"/></marker></defs>']
cols = [("Pressure", "Step 2", "#5e7a73"), ("What changes?", "Steps 2–3", "#5e7a73"),
        ("Indicator", "Step 4", "#7f93ad"), ("Satellite metric", "Step 5", "#7f93ad"), ("Condition map", "Step 6", "#7f93ad")]
LX, CW, AG, TOP = 170, 192, 22, 70
for j, (name, step, col) in enumerate(cols):
    x = LX + j * (CW + AG)
    o.append(f'<rect x="{x}" y="14" width="{CW}" height="44" rx="8" fill="{col}"/>')
    o.append(lines(x + CW / 2, 33, [name], 15, "#ffffff", weight="600"))
    o.append(lines(x + CW / 2, 50, [step], 11.5, "#eef2f4"))
rows = [
    ("Arid Thicket", "(published case study)", "#2f6b2f", [
        ["Chronic browsing by", "goats and sheep"],
        ["Spekboom and other", "palatable plants eaten;", "canopy opens; bare soil"],
        ["Canopy cover and", "bare-ground exposure"],
        ["Distance from the intact", "'fingerprint' (AlphaEarth", "satellite embeddings)"],
        ["Intact / moderate / severe", "classes, checked by", "Thicket experts"]]),
    ("Savanna", "(planned)", "#9a6a1c", [
        ["Bush encroachment"],
        ["Woody plants thicken;", "grass layer and fires", "decline"],
        ["Woody cover compared", "with the cover expected", "for that rainfall"],
        ["Woody cover and canopy", "height (Sentinel-1 & 2,", "GEDI), multi-year trends"],
        ["Map of departure from", "reference woody cover"]]),
    ("Savanna", "(planned)", "#9a6a1c", [
        ["Overgrazing and", "trampling"],
        ["Perennial grasses lost;", "bare ground and", "erosion increase"],
        ["Grass cover and growth", "per unit of rainfall"],
        ["Bare-ground fraction;", "rainfall-adjusted", "productivity trends"],
        ["Map of grazing-related", "degradation"]]),
]
RH, RG = 108, 22
for i, (lab, sub, col, cells) in enumerate(rows):
    y = TOP + 10 + i * (RH + RG)
    o.append(f'<rect x="12" y="{y}" width="{LX - 26}" height="{RH}" rx="8" fill="{col}"/>')
    o.append(lines((LX - 14) / 2 + 6, y + RH / 2 - 4, [lab], 15, "#ffffff", weight="600"))
    o.append(lines((LX - 14) / 2 + 6, y + RH / 2 + 15, [sub], 11.5, "#ffffff"))
    for j, txt in enumerate(cells):
        x = LX + j * (CW + AG)
        fill = "#f4f7f4" if i == 0 else "#fbf6ec"
        o.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{RH}" rx="8" fill="{fill}" stroke="{LINE}"/>')
        n = len(txt)
        o.append(lines(x + CW / 2, y + RH / 2 - (n - 1) * 8.5 + 4.5, txt, 13.2))
        if j < len(cells) - 1:
            o.append(f'<line x1="{x + CW + 2}" y1="{y + RH / 2}" x2="{x + CW + AG - 2}" y2="{y + RH / 2}" stroke="{INK2}" stroke-width="2" marker-end="url(#ah)"/>')
o.append(lines(W / 2, H - 14, ["Experts guide every step: they confirm the pressures, describe the natural reference state, "
                                "and check that the final map makes ecological sense."], 13, INK2))
o.append("</svg>")
open(f"{outdir}/pressure_to_map.svg", "w", encoding="utf-8").write("\n".join(o))

# =============================================================== 2. distance from the natural reference
random.seed(7)
W, H = 1180, 430
ref = [random.gauss(0, 1) for _ in range(64)]
pa = [v + random.gauss(0, 0.37) for v in ref]
pb = [v + random.gauss(0, 1.108) for v in ref]


def cosd(u, v):
    num = sum(x * y for x, y in zip(u, v))
    return 1 - num / (math.sqrt(sum(x * x for x in u)) * math.sqrt(sum(y * y for y in v)))


print('cosine distance A', round(cosd(ref, pa), 3), 'B', round(cosd(ref, pb), 3))


def colr(v):
    # diverging blue-grey-orange, value roughly in [-2.5, 2.5]
    t = max(-1, min(1, v / 2.2))
    if t < 0:
        c0, c1 = (0xee, 0xee, 0xee), (0x2b, 0x6c, 0xb0)
    else:
        c0, c1 = (0xee, 0xee, 0xee), (0xd3, 0x6b, 0x1f)
    k = abs(t)
    return "#%02x%02x%02x" % tuple(round(c0[m] + (c1[m] - c0[m]) * k) for m in range(3))


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img" aria-labelledby="t2 d2">',
     '<title id="t2">Measuring distance from the natural reference state</title>',
     '<desc id="d2">Each pixel has a 64-number satellite fingerprint. The fingerprints of intact reference sites are averaged; '
     'a pixel whose fingerprint points in nearly the same direction has a small cosine distance, while a pixel with a different pattern has a large distance.</desc>',
     f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
     '<defs><marker id="a1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>']
o.append(lines(20, 32, ["1. Every 10 m pixel has a satellite 'fingerprint'"], 17, INK, "start", "600"))
o.append(lines(20, 54, ["64 numbers that summarise a year of satellite observations (AlphaEarth embeddings)"], 13, INK2, "start"))
bars = [("Natural reference", "average of intact sites", ref, "#2f7d32"),
        ("Pixel A", "similar pattern", pa, "#7aa860"),
        ("Pixel B", "different pattern", pb, "#9a5a24")]
for i, (nm, sub, vec, c) in enumerate(bars):
    y = 82 + i * 92
    o.append(f'<circle cx="30" cy="{y + 22}" r="8" fill="{c}"/>')
    o.append(lines(46, y + 18, [nm], 14, INK, "start", "600"))
    o.append(lines(46, y + 36, [sub], 12, INK2, "start"))
    for k, v in enumerate(vec):
        o.append(f'<rect x="{200 + k * 6.2:.1f}" y="{y}" width="5.4" height="46" fill="{colr(v)}"/>')
o.append(lines(200, 370, ["Colours show each of the 64 values (blue = low, orange = high)."], 12, INK2, "start"))
# right panel: angle diagram
ox, oy = 700, 360
o.append(lines(650, 32, ["2. Compare the direction of the patterns"], 17, INK, "start", "600"))
o.append(lines(650, 54, ["Cosine distance = 1 − cos(angle between fingerprints)"], 13, INK2, "start"))
o.append(f'<line x1="{ox - 10}" y1="{oy}" x2="{ox + 440}" y2="{oy}" stroke="{LINE}"/><line x1="{ox}" y1="{oy + 10}" x2="{ox}" y2="{oy - 290}" stroke="{LINE}"/>')
dA, dB = 0.10, 0.33
angA, angB = 20 + math.degrees(math.acos(1 - dA)), 20 + math.degrees(math.acos(1 - dB))
angles = [(20, 300, "#2f7d32", "Natural reference"), (angA, 260, "#7aa860", "Pixel A: distance 0.10 (typical of intact sites)"), (angB, 235, "#9a5a24", "Pixel B: distance 0.33 (typical of severely browsed sites)")]
for ang, ln, c, lab in angles:
    x2 = ox + ln * math.cos(math.radians(ang))
    y2 = oy - ln * math.sin(math.radians(ang))
    o.append(f'<line x1="{ox}" y1="{oy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="4" marker-end="url(#a1)"/>')
    o.append(lines(x2 + 8, y2 - 6, [lab], 13, INK, "start", "600"))


def arc(r, a0, a1, c):
    x0, y0 = ox + r * math.cos(math.radians(a0)), oy - r * math.sin(math.radians(a0))
    x1, y1 = ox + r * math.cos(math.radians(a1)), oy - r * math.sin(math.radians(a1))
    return f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0,0 {x1:.1f},{y1:.1f}" stroke="{c}" stroke-width="2" fill="none"/>'


o.append(arc(140, 20, angA, "#7aa860"))
o.append(arc(80, 20, angB, "#9a5a24"))
o.append(lines(ox + 152, oy - 96, ["smaller angle"], 12, INK2, "start"))
o.append(lines(ox + 14, oy - 92, ["larger angle"], 12, INK2, "start"))
o.append(lines(650, 400, ["0 = same pattern as intact; larger values = more different. Experts then set thresholds",
                          "(0.139 and 0.256 in Arid Thicket) to map intact, moderate and severe condition."], 12.5, INK2, "start"))
o.append("</svg>")
open(f"{outdir}/distance_from_reference.svg", "w", encoding="utf-8").write("\n".join(o))
print("ok")
