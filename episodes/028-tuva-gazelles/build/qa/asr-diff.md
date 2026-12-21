# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1272 words compared (numbers and punctuation ignored); **73 differences** to listen to, 16 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:03 | Uvs Nuur | avzhanur | name | Tuva is a land of extremes. Here, in the Uvs Nuur basin, cold deserts, steppes, forests… |
| 1:26 | round-faced Pallas | face palace | name | Snow leopards live in these mountains, and argali sheep, Siberian ibex, and the round-f… |
| 1:30 | Mongun-Taiga Mongun-Taiga | mungantiga | name | The gazelles were seen in the Mongun-Taiga district, which borders Mongolia. It is name… |
| 1:38 | Mongun-Taiga Mongun-Taiga | mungantiga | name | In Tuvan, Mongun-Taiga means the Silver Mountain. Its highest point rises to three thou… |
| 1:48 | Chadan | chodan | name | The video was shot by a resident of the town of Chadan. On the twelfth of December, twe… |
| 1:57 | Artysh | artis | name | The head of the committee, Artysh Salchak, called it a real sensation. Nothing like thi… |
| 2:12 | Zabaikalye | zabikolai | name | But first, the animals had to be identified. Specialists and scientists studied the foo… |
| 2:15 | Daursky | dorsky | name | But first, the animals had to be identified. Specialists and scientists studied the foo… |
| 4:05 | Altan | alton | name | Researchers from the Wildlife Conservation Society put GPS collars on more than thirty … |
| 4:55 | Zabaikalye | zabikoli | name | Far to the east, in Zabaikalye, the dzerens had a happier story. |
| 5:00 | Daursky | dorski | name | In nineteen eighty-seven, the Daursky nature reserve was created to protect them. Durin… |
| 5:43 | Daursky | dorsky | name | Why did they come? Biologist Vadim Kirilyuk, from the Daursky reserve, studied this. |
| 6:18 | Solovyevsk | solovievsk | name | In the winter of twenty nineteen to twenty twenty, near the small border station of Sol… |
| 6:19 | Zabaikalye | zabikolaj | name | In the winter of twenty nineteen to twenty twenty, near the small border station of Sol… |
| 6:32 | Kirilyuk | kiriuk | name | It was about five hundred and forty kilometers from the edge of the species' range. Kir… |
| 6:53 | Kuksin | cuxin | name | Biologist Alexander Kuksin says that is exceptional, because jeyrans are much rarer tha… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:14 | two thousand three | — |  | Tuva is a land of extremes. Here, in the Uvs Nuur basin, cold deserts, steppes, forests… |
| 1:41 | three thousand nine hundred and seventy | — |  | In Tuvan, Mongun-Taiga means the Silver Mountain. Its highest point rises to three thou… |
| 1:49 | twelfth | — |  | The video was shot by a resident of the town of Chadan. On the twelfth of December, twe… |
| 1:50 | twenty twenty-six twenty-six | — |  | The video was shot by a resident of the town of Chadan. On the twelfth of December, twe… |
| 1:52 | s | — |  | The video was shot by a resident of the town of Chadan. On the twelfth of December, twe… |
| 2:24 | jeyrans | gerands |  | Their verdict was the same. These were not the Mongolian gazelles that sometimes wander… |
| 2:27 | jeyran | gerand |  | In English, the jeyran is called the goitered gazelle. Its scientific name is Gazella s… |
| 2:28 | goitered | goiterd |  | In English, the jeyran is called the goitered gazelle. Its scientific name is Gazella s… |
| 2:31 | subgutturosa | subgutterosa |  | In English, the jeyran is called the goitered gazelle. Its scientific name is Gazella s… |
| 2:52 | twenty | — |  | A grown male weighs twenty to forty-three kilograms. Males carry long black horns. Most… |
| 2:53 | forty-three forty-three | — |  | A grown male weighs twenty to forty-three kilograms. Males carry long black horns. Most… |
| 3:32 | six thousand | — |  | Large herds once lived in the Near East. About six thousand years ago, people there cau… |
| 3:40 | jeyran | jayran |  | Today, the jeyran is listed as Vulnerable. Once, it also lived in Dagestan, in the sout… |
| 3:47 | twentieth | — |  | Today, the jeyran is listed as Vulnerable. Once, it also lived in Dagestan, in the sout… |
| 3:52 | jeyrans | jayrans |  | Mongolia has the largest population of jeyrans in the world. And scientists there are s… |
| 4:02 | thirty | — |  | Researchers from the Wildlife Conservation Society put GPS collars on more than thirty … |
| 4:11 | two hundred and thirty | — |  | Every year she made the same journey, about two hundred and thirty kilometers, north to… |
| 4:27 | jeyran | jarin |  | But the jeyran has a famous cousin on the steppe. The dzeren, or Mongolian gazelle. |
| 4:29 | dzeren | dzarin |  | But the jeyran has a famous cousin on the steppe. The dzeren, or Mongolian gazelle. |
| 4:41 | two thousand seven | — |  | It has a fluffy coat, a bit like a teddy bear, and a heart-shaped white patch on its ru… |
| 4:43 | two hundred and fifty thousand | — |  | It has a fluffy coat, a bit like a teddy bear, and a heart-shaped white patch on its ru… |
| 4:48 | Dzerens | zarin s |  | Dzerens once lived in Tuva too. They disappeared from there around the nineteen seventies. |
| 4:51 | nineteen seventies | — |  | Dzerens once lived in Tuva too. They disappeared from there around the nineteen seventies. |
| 4:56 | dzerens | dzarens |  | Far to the east, in Zabaikalye, the dzerens had a happier story. |
| 4:59 | nineteen eighty-seven eighty-seven | — |  | In nineteen eighty-seven, the Daursky nature reserve was created to protect them. Durin… |
| 5:11 | is | s |  | And here is the best part. Border guards cut the wire of the fence to let them through. |
| 5:18 | nineteen ninety-eight ninety-eight dzerens | dzarens |  | In nineteen ninety-eight, dzerens lived on only two hundred and sixty square kilometers… |
| 5:19 | two hundred and sixty | — |  | In nineteen ninety-eight, dzerens lived on only two hundred and sixty square kilometers… |
| 5:22 | twenty twenty | — |  | In nineteen ninety-eight, dzerens lived on only two hundred and sixty square kilometers… |
| 5:25 | thirty thousand | — |  | In nineteen ninety-eight, dzerens lived on only two hundred and sixty square kilometers… |
| 5:27 | two thousand eight | — |  | From two thousand eight, the migrations came every year. In the winter of twenty eighte… |
| 5:32 | twenty eighteen | — |  | From two thousand eight, the migrations came every year. In the winter of twenty eighte… |
| 5:33 | twenty nineteen | — |  | From two thousand eight, the migrations came every year. In the winter of twenty eighte… |
| 5:47 | two thousand | — |  | He pointed to Mongolia. From two thousand to twenty nineteen, it suffered droughts, and… |
| 5:48 | twenty nineteen | — |  | He pointed to Mongolia. From two thousand to twenty nineteen, it suffered droughts, and… |
| 5:51 | steppes | steps |  | He pointed to Mongolia. From two thousand to twenty nineteen, it suffered droughts, and… |
| 5:55 | thirty | — |  | He pointed to Mongolia. From two thousand to twenty nineteen, it suffered droughts, and… |
| 5:56 | seventy-one seventy-one | — |  | He pointed to Mongolia. From two thousand to twenty nineteen, it suffered droughts, and… |
| 5:58 | twenty twenty | — |  | In twenty twenty, local specialists said a long, severe drought, too many grazing anima… |
| 6:07 | steppe | step |  | In twenty twenty, local specialists said a long, severe drought, too many grazing anima… |
| 6:11 | jeyran | jaren |  | And that is when the first jeyran appeared. |
| 6:14 | twenty nineteen | — |  | In the winter of twenty nineteen to twenty twenty, near the small border station of Sol… |
| 6:15 | twenty twenty | — |  | In the winter of twenty nineteen to twenty twenty, near the small border station of Sol… |
| 6:20 | jeyrans | j rans |  | In the winter of twenty nineteen to twenty twenty, near the small border station of Sol… |
| 6:22 | eleventh | — |  | In the winter of twenty nineteen to twenty twenty, near the small border station of Sol… |
| 6:23 | twenty twenty | — |  | In the winter of twenty nineteen to twenty twenty, near the small border station of Sol… |
| 6:27 | five hundred and forty | — |  | It was about five hundred and forty kilometers from the edge of the species' range. Kir… |
| 6:36 | jeyran | j ran |  | It was about five hundred and forty kilometers from the edge of the species' range. Kir… |
| 6:56 | jeyrans | jayrans |  | Biologist Alexander Kuksin says that is exceptional, because jeyrans are much rarer tha… |
| 6:57 | dzerens | xerans |  | Biologist Alexander Kuksin says that is exceptional, because jeyrans are much rarer tha… |
| 7:12 | ten | — |  | Snow is the big test. Snow only ten to fifteen centimeters deep is enough to limit how … |
| 7:13 | fifteen | — |  | Snow is the big test. Snow only ten to fifteen centimeters deep is enough to limit how … |
| 7:17 | jeyran | jarin |  | Snow is the big test. Snow only ten to fifteen centimeters deep is enough to limit how … |
| 7:27 | ten | — |  | Their main predator is the gray wolf. And in winter, herds can walk ten to thirty kilom… |
| 7:28 | thirty | — |  | Their main predator is the gray wolf. And in winter, herds can walk ten to thirty kilom… |
| 7:45 | jeyrans | jayrans |  | Most likely, they simply walked. Across the border, from Mongolia, where jeyrans live. |
| 7:55 | steppes | steps |  | Why now? Scientists suggest a mix of reasons. A species slowly spreading out, a climate… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
