"""YouTube topic check: search.list + videos.list (duration) for ';'-separated queries.

Free (YouTube Data API quota: 100 units per query + 1 per videos.list). Prints one line per video:
duration, published date, audio/default language, views, channel, title, id. Used before each script to
record «Почему эта тема» (is there a long English video on the topic?).
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://www.googleapis.com/youtube/v3/"


def token():
    data = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }).encode()
    with urllib.request.urlopen("https://oauth2.googleapis.com/token", data) as r:
        return json.load(r)["access_token"]


def get(path, params, tok):
    req = urllib.request.Request(API + path + "?" + urllib.parse.urlencode(params),
                                 headers={"Authorization": "Bearer " + tok})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def iso_dur(s):
    """ISO 8601 duration (PT1H2M3S) -> 'h:mm:ss' / 'm:ss'."""
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m:
        return "?"
    d, h, mi, se = (int(x or 0) for x in m.groups())
    h += 24 * d
    return f"{h}:{mi:02d}:{se:02d}" if h else f"{mi}:{se:02d}"


def queries(raw):
    return [q.strip() for q in raw.split(";") if q.strip()]


def main():
    qs = queries(os.environ.get("QUERIES", "") or " ".join(sys.argv[1:]))
    n = int(os.environ.get("MAX_RESULTS", "15") or 15)
    tok = token()
    for q in qs:
        print(f"\n=== {q}")
        res = get("search", {"part": "snippet", "q": q, "type": "video", "maxResults": n}, tok)
        ids = [it["id"]["videoId"] for it in res.get("items", [])]
        if not ids:
            print("  (no results)")
            continue
        vids = get("videos", {"part": "snippet,contentDetails,statistics", "id": ",".join(ids)}, tok)
        for v in vids.get("items", []):
            sn = v["snippet"]
            lang = sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "-"
            print(f"  {iso_dur(v['contentDetails'].get('duration')):>8}  {sn['publishedAt'][:10]}  {lang:6}"
                  f"  {v.get('statistics', {}).get('viewCount', '?'):>9} views  {sn['channelTitle'][:28]:28}"
                  f"  {sn['title'][:90]}  https://youtu.be/{v['id']}")


if __name__ == "__main__":
    main()
