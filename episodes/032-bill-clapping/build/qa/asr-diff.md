# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1405 words compared (numbers and punctuation ignored); **26 differences** to listen to, 4 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 2:07 | Magne | magna | name | Now, Magne Husby and Arild Husby, from Uppsala University in Sweden, have tried to answ… |
| 2:08 | Arild | arreald | name | Now, Magne Husby and Arild Husby, from Uppsala University in Sweden, have tried to answ… |
| 4:53 | Laysan | lysan | name | On the islands of the Pacific, Laysan albatrosses snap their bills during courtship. |
| 5:43 | Masayo | maseo | name | Two scientists, Masayo Soma and Chihiro Mori, studied thirty males. More than half of a… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:48 | two thousand twenty-one twenty-one | — |  | Our story starts in the far north of Norway, in Finnmark, in May of two thousand twenty… |
| 1:55 | two thousand twenty-four twenty-four | — |  | But for hooded crows, nobody had documented it before. In two thousand twenty-four, his… |
| 2:23 | two hundred and three | — |  | Then they went through all two hundred and three living families of birds, one by one. |
| 2:29 | forty-seven forty-seven | — |  | And here is the result. In forty-seven of those families, at least one species claps it… |
| 2:37 | Twenty-three Twenty-three | — |  | Twenty-three of them are songbirds, the group that includes crows and sparrows. The oth… |
| 2:44 | twenty-four twenty-four | — |  | Twenty-three of them are songbirds, the group that includes crows and sparrows. The oth… |
| 3:44 | shoebill | shubil |  | Now meet a bird that is often called the shoebill stork. |
| 3:54 | two point six | — |  | It lives only in Africa, in big wetlands. It can stand up to one and a half meters tall… |
| 5:16 | two thousand twenty-six twenty-six | — |  | In December of two thousand twenty-six, a very famous albatross came back to Midway Ato… |
| 5:25 | nineteen fifty-six fifty-six | — |  | In December of two thousand twenty-six, a very famous albatross came back to Midway Ato… |
| 5:28 | seventy-five seventy-five | — |  | She is at least seventy-five years old. And biologists have seen her with a new potenti… |
| 5:46 | thirty | — |  | Two scientists, Masayo Soma and Chihiro Mori, studied thirty males. More than half of a… |
| 5:59 | clicked | click |  | Birds raised alone, without hearing an adult, clicked too. So the clicking itself is no… |
| 6:44 | thirty-eight thirty-eight | — |  | And why do they do it? For thirty-eight families, the scientists found out when the cla… |
| 6:49 | seven | — |  | In seven families, birds clap to defend their territory against their own kind. |
| 6:51 | clap | clapped |  | In seven families, birds clap to defend their territory against their own kind. |
| 6:55 | eighteen | — |  | In eighteen, they clap to attract a mate, to talk with a partner, or between parents an… |
| 6:56 | clap | clapped |  | In eighteen, they clap to attract a mate, to talk with a partner, or between parents an… |
| 6:58 | with | — |  | In eighteen, they clap to attract a mate, to talk with a partner, or between parents an… |
| 7:03 | twenty-eight twenty-eight | — |  | But the most common reason, in twenty-eight families, is a warning. A signal aimed at p… |
| 7:22 | all | — |  | There's one more surprise. Bill clapping didn't appear just once, in some ancient ances… |
| 8:12 | and | — |  | The best clappers are big birds with long bills. Strong enough to slam it shut, and lou… |

Not listed: 3 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
