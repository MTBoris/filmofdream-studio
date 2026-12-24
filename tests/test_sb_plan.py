import sb2
import sb_plan


def timeline():
    words, t = [], 0.6
    for scene, text in (("a", "раз два три четыре пять шесть семь восемь девять десять " * 3), ("b", "один два три")):
        for w in text.split():
            words.append({"w": w, "start": round(t, 2), "end": round(t + 0.5, 2), "scene": scene})
            t += 0.6
    return {"duration": round(t + 1.5, 2), "scenes": [{"scene": "a", "start": 0.6}, {"scene": "b", "start": 18.6}], "words": words}


def test_plan_gives_short_shots_one_overlay_each_and_a_valid_storyboard(tmp_path):
    import json
    tl = timeline()
    plan = {"stock_profile": "nature-lake", "max_shot": 7.5, "fallback": ["lake"],
            "scenes": {"a": {"queries": ["flamingo", "salt lake"],
                             "overlays": [{"template": "lower-third", "cue": "три четыре", "data": {"text": "x"}},
                                          {"template": "lower-third", "cue": "пять шесть", "nth": 1, "data": {"text": "y"}}]},
                       "b": {"queries": ["savanna"]}}}
    p, t, o = tmp_path / "plan.json", tmp_path / "tl.json", tmp_path / "sb.json"
    p.write_text(json.dumps(plan, ensure_ascii=False))
    t.write_text(json.dumps(tl, ensure_ascii=False))
    sb_plan.main(str(p), str(t), str(o))
    sb = json.loads(o.read_text())
    assert sb["stock_profile"] == "nature-lake"
    for sc in sb["scenes"]:
        assert sc["shots"][-1]["dur"] == "rest"
        assert all(s["dur"] == "rest" or s["dur"] <= 8 for s in sc["shots"])
    a = sb["scenes"][0]["shots"]
    assert sum(1 for s in a if s.get("overlay")) == 2
    assert errs_ok(sb, tl)


def errs_ok(sb, tl):
    errs, _ = sb2.validate_structure(sb)
    assert not errs
    shots, _ = sb2.resolve(sb, tl, require_picks=False)
    assert all(s["dur"] <= 8.0 + 1e-6 for s in shots)
    return True


def test_shot_override_and_scene_grade(tmp_path):
    import json
    tl = timeline()
    plan = {"stock_profile": "nature-lake", "max_shot": 7.5, "fallback": ["lake", "nature"],
            "shots": {"a-02": {"query": "crow silhouette", "queries": ["cormorant tree", "crow silhouette"]}},
            "scenes": {"a": {"queries": ["flamingo", "salt lake"], "grade": {"saturation": 0.35, "cool": 0.06}},
                       "b": {"queries": ["savanna"]}}}
    p, t, o = tmp_path / "plan.json", tmp_path / "tl.json", tmp_path / "sb.json"
    p.write_text(json.dumps(plan, ensure_ascii=False))
    t.write_text(json.dumps(tl, ensure_ascii=False))
    sb_plan.main(str(p), str(t), str(o))
    sb = json.loads(o.read_text())
    a, b = sb["scenes"][0]["shots"], sb["scenes"][1]["shots"]
    assert a[1]["query"] == "crow silhouette" and a[1]["queries"] == ["cormorant tree"]   # no generic fallback
    assert "lake" in a[0]["queries"]
    assert all(s["grade"] == {"saturation": 0.35, "cool": 0.06} for s in a)
    assert all("grade" not in s for s in b)
    assert errs_ok(sb, tl)


def test_unknown_shot_override_stops(tmp_path):
    import json
    import pytest
    plan = {"scenes": {"a": {"queries": ["x"]}, "b": {"queries": ["y"]}}, "shots": {"zz-01": {"query": "q"}}}
    p, t, o = tmp_path / "plan.json", tmp_path / "tl.json", tmp_path / "sb.json"
    p.write_text(json.dumps(plan))
    t.write_text(json.dumps(timeline(), ensure_ascii=False))
    with pytest.raises(SystemExit):
        sb_plan.main(str(p), str(t), str(o))


def test_bad_grade_is_a_storyboard_error():
    sb = {"version": 2, "scenes": [{"scene": "a", "shots": [
        {"id": "s1", "type": "stock", "query": "x", "dur": "rest", "grade": {"saturation": 3}},
        {"id": "s2", "type": "stock", "query": "x", "dur": "rest", "grade": {"sepia": 1}}]}]}
    errs, _ = sb2.validate_structure(sb)
    assert any("saturation" in e for e in errs) and any("sepia" in e for e in errs)


def test_vessels_flag_from_scene_and_shot_override(tmp_path):
    import json
    tl = timeline()
    plan = {"stock_profile": "north-sea", "max_shot": 7.5, "fallback": ["sea"],
            "shots": {"b-01": {"query": "trawler", "queries": ["fishing boat"], "vessels": True}},
            "scenes": {"a": {"queries": ["trawler sea"], "vessels": True}, "b": {"queries": ["bog"]}}}
    p, t, o = tmp_path / "plan.json", tmp_path / "tl.json", tmp_path / "sb.json"
    p.write_text(json.dumps(plan, ensure_ascii=False))
    t.write_text(json.dumps(tl, ensure_ascii=False))
    sb_plan.main(str(p), str(t), str(o))
    sb = json.loads(o.read_text())
    a, b = sb["scenes"][0]["shots"], sb["scenes"][1]["shots"]
    assert all(s.get("vessels") for s in a) and b[0].get("vessels")
    assert errs_ok(sb, tl)


