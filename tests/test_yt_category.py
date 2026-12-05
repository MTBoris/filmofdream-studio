import yt_category as yc

ITEM = {"id": "abc", "snippet": {"title": "T", "description": "D", "tags": ["a"], "categoryId": "27",
                                 "defaultLanguage": "ru", "defaultAudioLanguage": "ru", "channelId": "X",
                                 "thumbnails": {}, "publishedAt": "2026", "localized": {}},
        "status": {"privacyStatus": "private", "publishAt": "2026-12-10T10:00:00Z"}}


def test_body_keeps_snippet_and_has_no_status():
    b = yc.update_body(ITEM, 24)
    assert "status" not in b and b["id"] == "abc"
    assert b["snippet"] == {"title": "T", "description": "D", "tags": ["a"], "categoryId": "24",
                            "defaultLanguage": "ru", "defaultAudioLanguage": "ru"}
    assert ITEM["snippet"]["categoryId"] == "27"  # input untouched


def test_body_without_tags():
    it = {"id": "x", "snippet": {"title": "T", "description": "", "categoryId": "27"}}
    assert "tags" not in yc.update_body(it, "24")["snippet"]


def test_compare_ok_and_problems():
    after = {"id": "abc", "snippet": dict(ITEM["snippet"], categoryId="24"), "status": dict(ITEM["status"])}
    assert yc.compare(ITEM, after, 24) == []
    bad = {"id": "abc", "snippet": dict(ITEM["snippet"], categoryId="27", title="X"),
           "status": {"privacyStatus": "public"}}
    p = yc.compare(ITEM, bad, 24)
    assert any("title" in x for x in p) and any("privacyStatus" in x for x in p)
    assert any("publishAt" in x for x in p) and any("categoryId" in x for x in p)
