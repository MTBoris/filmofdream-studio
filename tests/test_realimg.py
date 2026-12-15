import copy
import json
import os
import subprocess
import sys

import pytest

import realimg
import sb2

COMMONS = {"query": {"pages": {
    "1": {"title": "File:Colinda harpoon.jpg", "index": 1, "imageinfo": [{
        "url": "https://upload.wikimedia.org/a.jpg", "thumburl": "https://upload.wikimedia.org/thumb/a.jpg", "width": 3000,
        "height": 2000, "mime": "image/jpeg", "extmetadata": {
            "License": {"value": "cc-by-sa-4.0"}, "LicenseShortName": {"value": "CC BY-SA 4.0"},
            "Artist": {"value": "<a href='//x'>Jane Doe</a>"}, "Categories": {"value": "Mesolithic|Harpoons"}}}]},
    "2": {"title": "File:Nc photo.jpg", "index": 2, "imageinfo": [{
        "url": "u", "width": 3000, "height": 2000, "mime": "image/jpeg", "extmetadata": {
            "License": {"value": "cc-by-nc-2.0"}, "LicenseShortName": {"value": "CC BY-NC 2.0"}}}]},
    "3": {"title": "File:Museum logo.png", "index": 3, "imageinfo": [{
        "url": "u", "width": 3000, "height": 2000, "mime": "image/png", "extmetadata": {
            "License": {"value": "pd"}, "LicenseShortName": {"value": "Public domain"}}}]},
    "4": {"title": "File:Tiny.jpg", "index": 4, "imageinfo": [{
        "url": "u", "width": 640, "height": 480, "mime": "image/jpeg", "extmetadata": {
            "License": {"value": "cc0"}, "LicenseShortName": {"value": "CC0"}}}]},
}}}


def test_license_rules():
    assert realimg.license_ok("cc-by-sa-4.0", "CC BY-SA 4.0")
    assert realimg.license_ok("cc-by-2.0")
    assert realimg.license_ok("pd", "Public domain")
    assert realimg.license_ok("cc0", "CC0")
    assert not realimg.license_ok("cc-by-nc-2.0", "CC BY-NC 2.0")
    assert not realimg.license_ok("cc-by-nd-4.0")
    assert not realimg.license_ok("", "Fair use")
    assert not realimg.license_ok("gfdl", "GFDL")


def test_logo_words_are_whole_words():
    assert realimg.has_logo_words("NASA logo") == ["logo"]
    assert realimg.has_logo_words("Apollo 11 mission patch")
    assert not realimg.has_logo_words("Logogram tablet from Ur")     # 'logogram' is not 'logo'


def test_commons_search_filters(monkeypatch):
    monkeypatch.setattr(realimg, "_json", lambda url, headers=None: COMMONS)
    ok, bad = realimg.commons_search("harpoon")
    assert [i["source"] for i in ok] == ["commons:File:Colinda harpoon.jpg"]
    it = ok[0]
    assert it["author"] == "Jane Doe" and it["license"] == "CC BY-SA 4.0"
    assert "Jane Doe" in it["credit"] and "CC BY-SA 4.0" in it["credit"] and "commons.wikimedia.org/wiki/File:Colinda_harpoon.jpg" in it["credit"]
    why = {b["source"]: " ".join(b["problems"]) for b in bad}
    assert "licence" in why["commons:File:Nc photo.jpg"]
    assert "logo" in why["commons:File:Museum logo.png"]
    assert "too small" in why["commons:File:Tiny.jpg"]


def test_commons_resolve_refuses_nonfree(monkeypatch):
    nc = {"query": {"pages": {"2": COMMONS["query"]["pages"]["2"]}}}
    monkeypatch.setattr(realimg, "_json", lambda url, headers=None: nc)
    with pytest.raises(realimg.SourceError, match="licence"):
        realimg.commons_resolve("commons:File:Nc photo.jpg")


