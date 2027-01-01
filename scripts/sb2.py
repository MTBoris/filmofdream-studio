"""Storyboard v2: validate a storyboard (ChatGPT format) and resolve it to timed shots.

    python scripts/sb2.py check   STORYBOARD.json [TIMELINE.json] [--picks]
    python scripts/sb2.py resolve STORYBOARD.json TIMELINE.json OUT_SHOTS.json

Format (see docs/STORYBOARD.md):
  {"version": 2, "assets": {asset_id: {...}}, "scenes": [{"scene": name, "duration": 12.3, "shots": [shot, ...]}]}
  shot types: "stock" (Pixabay, needs "query"; "pick" chosen from candidates), "image" (ChatGPT picture, asset_id),
  "external-image" (real photo: either "source": "commons:File:X.jpg" | "nasa:ID" | "pexels:photo:ID" (scripts/realimg.py
  finds url + author + licence; asset_id optional) or asset_id declared in "assets" with url/page/credit),
  "video" (a real video "source": "pexels:video:ID", or an AI reconstruction "source": "veo:NAME" with
  "veo": {"prompt": "...", "seconds": 5..8} - Gemini Omni Flash, see scripts/veo.py; always labelled РЕКОНСТРУКЦИЯ).
  optional "caption": short text bottom-left (e.g. «Торф с гарпуном · Норвичский музей»), "faces_ok": why a face is fine.
  "dur": seconds, or "rest" on the last shot of a scene (takes what is left).
  "overlay": {"template": ..., "data": {...}, "cue": "words from the narration", "nth": 1, "at": seconds, "dur": seconds}

The scene time comes from the narration timeline, so re-recording the voice does not break the build:
the sum of the shot durations may differ from the real scene length by TOL seconds (it is then stretched to fit).
"""
import copy
import os
import json
import re
import sys

TOL = 1.5          # allowed difference between the sum of shot durations and the real scene length, seconds
MIN_SHOT = 1.0     # a "rest" shot must keep at least this much
OVERLAY_DELAY = 0.4  # overlay without cue/at appears this long after its shot starts
TYPES = ("stock", "image", "external-image", "video")
VEO_LABEL = "РЕКОНСТРУКЦИЯ"  # stamped on every AI reconstruction (CLAUDE.md, 2026-12-05)
STOCK_PROFILES = ("open-water", "nature-lake", "north-sea", "edinburgh", "winter-night", "macro", "night-sky", "stormy-sea",
                  "fossil-lab", "desert", "river-fish", "marsh-birds", "andes-night", "wallaby-islands",
                  "great-apes", "deep-sea", "sea-turtles", "ladybug-andes", "caucasus-horse",
                  "iberia-prehistory", "wisent-mountains", "tiger-moth", "tapir-cerrado", "drowned-city", "fish-vision", "steppe-rockart", "bats-pyrenees", "gazelles-steppe", "howler-hornero", "iceland-manuscript", "penguin-ice", "antwerp-port", "penguin-zoo", "bill-birds", "atacama-lizard", "alhambra-granada", "okhotsk-whales", "cave-harvestmen", "baked-stone")  # stock filter profiles, see scripts/stock2.py
MOTIONS = ("push-in", "pull-out", "pan-left", "pan-right", "none")
# optional colour grade of a shot: saturation 0-1.5 (render default 0.92), cool 0-0.3 (shifts mids/shadows to blue),
# brightness -0.3-0.3
GRADE_KEYS = {"saturation": (0.0, 1.5), "cool": (0.0, 0.3), "brightness": (-0.3, 0.3)}


class StoryboardError(Exception):
    pass


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def norm_word(s):
    """Lower-case, ё→е, only letters/digits (stress marks and punctuation removed)."""
    return re.sub(r"[^0-9a-zа-я]", "", s.lower().replace("ё", "е"))


def norm_words(text):
    return [w for w in (norm_word(x) for x in re.split(r"\s+", text)) if w]


