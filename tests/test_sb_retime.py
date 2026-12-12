import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import sb_retime  # noqa: E402



def test_scaled_and_cue_kept_inside_its_shot():
    sb = {"version": 2, "scenes": [
        {"scene": "a", "duration": 10, "shots": [{"id": "a-01", "type": "stock", "pick": "pix:1", "dur": 5},
                                                {"id": "a-02", "type": "stock", "pick": "pix:2", "dur": "rest",
                                                 "overlay": {"template": "lower-third", "cue": "big number", "data": {"text": "x"}}}]},
        {"scene": "b", "duration": 6, "shots": [{"id": "b-01", "type": "stock", "pick": "pix:3", "dur": "rest"}]}]}
    # new narration: scene a is 20 s, the cue is spoken at 6 s (before the scaled boundary at 10 s)
    words = [{"w": "big", "start": 6.0, "scene": "a"}, {"w": "number", "start": 6.3, "scene": "a"}]
    tl = {"duration": 28.0, "scenes": [{"scene": "a", "start": 0.0}, {"scene": "b", "start": 20.0}], "words": words}
    out, probs = sb_retime.retime(sb, tl)
    assert probs == []
    a = out["scenes"][0]
    assert a["duration"] == 20.0 and a["shots"][1]["dur"] == "rest"
    assert abs(a["shots"][0]["dur"] - 5.4) < 1e-6          # moved to just before the cue
    assert out["scenes"][1]["duration"] == 8.0 and a["shots"][0]["pick"] == "pix:1"


def test_unchanged_timeline_keeps_durations():
    sb = {"version": 2, "scenes": [{"scene": "a", "duration": 12, "shots": [
        {"id": "a-01", "type": "stock", "pick": "pix:1", "dur": 4}, {"id": "a-02", "type": "stock", "pick": "pix:2", "dur": 4},
        {"id": "a-03", "type": "stock", "pick": "pix:3", "dur": "rest"}]}]}
    tl = {"duration": 12.0, "scenes": [{"scene": "a", "start": 0.0}], "words": []}
    out, probs = sb_retime.retime(sb, tl)
    assert probs == [] and [s["dur"] for s in out["scenes"][0]["shots"]] == [4.0, 4.0, "rest"]
