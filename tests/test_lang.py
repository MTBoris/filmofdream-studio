import json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import lang  # noqa: E402


def test_default_is_russian(tmp_path):
    assert lang.code_of(str(tmp_path)) == "ru"
    st = lang.settings(str(tmp_path))
    assert st["voice"] == "ru-RU-DmitryNeural" and st["recon_label"] == "РЕКОНСТРУКЦИЯ" and st["stress_marks"]


def test_english_episode(tmp_path):
    (tmp_path / "meta.json").write_text(json.dumps({"language": "en"}))
    st = lang.settings(str(tmp_path))
    assert st["voice"].startswith("en-US") and st["whisper"] == "en" and st["yt"] == "en"
    assert st["recon_label"] == "RECONSTRUCTION" and not st["stress_marks"]
    sub = tmp_path / "build"; sub.mkdir()
    assert lang.code_of(str(sub)) == "en"   # a folder inside the episode finds the episode's meta.json


def test_existing_episodes_stay_russian():
    root = os.path.join(os.path.dirname(__file__), "..", "episodes")
    for d in sorted(os.listdir(root)):
        if d[:3].isdigit() and int(d[:3]) <= 17 and not d.endswith("-en"):   # NNN-name-en = English remake
            assert lang.code_of(os.path.join(root, d)) == "ru", d


def test_narration_language_switch(tmp_path, tmp_path_factory, monkeypatch):
    import narrate_azure as na
    monkeypatch.delenv("VOICE", raising=False); monkeypatch.delenv("RATE", raising=False)
    (tmp_path / "meta.json").write_text(json.dumps({"language": "en"}))
    st = na.use_language(str(tmp_path))
    assert na.VOICE == "en-US-AndrewNeural" and 'xml:lang="en-US"' in na.build_ssml("Hello.") and not st["stress_marks"]
    na.use_language(str(tmp_path_factory.mktemp("ru_ep")))
    assert na.VOICE == "ru-RU-DmitryNeural" and 'xml:lang="ru-RU"' in na.build_ssml("Привет.")


def test_english_remakes_are_english():
    root = os.path.join(os.path.dirname(__file__), "..", "episodes")
    for d in sorted(os.listdir(root)):
        if d.endswith("-en"):
            assert lang.code_of(os.path.join(root, d)) == "en", d
