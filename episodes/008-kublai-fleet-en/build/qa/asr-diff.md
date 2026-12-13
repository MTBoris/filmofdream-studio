# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1375 words compared (numbers and punctuation ignored); **30 differences** to listen to, 2 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:19 | Tokimune | tokumyan | name | Real power in Japan belongs to the samurai of the Kamakura shogunate, led by the regent… |
| 5:41 | Three hundred eighty-four eighty-four thousand | — | name | And in 2012, this patch of seabed became the first underwater site in Japan's history t… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:50 | thirteenth | — |  | The thirteenth century. The Mongol Empire is the largest state on Earth, stretching fro… |
| 1:26 | eight | — |  | 1274. The first fleet sets out from Korea: some eight or nine hundred ships, carrying M… |
| 1:27 | nine hundred | — |  | 1274. The first fleet sets out from Korea: some eight or nine hundred ships, carrying M… |
| 2:17 | nineteen | — |  | So in 1275, along the shore of Hakata Bay, they begin a stone wall, about nineteen kilo… |
| 2:19 | twelve | — |  | So in 1275, along the shore of Hakata Bay, they begin a stone wall, about nineteen kilo… |
| 2:42 | six hundred | — |  | And the Mongols did come back. By 1281, Kublai has conquered southern China and taken o… |
| 2:45 | four thousand | — |  | By one count, up to four thousand ships. Nobody knows exactly how many men were aboard:… |
| 2:51 | one hundred thousand | — |  | By one count, up to four thousand ships. Nobody knows exactly how many men were aboard:… |
| 2:53 | one hundred forty thousand | — |  | By one count, up to four thousand ships. Nobody knows exactly how many men were aboard:… |
| 3:06 | three thousand five hundred | — |  | The fleet sailed by two routes. The Eastern Army set out from Korea. The Southern Army,… |
| 3:11 | of | — |  | The two were supposed to meet near the island of Iki. But the southern fleet was late, … |
| 3:25 | rowed | rode |  | Japanese warriors held the line. At night, they rowed out in small boats and attacked t… |
| 4:10 | thirty | — |  | But the victory cost Japan dearly. For about thirty years, the country kept its army re… |
| 4:34 | of | — |  | Centuries passed. And the fishermen of Takashima kept pulling strange things out of the… |
| 5:17 | wood | what |  | And then came the slow work by hand. Divers checked every one of them. Professor Ikeda … |
| 5:21 | twenty-seven twenty-seven | — |  | In 2011, they found the first ship. About twenty-seven meters long, lying some twenty t… |
| 5:24 | twenty | — |  | In 2011, they found the first ship. About twenty-seven meters long, lying some twenty t… |
| 5:25 | twenty-five twenty-five | — |  | In 2011, they found the first ship. About twenty-seven meters long, lying some twenty t… |
| 5:31 | twenty | — |  | In 2015, a second one, about twenty meters long. |
| 6:01 | thirty-six thirty-six | — |  | And then there are the anchors. Divers have raised thirty-six stone anchor weights. The… |
| 6:06 | one hundred seventy | — |  | And then there are the anchors. Divers have raised thirty-six stone anchor weights. The… |
| 6:08 | three hundred seventy-five seventy-five | — |  | And then there are the anchors. Divers have raised thirty-six stone anchor weights. The… |
| 7:09 | khan | con |  | Historians add one more thing. The Mongols were great warriors on land, but they knew v… |
| 7:17 | thirty | — |  | It is estimated to be around thirty meters long, about a hundred feet, with living quar… |
| 7:19 | a hundred | — |  | It is estimated to be around thirty meters long, about a hundred feet, with living quar… |
| 7:31 | twenty-nine twenty-nine | — |  | And in November 2026, Japanese newspapers reported that this ship held those very five … |
| 7:34 | koppai | kapai |  | The game is called koppai. It came from China, and it is thought to be an ancestor of m… |
| 8:25 | seven hundred | — |  | And its ships still lie on the seabed. Researchers even hope to raise one of them somed… |

Not listed: 3 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
