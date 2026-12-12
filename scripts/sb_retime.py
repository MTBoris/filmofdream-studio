"""Retime an existing storyboard to a new narration timeline (same scenes, same shots, new scene lengths).

    python scripts/sb_retime.py STORYBOARD.json TIMELINE.json OUT_STORYBOARD.json

Used for re-voiced episodes (English remakes of 001-017, Boris 2026-12-12): every reviewed pick, photo, figure and
reconstruction stays on its shot; only the durations change. In each scene the shot boundaries are scaled to the new
scene length, then moved so that every overlay cue is spoken inside its shot and stays visible (MIN_VISIBLE s or until the
scene ends). Shots never get shorter than MIN_SHOT. The last shot of each scene becomes "rest".
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sb2  # noqa: E402

MIN_SHOT = 2.5
MIN_VISIBLE = 3.0
LEAD = 0.6   # a shot with an overlay starts this much before its cue when it has to be moved


def scene_bounds(shots, w0, w1, old_len):
    fixed = [s["dur"] for s in shots if s["dur"] != "rest"]
    durs = fixed + [max(old_len - sum(fixed), MIN_SHOT)] if len(fixed) < len(shots) else list(fixed)
    total = sum(durs)
    b, t = [w0], w0
    for d in durs:
        t += d * (w1 - w0) / total
        b.append(t)
    b[-1] = w1
    return b


def fit_cues(b, cues, w1):
    """cues: {shot index: cue time}. Moves inner boundaries; returns (bounds, problems)."""
    n = len(b) - 1
    for _ in range(4):
        for k, t in sorted(cues.items()):
            if t < b[k] and k > 0:                                  # the cue is spoken before the shot starts
                b[k] = max(b[k - 1] + MIN_SHOT, t - LEAD)
            if t >= b[k + 1] - 0.5 and k + 1 < n:                   # the cue is spoken after (or right at) the end
                b[k + 1] = min(b[k + 2] - MIN_SHOT, max(b[k + 1], t + MIN_VISIBLE))
            want = min(w1, t + MIN_VISIBLE)
            if b[k + 1] < want and k + 1 < n:                       # the overlay would be cut too early
                b[k + 1] = max(b[k + 1], min(b[k + 2] - MIN_SHOT, want))
    probs = []
    for k in range(n):
        if b[k + 1] - b[k] < MIN_SHOT - 1e-6:
            probs.append(f"shot {k + 1} only {b[k + 1] - b[k]:.2f}s")
    for k, t in cues.items():
        if not (b[k] - sb2.TOL <= t <= b[k + 1] - 0.5):
            probs.append(f"shot {k + 1}: cue at {t:.1f}s outside {b[k]:.1f}-{b[k + 1]:.1f}s")
    return b, probs


def retime(sb, tl):
    win = sb2.scene_windows(tl)
    words = tl.get("words") or []
    old = {sc["scene"]: sc for sc in sb["scenes"]}
    if list(old) != list(win):
        raise SystemExit(f"scenes differ: storyboard {list(old)} vs timeline {list(win)}")
    out, problems = dict(sb, scenes=[]), []
    for name, (w0, w1) in win.items():
        sc = old[name]
        shots = [dict(s) for s in sc["shots"]]
        b = scene_bounds(shots, w0, w1, float(sc.get("duration") or 0) or (w1 - w0))
        cues = {k: sb2.find_cue(words, name, s["overlay"]["cue"], int(s["overlay"].get("nth", 1)))
                for k, s in enumerate(shots) if (s.get("overlay") or {}).get("cue")}
        b, probs = fit_cues(b, cues, w1)
        problems += [f"scene {name}: {p}" for p in probs]
        for k, s in enumerate(shots):
            s["dur"] = round(b[k + 1] - b[k], 2) if k < len(shots) - 1 else "rest"
        out["scenes"].append(dict(sc, duration=round(w1 - w0, 2), shots=shots))
    return out, problems


def main(sb_path, tl_path, out_path):
    sb = json.load(open(sb_path, encoding="utf-8"))
    tl = json.load(open(tl_path, encoding="utf-8"))
    out, problems = retime(sb, tl)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    shots, _ = sb2.resolve(out, tl, require_picks=False)
    print(f"{len(out['scenes'])} scenes, {len(shots)} shots -> {out_path}")
    if problems:
        sys.exit("RETIME PROBLEMS:\n" + "\n".join(problems))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