def pick_id(pick):
    """'pix:123' | 123 | '123' -> 123 ; None/'' -> None."""
    if pick in (None, ""):
        return None
    m = re.fullmatch(r"(?:pix:)?(\d+)", str(pick).strip())
    if not m:
        raise StoryboardError(f"bad pick {pick!r} (use \"pix:123\")")
    return int(m.group(1))


SOURCE_RE = re.compile(r"^(commons:File:.+\.[A-Za-z0-9]{2,5}|nasa:[A-Za-z0-9_.\-]+|pexels:(photo|video):\d+)$")


def valid_source(src):
    return bool(SOURCE_RE.match(src or ""))


def source_asset_id(src):
    """Stable file-name-safe asset id for a real-image source: commons:File:Foo bar.jpg -> commons-foo-bar."""
    kind, rest = src.split(":", 1)
    rest = re.sub(r"^File:", "", rest)
    rest = re.sub(r"\.[A-Za-z0-9]{2,5}$", "", rest) if kind == "commons" else rest
    slug = re.sub(r"[^a-z0-9]+", "-", rest.lower()).strip("-")[:60]
    return f"{kind}-{slug}"


def asset_info(sb, asset_id):
    return (sb.get("assets") or {}).get(asset_id)


def find_cue(words, scene, cue, nth=1):
    """Start time of the nth occurrence of the phrase `cue` among the words of `scene`."""
    target = norm_words(cue)
    if not target:
        raise StoryboardError(f"empty cue in scene {scene}")
    seq = [(norm_word(w["w"]), w["start"]) for w in words if w.get("scene") == scene]
    seq = [(w, t) for w, t in seq if w]
    found = 0
    for i in range(len(seq) - len(target) + 1):
        if [w for w, _ in seq[i:i + len(target)]] == target:
            found += 1
            if found == nth:
                return seq[i][1]
    heard = " ".join(w for w, _ in seq[:25])
    raise StoryboardError(f"scene {scene}: cue {cue!r} (occurrence {nth}) not found in the narration words. Scene starts: {heard} ...")


def scene_windows(tl):
    sc, total = tl["scenes"], tl["duration"]
    out = {}
    for i, s in enumerate(sc):
        start = 0.0 if i == 0 else s["start"]
        end = sc[i + 1]["start"] if i + 1 < len(sc) else total
        out[s["scene"]] = (start, end)
    return out


