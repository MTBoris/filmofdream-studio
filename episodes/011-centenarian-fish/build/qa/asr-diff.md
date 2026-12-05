# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, ru. 882 words compared (numbers and punctuation ignored); **11 differences** to listen to, 7 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:28 | быстрой реки | быстрый рек | homograph, stress | Тихие пруды и озёра — не для него. Это рыба быстрой рек+и. |
| 1:43 | Ихтиолог Алек Лакманн | их теолог олег лакман | name, stress | Ихтиолог Алек Л+акманн из Университета Миннесоты в Д+улуте, биолог Л+юк Х+олмквист из с… |
| 1:45 | Миннесоты | миннесота | name | Ихтиолог Алек Л+акманн из Университета Миннесоты в Д+улуте, биолог Л+юк Х+олмквист из с… |
| 4:02 | Biology | biologi | name | Результат опубликовали в ноябре две тысячи двадцать шестого года в научном журнале Comm… |
| 4:52 | большеротого буффало | больширотового бухфала | stress | Это не первое такое открытие. В две тысячи девятнадцатом году тот же Лакманн изучал дру… |
| 7:23 | реки | рек | homograph, stress | Эта рыба видела, как менялся мир вокруг её рек+и. Но сейчас ей нужно другое: чтобы рядо… |
| 7:40 | Фильм оф Дрим | film of dream | name | Подпишитесь на «Фильм оф Дрим», чтобы первыми узнавать о новых открытиях, о которых ещё… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:49 | дичи | дичь |  | Ихтиолог Алек Л+акманн из Университета Миннесоты в Д+улуте, биолог Л+юк Х+олмквист из с… |
| 3:46 | оказаться | казаться |  | Значит, можно проверить: если рыбе действительно больше ста лет, метка шестидесятых дол… |
| 4:07 | процентов | — |  | Циклептус в Монтане живёт до ста тридцати лет. А больше шестидесяти процентов изученных… |
| 4:55 | буффало | бухфала |  | Считалось, что буффало живёт до двадцати шести лет. Но самой старой рыбе, самке из Минн… |

Not listed: 20 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
