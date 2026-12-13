"""Listen to the narration with speech recognition and list words that came out different from narration.txt.

    python scripts/asr_diff.py AUDIO EPISODE_DIR OUT.md [--model small|medium] [--json OUT.json]

faster-whisper (free, runs on the CI CPU, int8), language ru, word time stamps. The recognised words are aligned with the
words of narration.txt (stress marks "+", "//", "@scene", punctuation and numbers ignored: Whisper writes "1931" where the
text says «тысяча девятьсот тридцать первом»). The report lists every place where the recognised text differs:
time, expected words, heard words, the sentence. Names (capitalised words), words with "+" stress marks and
homographs (voices/homographs.json) are listed first, because there a wrong reading is most likely.

LIMIT: recognition gives text, not stress. A word read with the wrong stress but the same letters (рóга / рогá)
usually comes back spelled the same and is NOT caught; a mangled name or a wrong word form is. Not a build stopper:
the report lies next to the frame sheets (build/qa/asr-diff.md) for the reviewer.
"""
import difflib
import json
import os
import re
import sys

_ORD = (r"(перв|втор|трет|четверт|пят|шест|седьм|восьм|девят|десят|одиннадцат|двенадцат|тринадцат|четырнадцат|пятнадцат|"
        r"шестнадцат|семнадцат|восемнадцат|девятнадцат|двадцат|тридцат|сороков|пятидесят|шестидесят|семидесят|восьмидесят|"
        r"девяност|сот|двухсот|трехсот|четырехсот|пятисот|шестисот|семисот|восьмисот|девятисот|тысячн|миллионн)"
        r"(ый|ой|ая|ое|ые|ого|ому|ым|ом|ую|ых|ыми|ий|ья|ье|ьи|ьего|ьему|ьим|ьем|ью|ьих)")
NUM_RE = re.compile(
    r"(ноль|нуля|один|одна|одно|одного|одной|одному|одним|одном|два|две|двух|двум|двумя|три|трех|трем|тремя|четыре|четырех|"
    r"четырем|четырьмя|пять|пяти|пятью|шесть|шести|шестью|семь|семи|семью|восемь|восьми|восемью|девять|девяти|девятью|"
    r"десять|десяти|десятью|"
    r"(одиннадцат|двенадцат|тринадцат|четырнадцат|пятнадцат|шестнадцат|семнадцат|восемнадцат|девятнадцат|двадцат|тридцат)(ь|и|ью)|"
    r"сорок|сорока|пятьдесят|пятидесяти|шестьдесят|шестидесяти|семьдесят|семидесяти|восемьдесят|восьмидесяти|девяносто|девяноста|"
    r"сто|ста|сотни|сотен|сотня|двести|двухсот|триста|трехсот|четыреста|четырехсот|пятьсот|пятисот|шестьсот|шестисот|"
    r"семьсот|семисот|восемьсот|восьмисот|девятьсот|девятисот|тысяч\w*|миллион\w*|миллиард\w*|полтора|полторы|полутора|"
    + _ORD + r")")


def norm(w):
    w = w.lower().replace("ё", "е").replace("+", "")
    return re.sub(r"[^0-9a-zа-я-]", "", w).strip("-")


FINAL_DEVOICE = str.maketrans({"б": "п", "в": "ф", "г": "к", "д": "т", "ж": "ш", "з": "с"})


def sound_key(text):
    """Rough 'how it sounds' key, so that spelling noise of the recogniser (горпун/гарпун, сентябр/сентябрь,
    докгерлент/доггерленд) is not reported: о->а, е/я/э->и, ь/ъ dropped, double letters single, voiced->voiceless before
    a voiceless consonant and at the end, spaces ignored."""
    t = text.lower().replace("ё", "е").replace(" ", "").replace("-", "")
    t = t.translate(str.maketrans({"о": "а", "е": "и", "я": "и", "э": "и", "ы": "и", "ь": None, "ъ": None, "й": "и"}))
    t = re.sub(r"[бвгджз](?=[пфктшсхцчщ]|$)", lambda m: m.group(0).translate(FINAL_DEVOICE), t)
    t = re.sub(r"(.)\1+", r"\1", t)
    return t.replace("тс", "ц").replace("дс", "ц")


def is_number(w):
    """Digits (1931, 1931-м, 36%) or a Russian numeral word (тысяча, девятьсот, тридцать, первом...)."""
    return bool(re.match(r"[0-9]", w)) or bool(NUM_RE.fullmatch(w))


def narration_words(ep_dir):
    """[(norm word, original word, line, flags)] from narration.txt, in order. flags: name / stress / homograph."""
    try:
        hom = {norm(w) for w in json.load(open("voices/homographs.json", encoding="utf-8"))["words"]}
    except (OSError, ValueError, KeyError):
        hom = set()
    out = []
    for raw in open(os.path.join(ep_dir, "narration.txt"), encoding="utf-8"):
        s = raw.strip()
        if not s or s.startswith(("#", "@scene")):
            continue
        line = s.rstrip("/").strip()
        for k, tok in enumerate(re.findall(r"[0-9A-Za-zА-Яа-яЁё+]+(?:-[0-9A-Za-zА-Яа-яЁё+]+)*", line)):
            n = norm(tok)
            if not n:
                continue
            plain = tok.replace("+", "")
            flags = set()
            if plain[:1].isupper() and k > 0:
                flags.add("name")
            if "+" in tok:
                flags.add("stress")
            if n in hom:
                flags.add("homograph")
            out.append((n, plain, line, flags))
    return out


