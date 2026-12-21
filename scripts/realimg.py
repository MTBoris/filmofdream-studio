"""Free REAL pictures for the story: Wikimedia Commons, NASA Images, Pexels (photos and videos).

    python scripts/realimg.py search "QUERY" OUTDIR [--src commons,nasa,pexels] [--n 8]   # several queries: "q1; q2; q3"
    python scripts/realimg.py from-script EPISODE_DIR/script.md OUTDIR     # every row of the «Реальные изображения» table
    python scripts/realimg.py resolve SOURCE                                # prints url, credit, license of one source
    python scripts/realimg.py fetch-videos STORYBOARD.json STOCK_DIR        # downloads "video" shots with source pexels:video:N
    python scripts/realimg.py check "SRC1; SRC2" OUT.txt                    # pre-check chosen pictures (download, size, faces)

Sources (storyboard field "source"):
  commons:File:Name.jpg   Wikimedia Commons. ONLY Public domain, CC0, CC BY, CC BY-SA (no NC/ND, no "fair use").
                          Credit = title, author, license, link (CC BY / BY-SA require it).
  nasa:NASA_ID            NASA Image and Video Library (images-api.nasa.gov). Public domain; items with ©/copyright
                          notes in the description (third-party pictures) are refused.
  pexels:photo:ID         Pexels photo (PEXELS_API_KEY). Pexels licence, credit "Фото: NAME / Pexels" added anyway.
  pexels:video:ID         Pexels video for a "video" shot.
Filters (every source): no logos / watermarks / insignia (title, file name, categories, description), and no faces:
every downloaded picture (and 3 frames of a Pexels video) goes through the OpenCV face detector; a face -> refused,
unless the shot says "faces_ok": "<why>" (e.g. a public-domain portrait of a historical person, never a private person).
Every used source ends up in assets.json with its credit, and fill_meta.py prints it at {IMAGE_CREDITS}.
Search writes OUTDIR/realimg.json (candidates) and OUTDIR/realimg-NN.jpg (contact sheets with source + licence) for review.
Without PEXELS_API_KEY the Pexels part is skipped (and said so); Commons and NASA need no key.
"""
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sb2  # noqa: E402

UA = {"User-Agent": "FilmOfDreamStudio/1.0 (https://github.com/MTBoris/filmofdream-studio; YouTube channel tooling)"}
COMMONS_API = "https://commons.wikimedia.org/w/api.php"
NASA_API = "https://images-api.nasa.gov"
PEXELS_API = "https://api.pexels.com"
MIN_WIDTH = 1280
# licence codes from Commons extmetadata "License" (lower case). NC / ND / GFDL-only / fair use are never accepted.
FREE_PREFIXES = ("pd", "cc0", "cc-zero", "cc-by-", "cc-by-sa-", "public domain")
NONFREE_MARKS = ("-nc", "-nd", "fair use", "non-commercial", "noncommercial", "no derivatives")
LOGO_WORDS = ("logo", "logos", "watermark", "watermarked", "insignia", "emblem", "trademark", "brand", "meatball",
              "mission patch", "patch", "seal of", "coat of arms", "wordmark", "signage")
FACE_MIN = 40   # px: smaller detections on a 1920 px picture are ignored (crowds far away are caught by review, not here)


class SourceError(Exception):
    pass


# ---------------------------------------------------------------- helpers

RETRY_WAITS = (10, 30, 60)   # s: Wikimedia answers HTTP 429 "too many requests" when many files are fetched in a row (017)


def _get(url, headers=None, timeout=60):
    req = urllib.request.Request(url, headers=dict(UA, **(headers or {})))
    for wait in RETRY_WAITS + (None,):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or wait is None:
                raise
            ra = e.headers.get("Retry-After") if e.headers else None
            time.sleep(min(120, int(ra)) if ra and ra.isdigit() else wait)


def _json(url, headers=None):
    return json.loads(_get(url, headers).decode("utf-8"))


