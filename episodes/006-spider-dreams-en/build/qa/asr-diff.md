# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1401 words compared (numbers and punctuation ignored); **26 differences** to listen to, 9 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:55 | R ssler | rosler | name | Daniela Rössler, a German biologist, studies jumping spiders. Her fieldwork could take … |
| 1:25 | R ssler | rosseller | name | The way they twitched, Rössler said, made her think of dogs and cats dreaming. |
| 2:29 | Evarcha arcuata | a varcha arquata | name | Rössler and her colleagues took thirty four tiny spiderlings of one species, called Eva… |
| 3:16 | R ssler | rosseler | name | Single legs twitched, so did the abdomen, and even the spinnerets, the organs that rele… |
| 5:05 | R ssler | rossler | name | Then, four years later, the sequel came out. In October 2026, Rössler and her colleague… |
| 5:13 | Portia Portia | porsche porsche | name | Then, four years later, the sequel came out. In October 2026, Rössler and her colleague… |
| 6:49 | Reiter | ryder | name | For octopuses, scientists suggest two possibilities. The brain may be practicing contro… |
| 7:28 | R ssler | rossler | name | And you could compare jumping spiders with web-building spiders. Those barely use their… |
| 7:59 | R ssler | rossler | name | And Rössler has her own conclusion. If they dream, she says, you simply cannot squash a… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 2:24 | R ssler | rosseller |  | Rössler and her colleagues took thirty four tiny spiderlings of one species, called Eva… |
| 2:25 | thirty four | — |  | Rössler and her colleagues took thirty four tiny spiderlings of one species, called Eva… |
| 2:47 | seventeen | — |  | And here's what the recordings showed. About every seventeen minutes, a sleeping spider… |
| 2:59 | eleven percent | — |  | And as the night went on, these episodes got longer, by about eleven percent. |
| 3:07 | in toward | and tore |  | And the eyes weren't moving alone. During these bursts, the spiderlings curled their le… |
| 3:14 | release | released |  | Single legs twitched, so did the abdomen, and even the spinnerets, the organs that rele… |
| 3:30 | seven | — |  | The scientists also looked at adult spiders, seven to eight millimeters long. In adults… |
| 3:32 | eight | — |  | The scientists also looked at adult spiders, seven to eight millimeters long. In adults… |
| 4:12 | turned | turn |  | And here's the most striking part. How long these episodes last, and how often they com… |
| 4:18 | eighty six | — |  | In rats, one REM episode lasts eighty six seconds on average. In the spiderlings, about… |
| 4:22 | seventy seven | — |  | In rats, one REM episode lasts eighty six seconds on average. In the spiderlings, about… |
| 4:52 | keep | — |  | First, a sleeping animal is harder to wake up. Second, if you keep an animal from sleep… |
| 5:01 | four | for |  | Then, four years later, the sequel came out. In October 2026, Rössler and her colleague… |
| 5:17 | — | sometimes |  | Portia is a real trickster. It hunts other spiders. Sometimes it creeps up to someone e… |
| 5:28 | twelve | — |  | The spiders were filmed for several days and nights, each one in a small dish twelve ce… |
| 7:57 | our | — |  | Nathan Morehouse, who wasn't part of the study, put it this way: if spiders do dream, t… |
| 8:23 | the | — |  | Have you ever watched your cat or dog twitch in its sleep? What do you think they dream… |

Not listed: 1 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
