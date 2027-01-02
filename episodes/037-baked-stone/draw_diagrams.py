"""Code diagrams for episode 037 (1920x1080, palette/fonts from design/tokens.json)."""
import json
import math
import random
from PIL import Image, ImageDraw, ImageFont
T = json.load(open("design/tokens.json")); C = T["color"]; W, H = 1920, 1080
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
DEEP, PANEL, MUTED, ACC, TEXT = map(hexc, (C["deep"], C["panel"], C["muted"], C["accent"], C["text"]))
RED = (196, 86, 62); GREY = (120, 135, 150)
def F(kind, size): return ImageFont.truetype(T["font"][kind], size)
def base(title, sub=None):
    im = Image.new("RGB", (W, H), DEEP); d = ImageDraw.Draw(im)
    d.text((W // 2, 150), title, font=F("serif", 76), fill=TEXT, anchor="mt")
    if sub: d.text((W // 2, 250), sub, font=F("sans", 38), fill=MUTED, anchor="mt")
    return im, d
def foot(d, t): d.text((W // 2, H - 60), t, font=F("sans", 28), fill=GREY, anchor="ms")

# 1. temperature window
im, d = base("Baking the local stone", "what happens at each temperature (this rock, Coves del Fem)")
x0, x1, y0, y1 = 150, 1770, 560, 690
def X(t): return x0 + (x1 - x0) * t / 300
zones = [(0, 200, PANEL, "below ≈ 200 °C", "nothing changes"), (200, 250, ACC, "200–250 °C", "the sweet spot"),
         (250, 275, (150, 120, 70), "", ""), (275, 300, RED, "from ≈ 275 °C", "cracks inside")]
for a, b, col, l1, l2 in zones:
    d.rectangle([X(a), y0, X(b), y1], fill=col)
for t in range(0, 301, 50):
    d.line([X(t), y1, X(t), y1 + 22], fill=TEXT, width=3)
    d.text((X(t), y1 + 34), f"{t} °C", font=F("sans", 36), fill=TEXT, anchor="mt")
d.text(((X(0) + X(200)) / 2, y0 - 30), "nothing changes", font=F("sans_bold", 50), fill=MUTED, anchor="ms")
d.text(((X(200) + X(250)) / 2, y0 - 80), "the sweet spot", font=F("sans_bold", 54), fill=ACC, anchor="ms")
d.text(((X(200) + X(250)) / 2, y0 - 30), "200–250 °C", font=F("sans", 42), fill=ACC, anchor="ms")
d.text((X(287.5), y0 - 85), "cracks", font=F("sans_bold", 50), fill=RED, anchor="ms")
d.text((X(287.5), y0 - 30), "from ≈ 275 °C", font=F("sans", 34), fill=RED, anchor="ms")
d.line([X(200), y1 + 110, X(250), y1 + 110], fill=ACC, width=4)
d.text(((X(200) + X(250)) / 2, y1 + 130), "a window of ≈ 50 degrees", font=F("sans", 40), fill=TEXT, anchor="mt")
d.text((W // 2, 930), "Heat slowly and cool slowly — too fast, and the stone cracks.", font=F("sans", 40), fill=MUTED, anchor="mm")
foot(d, "Scheme after Minguell, Terradas, Palomo & Schmidt, PLOS One, 2026 (simplified)")
im.save("episodes/037-baked-stone/assets/temp_window.png")

# 2. lab recipe curve (example target 250 °C)
im, d = base("The lab recipe", "how the team baked the same stone in a furnace (example: 250 °C)")
gx0, gx1, gy0, gy1 = 260, 1750, 360, 880
hours_total = 3 + (250 - 75) / 12 + 2 + 6
def GX(h): return gx0 + (gx1 - gx0) * h / hours_total
def GY(t): return gy1 - (gy1 - gy0) * t / 300
d.line([gx0, gy1, gx1, gy1], fill=TEXT, width=3); d.line([gx0, gy0, gx0, gy1], fill=TEXT, width=3)
for t in (0, 100, 200, 300):
    d.text((gx0 - 20, GY(t)), f"{t} °C", font=F("sans", 34), fill=TEXT, anchor="rm")
    d.line([gx0, GY(t), gx1, GY(t)], fill=PANEL, width=1)
h1 = 3; h2 = h1 + (250 - 75) / 12; h3 = h2 + 2
pts = [(GX(0), GY(25)), (GX(0.3), GY(75)), (GX(h1), GY(75)), (GX(h2), GY(250)), (GX(h3), GY(250))]
d.line(pts, fill=ACC, width=8, joint="curve")
# slow cooling: dashed
prev = pts[-1]
for i in range(1, 41):
    h = h3 + 6 * i / 40; t = 25 + 225 * math.exp(-3 * i / 40)
    p = (GX(h), GY(t))
    if i % 2: d.line([prev, p], fill=ACC, width=6)
    prev = p
d.text((GX(2.2), GY(75) - 20), "dry: 75 °C, 3 h", font=F("sans", 36), fill=MUTED, anchor="ms")
d.text((GX((h1 + h2) / 2) - 60, GY(200)), "+12 °C per hour", font=F("sans_bold", 48), fill=ACC, anchor="rm")
d.text((GX((h2 + h3) / 2), GY(250) - 24), "2 h hot", font=F("sans", 40), fill=MUTED, anchor="ms")
d.text((GX(h3 + 4.2), GY(190)), "slow cooling", font=F("sans", 38), fill=MUTED, anchor="ms")
d.text((GX(h3 + 4.2), GY(190) + 40), "in the furnace", font=F("sans", 38), fill=MUTED, anchor="ms")
d.text((gx1, gy1 + 30), "time →", font=F("sans", 30), fill=TEXT, anchor="rt")
d.text((W // 2, 960), "6 temperatures: 150 · 200 · 225 · 250 · 275 · 300 °C", font=F("sans", 40), fill=TEXT, anchor="mm")
foot(d, "After Minguell et al., PLOS One, 2026 · cooling curve drawn as an illustration (its duration is not given)")
im.save("episodes/037-baked-stone/assets/lab_recipe.png")

# 3. timeline of heat treatment
im, d = base("People who baked stone", "a few dates from the story")
ly = 620; lx0, lx1 = 170, 1750
d.line([lx0, ly, lx1, ly], fill=TEXT, width=4)
ev = [(0.09, "≥ 72,000 years ago", "Pinnacle Point, South Africa", "(possibly 164,000)", ACC),
      (0.38, "≈ 25,000 years ago", "the old idea: heat treatment", "began in Europe", GREY),
      (0.70, "≈ 7,400 years ago", "Coves del Fem, Catalonia", "200–250 °C", ACC),
      (0.90, "> 1,000 years later", "Chasséen, southern France", "200–250 °C", MUTED)]
for i, (f, a, b, c, col) in enumerate(ev):
    x = lx0 + (lx1 - lx0) * f
    d.ellipse([x - 16, ly - 16, x + 16, ly + 16], fill=col)
    up = i % 2 == 0
    yt = ly - 240 if up else ly + 60
    d.line([x, ly - 16 if up else ly + 16, x, yt + (150 if up else 0)], fill=col, width=2)
    d.text((x, yt), a, font=F("sans_bold", 44), fill=col, anchor="mt")
    d.text((x, yt + 60), b, font=F("sans", 36), fill=TEXT, anchor="mt")
    d.text((x, yt + 108), c, font=F("sans", 32), fill=MUTED, anchor="mt")
d.text((lx1, ly + 260), "not to scale", font=F("sans", 26), fill=GREY, anchor="rt")
foot(d, "Sources: Brown et al., Science 2009 (Pinnacle Point); Minguell et al., PLOS One 2026")
im.save("episodes/037-baked-stone/assets/heat_timeline.png")
# 4. matte before / glossy after
im, d = base("Two kinds of surface on one stone", "how the scientists read a baked stone")
random.seed(7)
def stone(cx, cy, r, col, gloss):
    pts = []
    for i in range(14):
        a = 2 * math.pi * i / 14; rr = r * (0.8 + 0.25 * random.random())
        pts.append((cx + rr * math.cos(a) * 1.25, cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)
    if gloss:
        d.ellipse([cx - r * 0.55, cy - r * 0.55, cx - r * 0.05, cy - r * 0.3], fill=(225, 225, 230))
        d.ellipse([cx - r * 0.4, cy - r * 0.2, cx - r * 0.25, cy - r * 0.1], fill=(200, 205, 215))
    else:
        for _ in range(140):
            x = cx + random.uniform(-r, r) * 1.1; y = cy + random.uniform(-r, r) * 0.8
            d.point((x, y), fill=(150, 145, 135))
stone(560, 500, 170, (118, 112, 104), False)
stone(1360, 500, 170, (70, 72, 80), True)
d.text((560, 710), "knapped BEFORE heating", font=F("sans_bold", 46), fill=MUTED, anchor="mt")
d.text((560, 770), "dull, matte surface", font=F("sans", 40), fill=TEXT, anchor="mt")
d.text((1360, 710), "knapped AFTER heating", font=F("sans_bold", 46), fill=ACC, anchor="mt")
d.text((1360, 770), "smooth, glossy surface", font=F("sans", 40), fill=TEXT, anchor="mt")
d.text((W // 2, 500), "→", font=F("sans_bold", 90), fill=ACC, anchor="mm")
d.text((W - 90, H - 60), "Illustration (not real stones) · after Minguell et al., PLOS One, 2026", font=F("sans", 28), fill=GREY, anchor="rs")
im.save("episodes/037-baked-stone/assets/gloss_scheme.png")
print("ok")
