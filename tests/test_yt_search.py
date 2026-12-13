import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("yt_search", Path(__file__).parent.parent / "scripts" / "yt_search.py")
yt_search = importlib.util.module_from_spec(spec)
spec.loader.exec_module(yt_search)


def test_iso_dur():
    assert yt_search.iso_dur("PT8M5S") == "8:05"
    assert yt_search.iso_dur("PT1H2M3S") == "1:02:03"
    assert yt_search.iso_dur("PT45S") == "0:45"
    assert yt_search.iso_dur("P1DT1M") == "24:01:00"
    assert yt_search.iso_dur("") == "?"


def test_queries():
    assert yt_search.queries(" a b ; c;; ") == ["a b", "c"]
