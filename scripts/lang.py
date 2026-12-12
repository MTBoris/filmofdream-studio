"""Episode language: meta.json "language" ("ru" for episodes 001-017, "en" from 018 on - Boris, 2026-12-12).

Everything that depends on the language of an episode (voice, SSML language, recogniser language, YouTube language
fields, the reconstruction label, fixed words in the description and overlays) is read from here.
"""
import json, os

SETTINGS = {
    "ru": {"voice": "ru-RU-DmitryNeural", "rate": "-5%", "xml_lang": "ru-RU", "whisper": "ru", "yt": "ru",
           "recon_label": "РЕКОНСТРУКЦИЯ", "km": "км", "stress_marks": True,
           "pd_line": "Общественное достояние / CC0 (Wikimedia Commons, NASA): ",
           "commons_line": "Фото Wikimedia Commons (страница фото: commons.wikimedia.org/wiki/File: + имя файла):",
           "photo": "Фото", "video": "Видео"},
    "en": {"voice": "en-US-AndrewNeural", "rate": "-5%", "xml_lang": "en-US", "whisper": "en", "yt": "en",
           "recon_label": "RECONSTRUCTION", "km": "km", "stress_marks": False,
           "pd_line": "Public domain / CC0 (Wikimedia Commons, NASA): ",
           "commons_line": "Wikimedia Commons photos (photo page: commons.wikimedia.org/wiki/File: + file name):",
           "photo": "Photo", "video": "Video"},
}


def code_of(ep_dir):
    """Language code of an episode folder (or of a folder inside it): meta.json "language", default "ru"."""
    d = os.path.abspath(ep_dir or ".")
    for _ in range(3):
        p = os.path.join(d, "meta.json")
        if os.path.exists(p):
            try:
                return (json.load(open(p, encoding="utf-8")).get("language") or "ru").lower()
            except (ValueError, OSError):
                return "ru"
        d = os.path.dirname(d)
    return "ru"


def settings(ep_dir=None, code=None):
    c = code or code_of(ep_dir)
    if c not in SETTINGS:
        raise SystemExit(f"meta.json language {c!r} is not supported (use one of: {', '.join(SETTINGS)})")
    return dict(SETTINGS[c], code=c)
