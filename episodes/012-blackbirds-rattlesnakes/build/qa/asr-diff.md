# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, ru. 1000 words compared (numbers and punctuation ignored); **8 differences** to listen to, 4 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:38 | Фильм оф Дрим | film of dream | name | Если вам нравятся загадки природы, на которые у науки пока нет простого ответа, — подпи… |
| 1:20 | конк-ла-ри конк-ла-ри конк-ла-ри | conclari | stress | Весной самцы прилетают на места гнездования первыми, иногда на месяц раньше самок. И ср… |
| 3:25 | Behavioral | behavioural | name | Результаты вышли летом две тысячи двадцать шестого года в научном журнале Behavioral Ec… |
| 8:38 | Фильм оф Дрим | film of dream | name | Подпишитесь на «Фильм оф Дрим», чтобы первыми узнавать о загадках природы, о которых ещ… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 2:57 | — | xix |  | Гремучие змеи — коренные жители этих мест. Но в девятнадцатом веке на западе от Каскадн… |
| 4:42 | хвостом | фостом |  | И у неё есть хитрость. Если её напугать, она сворачивается кольцом, шипит, сплющивает г… |
| 6:00 | Лоусон | лоусен |  | Лоусон честно говорит: учёные пока не знают. Может быть, птицы узнают опасность. А може… |
| 8:17 | гремучка | гримочка |  | Может быть, птицы как-то распознают опасность. А может быть, их останавливают сами черт… |

Not listed: 33 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