def strip_html(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


valid_source = sb2.valid_source
asset_id_of = sb2.source_asset_id


def license_ok(code, short=""):
    c = (code or "").strip().lower()
    s = (short or "").strip().lower()
    both = c + " " + s
    if any(m in both for m in NONFREE_MARKS):
        return False
    return c.startswith(FREE_PREFIXES) or s.startswith(("public domain", "cc0", "cc by")) or s == "pd"


def has_logo_words(*texts):
    t = " ".join(x or "" for x in texts).lower()
    return [w for w in LOGO_WORDS if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", t)]


# ---------------------------------------------------------------- Wikimedia Commons

def _commons_item(page):
    ii = (page.get("imageinfo") or [{}])[0]
    em = ii.get("extmetadata") or {}
    val = lambda k: strip_html((em.get(k) or {}).get("value", ""))  # noqa: E731
    title = page["title"]
    lic, short = val("License"), val("LicenseShortName")
    author = val("Artist") or val("Credit") or "unknown author"
    name = re.sub(r"\.[A-Za-z0-9]{2,5}$", "", title.split(":", 1)[1])
    page_url = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"), safe=":/()_,-.")
    return {"source": "commons:" + title, "title": name, "author": author[:120], "license": short or lic, "license_code": lic,
            "page": page_url, "url": ii.get("thumburl") or ii.get("url"), "width": ii.get("width"), "height": ii.get("height"),
            "mime": ii.get("mime", ""), "thumb": ii.get("thumburl") or ii.get("url"),
            "categories": val("Categories"), "description": val("ImageDescription")[:300],
            "credit": f"«{name}» — {author[:120]}, {short or lic}, Wikimedia Commons: {page_url}"}


def commons_check(it):
    """Reasons to refuse a Commons item (empty list = usable)."""
    why = []
    if not license_ok(it["license_code"], it["license"]):
        why.append(f"licence not allowed: {it['license'] or it['license_code'] or '?'}")
    if not it["mime"].startswith("image/"):
        why.append(f"not an image: {it['mime']}")
    if (it.get("width") or 0) < MIN_WIDTH:
        why.append(f"too small: {it.get('width')} px")
    logo = has_logo_words(it["title"], it["categories"], it["description"])
    if logo:
        why.append("logo/watermark words: " + ", ".join(logo))
    return why


def _commons_query(params):
    base = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
            "iiurlwidth": "2560", "iiextmetadatafilter": "License|LicenseShortName|Artist|Credit|Categories|ImageDescription"}
    url = COMMONS_API + "?" + urllib.parse.urlencode(dict(base, **params))
    d = _json(url)
    if "error" in d:   # e.g. a search backend hiccup: the answer has no "query" and looked like "0 candidates" (028)
        print(f"   commons API error: {str(d['error'])[:300]} - retrying in 15 s", file=sys.stderr)
        time.sleep(15)
        d = _json(url)
        if "error" in d:
            print(f"   commons API error again: {str(d['error'])[:300]}", file=sys.stderr)
    if d.get("warnings"):
        print(f"   commons API warnings: {str(d['warnings'])[:300]}", file=sys.stderr)
    return list((d.get("query") or {}).get("pages", {}).values())


def commons_search(q, n=8):
    pages = _commons_query({"generator": "search", "gsrnamespace": "6", "gsrsearch": q + " filetype:bitmap", "gsrlimit": "40"})
    pages.sort(key=lambda p: p.get("index", 0))
    out = []
    for p in pages:
        if "imageinfo" not in p:
            continue
        it = _commons_item(p)
        it["problems"] = commons_check(it)
        out.append(it)
    ok = [i for i in out if not i["problems"]]
    return ok[:n], [i for i in out if i["problems"]]


def commons_resolve(src):
    title = src.split(":", 1)[1]
    pages = _commons_query({"titles": title})
    if not pages or "imageinfo" not in pages[0]:
        raise SourceError(f"{src}: no such file on Wikimedia Commons")
    it = _commons_item(pages[0])
    why = commons_check(it)
    if why:
        raise SourceError(f"{src}: refused - " + "; ".join(why))
    return it


# ---------------------------------------------------------------- NASA

def _nasa_item(d, href=""):
    who = d.get("photographer") or d.get("secondary_creator") or d.get("center") or ""
    nid = d["nasa_id"]
    credit_who = who if who.upper().startswith("NASA") else f"NASA/{who}" if who else "NASA"
    return {"source": "nasa:" + nid, "title": d.get("title", nid), "author": credit_who, "license": "Public domain (NASA)",
            "page": f"https://images.nasa.gov/details/{urllib.parse.quote(nid)}", "thumb": href,
            "description": strip_html(d.get("description", ""))[:400], "keywords": ", ".join(d.get("keywords") or []),
            "credit": f"«{d.get('title', nid)}» — {credit_who}, public domain, NASA Image Library: https://images.nasa.gov/details/{urllib.parse.quote(nid)}"}


def nasa_check(it):
    why = []
    text = " ".join([it["title"], it["description"], it.get("keywords", "")])
    if "©" in text or re.search(r"copyright|all rights reserved|courtesy of (?!nasa)", text, flags=re.I):
        why.append("third-party copyright note in the description")
    logo = has_logo_words(it["title"], it.get("keywords", ""))
    if logo:
        why.append("logo/insignia words: " + ", ".join(logo))
    partner = re.findall(r"(?<![A-Za-z])(ESA|ESO|JAXA|CSA|NOIRLab|STScI/AURA|Hubble Heritage)(?![A-Za-z])", it["author"])
    if partner:   # partner agencies' pictures are not automatically public domain - take the Commons copy with its licence
        why.append("partner agency credit (" + ", ".join(dict.fromkeys(partner)) + "): not plain NASA public domain")
    return why


def nasa_search(q, n=8):
    d = _json(f"{NASA_API}/search?" + urllib.parse.urlencode({"q": q, "media_type": "image", "page_size": "40"}))
    out = []
    for item in d["collection"].get("items", []):
        it = _nasa_item(item["data"][0], (item.get("links") or [{}])[0].get("href", ""))
        it["problems"] = nasa_check(it)
        out.append(it)
    return [i for i in out if not i["problems"]][:n], [i for i in out if i["problems"]]


def nasa_best_file(hrefs):
    """From the asset manifest: original jpg/png first, then large; never thumbnails or tif/metadata."""
    imgs = [h for h in hrefs if re.search(r"\.(jpe?g|png)$", h, flags=re.I)]
    for tag in ("~orig", "~large", "~medium"):
        for h in imgs:
            if tag in h:
                return h.replace("http://", "https://")
    return imgs[0].replace("http://", "https://") if imgs else None


def nasa_resolve(src):
    nid = src.split(":", 1)[1]
    d = _json(f"{NASA_API}/search?" + urllib.parse.urlencode({"nasa_id": nid}))
    items = d["collection"].get("items", [])
    if not items:
        raise SourceError(f"{src}: not found in the NASA library")
    it = _nasa_item(items[0]["data"][0])
    why = nasa_check(it)
    if why:
        raise SourceError(f"{src}: refused - " + "; ".join(why))
    man = _json(f"{NASA_API}/asset/{urllib.parse.quote(nid)}")
    it["url"] = nasa_best_file([x["href"] for x in man["collection"].get("items", [])])
    if not it["url"]:
        raise SourceError(f"{src}: no jpg/png file in the NASA asset")
    return it


# ---------------------------------------------------------------- Pexels

def pexels_key():
    return os.environ.get("PEXELS_API_KEY", "").strip()


def _pexels(path):
    k = pexels_key()
    if not k:
        raise SourceError("PEXELS_API_KEY is not set: Pexels is skipped (Boris has to create the key, see docs/HANDOFF.md)")
    return _json(PEXELS_API + path, {"Authorization": k})


def _pexels_photo_item(p):
    who = p.get("photographer") or "unknown"
    return {"source": f"pexels:photo:{p['id']}", "title": p.get("alt") or f"Pexels {p['id']}", "author": who,
            "license": "Pexels License", "page": p.get("url"), "url": (p.get("src") or {}).get("original"),
            "thumb": (p.get("src") or {}).get("medium"), "width": p.get("width"), "height": p.get("height"),
            "credit": f"Фото: {who} / Pexels: {p.get('url')}"}


def best_video_file(files, min_w=1280):
    """16:9 mp4 file closest to 1920 wide (>= min_w)."""
    ok = [f for f in files if (f.get("file_type") or "").endswith("mp4") and (f.get("width") or 0) >= min_w
          and f.get("height") and abs(f["width"] / f["height"] - 16 / 9) < 0.05]
    if not ok:
        return None
    return sorted(ok, key=lambda f: (abs(f["width"] - 1920), -f["width"]))[0]


def _pexels_video_item(v):
    who = (v.get("user") or {}).get("name") or "unknown"
    f = best_video_file(v.get("video_files") or [])
    return {"source": f"pexels:video:{v['id']}", "title": v.get("url", "").rstrip("/").split("/")[-1], "author": who,
            "license": "Pexels License", "page": v.get("url"), "url": f and f["link"], "width": f and f["width"],
            "thumb": v.get("image"), "duration": v.get("duration"), "credit": f"Видео: {who} / Pexels: {v.get('url')}"}


def pexels_check(it):
    why = []
    if not it.get("url") or (it.get("width") or 0) < MIN_WIDTH:
        why.append("no 16:9 file 1280+ wide")
    logo = has_logo_words(it["title"])
    if logo:
        why.append("logo words: " + ", ".join(logo))
    return why


def pexels_search(q, n=8, video=False):
    if video:
        d = _pexels("/videos/search?" + urllib.parse.urlencode({"query": q, "orientation": "landscape", "per_page": 30}))
        items = [_pexels_video_item(v) for v in d.get("videos", [])]
    else:
        d = _pexels("/v1/search?" + urllib.parse.urlencode({"query": q, "orientation": "landscape", "per_page": 30}))
        items = [_pexels_photo_item(p) for p in d.get("photos", [])]
    for it in items:
        it["problems"] = pexels_check(it)
    return [i for i in items if not i["problems"]][:n], [i for i in items if i["problems"]]


def pexels_resolve(src):
    _, kind, pid = src.split(":")
    it = _pexels_video_item(_pexels(f"/videos/videos/{pid}")) if kind == "video" else _pexels_photo_item(_pexels(f"/v1/photos/{pid}"))
    why = pexels_check(it)
    if why:
        raise SourceError(f"{src}: refused - " + "; ".join(why))
    return it


# ---------------------------------------------------------------- common

def resolve(src):
    if not valid_source(src):
        raise SourceError(f"bad source {src!r} (use commons:File:Name.jpg, nasa:ID, pexels:photo:ID, pexels:video:ID)")
    kind = src.split(":", 1)[0]
    return {"commons": commons_resolve, "nasa": nasa_resolve, "pexels": pexels_resolve}[kind](src)


def faces(img):
    """Number of faces the OpenCV frontal + profile detectors find in a PIL image (None if OpenCV is missing)."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return None
    g = cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2GRAY)
    scale = 1280 / max(g.shape[1], 1)
    if scale < 1:
        g = cv2.resize(g, (int(g.shape[1] * scale), int(g.shape[0] * scale)))
    n = 0
    for name in ("haarcascade_frontalface_default.xml", "haarcascade_profileface.xml"):
        det = cv2.CascadeClassifier(os.path.join(getattr(cv2, "data", None) and cv2.data.haarcascades or "", name))
        if det.empty():   # OpenCV 5 ships no cascades: we pin opencv-python-headless<5
            return None
        n += len(det.detectMultiScale(g, scaleFactor=1.1, minNeighbors=6, minSize=(FACE_MIN, FACE_MIN)))
    return n


def face_problem(img, faces_ok=None):
    n = faces(img)
    if n is None:
        return "OpenCV is not installed: faces cannot be checked (pip install opencv-python-headless)"
    if n and not faces_ok:
        return f"{n} face(s) detected - refused (no faces of real private people; set \"faces_ok\": \"why\" only for a public-domain portrait of a historical person)"
    return None


def download_image(src, faces_ok=None):
    """Resolve + download + checks. Returns (PIL image, info). Raises SourceError."""
    from PIL import Image
    it = resolve(src)
    if src.startswith("pexels:video:"):
        raise SourceError(f"{src}: a video source belongs on a \"video\" shot")
    img = Image.open(io.BytesIO(_get(it["url"], timeout=180))).convert("RGB")
    if img.width < MIN_WIDTH:
        raise SourceError(f"{src}: picture is only {img.width}px wide (need {MIN_WIDTH}+)")
    fp = face_problem(img, faces_ok)
    if fp:
        raise SourceError(f"{src}: {fp}")
    return img, it


def video_frames_faces(path, faces_ok=None):
    """Checks 3 frames of a downloaded video for faces. Returns a problem string or None."""
    import subprocess
    import tempfile
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        for k, t in enumerate((0.5, 2.5, 4.5)):
            p = os.path.join(d, f"{k}.jpg")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", path, "-frames:v", "1", p], check=False)
            if os.path.exists(p):
                fp = face_problem(Image.open(p), faces_ok)
                if fp:
                    return f"frame {t}s: {fp}"
    return None


# ---------------------------------------------------------------- script.md table

def script_rows(md_text):
    """Rows of the «Реальные изображения» table in script.md: [{scene, show, query, source}]."""
    m = re.search(r"^##\s*Реальные изображения.*?$(.*?)(?=^##\s|\Z)", md_text, flags=re.M | re.S)
    if not m:
        return []
    rows = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not line.strip().startswith("|") or set(cells[0]) <= set("-: ") or cells[0].lower() in ("scene", "сцена"):
            continue
        cells += [""] * (4 - len(cells))
        rows.append({"scene": cells[0], "show": cells[1], "query": cells[2], "source": cells[3].strip("` ")})
    return rows


def reconstruction_rows(md_text):
    """Rows of the «Реконструкции» table in script.md: [{scene, prompt, seconds, why}]."""
    m = re.search(r"^##\s*Реконструкции.*?$(.*?)(?=^##\s|\Z)", md_text, flags=re.M | re.S)
    if not m:
        return []
    rows = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not line.strip().startswith("|") or set(cells[0]) <= set("-: ") or cells[0].lower() in ("scene", "сцена"):
            continue
        cells += [""] * (4 - len(cells))
        sec = re.sub(r"\D", "", cells[2]) or "8"
        rows.append({"scene": cells[0], "prompt": cells[1], "seconds": int(sec), "why": cells[3]})
    return rows


# ---------------------------------------------------------------- CLI

def search_all(q, srcs=("commons", "nasa", "pexels"), n=8):
    found, refused, notes = [], [], []
    for s in srcs:
        try:
            if s == "commons":
                ok, bad = commons_search(q, n)
            elif s == "nasa":
                ok, bad = nasa_search(q, n)
            elif s in ("pexels", "pexels-video"):
                ok, bad = pexels_search(q, n, video=(s == "pexels-video"))
            else:
                raise SourceError(f"unknown source kind {s}")
        except SourceError as e:
            notes.append(str(e))
            continue
        except Exception as e:  # one dead API must not kill the others
            notes.append(f"{s}: {type(e).__name__}: {e}")
            continue
        found += ok
        refused += bad
    return found, refused, notes


def contact_sheet(items, path, cols=4):
    from PIL import Image, ImageDraw
    W, H = 480, 270
    rows = -(-len(items) // cols) or 1
    sheet = Image.new("RGB", (cols * W, rows * (H + 44)), "black")
    dr = ImageDraw.Draw(sheet)
    for k, it in enumerate(items):
        x, y = (k % cols) * W, (k // cols) * (H + 44)
        try:
            im = Image.open(io.BytesIO(_get(it["thumb"], timeout=60))).convert("RGB")
            im.thumbnail((W, H))
            sheet.paste(im, (x + (W - im.width) // 2, y + (H - im.height) // 2))
        except Exception as e:
            dr.text((x + 10, y + 10), f"no preview: {type(e).__name__}", fill="red")
        dr.text((x + 4, y + H + 2), it["source"][:70], fill="white")
        dr.text((x + 4, y + H + 22), f"{it['license']} · {it['author']}"[:70], fill="#9fd")
    sheet.save(path, quality=82)


def cmd_search(queries, outdir, srcs, n):
    os.makedirs(outdir, exist_ok=True)
    report = {}
    for label, q in queries:
        found, refused, notes = search_all(q, srcs, n)
        report[label] = {"query": q, "candidates": found, "refused": [{"source": r["source"], "why": r["problems"]} for r in refused],
                         "notes": notes}
        print(f"== {label}: {q!r}: {len(found)} candidates, {len(refused)} refused")
        for nt in notes:
            print("   note:", nt)
        for it in found:
            print(f"   {it['source']}  [{it['license']}]  {it['author'][:40]}")
        sheet = os.path.join(outdir, f"realimg-{len(report):02d}.jpg")
        if found:
            contact_sheet(found, sheet)
    json.dump(report, open(os.path.join(outdir, "realimg.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def cmd_fetch_videos(sb_path, stock_dir):
    """Downloads every "video" shot with a pexels:video source into STOCK_DIR/<shot id>.mp4 (+ credits in videos.json)."""
    sb = sb2.load(sb_path)
    os.makedirs(stock_dir, exist_ok=True)
    out, problems = {}, []
    for sc in sb["scenes"]:
        for k, s in enumerate(sc["shots"]):
            src = s.get("source", "")
            if s.get("type") != "video" or not src.startswith("pexels:video:"):
                continue
            sid = s.get("id") or f"{sc['scene']}-{k + 1}"
            try:
                it = resolve(src)
                path = os.path.join(stock_dir, sid + ".mp4")
                open(path, "wb").write(_get(it["url"], timeout=300))
                fp = video_frames_faces(path, s.get("faces_ok"))
                if fp:
                    raise SourceError(f"{src}: {fp}")
                out[sid] = {"source": src, "page": it["page"], "credit": it["credit"]}
                print(sid, "->", it["page"])
            except (SourceError, OSError) as e:
                problems.append(f"{sid}: {e}")
    json.dump(out, open(os.path.join(stock_dir, "videos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if problems:
        sys.exit("VIDEO SOURCE PROBLEMS:\n" + "\n".join(problems))


def cmd_check(srcs, out_path):
    """Runs the same download + size + face checks as the build on each source and writes one line per source
    («OK» or the reason), so refused pictures are found before a 20-minute build. Never stops on a refusal."""
    lines = []
    for src in srcs:
        try:
            if not valid_source(src):
                raise SourceError(f"bad source {src!r}")
            img, it = download_image(src)
            lines.append(f"OK      {src}  ({img.width}x{img.height}, {it.get('license', '')})")
        except (SourceError, OSError) as e:
            lines.append(f"REFUSED {src}  -- {e}")
        print(lines[-1])
    open(out_path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return lines


def main(argv):
    if not argv:
        sys.exit(__doc__)
    srcs = ("commons", "nasa", "pexels")
    n = 8
    if "--src" in argv:
        i = argv.index("--src")
        srcs = tuple(argv[i + 1].split(","))
        argv = argv[:i] + argv[i + 2:]
    if "--n" in argv:
        i = argv.index("--n")
        n = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    cmd = argv[0]
    if cmd == "search" and len(argv) == 3:
        qs = [q.strip() for q in argv[1].split(";") if q.strip()]
        cmd_search([(q if len(qs) > 1 else "query", q) for q in qs], argv[2], srcs, n)
    elif cmd == "from-script" and len(argv) == 3:
        rows = script_rows(open(argv[1], encoding="utf-8").read())
        if not rows:
            sys.exit("script.md has no «## Реальные изображения» table (see docs/HANDOFF.md for the format)")
        todo = [(f"{r['scene']}: {r['show']}", r["query"]) for r in rows if r["query"] and not r["source"]]
        for r in rows:
            if r["source"]:
                print(f"{r['scene']}: source given: {r['source']} ({'ok format' if valid_source(r['source']) else 'BAD FORMAT'})")
        cmd_search(todo, argv[2], srcs, n)
    elif cmd == "resolve" and len(argv) == 2:
        it = resolve(argv[1])
        print(json.dumps({k: it.get(k) for k in ("source", "url", "page", "license", "author", "credit")}, ensure_ascii=False, indent=1))
    elif cmd == "fetch-videos" and len(argv) == 3:
        cmd_fetch_videos(argv[1], argv[2])
    elif cmd == "check" and len(argv) == 3:
        cmd_check([q.strip() for q in argv[1].split(";") if q.strip()], argv[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
