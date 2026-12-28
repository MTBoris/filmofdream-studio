# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1391 words compared (numbers and punctuation ignored); **43 differences** to listen to, 5 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 2:05 | Safonov | safanov | name | In the third quarter of twenty twenty-six, a team from TINRO, the Pacific branch of Rus… |
| 2:55 | Dall | dahl | name | Three hundred and twenty-six of them were Dall's porpoises. |
| 2:57 | Dall | dahl | name | A Dall's porpoise is only about two meters long. It's black, with a big white patch on … |
| 3:34 | TINRO | tinrow | name | According to TINRO, that's a record for the Sea of Okhotsk, in the whole history of obs… |
| 6:13 | Varvara | vervara | name | And these whales can travel. In twenty eleven, scientists put a satellite tag on a fema… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:17 | twelve | — |  | And they saw seven whales that nobody had spotted in this part of the sea for twelve ye… |
| 0:55 | one point six | — |  | It's big: about one point six million square kilometers. On average it's about eight hu… |
| 0:59 | eight hundred and sixty | — |  | It's big: about one point six million square kilometers. On average it's about eight hu… |
| 1:03 | three | — |  | It's big: about one point six million square kilometers. On average it's about eight hu… |
| 1:44 | twenty-two twenty-two | — |  | Where there is so much food, there are hunters. About twenty-two kinds of marine mammal… |
| 1:56 | twenty twenty-six twenty-six | — |  | In the third quarter of twenty twenty-six, a team from TINRO, the Pacific branch of Rus… |
| 2:34 | five hundred and twenty-one twenty-one | — |  | The team recorded five hundred and twenty-one marine mammals of ten different species. |
| 2:36 | ten | — |  | The team recorded five hundred and twenty-one marine mammals of ten different species. |
| 2:43 | minke | mink |  | They saw killer whales, Pacific white-sided dolphins, minke whales, four sperm whales, … |
| 2:43 | four | for |  | They saw killer whales, Pacific white-sided dolphins, minke whales, four sperm whales, … |
| 2:47 | a hundred and thirty | — |  | Among them were a hundred and thirty large whales. But the most common animal by far wa… |
| 2:51 | Three hundred and twenty-six twenty-six | — |  | Three hundred and twenty-six of them were Dall's porpoises. |
| 2:58 | two | — |  | A Dall's porpoise is only about two meters long. It's black, with a big white patch on … |
| 3:19 | fifty-five fifty-five kilometers | km |  | But it's fast. It's considered the fastest swimmer of all the small whales and dolphins… |
| 3:31 | one hundred and twelve | — |  | Now, the giants. The team counted one hundred and twelve fin whales. |
| 3:46 | twenty-five twenty-five | — |  | The fin whale is the second-largest whale on Earth, after the blue whale. It can grow t… |
| 3:48 | eighty | — |  | The fin whale is the second-largest whale on Earth, after the blue whale. It can grow t… |
| 3:51 | eighty | — |  | It can live for eighty or ninety years. And it eats up to two tons of food a day: tiny … |
| 3:51 | ninety | — |  | It can live for eighty or ninety years. And it eats up to two tons of food a day: tiny … |
| 3:59 | strained | strain |  | It can live for eighty or ninety years. And it eats up to two tons of food a day: tiny … |
| 4:20 | five hundred | — |  | These are some of the rarest whales on Earth. In total, there are probably fewer than f… |
| 4:25 | fifty | — |  | In the eastern Pacific, near Alaska, fewer than fifty are left. The western group, whic… |
| 4:58 | twelve | — |  | In twelve years of observations, the team had never recorded gray whales in this wester… |
| 5:48 | nineteen nineties | — |  | Then, in the nineteen nineties, small numbers were found feeding off the coast of Sakha… |
| 5:57 | twenty twenty | — |  | Since then, scientists have watched them every summer. By twenty twenty, there were an … |
| 5:58 | two hundred and twenty | — |  | Since then, scientists have watched them every summer. By twenty twenty, there were an … |
| 6:00 | two hundred and seventy | — |  | Since then, scientists have watched them every summer. By twenty twenty, there were an … |
| 6:04 | two thousands | — |  | Since then, scientists have watched them every summer. By twenty twenty, there were an … |
| 6:07 | twenty eleven | — |  | And these whales can travel. In twenty eleven, scientists put a satellite tag on a fema… |
| 6:20 | twenty-two twenty-two thousand | — |  | She swam from Sakhalin all the way across the Pacific to Mexico, and back. More than tw… |
| 6:22 | a hundred and seventy-two seventy-two | — |  | She swam from Sakhalin all the way across the Pacific to Mexico, and back. More than tw… |
| 7:01 | the | — |  | To learn more, the team also photographed the whales. |
| 7:01 | Fifteen | — |  | Fifteen animals were photographed well enough to be identified as individuals: by the s… |
| 7:14 | a hundred and twenty-seven twenty-seven | — |  | The laboratory's catalog now holds a hundred and twenty-seven whales known by sight. |
| 7:28 | of | — |  | The results will go to the scientific committee of the International Whaling Commission… |
| 7:31 | twenty twenty-eight twenty-eight | — |  | The results will go to the scientific committee of the International Whaling Commission… |
| 7:51 | twelve | — |  | So, which whales came back? Seven gray whales, from one of the smallest whale populatio… |
| 7:55 | hundred and twelve | — |  | So, which whales came back? Seven gray whales, from one of the smallest whale populatio… |

Not listed: 0 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
