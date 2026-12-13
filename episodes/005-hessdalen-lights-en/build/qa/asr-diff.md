# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1403 words compared (numbers and punctuation ignored); **41 differences** to listen to, 7 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:31 | Hessdalen | hestalen | name | So what is glowing over the Hessdalen valley? Why have hundreds of people seen it, whil… |
| 0:58 | R ros | roros | name | Hessdalen is a small valley in central Norway, about forty kilometers, or twenty-five m… |
| 1:28 | Fifteen twenty | — | name | The lights appeared almost every night. Fifteen, twenty times a week. |
| 4:15 | Bj rn Gitle Hauge | bjorn giddlehoge | name | The leading research groups come from Østfold University College in Norway and from Ita… |
| 6:43 | Monari | manari | name | And in twenty-fourteen, the Italian engineer Jader Monari proposed what may be the most… |
| 7:00 | Hesja | hesha | name | And between them flows the river Hesja. Nearby is an abandoned mine that could be leaki… |
| 7:27 | Bj rn Samset | bjorn sam set | name | But not every physicist is convinced. The Norwegian physicist Bjørn Samset is skeptical… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:19 | nineteen-eighties nineteen-eighties | — |  | In the early nineteen-eighties, the people of this valley saw lights like this up to tw… |
| 0:23 | twenty | — |  | In the early nineteen-eighties, the people of this valley saw lights like this up to tw… |
| 0:53 | forty | — |  | Hessdalen is a small valley in central Norway, about forty kilometers, or twenty-five m… |
| 0:54 | twenty-five twenty-five | — |  | Hessdalen is a small valley in central Norway, about forty kilometers, or twenty-five m… |
| 0:59 | a hundred and forty | — |  | About a hundred and forty people live here. Almost all the houses stand along a single … |
| 1:04 | seven hundred | — |  | About a hundred and forty people live here. Almost all the houses stand along a single … |
| 1:09 | twelve | — |  | The valley itself is only about twelve kilometers long. Forest, steep slopes, a river, … |
| 1:21 | nineteen-thirties nineteen-thirties | — |  | Strange lights had been noticed here for a long time. Stories about them go back at lea… |
| 1:24 | nineteen eighty-one eighty-one | — |  | But the real wave began in December of nineteen eighty-one. |
| 2:06 | nineteen eighty-three eighty-three | — |  | In nineteen eighty-three, Norwegian and Swedish UFO researchers launched something call… |
| 2:18 | twenty-first twenty-first nineteen eighty-four eighty-four | — |  | On January twenty-first, nineteen eighty-four, a team of forty people arrived in the va… |
| 2:21 | forty | — |  | On January twenty-first, nineteen eighty-four, a team of forty people arrived in the va… |
| 2:40 | fifty-three fifty-three | — |  | During that time, they recorded fifty-three events. |
| 2:52 | forty percent | — |  | But the magnetometer told a different story. In about forty percent of cases, it picked… |
| 3:06 | thirty thousand | — |  | According to its data, one of the lights was moving north at around thirty thousand kil… |
| 3:09 | eighteen thousand | — |  | According to its data, one of the lights was moving north at around thirty thousand kil… |
| 3:44 | nineteen eighty-four eighty-four | — |  | Then came a strange twist. In the summer of nineteen eighty-four, the lights became muc… |
| 3:47 | twenty | — |  | Instead of twenty a week, there were about twenty a year. The wave faded just as sudden… |
| 3:49 | twenty | — |  | Instead of twenty a week, there were about twenty a year. The wave faded just as sudden… |
| 3:56 | nineteen ninety-eight ninety-eight | — |  | But the scientists didn't leave. In nineteen ninety-eight, an automatic measurement sta… |
| 4:08 | stfold | ostfold |  | The leading research groups come from Østfold University College in Norway and from Ita… |
| 4:18 | eighties | — |  | The leading research groups come from Østfold University College in Norway and from Ita… |
| 4:21 | nineteen ninety-seven ninety-seven | — |  | Even earlier, in nineteen ninety-seven and ninety-eight, a group of students, engineers… |
| 4:22 | ninety-eight ninety-eight | — |  | Even earlier, in nineteen ninety-seven and ninety-eight, a group of students, engineers… |
| 4:37 | two thousand four | — |  | In two thousand four, the Italian astrophysicist Massimo Teodorani noticed one more det… |
| 5:16 | five thousand | — |  | From the spectrum of the glow, researchers estimated a temperature of about five thousa… |
| 5:40 | two thousand seven | — |  | In two thousand seven, Norwegian newspapers even announced that the mystery had been so… |
| 5:51 | — | well |  | An analysis of the spectrum found oxygen, hydrogen and titanium in the glow. One idea w… |
| 6:11 | twenty-ten twenty-ten | — |  | In twenty-ten, researchers proposed something called dusty plasma. Norway has a lot of … |
| 6:40 | twenty-fourteen twenty-fourteen | — |  | And in twenty-fourteen, the Italian engineer Jader Monari proposed what may be the most… |
| 6:59 | And | in |  | And between them flows the river Hesja. Nearby is an abandoned mine that could be leaki… |
| 7:14 | Monari | minari |  | Monari and a colleague placed stones on both sides of the river. And according to them,… |
| 8:00 | cause in the valley itself in its rocks its water | — |  | And none of the serious explanations involve aliens. Every one of them looks for the ca… |
| 8:07 | Hessdalen | hestalen |  | Hessdalen is one of the very few places on Earth where a rare natural glow can be studi… |

Not listed: 1 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
