"""AI reconstructions (scripts/veo.py): Gemini Omni Flash backend, hard monthly cap, cache, ledger."""
import base64
import datetime
import json
import os

import pytest

import veo

CFG = {"cap_usd_per_month": 30, "default_model": "omni",
       "models": {"omni": {"id": "omni-test", "duration_field": True, "usd_per_second": {"720p": 0.07}},
                  "old": {"id": "omni-old", "duration_field": False, "usd_per_second": {"720p": 0.10}}}}
NOW = datetime.datetime(2026, 12, 5, 12, tzinfo=datetime.timezone.utc)


def sb(*shots):
    return {"version": 2, "scenes": [{"scene": "a", "shots": list(shots)}]}


def vshot(i, name, prompt="green plain, 8000 BC", **v):
    return {"id": i, "type": "video", "source": f"veo:{name}", "veo": dict({"prompt": prompt, "seconds": 8}, **v), "dur": 5}


def test_config_file_is_omni_with_30_dollar_cap():
    cfg = json.load(open("config/veo.json", encoding="utf-8"))
    assert cfg["cap_usd_per_month"] == 30 and cfg["default_model"] == "omni"
    m = cfg["models"]["omni"]
    assert m["id"].startswith("gemini-omni") and m["usd_per_second"]["720p"] >= 0.0695   # never below the price list
    assert m["usd_per_1m_video_tokens"] * m["video_tokens_per_second"]["720p"] / 1e6 <= m["usd_per_second"]["720p"]


def test_ledger_december_veo_reservation_released():
    led = json.load(open("data/veo_spend.json"))
    veo_dec = [e for e in led["entries"] if e.get("model") == "lite" and e["month"] == "2026-12"]
    assert veo_dec and all(e["status"] == "released" and e["usd"] == 0 for e in veo_dec)   # Google billed nothing


def test_price_and_plan(tmp_path):
    assert veo.price(CFG, "omni", "720p", 8) == 0.56
    assert veo.price(CFG, "omni", "720p", 6) == 0.42
    rows, new, before = veo.plan(sb(vshot("a1", "plain"), vshot("a2", "forest", seconds=5, model="old")), str(tmp_path), CFG,
                                 {"entries": []}, NOW)
    assert [r["usd"] for r in rows] == [0.56, 0.50] and new == 1.06 and before == 0


def test_cap_refuses_before_any_request(tmp_path):
    led = {"entries": [{"month": "2026-12", "usd": 29.5, "key": "x", "status": "done"},
                       {"month": "2026-12", "usd": 0.0, "key": "r", "status": "released"},
                       {"month": "2026-11", "usd": 25.0, "key": "y", "status": "done"}]}   # last month does not count
    veo.plan(sb(vshot("a1", "plain", seconds=6)), str(tmp_path), CFG, led, NOW)  # 29.5 + 0.42 <= 30: allowed
    with pytest.raises(veo.VeoError, match="REFUSED"):
        veo.plan(sb(vshot("a1", "plain"), vshot("a2", "b", prompt="forest")), str(tmp_path), CFG, led, NOW)
    with pytest.raises(veo.VeoError, match="already used"):
        veo.plan(sb(vshot("a1", "plain"), vshot("a2", "b")), str(tmp_path), CFG, {"entries": []}, NOW)


def test_released_reservation_does_not_count_as_reserved(tmp_path):
    rows, _, _ = veo.plan(sb(vshot("a1", "plain")), str(tmp_path), CFG, {"entries": []}, NOW)
    led = {"entries": [{"month": "2026-12", "usd": 0.0, "key": rows[0]["key"], "status": "released"}]}
    rows2, new2, _ = veo.plan(sb(vshot("a1", "plain")), str(tmp_path), CFG, led, NOW)
    assert not rows2[0]["reserved"] and new2 == 0.56


def test_cached_clip_costs_nothing(tmp_path):
    s = veo.spec_of(vshot("a1", "plain"))
    p = veo.cache_path(str(tmp_path), s, veo.cache_key(CFG, s))
    os.makedirs(os.path.dirname(p))
    open(p, "wb").write(b"x")
    full = {"entries": [{"month": "2026-12", "usd": 30.0, "key": "z", "status": "done"}]}
    rows, new, _ = veo.plan(sb(vshot("a1", "plain")), str(tmp_path), CFG, full, NOW)   # cap reached, but cached = free
    assert rows[0]["cached"] and new == 0
    other = veo.spec_of(vshot("a1", "plain", prompt="a different prompt"))
    assert veo.cache_key(CFG, other) != veo.cache_key(CFG, s)


def test_rules_seconds_resolution_and_max_per_episode(tmp_path):
    for bad in (4, 9, 10):
        with pytest.raises(veo.VeoError, match="5-8"):
            veo.spec_of(vshot("a", "x", seconds=bad))
    for ok in (5, 6, 7, 8):
        assert veo.spec_of(vshot("a", "x", seconds=ok))["seconds"] == ok
    with pytest.raises(veo.VeoError, match="720p"):
        veo.spec_of(vshot("a", "x", seconds=6, resolution="1080p"))
    five = sb(*[vshot(f"s{i}", f"n{i}", prompt=f"p{i}") for i in range(5)])
    with pytest.raises(veo.VeoError, match="2-4"):
        veo.plan(five, str(tmp_path), CFG, {"entries": []}, NOW)