def validate_structure(sb):
    """Checks that do not need the timeline. Returns (errors, warnings)."""
    errs, warns = [], []
    if not isinstance(sb.get("scenes"), list) or not sb["scenes"]:
        hint = " (this looks like the old v1 format: scene -> shots; v2 needs {\"version\": 2, \"scenes\": [...]})" if isinstance(sb, dict) else ""
        return ["storyboard has no 'scenes' list" + hint], warns
    seen_scenes, seen_ids = set(), set()
    id_sources = {}   # asset id -> the source it was made from
    if sb.get("stock_profile", "open-water") not in STOCK_PROFILES:
        errs.append(f"stock_profile must be one of {STOCK_PROFILES}, got {sb.get('stock_profile')!r}")
    for sc in sb["scenes"]:
        name = sc.get("scene")
        if not name:
            errs.append("a scene without 'scene' name"); continue
        if name in seen_scenes:
            errs.append(f"scene {name}: listed twice")
        seen_scenes.add(name)
        shots = sc.get("shots") or []
        if not shots:
            errs.append(f"scene {name}: no shots")
        for k, s in enumerate(shots):
            sid = s.get("id") or f"{name}-{k + 1}"
            where = f"scene {name}, shot {sid}"
            if sid in seen_ids:
                errs.append(f"{where}: duplicate shot id")
            seen_ids.add(sid)
            t = s.get("type")
            if t not in TYPES:
                errs.append(f"{where}: type must be one of {TYPES}, got {t!r}")
                continue
            d = s.get("dur")
            if d == "rest":
                if k != len(shots) - 1:
                    errs.append(f"{where}: 'rest' is allowed only on the last shot of a scene")
            elif not isinstance(d, (int, float)) or d <= 0:
                errs.append(f"{where}: dur must be a positive number or 'rest'")
            if t == "stock":
                if s.get("stock_profile", "open-water") not in STOCK_PROFILES:
                    errs.append(f"{where}: stock_profile must be one of {STOCK_PROFILES}")
                if not s.get("query"):
                    errs.append(f"{where}: stock shot needs 'query'")
                try:
                    pick_id(s.get("pick"))
                except StoryboardError as e:
                    errs.append(f"{where}: {e}")
            elif t == "video":
                src = s.get("source") or ""
                if src.startswith("veo:"):
                    v = s.get("veo") or {}
                    if not re.fullmatch(r"veo:[a-z0-9_-]+", src):
                        errs.append(f"{where}: veo source must look like veo:short_name (a-z 0-9 _ -)")
                    if not (v.get("prompt") or "").strip():
                        errs.append(f"{where}: veo shot needs veo.prompt")
                    if v.get("seconds", 8) not in (5, 6, 7, 8):
                        errs.append(f"{where}: veo.seconds must be 5-8 (reconstructions are 5-8 s)")
                elif not re.fullmatch(r"pexels:video:\d+", src):
                    errs.append(f"{where}: video shot needs source pexels:video:ID or veo:NAME")
            else:
                aid = s.get("asset_id") or (source_asset_id(s.get("source")) if s.get("source") else None)
                if s.get("source") and not valid_source(s["source"]):
                    errs.append(f"{where}: bad source {s['source']!r} (commons:File:Name.jpg, nasa:ID, pexels:photo:ID)")
                elif s.get("source") and t != "external-image":
                    errs.append(f"{where}: 'source' belongs on an external-image shot")
                if aid and s.get("source"):   # 021: two Cyrillic Commons names slugged to one id -> the same photo twice
                    prev = id_sources.setdefault(aid, s["source"])
                    if prev != s["source"]:
                        errs.append(f"{where}: asset id {aid!r} is made from two different sources ({prev!r} and "
                                    f"{s['source']!r}) - set an explicit 'asset_id' on one of the shots")
                if not aid:
                    errs.append(f"{where}: {t} shot needs 'asset_id'")
                elif t == "external-image" and not s.get("source"):
                    a = asset_info(sb, aid)
                    if not a or not (a.get("url") or a.get("page")) or not a.get("credit"):
                        errs.append(f"{where}: external-image asset {aid!r} must be declared in 'assets' with url/page and credit")
                if s.get("motion", "push-in") not in MOTIONS:
                    errs.append(f"{where}: motion must be one of {MOTIONS}")
                fy = s.get("focus_y")
                if fy is not None and (not isinstance(fy, (int, float)) or not 0 <= fy <= 1):
                    errs.append(f"{where}: focus_y must be a number 0..1 (0 = top of the picture)")
            g = s.get("grade")
            if g is not None:
                if not isinstance(g, dict) or not g:
                    errs.append(f"{where}: grade must be an object like {{\"saturation\": 0.4}}")
                else:
                    for gk, gv in g.items():
                        lo_hi = GRADE_KEYS.get(gk)
                        if not lo_hi:
                            errs.append(f"{where}: unknown grade key {gk!r} (known: {', '.join(GRADE_KEYS)})")
                        elif not isinstance(gv, (int, float)) or not lo_hi[0] <= gv <= lo_hi[1]:
                            errs.append(f"{where}: grade {gk} must be a number {lo_hi[0]}..{lo_hi[1]}")
            ov = s.get("overlay")
            if ov is not None:
                if not ov.get("template"):
                    errs.append(f"{where}: overlay needs 'template'")
                if ov.get("template") == "image-pin":
                    d = ov.get("data") or {}
                    if t not in ("image", "external-image"):
                        errs.append(f"{where}: image-pin works only on image / external-image shots")
                    elif s.get("motion") != "none":
                        errs.append(f"{where}: image-pin needs \"motion\": \"none\" (the pin is placed by pixels and must not move with the picture)")
                    if not (isinstance(d.get("x"), (int, float)) and isinstance(d.get("y"), (int, float)) and 0 <= d["x"] <= 1920 and 0 <= d["y"] <= 1080):
                        errs.append(f"{where}: image-pin needs data.x (0-1920) and data.y (0-1080) in pixels of the 1920x1080 picture")
                if "data" in ov and not isinstance(ov["data"], dict):
                    errs.append(f"{where}: overlay.data must be an object")
    picks = {}
    for sc in sb["scenes"]:
        for k, s in enumerate(sc.get("shots") or []):
            if s.get("type") == "stock":
                try:
                    p = pick_id(s.get("pick"))
                except StoryboardError:
                    continue
                if p is not None:
                    sid = s.get("id") or f"{sc['scene']}-{k + 1}"
                    if p in picks:
                        errs.append(f"stock clip pix:{p} is used twice ({picks[p]} and {sid}): no clip may repeat in an episode")
                    picks[p] = sid
    return errs, warns


