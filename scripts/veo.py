"""AI video reconstructions with Google Veo 3.1 (Gemini API) - PILOT with a hard spending cap.

    python scripts/veo.py plan     STORYBOARD.json EPISODE_DIR [--reserve]   # cost, cap check; --reserve writes the ledger
    python scripts/veo.py generate STORYBOARD.json EPISODE_DIR               # only the shots reserved by `plan --reserve`
    python scripts/veo.py place    STORYBOARD.json EPISODE_DIR STOCK_DIR     # copies cached clips to STOCK_DIR/<shot id>.mp4
    python scripts/veo.py status                                             # month total / cap

Rules (CLAUDE.md, Boris 2026-12-05):
* Only where no footage can exist (prehistory, lost places, past events); 2-4 inserts of 5-8 s per video
  (MAX_PER_EPISODE); the renderer stamps РЕКОНСТРУКЦИЯ on every one; uploads always say containsSyntheticMedia: true.
* Storyboard shot: {"type": "video", "source": "veo:NAME", "veo": {"prompt": "...", "seconds": 6|8,
  "resolution"?: "720p"|"1080p", "model"?: "lite"|"fast"}, "dur": ...}. Default model lite, 720p.
* HARD CAP (config/veo.json cap_usd_per_month, $30 in the pilot): the ledger data/veo_spend.json holds every request
  (date, month, episode, shot, seconds, model, resolution, price by the price list). Before a request: if this month's
  total + the new request > cap -> refused with a clear error, nothing is sent. Reserved entries count even if the
  generation later fails (conservative: the cap can only be under-used, never exceeded).
* Cache: episodes/<ep>/assets/veo/<NAME>-<hash>.mp4 (hash of model, resolution, seconds, prompt). A cached clip is
  never paid for again; changing the prompt makes a new clip.
* No GEMINI_API_KEY -> dry run only: plan and cap check work, nothing is reserved or generated.
* The clip's own sound is removed (ffmpeg -an); the episode uses only narration + music.
"""
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sb2  # noqa: E402

CONFIG = "config/veo.json"
LEDGER = "data/veo_spend.json"
API = "https://generativelanguage.googleapis.com/v1beta"
MAX_PER_EPISODE = 4
GUARD = (" Realistic documentary look, natural light, no text, no captions, no logos, no watermarks,"
         " no recognisable faces (people only far away or from behind), no modern objects.")
NEGATIVE = "text, captions, subtitles, watermark, logo, face close-up, portrait, cartoon, anime, 3d render, CGI look"


class VeoError(Exception):
    pass


def config():
    return json.load(open(CONFIG, encoding="utf-8"))


def load_ledger(path=LEDGER):
    if not os.path.exists(path):
        return {"entries": []}
    return json.load(open(path, encoding="utf-8"))


