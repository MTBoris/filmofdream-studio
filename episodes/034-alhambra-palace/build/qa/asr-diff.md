# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1446 words compared (numbers and punctuation ignored); **40 differences** to listen to, 11 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:08 | the First | i | name | Construction began in twelve thirty-eight, under Muhammad the First, the founder of the… |
| 2:24 | Alijares | elijahres | name | There were more royal estates up here. One was the palace of the Alijares, built under … |
| 2:27 | the Fifth | v | name | There were more royal estates up here. One was the palace of the Alijares, built under … |
| 2:53 | Balb s | balbis | name | The architect Leopoldo Torres Balbás excavated it for three years. He found a courtyard… |
| 3:18 | Acequia Real | asikyaril | name | The Alhambra and the Generalife got their water from a canal called the Acequia Real, t… |
| 4:11 | Alberca | albuquerque | name | The water from the wells went into a big reservoir. Today it's called the Alberca Rota,… |
| 4:23 | Alijares estate | elijah as a state | name | From here, water ran on to Dar al-Arusa, to a hilltop building known as the Silla del M… |
| 4:30 | the Fifth | v | name | One writer of that time, Ibn Zamrak, credited this water project to Muhammad the Fifth,… |
| 5:16 | Palaz n | palazan | name | It's led by Julio Navarro Palazón and Javier Valera Martínez, from the School of Arabic… |
| 5:18 | Mart nez | martinez | name | It's led by Julio Navarro Palazón and Javier Valera Martínez, from the School of Arabic… |
| 6:36 | Generalife | life | name | The layout looks a lot like two famous places: the long water courtyard of the Generali… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:13 | nineteen twenty-four twenty-four | — |  | For about a hundred years, the only clue to what was hidden there was a few pencil line… |
| 0:25 | twenty-seventh twenty-seventh | — |  | On the twenty-seventh of December, two thousand twenty-six, they announced it: these co… |
| 0:26 | two thousand twenty-six twenty-six | — |  | On the twenty-seventh of December, two thousand twenty-six, they announced it: these co… |
| 1:06 | twelve thirty-eight thirty-eight | — |  | Construction began in twelve thirty-eight, under Muhammad the First, the founder of the… |
| 1:18 | fourteen ninety-two ninety-two | — |  | For more than two and a half centuries, the Nasrid sultans ruled the kingdom of Granada… |
| 1:25 | seven hundred and forty | — |  | The whole site is about seven hundred and forty meters long. Since nineteen eighty-four… |
| 1:27 | nineteen eighty-four eighty-four | — |  | The whole site is about seven hundred and forty meters long. Since nineteen eighty-four… |
| 1:41 | thirteenth | — |  | It was most likely built in the late thirteenth century. And it was more than a palace.… |
| 1:52 | almunia | al muniyah |  | In Arabic, a place like this was called an almunia: a royal house in the countryside, w… |
| 2:03 | forty-nine forty-nine | — |  | Its most famous courtyard is named after a water channel. It's long and narrow, about f… |
| 2:05 | thirteen | — |  | Its most famous courtyard is named after a water channel. It's long and narrow, about f… |
| 2:29 | fourteenth | — |  | There were more royal estates up here. One was the palace of the Alijares, built under … |
| 2:31 | fourteen thirty-one thirty-one | — |  | In fourteen thirty-one, it was destroyed by earthquakes. |
| 2:37 | nineteen thirty-three thirty-three | — |  | Another was found almost by accident. In nineteen thirty-three, workers were planting p… |
| 3:39 | ninety-seven ninety-seven | — |  | So the Nasrid engineers built something remarkable. A tunnel about ninety-seven meters … |
| 3:54 | fifty-nine fifty-nine | — |  | From about fifty-nine meters down. That's roughly as high as a twenty-story building. |
| 3:58 | twenty-story | — |  | From about fifty-nine meters down. That's roughly as high as a twenty-story building. |
| 4:21 | and to | into |  | From here, water ran on to Dar al-Arusa, to a hilltop building known as the Silla del M… |
| 4:32 | fourteenth | — |  | One writer of that time, Ibn Zamrak, credited this water project to Muhammad the Fifth,… |
| 4:42 | nineteen twenty-four twenty-four | — |  | And now, the clue. On a plan of the area from nineteen twenty-four, someone drew a few … |
| 4:45 | in | and |  | And now, the clue. On a plan of the area from nineteen twenty-four, someone drew a few … |
| 5:09 | two thousand twenty-six twenty-six | — |  | In November two thousand twenty-six, the first dig began. |
| 5:44 | forty-one forty-one | — |  | Under the earth, the team found a long rectangular building, about forty-one meters lon… |
| 5:46 | twelve | — |  | Under the earth, the team found a long rectangular building, about forty-one meters lon… |
| 7:31 | an | and |  | The archaeologists call it a possible palace. And the idea that it was part of a royal … |
| 8:11 | sixty | — |  | How did the water get up here? Through a tunnel, a deep well, and a wheel turned by ani… |
| 8:20 | twentieth | — |  | And why was it forgotten? We don't know exactly. But over the centuries the walls fell,… |
| 8:26 | nineteen twenty-four twenty-four | — |  | All that was left was a few pencil lines from nineteen twenty-four. And they turned out… |
| 8:28 | turned | turn |  | All that was left was a few pencil lines from nineteen twenty-four. And they turned out… |

Not listed: 5 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
