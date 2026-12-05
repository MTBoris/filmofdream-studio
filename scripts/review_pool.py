"""Big review sheets for picking clips by eye: every usable clip of a scene's queries (from the cached pool.json), not only 3.

    python scripts/review_pool.py STORYBOARD.json POOL.json OUTDIR [--scenes a,b] [--max 16] [--queries q1,q2] [--unique 1] [--frames 1]

For each scene: the clips that pass the stock profile of its shots (stock2.filter_hits: tags, 16:9, size, blocklist) for all
queries of the scene's shots, best first, up to --max. Each tile: 2 frames (20 % and 65 %) + pix id, length, tags.
Clips already picked in the storyboard are marked PICKED. Previews (Pixabay "tiny" files) are cached in OUTDIR/previews.
Needs only network access to cdn.pixabay.com (no API key): the pool comes from the Stock candidates workflow.
"""
import json
import os
import subprocess
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sb2  # noqa: E402
import stock2  # noqa: E402

TW, TH = 236, 133


def preview(h, cache, nframes=2):
    v = h["videos"].get("tiny") or h["videos"].get("small") or {}
    mp4 = os.path.join(cache, f"{h['id']}.mp4")
    if not os.path.exists(mp4):
        req = urllib.request.Request(v["url"], headers=stock2.UA)
        with urllib.request.urlopen(req, timeout=90) as r:
            open(mp4, "wb").write(r.read())
    out = []
    for i, f in enumerate((0.2, 0.65) if nframes == 2 else (0.5,)):
        p = os.path.join(cache, f"{h['id']}_r{i}{'' if nframes == 2 else 'm'}.jpg")
        if not os.path.exists(p):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{h['duration'] * f:.2f}", "-i", mp4, "-frames:v", "1",
                            "-vf", f"scale={TW}:{TH}:force_original_aspect_ratio=increase,crop={TW}:{TH}", p], check=True)
        out.append(p)
    return out


def scene_clips(shots, pool, maxn, extra_queries=(), shown=None):
    seen, out = set(shown or ()), []
    qs = []
    for s in shots:   # the shots' own queries first, then their alternatives (fallback last)
        if s["query"] not in qs:
            qs.append(s["query"])
    for s in shots:
        for q in list(s.get("queries") or []):
            if q not in qs:
                qs.append(q)
    qs = list(extra_queries) + qs
    prof, ves = stock2.profile_of(shots[0]), any(stock2.vessels_allowed(s) for s in shots)
    for q in qs:
        for h in stock2.filter_hits(pool.get(q, []), q, ves, prof):
            if h["id"] not in seen:
                seen.add(h["id"])
                out.append((q, h))
    return out[:maxn]


def main(argv):
    from PIL import Image, ImageDraw
    sbp, poolp, outdir = argv[:3]
    opts = dict(zip(argv[3::2], argv[4::2]))
    sb = sb2.load(sbp)
    pool = json.load(open(poolp, encoding="utf-8"))
    maxn = int(opts.get("--max", 16))
    only = set(opts["--scenes"].split(",")) if opts.get("--scenes") else None
    extra = opts["--queries"].split(",") if opts.get("--queries") else []
    cache = os.path.join(outdir, "previews")
    os.makedirs(cache, exist_ok=True)
    shots = stock2.stock_shots(sb)
    picked = {stock2.sb2.pick_id(s.get("pick")): s["id"] for s in shots if s.get("pick")}
    blocks = []
    shown = set()   # --unique 1: a clip shown for an earlier scene is not shown again
    for sc in sb["scenes"]:
        if only and sc["scene"] not in only:
            continue
        ss = [s for s in shots if s["scene"] == sc["scene"]]
        if not ss:
            continue
        clips = scene_clips(ss, pool, maxn, extra, shown if opts.get("--unique") else None)
        shown |= {h["id"] for _, h in clips}
        blocks.append((sc["scene"], ss, clips))
    nfr = int(opts.get("--frames", 2))   # --frames 1: one middle frame per clip, 7 clips per row (compact sheets)
    tile = nfr * TW + 10
    col = 1920 // tile
    from concurrent.futures import ThreadPoolExecutor   # download all previews in parallel first (much faster)

    bars = {}

    def fetch(h):
        try:
            preview(h, cache, nfr)
            bars[h["id"]] = stock2.black_bars(os.path.join(cache, f"{h['id']}.mp4"))
        except Exception:  # noqa: BLE001
            pass
    with ThreadPoolExecutor(16) as ex:
        list(ex.map(fetch, [h for _, _, clips in blocks for _, h in clips]))
    for bi, (name, ss, clips) in enumerate(blocks):
        rows = max(1, -(-len(clips) // col))
        head = 30 + 20 * len(ss)
        im = Image.new("RGB", (1920, head + rows * (TH + 24)), (18, 20, 24))
        d = ImageDraw.Draw(im)
        f, fs = stock2.font(20), stock2.font(13)
        d.text((8, 4), f"{name}: {len(ss)} shots, {len(clips)} usable clips", font=f, fill=(255, 220, 90))
        for k, s in enumerate(ss):
            d.text((8, 28 + 20 * k), f"{s['id']} {s['dur']}s «{s['query']}» {s.get('pick', '')}"[:120], font=fs, fill=(200, 200, 160))
        for i, (q, h) in enumerate(clips):
            x, y = (i % col) * tile, head + (i // col) * (TH + 24)
            try:
                frames = preview(h, cache, nfr)
                if bars.get(h["id"]):   # the build would refuse it: mark it
                    d.text((x + 2, y + 3), f"{h['id']} BLACK BARS - do not pick", font=fs, fill=(255, 80, 80))
                    continue
            except Exception as e:  # noqa: BLE001
                d.text((x + 4, y + 40), f"pix:{h['id']} preview failed {e}"[:60], font=fs, fill=(255, 90, 90))
                continue
            for j, p in enumerate(frames):
                im.paste(Image.open(p), (x + j * TW, y + 20))
            mark = f" PICKED {picked[h['id']]}" if h["id"] in picked else ""
            d.text((x + 2, y + 3), f"{h['id']} {h['duration']}s {h['tags']}"[:62 if nfr == 2 else 30] + mark, font=fs,
                   fill=(255, 120, 120) if mark else (225, 225, 225))
        p = os.path.join(outdir, f"review-{bi + 1:02d}-{name}.jpg")
        im.save(p, quality=82)
        print(p, len(clips))


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(sys.argv[1:])
