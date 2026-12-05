"""Change ONLY the category of already uploaded videos (e.g. Education 27 -> Entertainment 24).

    python scripts/yt_category.py --category 24 [--apply] VIDEO_ID [VIDEO_ID ...]

Without --apply it is a dry run: prints what would change, changes nothing.
How: videos.list(part=snippet,status) -> videos.update(part=snippet) with the SAME snippet (title, description, tags,
languages) and only categoryId replaced. part=snippet only, so privacyStatus / publishAt (schedule) are never sent and
cannot change. After the update every video is read again and compared: title, description, tags, languages,
privacyStatus and publishAt must be exactly as before, categoryId must be the new one. Any difference -> exit 1.
Never prints tokens.
"""
import argparse
import json
import sys
import urllib.request

API = "https://www.googleapis.com/youtube/v3/videos"
# snippet fields that videos.update accepts back; everything else in the snippet is read-only
WRITABLE = ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage")
KEEP = ("title", "description", "tags", "defaultLanguage", "defaultAudioLanguage")
STATUS_KEEP = ("privacyStatus", "publishAt")


def update_body(item, category):
    """The videos.update body: same writable snippet, new categoryId. Never contains 'status'."""
    sn = item["snippet"]
    snippet = {k: sn[k] for k in WRITABLE if k in sn}
    snippet["categoryId"] = str(category)
    return {"id": item["id"], "snippet": snippet}


def compare(before, after, category):
    """List of problems between the item before and after the update (empty = OK)."""
    probs = []
    b, a = before["snippet"], after["snippet"]
    for k in KEEP:
        if b.get(k) != a.get(k):
            probs.append(f"{before['id']}: snippet.{k} changed")
    bs, as_ = before.get("status") or {}, after.get("status") or {}
    for k in STATUS_KEEP:
        if bs.get(k) != as_.get(k):
            probs.append(f"{before['id']}: status.{k} changed ({bs.get(k)!r} -> {as_.get(k)!r})")
    if str(a.get("categoryId")) != str(category):
        probs.append(f"{before['id']}: categoryId is {a.get('categoryId')}, expected {category}")
    return probs


def _call(url, tok, body=None, method="GET"):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json; charset=UTF-8"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def fetch(ids, tok):
    d = _call(f"{API}?part=snippet,status&id={','.join(ids)}", tok)
    return {it["id"]: it for it in d.get("items", [])}


def row(it):
    sn, st = it["snippet"], it.get("status") or {}
    return f"{it['id']}  cat={sn.get('categoryId')}  {st.get('privacyStatus')}  publishAt={st.get('publishAt', '-')}  {sn['title'][:60]}"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--category", default="24")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("ids", nargs="+")
    a = ap.parse_args(argv)
    ids = [i.strip() for s in a.ids for i in s.replace(",", " ").split() if i.strip()]
    sys.path.insert(0, "scripts")
    from yt_upload import token
    tok = token()
    before = fetch(ids, tok)
    missing = [i for i in ids if i not in before]
    if missing:
        sys.exit(f"not found on the channel (or no access): {missing}")
    print("BEFORE:")
    for i in ids:
        print("  " + row(before[i]))
    todo = [i for i in ids if str(before[i]["snippet"].get("categoryId")) != str(a.category)]
    print(f"to change: {len(todo)} -> category {a.category}" + ("" if a.apply else "  (dry run, nothing changed)"))
    if not a.apply or not todo:
        return 0
    for i in todo:
        _call(f"{API}?part=snippet", tok, update_body(before[i], a.category), method="PUT")
        print("  updated", i)
    import time
    for _ in range(6):  # YouTube may return the old category for a few seconds after the update
        after = fetch(ids, tok)
        if all(str(after[i]["snippet"].get("categoryId")) == str(a.category) for i in ids):
            break
        time.sleep(10)
    print("AFTER:")
    probs = []
    for i in ids:
        print("  " + row(after[i]))
        probs += compare(before[i], after[i], a.category)
    if probs:
        print("PROBLEMS:\n" + "\n".join(probs))
        return 1
    print("OK: only categoryId changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