def missing_picks(sb):
    """Stock shots that have no pick yet (the build must stop)."""
    out = []
    for sc in sb["scenes"]:
        for k, s in enumerate(sc.get("shots") or []):
            if s.get("type") == "stock" and pick_id(s.get("pick")) is None:
                out.append(s.get("id") or f"{sc['scene']}-{k + 1}")
    return out


def resolve(sb, tl, require_picks=True):
    """Return (shots, warnings): a flat list of shots with absolute start/end times and overlay start times."""
    errs, warns = validate_structure(sb)
    if require_picks:
        mp = missing_picks(sb)
        if mp:
            errs.append("no clip chosen (pick) for stock shots: " + ", ".join(mp))
    win = scene_windows(tl)
    by_name = {sc["scene"]: sc for sc in sb["scenes"] if sc.get("scene")}
    for name in win:
        if name not in by_name:
            errs.append(f"scene {name} is in the narration but not in the storyboard")
    for name in by_name:
        if name not in win:
            errs.append(f"scene {name} is in the storyboard but not in the narration")
    if errs:
        raise StoryboardError("\n".join(errs))

    words = tl.get("words") or []
    if words and tl.get("words_source") not in (None, "azure"):
        warns.append(f"word times are {tl.get('words_source')}, not exact Azure boundaries: overlay sync may be off")
    shots = []
    for name, (w0, w1) in win.items():
        sc = by_name[name]
        real = w1 - w0
        if isinstance(sc.get("duration"), (int, float)) and abs(sc["duration"] - real) > TOL:
            warns.append(f"scene {name}: storyboard says {sc['duration']:.1f}s, narration is {real:.1f}s")
        items = sc["shots"]
        fixed = sum(s["dur"] for s in items if s["dur"] != "rest")
        has_rest = any(s["dur"] == "rest" for s in items)
        if has_rest:
            rest = real - fixed
            if rest < MIN_SHOT:
                errs.append(f"scene {name}: only {rest:.1f}s left for the 'rest' shot (scene is {real:.1f}s, other shots {fixed:.1f}s)")
                continue
            durs = [rest if s["dur"] == "rest" else s["dur"] for s in items]
        else:
            if abs(fixed - real) > TOL:
                errs.append(f"scene {name}: shots add up to {fixed:.1f}s but the narration scene is {real:.1f}s (allowed ±{TOL}s)")
                continue
            durs = [s["dur"] * real / fixed for s in items]  # stretch to fit exactly
        t = w0
        for k, (s, d) in enumerate(zip(items, durs)):
            sid = s.get("id") or f"{name}-{k + 1}"
            shot = dict(s, id=sid, scene=name, n=k, start=round(t, 3), end=round(t + d, 3), dur=round(d, 3))
            if s["type"] == "stock":
                shot["pick"] = pick_id(s.get("pick"))
            if s["type"] in ("image", "external-image") and not s.get("asset_id") and s.get("source"):
                shot["asset_id"] = source_asset_id(s["source"])
            if s["type"] == "video" and str(s.get("source", "")).startswith("veo:"):
                shot["label"] = VEO_LABEL
            ov = s.get("overlay")
            if ov:
                try:
                    if ov.get("cue"):
                        if not words:
                            raise StoryboardError(f"scene {name}, shot {sid}: overlay has a cue but the timeline has no word times (re-run the narration)")
                        at = find_cue(words, name, ov["cue"], int(ov.get("nth", 1)))
                        if at < shot["start"] - TOL or at > shot["end"]:
                            raise StoryboardError(
                                f"scene {name}, shot {sid}: cue {ov['cue']!r} is spoken at {at:.1f}s but the shot is {shot['start']:.1f}–{shot['end']:.1f}s")
                        at = min(max(at, shot["start"]), shot["end"] - 0.5)
                    else:
                        at = shot["start"] + float(ov.get("at", OVERLAY_DELAY))
                    oend = min(shot["end"], at + float(ov["dur"])) if ov.get("dur") else shot["end"]
                    data = copy.deepcopy(ov.get("data") or {})
                    for key in ("events", "items"):  # list entries may carry their own cue -> absolute time "t"
                        for e in data.get(key) or []:
                            if isinstance(e, dict) and e.get("cue"):
                                if not words:
                                    raise StoryboardError(f"scene {name}, shot {sid}: {key} cue but the timeline has no word times")
                                te = find_cue(words, name, e["cue"], int(e.get("nth", 1)))
                                if te < at - TOL or te > oend:
                                    raise StoryboardError(f"scene {name}, shot {sid}: cue {e['cue']!r} is spoken at {te:.1f}s, "
                                                          f"outside the overlay {at:.1f}–{oend:.1f}s")
                                e["t"] = round(max(te, at), 3)
                    shot["overlay"] = dict(ov, data=data, start=round(at, 3), end=round(oend, 3))
                except StoryboardError as e:
                    errs.append(str(e))
            shots.append(shot)
            t += d
    if errs:
        raise StoryboardError("\n".join(errs))
    return shots, warns


