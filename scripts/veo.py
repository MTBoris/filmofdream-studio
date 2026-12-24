"""AI video reconstructions with Google Gemini Omni Flash (Gemini API, Interactions API) - PILOT with a hard spending cap.

Google switched Veo off in the Gemini Developer API (November 2026); Boris moved the pilot to Gemini Omni Flash
(2026-12-06, same monthly cap; $40 since 2026-12-23). The file keeps its old name so the storyboard syntax ("veo:NAME"), the
«Reconstructions» table in script.md, the workflow and the ledger keep working unchanged.

    python scripts/veo.py plan     STORYBOARD.json EPISODE_DIR [--reserve]   # cost, cap check; --reserve writes the ledger
    python scripts/veo.py generate STORYBOARD.json EPISODE_DIR               # only the shots reserved by `plan --reserve`
    python scripts/veo.py place    STORYBOARD.json EPISODE_DIR STOCK_DIR     # copies cached clips to STOCK_DIR/<shot id>.mp4
    python scripts/veo.py status                                             # month total / cap
    python scripts/veo.py models                                             # free: which video models this key sees

Rules (CLAUDE.md, Boris 2026-12-05/06):
* Only where no footage can exist (prehistory, lost places, past events); 2-4 inserts of 5-8 s per video
  (MAX_PER_EPISODE); the renderer stamps РЕКОНСТРУКЦИЯ on every one; uploads always say containsSyntheticMedia: true.
* Storyboard shot: {"type": "video", "source": "veo:NAME", "veo": {"prompt": "...", "seconds": 5..8}, "dur": ...}.
  Model: config/veo.json default_model ("omni" = Gemini Omni Flash), 16:9, 720p.
* HARD CAP (config/veo.json cap_usd_per_month, $40 since 2026-12-23): the ledger data/veo_spend.json holds every request
  (date, month, episode, shot, seconds, model, resolution, price by the price list). Before a request: if this month's
  total + the new request > cap -> refused with a clear error, nothing is sent. Reserved entries count even if the
  generation later fails (conservative: the cap can only be under-used, never exceeded).
* Cache: episodes/<ep>/assets/veo/<NAME>-<hash>.mp4 (hash of model id, resolution, seconds, prompt). A cached clip is
  never paid for again; changing the prompt makes a new clip.
* No GEMINI_API_KEY -> dry run only: plan and cap check work, nothing is reserved or generated.
* The clip's own sound (Omni always makes audio) is removed (ffmpeg -an); the episode uses only narration + music.
"""
import base64
import datetime
import hashlib
import json
import os
import re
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
SECONDS = range(5, 9)          # CLAUDE.md: inserts of 5-8 s
RESOLUTIONS = ("720p",)        # Omni Flash: 720p is native (1080p/4k are upscaled and cost more)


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
        raise VeoError(f"unknown reconstruction model {model!r} (known: {', '.join(cfg['models'])})")
    p = m["usd_per_second"].get(resolution)
    if p is None:
        raise VeoError(f"model {model} has no price for {resolution}")
    return round(p * seconds, 4)