def save_ledger(led, path=LEDGER):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(led, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def month_of(now=None):
    return (now or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m")


def month_total(led, month):
    return round(sum(e["usd"] for e in led["entries"] if e["month"] == month), 4)


def price(cfg, model, resolution, seconds):
    m = cfg["models"].get(model)
    if not m:
        raise VeoError(f"unknown Veo model {model!r} (known: {', '.join(cfg['models'])})")
    p = m["usd_per_second"].get(resolution)
    if p is None:
        raise VeoError(f"model {model} has no price for {resolution}")
    return round(p * seconds, 4)


def spec_of(shot, default_model="lite"):
    v = shot["veo"]
    s = {"name": shot["source"].split(":", 1)[1], "prompt": v["prompt"].strip(), "seconds": int(v.get("seconds", 8)),
         "resolution": v.get("resolution", "720p"), "model": v.get("model", default_model)}
    if s["seconds"] not in (6, 8):
        raise VeoError(f"{s['name']}: seconds must be 6 or 8")
    if s["resolution"] not in ("720p", "1080p"):
        raise VeoError(f"{s['name']}: resolution must be 720p or 1080p")
    if s["resolution"] == "1080p" and s["seconds"] != 8:
        raise VeoError(f"{s['name']}: Veo 3.1 makes 1080p only as 8 s clips")
    return s


def cache_key(cfg, s):
    raw = "|".join([cfg["models"][s["model"]]["id"], s["resolution"], str(s["seconds"]), s["prompt"], GUARD, NEGATIVE])
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]


def cache_path(ep_dir, s, key):
    return os.path.join(ep_dir, "assets", "veo", f"{s['name']}-{key}.mp4")


def veo_shots(sb):
    out = []
    for sc in sb["scenes"]:
        for k, sh in enumerate(sc["shots"]):
            if sh.get("type") == "video" and str(sh.get("source", "")).startswith("veo:"):
                out.append(dict(sh, id=sh.get("id") or f"{sc['scene']}-{k + 1}", scene=sc["scene"]))
    return out


def plan(sb, ep_dir, cfg, led, now=None):
    """Returns (rows, new_cost, month_total_before). Raises VeoError if over the cap or over MAX_PER_EPISODE."""
    shots = veo_shots(sb)
    names = [s["source"] for s in shots]
    if len(set(names)) > MAX_PER_EPISODE:
        raise VeoError(f"{len(set(names))} reconstructions in this episode; the rule is 2-{MAX_PER_EPISODE} per video")
    month = month_of(now)
    before = month_total(led, month)
    rows, seen, new = [], set(), 0.0
    for sh in shots:
        s = spec_of(sh, cfg.get("default_model", "lite"))
        key = cache_key(cfg, s)
        if key in seen:   # the same clip twice would break "no clip repeats in an episode"
            raise VeoError(f"{sh['id']}: the same reconstruction (same prompt/model/length) is already used in this episode")
        seen.add(key)
        cached = os.path.exists(cache_path(ep_dir, s, key))
        reserved = any(e["key"] == key and e["status"] in ("reserved", "done") for e in led["entries"])
        cost = 0.0 if (cached or reserved) else price(cfg, s["model"], s["resolution"], s["seconds"])
        rows.append(dict(s, shot=sh["id"], scene=sh["scene"], key=key, cached=cached, reserved=reserved, usd=cost))
        new += cost
    cap = float(cfg["cap_usd_per_month"])
    if before + new > cap + 1e-9:
        raise VeoError(f"REFUSED: Veo spending cap. This month ({month}) already ${before:.2f}, this episode needs ${new:.2f} more, "
                       f"cap ${cap:.2f}. Nothing was requested. Raising the cap needs Boris's «да» (config/veo.json).")
    return rows, round(new, 4), before


def reserve(rows, led, episode, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    for r in rows:
        if r["usd"] > 0:
            led["entries"].append({"date": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "month": month_of(now), "episode": episode,
                                   "scene": r["scene"], "shot": r["shot"], "name": r["name"], "seconds": r["seconds"],
                                   "model": r["model"], "resolution": r["resolution"], "usd": r["usd"], "key": r["key"],
                                   "status": "reserved"})
    return led


# ---------------------------------------------------------------- Gemini API

def _req(url, key, body=None, timeout=120):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
                                 method="POST" if body is not None else "GET",
                                 headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise VeoError(f"Gemini API HTTP {e.code}: {e.read()[:400].decode('utf-8', 'replace')}") from None


def request_body(s):
    return {"instances": [{"prompt": s["prompt"] + GUARD}],
            "parameters": {"aspectRatio": "16:9", "resolution": s["resolution"], "durationSeconds": s["seconds"],
                           "negativePrompt": NEGATIVE}}


def generate_one(cfg, s, key, out_path, poll=10, max_wait=900, sleep=time.sleep):
    model_id = cfg["models"][s["model"]]["id"]
    op = json.loads(_req(f"{API}/models/{model_id}:predictLongRunning", key, request_body(s)))
    name = op.get("name")
    if not name:
        raise VeoError(f"no operation name in the answer: {str(op)[:300]}")
    waited = 0
    while not op.get("done"):
        if waited >= max_wait:
            raise VeoError(f"{s['name']}: still not done after {max_wait}s (operation {name})")
        sleep(poll)
        waited += poll
        op = json.loads(_req(f"{API}/{name}", key))
    if op.get("error"):
        raise VeoError(f"{s['name']}: generation failed: {op['error']}")
    resp = op.get("response") or {}
    samples = ((resp.get("generateVideoResponse") or {}).get("generatedSamples") or resp.get("generatedVideos") or [])
    uri = samples and (samples[0].get("video") or {}).get("uri")
    if not uri:
        raise VeoError(f"{s['name']}: no video in the answer (maybe blocked by the safety filter): {str(resp)[:300]}")
    raw = _req(uri, key, timeout=300)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + ".raw.mp4"
    open(tmp, "wb").write(raw)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-an", "-c:v", "copy", out_path], check=True)  # no sound
    os.remove(tmp)


def cmd_plan(sb_path, ep_dir, do_reserve=False):
    cfg, led = config(), load_ledger()
    sb = sb2.load(sb_path)
    try:
        rows, new, before = plan(sb, ep_dir, cfg, led)
    except VeoError as e:
        sys.exit(str(e))
    for r in rows:
        state = "cached" if r["cached"] else "reserved earlier" if r["reserved"] else f"${r['usd']:.2f}"
        print(f"{r['shot']}: veo:{r['name']} {r['model']} {r['resolution']} {r['seconds']}s -> {state}")
    print(f"month {month_of()}: spent ${before:.2f}, this episode +${new:.2f}, cap ${cfg['cap_usd_per_month']:.2f}")
    if not do_reserve:
        return 0
    if not os.environ.get("GEMINI_API_KEY"):
        print("DRY RUN: GEMINI_API_KEY is not set - nothing reserved, nothing generated "
              "(Boris has to create the key and add the secret, see docs/HANDOFF.md)")
        return 0
    save_ledger(reserve(rows, led, os.path.basename(os.path.normpath(ep_dir))))
    print("reserved in", LEDGER)
    return 0


def cmd_generate(sb_path, ep_dir):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("DRY RUN: GEMINI_API_KEY is not set - nothing generated")
        return 0
    cfg, led = config(), load_ledger()
    sb = sb2.load(sb_path)
    ep = os.path.basename(os.path.normpath(ep_dir))
    problems = []
    for sh in veo_shots(sb):
        s = spec_of(sh, cfg.get("default_model", "lite"))
        k = cache_key(cfg, s)
        out = cache_path(ep_dir, s, k)
        if os.path.exists(out):
            continue
        entry = next((e for e in led["entries"] if e["key"] == k and e["status"] == "reserved" and e["episode"] == ep), None)
        if not entry:   # never pay without a reservation that passed the cap check
            problems.append(f"{sh['id']}: not reserved - run `veo.py plan --reserve` first")
            continue
        try:
            generate_one(cfg, s, key, out)
            entry["status"] = "done"
            json.dump({"prompt": s["prompt"], "guard": GUARD, "model": cfg["models"][s["model"]]["id"], "resolution": s["resolution"],
                       "seconds": s["seconds"], "usd": entry["usd"], "date": entry["date"]},
                      open(out[:-4] + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"{sh['id']}: generated -> {out}")
        except VeoError as e:
            entry["status"] = "failed"
            entry["error"] = str(e)[:300]
            problems.append(f"{sh['id']}: {e}")
        save_ledger(led)
    if problems:
        sys.exit("VEO PROBLEMS:\n" + "\n".join(problems))
    return 0


def cmd_place(sb_path, ep_dir, stock_dir):
    cfg = config()
    os.makedirs(stock_dir, exist_ok=True)
    missing = []
    for sh in veo_shots(sb2.load(sb_path)):
        s = spec_of(sh, cfg.get("default_model", "lite"))
        p = cache_path(ep_dir, s, cache_key(cfg, s))
        if os.path.exists(p):
            shutil.copy(p, os.path.join(stock_dir, sh["id"] + ".mp4"))
            print(f"{sh['id']}: {p}")
        else:
            missing.append(f"{sh['id']} (veo:{s['name']})")
    if missing:
        sys.exit("no generated clip for: " + ", ".join(missing) + " - run the «Veo reconstructions» workflow first")
    return 0


def cmd_status():
    cfg, led = config(), load_ledger()
    m = month_of()
    print(f"Veo {m}: ${month_total(led, m):.2f} of ${cfg['cap_usd_per_month']:.2f}; {len(led['entries'])} ledger entries in total")
    return 0


def cmd_models():
    """Print the Veo models this GEMINI_API_KEY can use (free call; for fixing the 'id' in config/veo.json after a 404)."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("GEMINI_API_KEY: no - model list skipped")
        return 0
    page, names, total, video_like = "", [], 0, []
    for _ in range(10):
        ans = json.loads(_req(f"{API}/models?pageSize=1000" + (f"&pageToken={page}" if page else ""), key))
        for m in ans.get("models", []):
            total += 1
            if "predictLongRunning" in m.get("supportedGenerationMethods", []):
                video_like.append(m["name"].split("/", 1)[-1])
            if "veo" in m.get("name", ""):
                names.append(f"{m['name'].split('/', 1)[-1]}  methods={','.join(m.get('supportedGenerationMethods', []))}")
        page = ans.get("nextPageToken")
        if not page:
            break
    print(f"models visible to this key: {total}; long-running (video) models: {', '.join(video_like) or 'none'}")
    print("Veo models for this key:" if names else "no Veo models for this key")
    for n in names:
        print("  " + n)
    return 0


def main(a):
    if a[:1] == ["plan"] and len(a) in (3, 4):
        return cmd_plan(a[1], a[2], "--reserve" in a)
    if a[:1] == ["generate"] and len(a) == 3:
        return cmd_generate(a[1], a[2])
    if a[:1] == ["place"] and len(a) == 4:
        return cmd_place(*a[1:])
    if a[:1] == ["status"]:
        return cmd_status()
    if a[:1] == ["models"]:
        return cmd_models()
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