def test_shot_override_can_put_a_code_picture_and_a_label(tmp_path):
    import json
    tl = timeline()
    plan = {"stock_profile": "desert", "max_shot": 7.5, "fallback": ["desert"],
            "shots": {"a-01": {"type": "image", "asset_id": "well_section", "motion": "none", "label": "СХЕМА"},
                      "b-01": {"query": "acacia", "label": "ПОХОЖЕЕ ДЕРЕВО"}},
            "scenes": {"a": {"queries": ["dunes"]}, "b": {"queries": ["acacia tree"]}}}
    p, t, o = tmp_path / "plan.json", tmp_path / "tl.json", tmp_path / "sb.json"
    p.write_text(json.dumps(plan, ensure_ascii=False))
    t.write_text(json.dumps(tl, ensure_ascii=False))
    sb_plan.main(str(p), str(t), str(o))
    sb = json.loads(o.read_text())
    a0, b0 = sb["scenes"][0]["shots"][0], sb["scenes"][1]["shots"][0]
    assert a0["type"] == "image" and a0["asset_id"] == "well_section" and a0["label"] == "СХЕМА" and "query" not in a0
    assert b0["type"] == "stock" and b0["label"] == "ПОХОЖЕЕ ДЕРЕВО"


def test_overlay_given_up_with_fewer_shots_is_retried_after_a_new_split():
    """003 'dating': with 4 shots the first caption could not be fixed, the scene got a 5th shot, but the caption kept 0.6 s."""
    words, t = [], 0.0
    while t < 29.6:
        words.append({"w": "слово", "start": round(t, 2), "end": round(t + 0.5, 2), "scene": "a"})
        t += 0.6
    def put(at, text):
        i = min(range(len(words)), key=lambda k: abs(words[k]["start"] - at))
        for j, w in enumerate(text.split()):
            words[i + j]["w"] = w
    put(5.28, "это мезолит")
    put(13.9, "изучили пыльцу")
    spec = {"queries": ["bog"], "overlays": [{"template": "lower-third", "cue": "это мезолит", "data": {"text": "x"}},
                                             {"template": "lower-third", "cue": "изучили пыльцу", "data": {"text": "y"}}]}
    shots = sb_plan.scene_shots("a", 0.0, 29.61, spec, words, 7.5, [])
    t0 = 0.0
    for s in shots:
        d = 29.61 - t0 if s["dur"] == "rest" else s["dur"]
        if s.get("overlay"):
            cue = 5.28 if s["overlay"]["cue"] == "это мезолит" else 13.9
            assert t0 + d - cue >= 2.9, (s["id"], t0, d, cue)
        t0 += d


def test_focus_y_zero_is_kept(tmp_path):
    """021: focus_y 0 (keep the top of a tall photo) was dropped because 0 is falsy."""
    import json
    plan = {"stock_profile": "nature-lake", "max_shot": 7.5, "fallback": ["lake"],
            "shots": {"a-01": {"type": "external-image", "source": "commons:File:X.jpg", "focus_y": 0.0}},
            "scenes": {"a": {"queries": ["flamingo"]}, "b": {"queries": ["savanna"]}}}
    p, t, o = tmp_path / "plan.json", tmp_path / "tl.json", tmp_path / "sb.json"
    p.write_text(json.dumps(plan))
    t.write_text(json.dumps(timeline(), ensure_ascii=False))
    sb_plan.main(str(p), str(t), str(o))
    assert json.loads(o.read_text())["scenes"][0]["shots"][0]["focus_y"] == 0.0


def test_stock_profile_from_scene_and_shot_override(tmp_path):
    import json
    tl = timeline()
    plan = {"stock_profile": "penguin-ice", "max_shot": 7.5, "fallback": ["ice"],
            "shots": {"b-01": {"query": "penguins zoo", "queries": ["aquarium penguins"], "stock_profile": "penguin-zoo"}},
            "scenes": {"a": {"queries": ["antwerp port"], "stock_profile": "antwerp-port"}, "b": {"queries": ["sea ice"]}}}
    p, t, o = tmp_path / "plan.json", tmp_path / "tl.json", tmp_path / "sb.json"
    p.write_text(json.dumps(plan, ensure_ascii=False))
    t.write_text(json.dumps(tl, ensure_ascii=False))
    sb_plan.main(str(p), str(t), str(o))
    sb = json.loads(o.read_text())
    a, b = sb["scenes"][0]["shots"], sb["scenes"][1]["shots"]
    assert all(s.get("stock_profile") == "antwerp-port" for s in a)
    assert b[0].get("stock_profile") == "penguin-zoo"
    assert errs_ok(sb, tl)
