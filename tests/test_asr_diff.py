import asr_diff as A

NARR = """# comment
@scene hook
В тысяча девятьсот тридцать первом году траулер «Кол+инда» поднял ком торфа. //
Внутри — гарпун из оленьего рога. Д+оггер-банка рядом.
Подпишитесь на «Фильм оф Дрим».
"""


def ep(tmp_path):
    (tmp_path / "narration.txt").write_text(NARR, encoding="utf-8")
    return str(tmp_path)


def hyp(text):
    return [(A.norm(w), 1.0 + i) for i, w in enumerate(text.split())]


def test_numbers_are_ignored():
    assert A.is_number("1931") and A.is_number("1931-м") and A.is_number("тысяча") and A.is_number("девятьсот")
    assert A.is_number("тридцать") and A.is_number("первом") and A.is_number("сорока")
    assert not A.is_number("стоит") and not A.is_number("семья") and not A.is_number("двери") and not A.is_number("сторона")


def test_perfect_reading_has_no_differences(tmp_path):
    ref = A.narration_words(ep(tmp_path))
    d, n = A.align(ref, hyp("В 1931 году траулер Колинда поднял ком торфа. Внутри гарпун из оленьего рога. "
                            "Доггер банка рядом. Подпишитесь на Фильм оф Дрим."))
    assert d == [] and n > 10


def test_mangled_name_and_channel_name_are_flagged(tmp_path):
    ref = A.narration_words(ep(tmp_path))
    d, _ = A.align(ref, hyp("В 1931 году траулер Калинга поднял ком торфа. Внутри гарпун из оленьего рога. "
                            "Доггер банка рядом. Подпишитесь на фильм от дрима."))
    exp = {x["expected"]: x for x in d}
    assert exp["Колинда"]["heard"] == "калинга" and "stress" in exp["Колинда"]["flags"] and "name" in exp["Колинда"]["flags"]
    assert any("Дрим" in x["expected"] and "дрима" in x["heard"] for x in d)
    md = A.report(d, 20, "a.mp3", "small")
    assert "Колинда" in md and "not stress" in md


def test_stress_error_with_same_letters_is_not_visible(tmp_path):
    # рогá vs рóга: Whisper writes the same letters -> the check cannot see it (documented limit)
    ref = A.narration_words(ep(tmp_path))
    d, _ = A.align(ref, hyp("В 1931 году траулер Колинда поднял ком торфа. Внутри гарпун из оленьего рога. "
                            "Доггер банка рядом. Подпишитесь на Фильм оф Дрим."))
    assert not any("рога" in x["expected"] for x in d)


def test_homograph_flag(tmp_path):
    ref = A.narration_words(ep(tmp_path))
    assert "homograph" in next(f for w, _, _, f in ref if w == "рога")


def test_spelling_only_differences_are_minor(tmp_path):
    ref = A.narration_words(ep(tmp_path))
    d, _ = A.align(ref, hyp("В 1931 году траулер Колинда поднял ком торфа. Внутри горпун из оленьего рога. "
                            "Доггер банка рядом. Подпишитесь на Фильм оф Дрим."))
    assert len(d) == 1 and d[0]["minor"] and d[0]["heard"] == "горпун"
    assert "горпун" not in A.report(d, 20, "a", "small").split("Not listed")[0]
    d2, _ = A.align(ref, hyp("В 1931 году траулер Колинда поднял ком торфа. Внутри гарпун из олени врага. "
                             "Доггер банка рядом. Подпишитесь на Фильм оф Дрим."))
    assert d2 and not d2[0]["minor"]   # «олени врага» for «оленьего рога» is a real hit (рогá)


def test_single_consonant_junk_is_ignored(tmp_path):
    ref = A.narration_words(ep(tmp_path))
    d, _ = A.align(ref, hyp("В 1931 м году траулер Колинда поднял ком торфа. Внутри гарпун из оленьего рога. "
                            "Доггер банка рядом. Подпишитесь на Фильм оф Дрим."))
    assert d == []
