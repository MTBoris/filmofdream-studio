# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1380 words compared (numbers and punctuation ignored); **29 differences** to listen to, 3 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:47 | Allen | alan | name | Fish scientist Alec Lackmann from the University of Minnesota Duluth, biologist Luke Ho… |
| 2:37 | Fifty | — | name | So the team started counting. Fifty layers. Eighty. A hundred. A hundred and thirty. |
| 2:38 | Eighty A hundred A hundred and thirty | — | name | So the team started counting. Fifty layers. Eighty. A hundred. A hundred and thirty. |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:10 | twenty | — |  | It is older than the Titanic by almost twenty years. And it is still alive. |
| 0:16 | a hundred and thirty | — |  | How can an ordinary river fish live for a hundred and thirty years? Why did nobody noti… |
| 0:55 | four | — |  | The body is long and narrow, almost like a torpedo. A typical adult weighs about four t… |
| 0:55 | seven | — |  | The body is long and narrow, almost like a torpedo. A typical adult weighs about four t… |
| 0:58 | eighty | — |  | The body is long and narrow, almost like a torpedo. A typical adult weighs about four t… |
| 1:00 | three | — |  | The body is long and narrow, almost like a torpedo. A typical adult weighs about four t… |
| 1:24 | believed | believe |  | Until recently, biologists believed the blue sucker lived for about forty years. For a … |
| 1:26 | forty | — |  | Until recently, biologists believed the blue sucker lived for about forty years. For a … |
| 1:54 | fifty | — |  | From 2023 to 2026, they collected and studied nearly fifty fish from the upper Missouri… |
| 2:08 | ninety-seven ninety-seven percent | — |  | The age of a fish is hidden inside its head. In the inner ear of almost every fish, the… |
| 3:53 | sixties | — |  | And that makes a perfect test. If a fish really is more than a hundred years old, the m… |
| 4:11 | a hundred and thirty | — |  | Blue suckers in Montana live up to a hundred and thirty years. And more than sixty perc… |
| 4:13 | sixty percent | — |  | Blue suckers in Montana live up to a hundred and thirty years. And more than sixty perc… |
| 4:16 | ninety | — |  | Blue suckers in Montana live up to a hundred and thirty years. And more than sixty perc… |
| 4:47 | twenty | — |  | When the Titanic went down in 1912, this fish was about twenty years old. In its lifeti… |
| 5:13 | twenty-six twenty-six | — |  | People thought the bigmouth buffalo lived up to twenty-six years. But the oldest fish, … |
| 5:18 | a hundred and twelve | — |  | People thought the bigmouth buffalo lived up to twenty-six years. But the oldest fish, … |
| 5:46 | eighties | — |  | And then came the most surprising part. In 2023, Lackmann and his colleagues noticed th… |
| 5:47 | nineties | — |  | And then came the most surprising part. In 2023, Lackmann and his colleagues noticed th… |
| 6:01 | a hundred | — |  | The blue sucker is now the fourth species in this family found to live past a hundred. … |
| 6:14 | four hundred | — |  | And the very same bomb carbon helped scientists estimate the age of the Greenland shark… |
| 6:21 | thirty | — |  | In almost thirty years of monitoring in Montana, biologists have found hardly any young… |
| 6:44 | twentieth | — |  | Why is that happening? Scientists suspect the big dams that were built on these rivers … |
| 7:22 | twenty-three twenty-three | — |  | The blue sucker is native to twenty-three American states. And in twenty-two of them, i… |
| 7:24 | twenty-two twenty-two | — |  | The blue sucker is native to twenty-three American states. And in twenty-two of them, i… |
| 7:49 | a hundred and thirty | — |  | So how can a river fish live for a hundred and thirty years? |

Not listed: 9 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
