"""Fill {CHAPTERS} (and image credits) in meta.json from the build.
python scripts/fill_meta.py META TIMELINE OUT [ASSETS_JSON [MORE_CREDITS_JSON ...]]

ASSETS_JSON (from scripts/assets.py): the credit of every external image is printed into the description,
at {IMAGE_CREDITS} if the description has it, else at the end. MORE_CREDITS_JSON: other {id: {"credit": ...}} files
(stock/videos.json of Pexels videos); missing files are skipped.
"""
import os
import json
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lang  # noqa: E402

TXT = lang.SETTINGS["ru"]   # replaced below by the language of the meta.json being filled

LIMIT = 4900   # YouTube's limit is 5000 characters; keep a margin


def is_free(lic):
    lic = (lic or "").lower()
    return "public domain" in lic or lic.startswith("cc0") or lic == "pd"


def short_credit(a):
    """Tightest attribution line that still names author, licence and the file page (the file name in the link is the title):
    'Author, CC BY-SA 4.0 — commons.wikimedia.org/wiki/File:X.jpg'. Used only when the description is still too long."""
    page = (a.get("page") or "").replace("https://", "").replace("http://", "")
    who = (a.get("author") or "").replace("( talk · contribs )", "").replace("(talk · contribs)", "").strip(" ,")
    if not page or not who or not a.get("license"):
        return a["credit"]
    return f"{who}, {a['license']} — {page}"


def compact_credits(items, tight=False):
    """Attribution licences (CC BY / CC BY-SA) keep their full line (author, licence, link); public-domain and CC0 pictures,
    which need no attribution, are listed in one short line (title, author) instead of one line with a link each.
    tight=True: attribution lines in the short form of short_credit() (episode 012: 15 CC BY/BY-SA photos)."""
    full, free = [], []
    for a in items:
        if not a.get("credit"):
            continue
        if is_free(a.get("license")):
            name = a["credit"].split("» — ")[0].lstrip("«")
            who = (a.get("author") or "").split(",")[0].strip()
            who = "" if who.lower().startswith("unknown") else who
            free.append(f"{name} ({who})" if who else name)
        else:
            full.append(short_credit(a) if tight else a["credit"])
    out = list(dict.fromkeys(full))
    if free:
        out.append(TXT["pd_line"] + "; ".join(dict.fromkeys(free)) + ".")
    return "\n".join(out)


def grouped_credits(items):
    """Tightest form (episode 013: 37 photos, 16 by one author): one line per author + licence with the Commons file names
    of their pictures ('Diego Delso, CC BY-SA 4.0: A.jpg; B.jpg'), under one header that says where the files live.
    Still author + licence + title/source for every picture. Non-Commons attribution credits keep their own line."""
    groups, other, free = {}, [], []
    for a in items:
        if not a.get("credit"):
            continue
        if is_free(a.get("license")):
            name = a["credit"].split("» — ")[0].lstrip("«")
            who = (a.get("author") or "").split(",")[0].strip()
            who = "" if who.lower().startswith("unknown") else who
            free.append(f"{name} ({who})" if who else name)
            continue
        page = a.get("page") or ""
        who = (a.get("author") or "").replace("( talk · contribs )", "").replace("(talk · contribs)", "").strip(" ,")
        if "commons.wikimedia.org/wiki/File:" not in page or not who or not a.get("license"):
            other.append(a["credit"])
            continue
        name = urllib.parse.unquote(page.split("/wiki/File:", 1)[1])
        groups.setdefault((who, a["license"]), []).append(name)
    out = []
    if groups:
        out.append(TXT["commons_line"])
        out += [f"{w}, {lic}: " + "; ".join(dict.fromkeys(names)) for (w, lic), names in groups.items()]
    out += list(dict.fromkeys(other))
    if free:
        out.append(TXT["pd_line"] + "; ".join(dict.fromkeys(free)) + ".")
    return "\n".join(out)


m = json.load(open(sys.argv[1], encoding="utf-8"))
TXT = lang.settings(code=(m.get("language") or "ru").lower())
tl = json.load(open(sys.argv[2]))
starts = {s["scene"]: s["start"] for s in tl["scenes"]}
rows = []
for i, (scene, title) in enumerate(m.get("chapters", [])):
    t = 0 if i == 0 else starts[scene]
    rows.append(f"{int(t // 60):02d}:{int(t % 60):02d} {title}")
m["description"] = m["description"].replace("{CHAPTERS}", "\n".join(rows))
if len(sys.argv) > 4:
    assets = {}
    for k, path in enumerate(sys.argv[4:]):
        if os.path.exists(path):
            assets.update({f"{k}:{i}": v for i, v in json.load(open(path, encoding="utf-8")).items()})
    for a in assets.values():   # authors' own Commons text may hold «—>» etc.; YouTube refuses < and > (020: «… (España) —> Locutus Borg»)
        for key in ("credit", "author", "title"):
            if isinstance(a.get(key), str):
                a[key] = a[key].replace("—>", "→").replace("->", "→").replace("<-", "←").replace("<", "‹").replace(">", "›")
    credits = list(dict.fromkeys(a["credit"] for a in assets.values() if a.get("credit")))
    block = "\n".join(credits)
    base = len(m["description"].replace("{IMAGE_CREDITS}", ""))
    if base + len(block) > LIMIT:   # YouTube refuses descriptions over 5000 characters (episode 011: 24 photos)
        block = compact_credits(assets.values())
    if base + len(block) > LIMIT:
        block = compact_credits(assets.values(), tight=True)
    if base + len(block) > LIMIT:
        block = grouped_credits(assets.values())
    if "{IMAGE_CREDITS}" in m["description"]:
        m["description"] = m["description"].replace("{IMAGE_CREDITS}", block)
    elif block:
        m["description"] = m["description"].rstrip() + "\n\n" + block
else:
    m["description"] = m["description"].replace("{IMAGE_CREDITS}", "")
if "<" in m["description"] or ">" in m["description"]:   # YouTube refuses them: HTTP 400 invalidDescription (013, 2026-12-08)
    sys.exit("description contains < or >: YouTube refuses such descriptions (invalidDescription)")
if len(m["description"]) > 5000:
    sys.exit(f"description is {len(m['description'])} characters, YouTube allows 5000: shorten meta.json")
json.dump(m, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n".join(rows))
