import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import render3  # noqa: E402
import sb2  # noqa: E402


def test_kenburns_focus_y_default_centre_and_top():
    assert "crop=3840:2160:(iw-3840)/2:(ih-2160)*0.500," in render3.kenburns_filter("push-in", 100)
    assert "(ih-2160)*0.150," in render3.kenburns_filter("pan-left", 100, 0.15)
    assert "(ih-2160)*0.000," in render3.kenburns_filter("none", 100, -3)


def test_focus_y_validated():
    sb = {"version": 2, "scenes": [{"scene": "a", "shots": [
        {"id": "a-01", "type": "external-image", "source": "commons:File:X.jpg", "dur": "rest", "focus_y": 2}]}]}
    errs, _ = sb2.validate_structure(sb)
    assert any("focus_y" in e for e in errs)