def spec_of(shot, default_model="omni"):
    v = shot["veo"]
    s = {"name": shot["source"].split(":", 1)[1], "prompt": v["prompt"].strip(), "seconds": int(v.get("seconds", 8)),
         "resolution": v.get("resolution", "720p"), "model": v.get("model", default_model)}
    if s["seconds"] not in SECONDS:
        raise VeoError(f"{s['name']}: seconds must be 5-8 (reconstruction inserts are 5-8 s)")
    if s["resolution"] not in RESOLUTIONS:
        raise VeoError(f"{s['name']}: resolution must be {' or '.join(RESOLUTIONS)}")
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
        s = spec_of(sh, cfg.get("default_model", "omni"))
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
        raise VeoError(f"REFUSED: reconstruction spending cap. This month ({month}) already ${before:.2f}, this episode needs ${new:.2f} more, "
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


# ---------------------------------------------------------------- Gemini API (Interactions API, Omni Flash)

def _req(url, key, body=None, timeout=120, raw=False):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
                                 method="POST" if body is not None else "GET",
                                 headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise VeoError(f"Gemini API HTTP {e.code}: {e.read()[:400].decode('utf-8', 'replace')}") from None


def prompt_text(s):
    return f"{s['prompt'].rstrip('. ')}. One continuous {s['seconds']}-second shot.{GUARD} Avoid: {NEGATIVE}."


def request_body(cfg, s):
    m = cfg["models"][s["model"]]
    fmt = {"type": "video", "aspect_ratio": "16:9", "resolution": s["resolution"], "delivery": "uri"}
    if m.get("duration_field", True):
        fmt["duration"] = f"{s['seconds']}s"
    # store=true: Google requires it for URI delivery; background=false: one synchronous call (docs: best practices)
    return {"model": m["id"], "input": prompt_text(s), "response_format": fmt,
            "background": False, "store": True, "stream": False}


def find_video(inter):
    """The video item of an interaction: steps[].type == model_output -> content[].type == video."""
    for st in inter.get("steps") or []:
        if st.get("type") == "model_output":
            for c in st.get("content") or []:
                if c.get("type") == "video":
                    return c
    ov = inter.get("output_video")
    return ov if isinstance(ov, dict) else None


def usage_tokens(inter):
    u = inter.get("usage") or inter.get("usage_metadata") or inter.get("usageMetadata") or {}
    for k in ("total_output_tokens", "output_tokens", "candidatesTokenCount", "total_tokens"):
        if isinstance(u.get(k), int):
            return u[k]
    return None


def _download_file(uri, key, poll, max_wait, sleep):
    m = re.search(r"files/([A-Za-z0-9_-]+)", uri)
    if not m:
        return _req(uri, key, timeout=300)
    fid, waited = m.group(1), 0
    while True:
        st = json.loads(_req(f"{API}/files/{fid}", key)).get("state")
        if st == "ACTIVE":
            break
        if st == "FAILED":
            raise VeoError(f"file {fid}: state FAILED")
        if waited >= max_wait:
            raise VeoError(f"file {fid}: still {st} after {max_wait}s")
        sleep(poll)
        waited += poll
    return _req(f"{API}/files/{fid}:download?alt=media", key, timeout=300)


def generate_one(cfg, s, key, out_path, poll=10, max_wait=900, sleep=time.sleep):
    """One paid request. Returns {"model_id", "interaction", "output_tokens"} for the ledger."""
    body = request_body(cfg, s)
    inter = json.loads(_req(f"{API}/interactions", key, body, timeout=max_wait))
    waited = 0
    while find_video(inter) is None and inter.get("status") in ("in_progress", "queued", "pending", "running"):
        if waited >= max_wait or not inter.get("id"):
            raise VeoError(f"{s['name']}: still {inter.get('status')} after {waited}s (interaction {inter.get('id')})")
        sleep(poll)
        waited += poll
        inter = json.loads(_req(f"{API}/interactions/{inter['id']}", key))
    vid = find_video(inter)
    if not vid:
        raise VeoError(f"{s['name']}: no video in the answer (status {inter.get('status')}; maybe blocked by the "
                       f"safety filter): {json.dumps(inter)[:300]}")
    if vid.get("data"):
        raw = base64.b64decode(vid["data"])
    elif vid.get("uri"):
        raw = _download_file(vid["uri"], key, poll, max_wait, sleep)
    else:
        raise VeoError(f"{s['name']}: video item without data or uri: {str(vid)[:200]}")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + ".raw.mp4"
    open(tmp, "wb").write(raw)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-an", "-c:v", "copy", out_path], check=True)  # no sound
    os.remove(tmp)
    return {"model_id": body["model"], "interaction": inter.get("id"), "output_tokens": usage_tokens(inter)}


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


def _recon_label(ep_dir):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lang
    return lang.settings(ep_dir)["recon_label"]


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
        s = spec_of(sh, cfg.get("default_model", "omni"))
        k = cache_key(cfg, s)
        out = cache_path(ep_dir, s, k)
        if os.path.exists(out):
            continue
        entry = next((e for e in led["entries"] if e["key"] == k and e["status"] == "reserved" and e["episode"] == ep), None)
        if not entry:   # never pay without a reservation that passed the cap check
            problems.append(f"{sh['id']}: not reserved - run `veo.py plan --reserve` first")
            continue
        try:
            info = generate_one(cfg, s, key, out)
            entry["status"] = "done"
            entry["model_id"] = info["model_id"]
            if info.get("output_tokens"):
                entry["output_tokens"] = info["output_tokens"]
            json.dump({"prompt": s["prompt"], "sent_prompt": prompt_text(s), "model": info["model_id"],
                       "interaction": info.get("interaction"), "output_tokens": info.get("output_tokens"),
                       "resolution": s["resolution"], "seconds": s["seconds"], "usd": entry["usd"], "date": entry["date"],
                       "synthetic": True, "label": _recon_label(ep_dir)},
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
        s = spec_of(sh, cfg.get("default_model", "omni"))
        p = cache_path(ep_dir, s, cache_key(cfg, s))
        if os.path.exists(p):
            shutil.copy(p, os.path.join(stock_dir, sh["id"] + ".mp4"))
            print(f"{sh['id']}: {p}")
        else:
            missing.append(f"{sh['id']} (veo:{s['name']})")
    if missing:
        sys.exit("no generated clip for: " + ", ".join(missing) + " - run the «AI reconstructions» workflow first")
    return 0


def cmd_status():
    cfg, led = config(), load_ledger()
    m = month_of()
    print(f"Reconstructions ({cfg['models'][cfg.get('default_model', 'omni')]['id']}) {m}: ${month_total(led, m):.2f} of ${cfg['cap_usd_per_month']:.2f}; {len(led['entries'])} ledger entries in total")
    return 0


VIDEO_HINTS = ("omni", "veo", "video")


def cmd_models():
    """Free call: print the video-generation models this GEMINI_API_KEY sees (Omni Flash / Veo), to check the 'id'
    in config/veo.json. Omni is called through the Interactions API, so it is found by name, not by method."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("GEMINI_API_KEY: no - model list skipped")
        return 0
    page, video, total = "", [], 0
    for _ in range(10):
        ans = json.loads(_req(f"{API}/models?pageSize=1000" + (f"&pageToken={page}" if page else ""), key))
        for m in ans.get("models", []):
            total += 1
            name = m.get("name", "").split("/", 1)[-1]
            methods = m.get("supportedGenerationMethods", [])
            if any(h in name.lower() for h in VIDEO_HINTS) or "predictLongRunning" in methods:
                video.append(f"{name}  methods={','.join(methods) or '-'}")
        page = ans.get("nextPageToken")
        if not page:
            break
    cfg = config()
    want = cfg["models"][cfg.get("default_model", "omni")]["id"]
    print(f"models visible to this key: {total}; video-generation models: {len(video)}")
    for n in video:
        print("  " + n)
    seen = any(n.split()[0] == want for n in video)
    print(f"configured model {want}: {'LISTED' if seen else 'not in the list (Interactions-only models may be unlisted; a 404 on generate means no access)'}")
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
