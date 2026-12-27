"""Re-draw the thumbnail of an episode that is already built (new text, no rebuild of the video).

    python scripts/thumbs_refresh.py EPISODE_DIR

Writes EPISODE_DIR/thumbnail.jpg (the main one, spec "text") and thumbnail_b.jpg, thumbnail_c.jpg ... for each entry of
spec "variants" (each variant may override text / badge / shot / t; the rest comes from the main spec). The variants are
for YouTube Studio «Test & Compare» (Boris uploads them by hand: the API cannot create such tests).
The background comes from the same place as in the build: the picked Pixabay clip of the shot (needs PIXABAY_API_KEY),
the Commons / NASA picture of an external-image shot, or the episode's own image asset.
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sb2  # noqa: E402
import thumbnail  # noqa: E402

LETTERS = "bcdefgh"


def shot_of(sb, sid):
    return next((s for sc in sb["scenes"] for s in sc["shots"] if s.get("id") == sid), None)


def source_for(ep, sb, sid, tmp):
    sh = shot_of(sb, sid)
    if not sh:
        sys.exit(f"{ep}: thumbnail shot {sid!r} is not in storyboard.json")
    if sh.get("type") == "stock" and sh.get("pick"):
        import stock2
        import urllib.request
        out = os.path.join(tmp, f"{sid}.mp4")
        h = stock2.slim(stock2.api({"id": sb2.pick_id(sh["pick"])})[0])
        r = stock2.rendition(h)
        with urllib.request.urlopen(urllib.request.Request(r[1]["url"], headers=stock2.UA), timeout=180) as resp:
            open(out, "wb").write(resp.read())
        return out
    if sh.get("type") == "external-image" and sh.get("source"):
        import realimg
        # the picture was already reviewed in the build (faces checked there); the detector's false hits on animals
        # must not block a text-only thumbnail refresh
        img, _ = realimg.download_image(sh["source"], faces_ok="already reviewed in the episode build")
        out = os.path.join(tmp, f"{sid}.png")
        img.save(out)
        return out
    if sh.get("type") == "image" and sh.get("asset_id"):
        for ext in (".jpg", ".png", ".jpeg", ".webp"):
            p = os.path.join(ep, "assets", sh["asset_id"] + ext)
            if os.path.exists(p):
                return p
    sys.exit(f"{ep}: no background source for thumbnail shot {sid!r} (type {sh.get('type')})")


def main(ep):
    spec = json.load(open(os.path.join(ep, "thumbnail.json"), encoding="utf-8"))
    sb = sb2.load(os.path.join(ep, "storyboard.json"))
    made = []
    with tempfile.TemporaryDirectory() as tmp:
        cache = {}
        jobs = [("thumbnail.jpg", spec)]
        for k, v in enumerate(spec.get("variants") or []):
            jobs.append((f"thumbnail_{LETTERS[k]}.jpg", {**{x: y for x, y in spec.items() if x != "variants"}, **v}))
        for name, sp in jobs:
            sid = sp["shot"]
            if sid not in cache:
                cache[sid] = source_for(ep, sb, sid, tmp)
            out = os.path.join(ep, name)
            thumbnail.make(sp, cache[sid], out)
            made.append(out)
    print("\n".join(made))


if __name__ == "__main__":
    for e in sys.argv[1:]:
        main(e)