def split_hyphens(words):
    """Hyphenated words are compared part by part: доггер-банка == доггер банка."""
    return [(p,) + tuple(w[1:]) for w in words for p in w[0].split("-") if p]


def align(ref, hyp):
    """ref: [(norm, orig, line, flags)], hyp: [(norm, start)]. Numbers dropped on both sides.
    Returns a list of differences {"t", "expected", "heard", "line", "flags"}."""
    ref = [r for r in split_hyphens(ref) if not is_number(r[0])]
    junk = re.compile(r"[б-джзй-нп-тф-щ]")   # a lone consonant (e.g. "м" left from "10-м"), except the words в / с / к
    hyp = [h for h in split_hyphens(hyp) if not is_number(h[0]) and (h[0] in ("в", "с", "к") or not junk.fullmatch(h[0]))]
    a, b = [r[0] for r in ref], [h[0] for h in hyp]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    diffs = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        exp, heard = ref[i1:i2], hyp[j1:j2]
        minor = sound_key(" ".join(x[0] for x in exp)) == sound_key(" ".join(x[0] for x in heard))
        t = heard[0][1] if heard else (hyp[j1 - 1][1] if j1 > 0 and hyp else 0.0)
        line = exp[0][2] if exp else (ref[i1 - 1][2] if i1 > 0 else "")
        flags = sorted(set().union(*[x[3] for x in exp])) if exp else []
        diffs.append({"t": round(float(t), 1), "op": op, "expected": " ".join(x[1] for x in exp),
                      "heard": " ".join(x[0] for x in heard), "line": line, "flags": flags, "minor": minor})
    return diffs, len(a)


def transcribe(audio, model="small", language="ru"):
    from faster_whisper import WhisperModel
    m = WhisperModel(model, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language=language, word_timestamps=True, beam_size=5, vad_filter=False,
                           condition_on_previous_text=False)
    words = []
    for s in segs:
        for w in s.words or []:
            for tok in re.findall(r"[0-9A-Za-zА-Яа-яЁё]+(?:-[0-9A-Za-zА-Яа-яЁё]+)*", w.word):
                n = norm(tok)
                if n:
                    words.append((n, w.start))
    return words


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def report(diffs, nref, audio, model, language="ru"):
    minor = [d for d in diffs if d.get("minor")]
    diffs = [d for d in diffs if not d.get("minor")]
    pri = [d for d in diffs if d["flags"]]
    rest = [d for d in diffs if not d["flags"]]
    L = ["# ASR check: what the recogniser heard vs narration.txt", "",
         f"Audio `{audio}`, faster-whisper `{model}`, {language}. {nref} words compared (numbers and punctuation ignored); "
         f"**{len(diffs)} differences** to listen to, {len(pri)} of them in names / stress-marked words / homographs.", "",
         "Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. "
         "A difference is a place to LISTEN to, not always an error (Whisper also mishears).", ""]

    def table(rows):
        out = ["| time | expected | heard | flags | sentence |", "|---|---|---|---|---|"]
        for d in rows:
            line = d["line"] if len(d["line"]) <= 90 else d["line"][:87] + "…"
            out.append(f"| {mmss(d['t'])} | {d['expected'] or '—'} | {d['heard'] or '—'} | {', '.join(d['flags'])} | {line.replace('|', '/')} |")
        return out

    L += ["## Names, stress-marked words, homographs", ""] + (table(pri) if pri else ["none"]) + [""]
    L += ["## Other differences", ""] + (table(rest) if rest else ["none"]) + [""]
    L += [f"Not listed: {len(minor)} places where only the recogniser's spelling differs but the sound is the same "
          "(гарпун/горпун, доггер-банка/доггер банка) - see the json.", ""]
    return "\n".join(L)


def main(argv):
    model, js = "small", None
    if "--model" in argv:
        i = argv.index("--model")
        model = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if "--json" in argv:
        i = argv.index("--json")
        js = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 3:
        sys.exit(__doc__)
    audio, ep, out = argv
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lang
    hyp = transcribe(audio, model, lang.settings(ep)["whisper"])
    diffs, nref = align(narration_words(ep), hyp)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    open(out, "w", encoding="utf-8").write(report(diffs, nref, audio, model, lang.settings(ep)["whisper"]))
    if js:
        json.dump({"heard": [w for w, _ in hyp], "diffs": diffs}, open(js, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    real = [d for d in diffs if not d["minor"]]
    print(f"{len(real)} differences ({sum(1 for d in real if d['flags'])} flagged, {len(diffs) - len(real)} spelling-only) -> {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