def main(argv):
    if len(argv) < 2 or argv[0] not in ("check", "resolve"):
        print(__doc__); return 2
    sb = load(argv[1])
    global VEO_LABEL
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lang
    # produce3 resolves a copy (picked.json) outside the episode folder: then the language comes from $EP (the episode).
    sb_dir = os.path.dirname(os.path.abspath(argv[1]))
    ep_dir = sb_dir if os.path.exists(os.path.join(sb_dir, "meta.json")) else (os.environ.get("EP") or sb_dir)
    st = lang.settings(ep_dir)
    VEO_LABEL = st["recon_label"]
    try:
        if argv[0] == "check":
            errs, warns = validate_structure(sb)
            if len(argv) > 2 and not argv[2].startswith("--"):
                tl = load(argv[2])
                try:
                    _, w2 = resolve(sb, tl, require_picks="--picks" in argv)
                    warns += w2
                except StoryboardError as e:
                    errs += str(e).split("\n")
            elif "--picks" in argv:
                errs += [f"no pick for {i}" for i in missing_picks(sb)]
            errs = list(dict.fromkeys(errs))
            for w in warns:
                print("WARN:", w)
            for e in errs:
                print("ERROR:", e)
            print("storyboard OK" if not errs else f"{len(errs)} problem(s)")
            return 1 if errs else 0
        shots, warns = resolve(sb, load(argv[2]))
        for sh in shots:   # fixed words inside templates follow the episode language
            if isinstance(sh.get("overlay"), dict) and isinstance(sh["overlay"].get("data"), dict):
                sh["overlay"]["data"].setdefault("km_label", st["km"])
        for w in warns:
            print("WARN:", w)
        json.dump({"shots": shots, "assets": sb.get("assets") or {}}, open(argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{len(shots)} shots -> {argv[3]}")
        return 0
    except StoryboardError as e:
        print("STORYBOARD ERROR:\n" + str(e))
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
