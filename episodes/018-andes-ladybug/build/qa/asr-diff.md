# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1374 words compared (numbers and punctuation ignored); **44 differences** to listen to, 15 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:55 | Salar | salad | name | This is the Atacama Region of northern Chile. High in the mountains lies the Salar de M… |
| 0:56 | Maricunga | maracanga | name | This is the Atacama Region of northern Chile. High in the mountains lies the Salar de M… |
| 1:04 | Tres Cruces | trace crucis | name | Part of it belongs to Nevado Tres Cruces National Park. Here you find Laguna Santa Rosa… |
| 1:53 | Wallem | wallum | name | Petra Wallem, an ecologist from Universidad del Desarrollo, later told her university w… |
| 1:56 | Desarrollo | desarroyo | name | Petra Wallem, an ecologist from Universidad del Desarrollo, later told her university w… |
| 2:34 | Eriopis | areopes | name | In November 2026, the journal Alpine Entomology made it official. These ladybugs are a … |
| 2:38 | Gonz lez | gonzalez | name | The authors are Guillermo González, Petra Wallem, Javiera de la Fuente and Francisco Te… |
| 2:41 | Javiera | giviera | name | The authors are Guillermo González, Petra Wallem, Javiera de la Fuente and Francisco Te… |
| 2:43 | Tello | teo | name | The authors are Guillermo González, Petra Wallem, Javiera de la Fuente and Francisco Te… |
| 3:42 | Marienk fer | maryankofer | name | In German, it's Marienkäfer, Mary's beetle. In Argentina, it's the little cow of Saint … |
| 3:46 | Saint | st | name | In German, it's Marienkäfer, Mary's beetle. In Argentina, it's the little cow of Saint … |
| 4:50 | Eriopis | areopis | name | There is also a close relative, a species called Eriopis minima. It is about the same s… |
| 5:48 | Koebele | kobely | name | So an American entomologist, Albert Koebele, sailed to Australia to look for something … |
| 6:48 | Koebele | cobbly | name | Decades later, the writer Rachel Carson called it the world's most successful experimen… |
| 8:20 | Wallem | wallum | name | Petra Wallem put it simply: we are still far from knowing all the species that live on … |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:00 | Thirteen thousand | — |  | Thirteen thousand feet up in the Andes, next to a salty lagoon, scientists found someth… |
| 0:33 | four thousand | — |  | So how does a beetle that cannot fly survive at four thousand meters, in a cold, salty … |
| 0:58 | three thousand seven hundred | — |  | This is the Atacama Region of northern Chile. High in the mountains lies the Salar de M… |
| 1:01 | twelve thousand | — |  | This is the Atacama Region of northern Chile. High in the mountains lies the Salar de M… |
| 1:12 | nineteen ninety-six ninety-six | — |  | Part of it belongs to Nevado Tres Cruces National Park. Here you find Laguna Santa Rosa… |
| 1:29 | four thousand three hundred | — |  | Further south is Laguna Verde, a green lagoon at about four thousand three hundred mete… |
| 2:04 | four thousand | — |  | Petra Wallem, an ecologist from Universidad del Desarrollo, later told her university w… |
| 2:50 | two point nine | — |  | The beetle is black, with yellow spots. Each wing cover carries seven of them. The smal… |
| 3:16 | four thousand | — |  | According to the paper, it is the southernmost ladybug ever recorded above four thousan… |
| 3:49 | chinita | chanita |  | In German, it's Marienkäfer, Mary's beetle. In Argentina, it's the little cow of Saint … |
| 4:20 | six thousand | — |  | There are almost six thousand species of ladybugs in the world. Most wear bright colors… |
| 5:17 | eighteen seventies | — |  | In the eighteen seventies and eighties, southern California planted oranges. Lots of or… |
| 5:19 | eighties | — |  | In the eighteen seventies and eighties, southern California planted oranges. Lots of or… |
| 5:23 | eighteen seventy-seven seventy-seven | — |  | In the eighteen seventies and eighties, southern California planted oranges. Lots of or… |
| 5:25 | eighteen ninety | — |  | In the eighteen seventies and eighties, southern California planted oranges. Lots of or… |
| 5:34 | eighteen eighty-four eighty-four | — |  | Then a tiny pest arrived from abroad, the cottony cushion scale. By eighteen eighty-fou… |
| 5:38 | eighteen eighty-seven eighty-seven | — |  | In eighteen eighty-seven, California's oranges filled two thousand railroad cars. The n… |
| 5:41 | two thousand | — |  | In eighteen eighty-seven, California's oranges filled two thousand railroad cars. The n… |
| 5:44 | four hundred | — |  | In eighteen eighty-seven, California's oranges filled two thousand railroad cars. The n… |
| 5:54 | eighteen eighty-eight eighty-eight | — |  | So an American entomologist, Albert Koebele, sailed to Australia to look for something … |
| 5:58 | Koebele | kobely |  | Koebele shipped the ladybugs to California. Today we call them vedalia beetles. And her… |
| 6:02 | vedalia | vidalia |  | Koebele shipped the ladybugs to California. Today we call them vedalia beetles. And her… |
| 6:05 | vedalia | vidalia |  | Koebele shipped the ladybugs to California. Today we call them vedalia beetles. And her… |
| 6:13 | eighteen eighty-nine eighty-nine | — |  | Koebele shipped the ladybugs to California. Today we call them vedalia beetles. And her… |
| 6:23 | ten thousand | — |  | Within weeks, the trees on that farm were clean. By June, more than ten thousand beetle… |
| 6:26 | two hundred | — |  | Within weeks, the trees on that farm were clean. By June, more than ten thousand beetle… |
| 6:29 | fifteen hundred dollars | — |  | Within weeks, the trees on that farm were clean. By June, more than ten thousand beetle… |
| 7:16 | fifteen hundred | — |  | To protect a single rose bush, a gardener may need about fifteen hundred beetles, relea… |
| 7:59 | four thousand | — |  | So, how does a ladybug that cannot fly survive at four thousand meters? |

Not listed: 0 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
