# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1340 words compared (numbers and punctuation ignored); **29 differences** to listen to, 4 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 2:23 | B la Julesz | bela gilesh | name | More than a century later, around nineteen fifty-six, at Bell Labs in America, a scient… |
| 5:13 | Taichiro | takeru | name | At Kyoto University, a third-year student named Taichiro Oda wanted to know. He was cur… |
| 5:22 | Satoh | sato | name | He went to Shun Satoh, an assistant professor at the university's Hakubi Center, who st… |
| 6:29 | Eighteen | — | name | With the prism goggles, they tried seventy-two times, and missed thirteen times. Eighte… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:46 | twelve | — |  | It comes from the rivers and streams of Central America, and grows to about twelve cent… |
| 0:50 | grey-blue | gray |  | Its body is grey-blue, with eight or nine black stripes across it. That is where the na… |
| 1:01 | Convict | convicts |  | Convict cichlids are tough and bold. A breeding pair defends its territory, biting and … |
| 1:34 | six | — |  | Your eyes are about six and a half centimeters apart, so each one sees the world from a… |
| 1:52 | nineteenth | — |  | In the nineteenth century, an English scientist, Charles Wheatstone, showed how it works. |
| 1:58 | eighteen thirty-eight thirty-eight | — |  | In eighteen thirty-eight, he showed that two flat drawings, slightly different from eac… |
| 2:18 | nineteen fifty-six fifty-six | — |  | More than a century later, around nineteen fifty-six, at Bell Labs in America, a scient… |
| 2:51 | nineteen sixties | — |  | In the nineteen sixties, scientists found brain cells in cats, and later in monkeys, th… |
| 3:19 | twenty sixteen | — |  | In twenty sixteen, a team at Newcastle University in England made tiny three-dimensiona… |
| 3:48 | nineteen eighties | — |  | Back in the nineteen eighties, another scientist, Samuel Rossel, had already tested man… |
| 3:58 | twenty twenty | — |  | Then came the cuttlefish. In twenty twenty, a team led by the University of Minnesota w… |
| 4:17 | of | — |  | They glued a small piece of Velcro between the eyes of each cuttlefish, and attached re… |
| 5:18 | judge | judged |  | At Kyoto University, a third-year student named Taichiro Oda wanted to know. He was cur… |
| 5:31 | Satoh | sato |  | Satoh often works far from the lab, filming young cichlids underwater in Lake Tanganyik… |
| 5:48 | convict | convicts |  | He designed light goggles for convict cichlids about six centimeters long. In each lens… |
| 6:19 | sixty-four sixty-four | — |  | According to a summary of the study, eight fish took part. With the plain goggles, they… |
| 6:27 | seventy-two seventy-two | — |  | With the prism goggles, they tried seventy-two times, and missed thirteen times. Eighte… |
| 6:28 | thirteen | — |  | With the prism goggles, they tried seventy-two times, and missed thirteen times. Eighte… |
| 6:32 | twelve | — |  | With the prism goggles, they tried seventy-two times, and missed thirteen times. Eighte… |
| 6:40 | nine point seven | — |  | And the way they missed was the key. When a fish failed, it had started to open its mou… |
| 7:16 | tenth | — |  | The paper appeared on the tenth of December, twenty twenty-six, in the Journal of Compa… |
| 7:17 | twenty twenty-six twenty-six | — |  | The paper appeared on the tenth of December, twenty twenty-six, in the Journal of Compa… |
| 7:36 | Satoh | sado |  | Satoh calls the question of how animals see one of the hardest topics in behavior scien… |
| 7:53 | — | s |  | At least one does. The convict cichlid uses both eyes to judge how far away its food is… |
| 8:13 | — | then |  | A mantis in beeswax glasses. A cuttlefish with Velcro. A fish in goggles. Each one tell… |

Not listed: 1 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
