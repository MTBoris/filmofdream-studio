from PIL import Image

import thumbnail


def test_thumbnail_is_1280x720_with_white_bird_and_title(tmp_path):
    src = tmp_path / "bg.png"
    Image.new("RGB", (1920, 1080), (200, 70, 40)).save(src)
    out = tmp_path / "t.jpg"
    thumbnail.make({"text": ["ПТИЦЫ", "ИЗ КАМНЯ?"], "bird": "left"}, str(src), str(out))
    im = Image.open(out)
    assert im.size == (1280, 720)
    left = im.crop((100, 300, 500, 500)).convert("L")
    assert max(left.getdata()) > 230   # the white bird is on the left


def test_map_thumbnail_draws_palaeo_land_and_title_on_the_left(tmp_path):
    src = tmp_path / "bg.png"
    Image.new("RGB", (1920, 1080), (70, 90, 105)).save(src)
    out = tmp_path / "t.jpg"
    spec = {"map": {"center": [54.1, 4.2], "span_km": 1000, "paleo": {"grid": "north_sea", "sea_level": -45}, "land_grid": "north_sea"},
            "bird": None, "side": "left", "text": ["СТРАНА", "ПОД", "МОРЕМ"]}
    thumbnail.make(spec, str(src), str(out))
    im = Image.open(out).convert("RGB")
    assert im.size == (1280, 720)
    r, g, b = im.getpixel((900, 300))        # former land (Doggerland) in the warm accent colour
    assert r > b + 40
