"""Pictures drawn by code for shots where no real footage may be used (typography, schemas, illustrations).

    python scripts/figures.py NAME OUT.png          # one figure, 1920x1080
    python scripts/figures.py --episode EP_DIR      # every figure listed in EP_DIR/figures.json -> EP_DIR/assets/<name>.png

figures.json: {"<asset_id>": "<figure name>"} (or {"<asset_id>": {"figure": name, ...params}}).
Style: palette and fonts from design/tokens.json (same as the overlays). Every figure is a drawing, never a photo imitation;
the shot that shows it carries a label (СХЕМА / ГРАФИКА / ИЛЛЮСТРАЦИЯ) in the storyboard.
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOK = json.load(open(os.path.join(ROOT, "design", "tokens.json"), encoding="utf-8"))
W, H = 1920, 1080


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


C = {k: rgb(v) for k, v in TOK["color"].items()}


def font(key, px):
    return ImageFont.truetype(os.path.join(ROOT, TOK["font"][key]), int(px))


def background(top=(16, 29, 43), bottom=(8, 14, 22), vignette=0.55, seed=1):
    """Deep navy gradient with a soft vignette and a little film grain (no flat digital look)."""
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    base = np.array(top)[None, None, :] * (1 - y[..., None]) + np.array(bottom)[None, None, :] * y[..., None]
    r = np.sqrt(x ** 2 + ((y - 0.5) * 2) ** 2)
    v = 1 - vignette * np.clip(r - 0.35, 0, None) ** 1.5
    rng = np.random.default_rng(seed)
    img = base * v[..., None] + rng.normal(0, 2.2, (H, W, 1))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


def ctext(d, xy, s, f, fill, anchor="mm", spacing=0):
    if spacing:
        total = sum(d.textlength(ch, font=f) for ch in s) + spacing * (len(s) - 1)
        x = xy[0] - total / 2 if anchor[0] == "m" else xy[0]
        for ch in s:
            d.text((x, xy[1]), ch, font=f, fill=fill, anchor="l" + anchor[1])
            x += d.textlength(ch, font=f) + spacing
    else:
        d.text(xy, s, font=f, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- 004 Greyfriars Bobby
def collar_plate(p):
    """Brass plate of Bobby's collar: the inscription as typography (not a photo of the museum object) + Russian translation."""
    img = background()
    # leather strap across the frame
    strap = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(strap)
    y0, y1 = 275, 690
    sd.rectangle([0, y0, W, y1], fill=(58, 36, 24, 255))
    rng = np.random.default_rng(4)
    for _ in range(2600):   # leather grain
        x, y = rng.integers(0, W), rng.integers(y0, y1)
        c = int(rng.integers(40, 80))
        sd.point((int(x), int(y)), fill=(c + 18, c, c - 12, 255))
    for yy in (y0 + 22, y1 - 22):   # stitching
        for x in range(0, W, 34):
            sd.line([(x, yy), (x + 18, yy)], fill=(196, 170, 128, 200), width=3)
    strap = strap.filter(ImageFilter.GaussianBlur(0.6))
    img.paste(strap, (0, 0), strap)
    # shadow under the plate
    px0, py0, px1, py1 = 520, 305, 1400, 660
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([px0 + 10, py0 + 16, px1 + 10, py1 + 16], 40, fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, sh)
    # brass plate: vertical gradient + brushed lines
    pw, ph = px1 - px0, py1 - py0
    yy = np.linspace(0, 1, ph)[:, None]
    brass = np.array([214, 172, 96])[None, None, :] * (1.08 - 0.35 * yy[..., None]) + np.array([30, 20, 0]) * np.sin(yy * 9)[..., None]
    brass = brass + rng.normal(0, 4, (ph, 1, 1)) + rng.normal(0, 2, (ph, pw, 1))
    plate = Image.fromarray(np.clip(np.broadcast_to(brass, (ph, pw, 3)), 0, 255).astype(np.uint8), "RGB")
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw - 1, ph - 1], 38, fill=255)
    img.paste(plate, (px0, py0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([px0 + 14, py0 + 14, px1 - 14, py1 - 14], 30, outline=(120, 86, 34), width=3)
    for rx in (px0 + 44, px1 - 44):   # rivets
        for ry in (py0 + 44, py1 - 44):
            d.ellipse([rx - 11, ry - 11, rx + 11, ry + 11], fill=(150, 112, 52), outline=(96, 66, 24), width=2)
    eng, hi = (74, 50, 16), (236, 206, 140)
    lines = [("GREYFRIARS BOBBY", 64, 78), ("FROM THE LORD PROVOST", 40, 160), ("1867", 58, 230), ("LICENSED", 40, 296)]
    for s, px, y in lines:
        f = font("serif", px)
        ctext(d, ((px0 + px1) / 2 + 2, py0 + y + 2), s, f, hi, spacing=4)   # engraved: light edge below
        ctext(d, ((px0 + px1) / 2, py0 + y), s, f, eng, spacing=4)
    # translation
    ctext(d, (W / 2, 790), "«Грейфрайерс Бобби от лорда-провоста. 1867. Лицензия»", font("serif", 50), C["text"])
    ctext(d, (W / 2, 858), "надпись на латунной пластинке ошейника · ошейник хранится в Музее Эдинбурга", font("sans", 32), C["muted"])
    return img


FIGURES = {"collar_plate": collar_plate}


def make(name, out, **params):
    if name not in FIGURES:
        raise SystemExit(f"unknown figure {name!r} (have: {', '.join(FIGURES)})")
    img = FIGURES[name](params)
    assert img.size == (W, H)
    img.convert("RGB").save(out)
    return out


def main(argv):
    if len(argv) == 2 and argv[0] == "--episode":
        ep = argv[1]
        spec = json.load(open(os.path.join(ep, "figures.json"), encoding="utf-8"))
        os.makedirs(os.path.join(ep, "assets"), exist_ok=True)
        for aid, f in spec.items():
            f = {"figure": f} if isinstance(f, str) else dict(f)
            print(make(f.pop("figure"), os.path.join(ep, "assets", aid + ".png"), **f))
        return 0
    if len(argv) == 2:
        print(make(argv[0], argv[1]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