def test_nasa_rules(monkeypatch):
    assert realimg.nasa_best_file(["http://x/a~thumb.jpg", "http://x/a~orig.jpg", "http://x/a~large.jpg", "http://x/metadata.json"]) == "https://x/a~orig.jpg"
    assert realimg.nasa_best_file(["http://x/a~orig.tif", "http://x/a~medium.jpg"]) == "https://x/a~medium.jpg"
    good = realimg._nasa_item({"nasa_id": "PIA1", "title": "Betelgeuse", "center": "JPL", "description": "Image of the star"})
    assert realimg.nasa_check(good) == [] and "public domain" in good["credit"] and "NASA/JPL" in good["credit"]
    own = realimg._nasa_item({"nasa_id": "A", "title": "Mars", "secondary_creator": "NASA/JPL-Caltech", "description": ""})
    assert own["author"] == "NASA/JPL-Caltech" and realimg.nasa_check(own) == []
    esa = realimg._nasa_item({"nasa_id": "B", "title": "Star", "secondary_creator": "ESA/Herschel/PACS", "description": ""})
    assert "partner agency" in " ".join(realimg.nasa_check(esa))
    bad = realimg._nasa_item({"nasa_id": "X", "title": "Star", "description": "Image © ESO, all rights reserved"})
    assert realimg.nasa_check(bad)
    data = {"collection": {"items": [{"data": [{"nasa_id": "PIA1", "title": "Betelgeuse", "description": "x"}],
                                      "links": [{"href": "https://images-assets.nasa.gov/image/PIA1/PIA1~thumb.jpg"}]},
                                     {"data": [{"nasa_id": "P2", "title": "Apollo insignia", "description": "x"}]}]}}
    monkeypatch.setattr(realimg, "_json", lambda url, headers=None: data)
    ok, bad = realimg.nasa_search("betelgeuse")
    assert [i["source"] for i in ok] == ["nasa:PIA1"] and bad[0]["source"] == "nasa:P2"


def test_pexels_skipped_without_key(monkeypatch):
    monkeypatch.delenv("PEXELS_API_KEY", raising=False)
    monkeypatch.setattr(realimg, "_json", lambda url, headers=None: {"query": {"pages": {}}, "collection": {"items": []}})
    found, refused, notes = realimg.search_all("x")
    assert any("PEXELS_API_KEY is not set" in n for n in notes)


def test_pexels_video_file_choice():
    files = [{"file_type": "video/mp4", "width": 3840, "height": 2160, "link": "4k"},
             {"file_type": "video/mp4", "width": 1920, "height": 1080, "link": "hd"},
             {"file_type": "video/mp4", "width": 1080, "height": 1920, "link": "vertical"},
             {"file_type": "video/mp4", "width": 960, "height": 540, "link": "sd"}]
    assert realimg.best_video_file(files)["link"] == "hd"
    assert realimg.best_video_file(files[2:]) is None


def test_script_tables():
    md = """# Script
## Факты
| a | b |
## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| hook_find | гарпун из торфа | Colinda harpoon Mesolithic | |
| dating | пыльца под микроскопом | pollen microscope | `commons:File:Pollen.jpg` |
## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| locator | Wide aerial view of a green plain with rivers where the North Sea is now, 8000 BC, no people | 8 | prehistory |
"""
    rows = realimg.script_rows(md)
    assert rows == [{"scene": "hook_find", "show": "гарпун из торфа", "query": "Colinda harpoon Mesolithic", "source": ""},
                    {"scene": "dating", "show": "пыльца под микроскопом", "query": "pollen microscope", "source": "commons:File:Pollen.jpg"}]
    rec = realimg.reconstruction_rows(md)
    assert rec[0]["scene"] == "locator" and rec[0]["seconds"] == 8 and "no people" in rec[0]["prompt"]


def test_faces_detector_on_blank_picture():
    pytest.importorskip("cv2")
    from PIL import Image
    assert realimg.faces(Image.new("RGB", (1920, 1080), "gray")) == 0
    assert realimg.face_problem(Image.new("RGB", (1920, 1080), "gray")) is None


def board():
    return {"version": 2, "scenes": [{"scene": "a", "shots": [
        {"id": "a1", "type": "external-image", "source": "commons:File:Colinda harpoon.jpg", "dur": 5, "caption": "Гарпун"},
        {"id": "a2", "type": "video", "source": "pexels:video:123", "dur": 5},
        {"id": "a3", "type": "video", "source": "veo:doggerland_plain", "veo": {"prompt": "green plain", "seconds": 8}, "dur": "rest"}]}]}


def test_storyboard_sources_validate_and_resolve():
    b = board()
    errs, _ = sb2.validate_structure(b)
    assert errs == []
    shots, _ = sb2.resolve(b, {"duration": 20.0, "scenes": [{"scene": "a", "start": 0.0}]})
    assert shots[0]["asset_id"] == "commons-colinda-harpoon"
    assert shots[2]["label"] == sb2.VEO_LABEL and "label" not in shots[1]


def test_storyboard_bad_sources():
    b = board()
    b["scenes"][0]["shots"][0]["source"] = "flickr:123"
    b["scenes"][0]["shots"][1]["source"] = "pexels:photo:1"
    b["scenes"][0]["shots"][2]["veo"] = {"prompt": "", "seconds": 4}
    errs, _ = sb2.validate_structure(copy.deepcopy(b))
    text = "\n".join(errs)
    assert "bad source" in text and "pexels:video:ID or veo:NAME" in text
    assert "veo.prompt" in text and "5-8" in text


