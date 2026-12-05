import datetime
import json
import os

import pytest

import veo

CFG = {"cap_usd_per_month": 30, "default_model": "lite",
       "models": {"lite": {"id": "veo-lite", "usd_per_second": {"720p": 0.05, "1080p": 0.08}},
                  "fast": {"id": "veo-fast", "usd_per_second": {"720p": 0.10, "1080p": 0.12}}}}
NOW = datetime.datetime(2026, 12, 5, 12, tzinfo=datetime.timezone.utc)


def sb(*shots):
    return {"version": 2, "scenes": [{"scene": "a", "shots": list(shots)}]}


def vshot(i, name, prompt="green plain, 8000 BC", **v):
    return {"id": i, "type": "video", "source": f"veo:{name}", "veo": dict({"prompt": prompt, "seconds": 8}, **v), "dur": 5}


def test_config_file_has_30_dollar_cap():
    cfg = json.load(open("config/veo.json", encoding="utf-8"))
    assert cfg["cap_usd_per_month"] == 30 and cfg["default_model"] == "lite"
    assert json.load(open("data/veo_spend.json"))["entries"] is not None


def test_price_and_plan(tmp_path):
    assert veo.price(CFG, "lite", "720p", 8) == 0.40
    assert veo.price(CFG, "fast", "1080p", 8) == 0.96
    rows, new, before = veo.plan(sb(vshot("a1", "plain"), vshot("a2", "forest", seconds=6, model="fast")), str(tmp_path), CFG,
                                 {"entries": []}, NOW)
    assert [r["usd"] for r in rows] == [0.40, 0.60] and new == 1.0 and before == 0


def test_cap_refuses_before_any_request(tmp_path):
    led = {"entries": [{"month": "2026-12", "usd": 29.6, "key": "x", "status": "done"},
                       {"month": "2026-11", "usd": 25.0, "key": "y", "status": "done"}]}   # last month does not count
    veo.plan(sb(vshot("a1", "plain", seconds=6)), str(tmp_path), CFG, led, NOW)  # 29.6 + 0.30 <= 30: allowed
    with pytest.raises(veo.VeoError, match="REFUSED"):
        veo.plan(sb(vshot("a1", "plain"), vshot("a2", "b", prompt="forest")), str(tmp_path), CFG, led, NOW)
    with pytest.raises(veo.VeoError, match="already used"):
        veo.plan(sb(vshot("a1", "plain"), vshot("a2", "b")), str(tmp_path), CFG, {"entries": []}, NOW)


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
    with pytest.raises(veo.VeoError):
        veo.spec_of(vshot("a", "x", seconds=4))
    with pytest.raises(veo.VeoError, match="1080p"):
        veo.spec_of(vshot("a", "x", seconds=6, resolution="1080p"))
    five = sb(*[vshot(f"s{i}", f"n{i}", prompt=f"p{i}") for i in range(5)])
    with pytest.raises(veo.VeoError, match="2-4"):
        veo.plan(five, str(tmp_path), CFG, {"entries": []}, NOW)


def test_reserve_then_reserved_is_not_counted_twice(tmp_path):
    led = {"entries": []}
    rows, new, _ = veo.plan(sb(vshot("a1", "plain")), str(tmp_path), CFG, led, NOW)
    veo.reserve(rows, led, "011-test", NOW)
    assert led["entries"][0]["status"] == "reserved" and led["entries"][0]["usd"] == 0.40
    rows2, new2, before2 = veo.plan(sb(vshot("a1", "plain")), str(tmp_path), CFG, led, NOW)
    assert new2 == 0 and before2 == 0.40


def test_generate_one_with_fake_api(tmp_path, monkeypatch):
    calls = []

    def fake_req(url, key, body=None, timeout=120):
        calls.append((url, body))
        if url.endswith(":predictLongRunning"):
            assert body["parameters"] == {"aspectRatio": "16:9", "resolution": "720p", "durationSeconds": 8,
                                          "negativePrompt": veo.NEGATIVE}
            assert "no recognisable faces" in body["instances"][0]["prompt"]
            return json.dumps({"name": "models/veo-lite/operations/op1"}).encode()
        if url.endswith("operations/op1"):
            n = sum(1 for c in calls if c[0].endswith("op1"))
            done = n >= 2
            return json.dumps({"done": done, "response": {"generateVideoResponse": {"generatedSamples": [
                {"video": {"uri": "https://files/v.mp4"}}]}}} if done else {"done": False}).encode()
        return b"MP4"

    ran = []
    monkeypatch.setattr(veo, "_req", fake_req)
    monkeypatch.setattr(veo.subprocess, "run", lambda cmd, check: ran.append(cmd) or open(cmd[-1], "wb").write(b"silent"))
    out = tmp_path / "c.mp4"
    veo.generate_one(CFG, veo.spec_of(vshot("a", "plain")), "KEY", str(out), poll=0, sleep=lambda s: None)
    assert out.read_bytes() == b"silent" and "-an" in ran[0]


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
