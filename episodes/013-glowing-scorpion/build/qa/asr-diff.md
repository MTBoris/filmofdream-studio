# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, ru. 1007 words compared (numbers and punctuation ignored); **11 differences** to listen to, 5 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:54 | Миньо | миня | name, stress | Лоа начинается у подножия вулкана М+иньо, у самой боливийской границы. Её верхнее течен… |
| 2:24 | солончака Аскотан | солончика скотан | name | И у солончака Аскотан, в двух местах на высоте от трёх тысяч семисот до четырёх тысяч с… |
| 2:44 | брахистостернус | brachistosternus | stress | Он относится к роду брахистост+ернус. В этом роду около пятидесяти видов, и вс+е они жи… |
| 3:28 | ПЛОС Уан | plos one | name | Второго декабря две тысячи двадцать шестого года вид описали в научном журнале «ПЛОС Уа… |
| 8:47 | Фильм оф Дрим | film of dream | name | И если вам нравятся такие истории, подпишитесь на «Фильм оф Дрим». Впереди ещё много от… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:07 | фонари | фонарис |  | Ночь. Пустыня Атак+ама, высота четыре километра. Учёные включают фонари с ультрафиолето… |
| 0:56 | не | — |  | Пустыня Атакама на севере Чили считается одной из самых сухих на Земле. По словам учёны… |
| 1:34 | солончака | саланчика |  | Вдоль западного края солончака больше тридцати пяти километров тянется железная дорога,… |
| 3:32 | брахистостернус аскотан | brachistosternus ascotan |  | Второго декабря две тысячи двадцать шестого года вид описали в научном журнале «ПЛОС Уа… |
| 7:06 | тень | тени |  | Гаффин предполагает, что так скорпион может почувствовать даже тень от веточки или трав… |
| 7:38 | с половиной сантиметров | см |  | Длиной они были всего около двух с половиной сантиметров. И, возможно, могли дышать и в… |

Not listed: 9 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