def test_assets_uses_realimg(monkeypatch, tmp_path):
    import assets
    from PIL import Image
    sbp = tmp_path / "sb.json"
    sbp.write_text(json.dumps(board()), encoding="utf-8")
    info = {"url": "https://upload.wikimedia.org/a.jpg", "page": "https://commons.wikimedia.org/wiki/File:A.jpg",
            "credit": "«A» — Jane Doe, CC BY 4.0, Wikimedia Commons", "license": "CC BY 4.0", "author": "Jane Doe"}
    monkeypatch.setattr(realimg, "download_image", lambda src, faces_ok=None: (Image.new("RGB", (1920, 1080)), info))
    assets.main(str(tmp_path), str(sbp), str(tmp_path / "out"))
    used = json.load(open(tmp_path / "out" / "assets.json", encoding="utf-8"))
    assert used["commons-colinda-harpoon"]["credit"] == info["credit"]
    assert os.path.exists(tmp_path / "out" / "commons-colinda-harpoon.png")


def test_fill_meta_merges_credit_files(tmp_path):
    meta = {"title": "t", "description": "Видео\n{CHAPTERS}\nИзображения:\n{IMAGE_CREDITS}", "chapters": [["a", "Начало"]]}
    (tmp_path / "m.json").write_text(json.dumps(meta), encoding="utf-8")
    (tmp_path / "tl.json").write_text(json.dumps({"scenes": [{"scene": "a", "start": 0}]}))
    (tmp_path / "assets.json").write_text(json.dumps({"x": {"credit": "Фото A"}, "y": {"credit": "Фото A"}}), encoding="utf-8")
    (tmp_path / "videos.json").write_text(json.dumps({"s1": {"credit": "Видео B / Pexels"}}), encoding="utf-8")
    subprocess.run([sys.executable, "scripts/fill_meta.py", str(tmp_path / "m.json"), str(tmp_path / "tl.json"),
                    str(tmp_path / "out.json"), str(tmp_path / "assets.json"), str(tmp_path / "videos.json"),
                    str(tmp_path / "missing.json")], check=True)
    d = json.load(open(tmp_path / "out.json", encoding="utf-8"))["description"]
    assert d.count("Фото A") == 1 and "Видео B / Pexels" in d and "{IMAGE_CREDITS}" not in d


def test_check_writes_one_line_per_source(tmp_path, monkeypatch):
    from PIL import Image

    def fake_download(src, faces_ok=None):
        if "Face" in src:
            raise realimg.SourceError(f"{src}: 1 face(s) detected - refused")
        return Image.new("RGB", (2000, 1500)), {"license": "CC0"}

    monkeypatch.setattr(realimg, "download_image", fake_download)
    out = tmp_path / "check.txt"
    lines = realimg.cmd_check(["commons:File:Gorilla.jpg", "commons:File:Face.jpg", "bad"], str(out))
    assert lines[0].startswith("OK") and "2000x1500" in lines[0]
    assert lines[1].startswith("REFUSED") and "face" in lines[1]
    assert lines[2].startswith("REFUSED") and "bad source" in lines[2]
    assert out.read_text(encoding="utf-8").count("\n") == 3


def test_fill_meta_replaces_angle_brackets_in_credits(tmp_path):
    # 020: a Commons author string «José-Manuel Benito Álvarez (España) —> Locutus Borg» made YouTube refuse the description
    meta = {"title": "t", "description": "Video\n{CHAPTERS}\n{IMAGE_CREDITS}", "chapters": [["a", "Start"]]}
    (tmp_path / "m.json").write_text(json.dumps(meta), encoding="utf-8")
    (tmp_path / "tl.json").write_text(json.dumps({"scenes": [{"scene": "a", "start": 0}]}))
    (tmp_path / "assets.json").write_text(json.dumps({"x": {"credit": "«Chopper» — J. B. (España) —> Locutus Borg, CC BY-SA 2.5 <x>"}}),
                                          encoding="utf-8")
    subprocess.run([sys.executable, "scripts/fill_meta.py", str(tmp_path / "m.json"), str(tmp_path / "tl.json"),
                    str(tmp_path / "out.json"), str(tmp_path / "assets.json")], check=True)
    d = json.load(open(tmp_path / "out.json", encoding="utf-8"))["description"]
    assert "<" not in d and ">" not in d and "→ Locutus Borg" in d