def test_reserve_then_reserved_is_not_counted_twice(tmp_path):
    led = {"entries": []}
    rows, new, _ = veo.plan(sb(vshot("a1", "plain")), str(tmp_path), CFG, led, NOW)
    veo.reserve(rows, led, "011-test", NOW)
    assert led["entries"][0]["status"] == "reserved" and led["entries"][0]["usd"] == 0.56
    rows2, new2, before2 = veo.plan(sb(vshot("a1", "plain")), str(tmp_path), CFG, led, NOW)
    assert new2 == 0 and before2 == 0.56


def test_request_body_omni():
    b = veo.request_body(CFG, veo.spec_of(vshot("a", "plain", seconds=6)))
    assert b["model"] == "omni-test" and b["store"] is True and b["background"] is False
    assert b["response_format"] == {"type": "video", "aspect_ratio": "16:9", "resolution": "720p", "delivery": "uri",
                                    "duration": "6s"}
    assert "no recognisable faces" in b["input"] and "6-second" in b["input"] and "watermark" in b["input"]
    old = veo.request_body(CFG, veo.spec_of(vshot("a", "plain", seconds=6, model="old")))
    assert "duration" not in old["response_format"]


def _fake_ffmpeg(ran):
    return lambda cmd, check: ran.append(cmd) or open(cmd[-1], "wb").write(b"silent")


def test_generate_one_uri_delivery(tmp_path, monkeypatch):
    calls = []

    def fake_req(url, key, body=None, timeout=120, raw=False):
        calls.append((url, body))
        if url.endswith("/interactions"):
            return json.dumps({"id": "v1_x", "status": "completed", "usage": {"total_output_tokens": 46336},
                               "steps": [{"type": "user_input", "content": []},
                                         {"type": "model_output", "content": [
                                             {"type": "video", "mime_type": "video/mp4",
                                              "uri": "https://generativelanguage.googleapis.com/v1beta/files/abc123:download?alt=media"}]}]}).encode()
        if url.endswith("/files/abc123"):
            n = sum(1 for c in calls if c[0].endswith("/files/abc123"))
            return json.dumps({"state": "ACTIVE" if n >= 2 else "PROCESSING"}).encode()
        if url.endswith("files/abc123:download?alt=media"):
            return b"MP4"
        raise AssertionError(url)

    ran = []
    monkeypatch.setattr(veo, "_req", fake_req)
    monkeypatch.setattr(veo.subprocess, "run", _fake_ffmpeg(ran))
    out = tmp_path / "c.mp4"
    info = veo.generate_one(CFG, veo.spec_of(vshot("a", "plain")), "KEY", str(out), poll=0, sleep=lambda s: None)
    assert out.read_bytes() == b"silent" and "-an" in ran[0]            # model sound removed
    assert info == {"model_id": "omni-test", "interaction": "v1_x", "output_tokens": 46336}


def test_generate_one_inline_data_after_polling(tmp_path, monkeypatch):
    def fake_req(url, key, body=None, timeout=120, raw=False):
        if url.endswith("/interactions"):
            return json.dumps({"id": "v1_y", "status": "in_progress"}).encode()
        if url.endswith("/interactions/v1_y"):
            return json.dumps({"id": "v1_y", "status": "completed", "steps": [{"type": "model_output", "content": [
                {"type": "video", "data": base64.b64encode(b"MP4").decode()}]}]}).encode()
        raise AssertionError(url)

    ran = []
    monkeypatch.setattr(veo, "_req", fake_req)
    monkeypatch.setattr(veo.subprocess, "run", _fake_ffmpeg(ran))
    veo.generate_one(CFG, veo.spec_of(vshot("a", "plain")), "KEY", str(tmp_path / "c.mp4"), poll=0, sleep=lambda s: None)
    assert "-an" in ran[0]


def test_generate_one_blocked_answer_is_an_error(tmp_path, monkeypatch):
    monkeypatch.setattr(veo, "_req", lambda *a, **k: json.dumps({"id": "v1_z", "status": "failed", "steps": []}).encode())
    with pytest.raises(veo.VeoError, match="no video"):
        veo.generate_one(CFG, veo.spec_of(vshot("a", "plain")), "KEY", str(tmp_path / "c.mp4"), poll=0, sleep=lambda s: None)


def test_generate_without_key_is_dry_run(monkeypatch, capsys):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setattr(veo, "_req", lambda *a, **k: pytest.fail("no API call without a key"))
    assert veo.cmd_generate("unused.json", "unused") == 0
    assert "DRY RUN" in capsys.readouterr().out


def test_generate_refuses_unreserved(tmp_path, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.chdir(tmp_path)
    os.makedirs("config")
    json.dump(CFG, open("config/veo.json", "w"))
    json.dump(sb(vshot("a1", "plain")), open("sb.json", "w"))
    monkeypatch.setattr(veo, "_req", lambda *a, **k: pytest.fail("no paid request without a reservation"))
    with pytest.raises(SystemExit, match="not reserved"):
        veo.cmd_generate("sb.json", "ep")


def test_models_lists_omni(monkeypatch, capsys):
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setattr(veo, "_req", lambda *a, **k: json.dumps({"models": [
        {"name": "models/gemini-2.5-flash", "supportedGenerationMethods": ["generateContent"]},
        {"name": "models/gemini-omni-1.2-flash", "supportedGenerationMethods": []}]}).encode())
    veo.cmd_models()
    out = capsys.readouterr().out
    assert "video-generation models: 1" in out and "gemini-omni-1.2-flash" in out and "LISTED" in out
