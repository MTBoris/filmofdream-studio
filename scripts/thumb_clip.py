"""Download the stock clip of the shot named in EP/thumbnail.json (its pick in EP/storyboard.json) to OUT.mp4.

    python scripts/thumb_clip.py EPISODE_DIR OUT.mp4
"""
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sb2  # noqa: E402
import stock2  # noqa: E402


def main(ep, out):
    spec = json.load(open(os.path.join(ep, "thumbnail.json"), encoding="utf-8"))
    sb = sb2.load(os.path.join(ep, "storyboard.json"))
    shot = next((s for sc in sb["scenes"] for s in sc["shots"] if s.get("id") == spec["shot"]), None)
    if not shot or shot.get("type") != "stock" or not shot.get("pick"):
        sys.exit(f"thumbnail shot {spec['shot']!r} is not a picked stock shot")
    h = stock2.slim(stock2.api({"id": sb2.pick_id(shot["pick"])})[0])
    r = stock2.rendition(h)
    with urllib.request.urlopen(urllib.request.Request(r[1]["url"], headers=stock2.UA), timeout=180) as resp:
        open(out, "wb").write(resp.read())
    print(spec["shot"], "->", h["page"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
