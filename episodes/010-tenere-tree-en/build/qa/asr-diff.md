# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1416 words compared (numbers and punctuation ignored); **47 differences** to listen to, 13 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:10 | Four hundred | for | name | The nearest other tree was about two hundred and fifty miles away. Four hundred kilomet… |
| 0:46 | T n r | tenerah | name | The Ténéré is a part of the Sahara in northeastern Niger. Endless seas of sand and flat… |
| 2:35 | T n r | tenera | name | And desert animals love its leaves and pods. So the fact that nobody ever let an animal… |
| 2:45 | T n r | tenara | name | Caravans crossed the Ténéré. The most famous were the salt caravans, called the azalai. |
| 3:06 | Lesourd | le sword | name | For those caravans, the tree was a lighthouse. A French officer named Michel Lesourd wo… |
| 3:14 | T n r | tenerah | name | Every year, before facing the crossing of the Ténéré, the caravans gathered around the … |
| 3:40 | Lesourd | lassord | name | In nineteen thirty-nine, Michel Lesourd came out to the tree himself. A well was being … |
| 4:40 | Lhote | lotte | name | The French explorer Henri Lhote saw the tree twice. |
| 4:45 | Lhote | lotte | name | In nineteen thirty-four, it was already old. Lhote described an acacia with a degenerat… |
| 6:39 | T n r | tenera | name | And here's a remarkable detail. On maps of the Sahara at a scale of one to four million… |
| 6:52 | Perdu | de perdue | name | On those maps there were only two trees. The other one, further north, is known in Fren… |
| 7:04 | Ranfurly | ramphly | name | It's called the Ranfurly tree. The nearest other tree grows more than two hundred and t… |
| 7:16 | T n r | tenara | name | But that spruce was planted by people, a little over a hundred years ago. The acacia of… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:07 | two hundred and fifty | — |  | The nearest other tree was about two hundred and fifty miles away. Four hundred kilomet… |
| 0:27 | its | — |  | Caravans steered by it. Nomads never cut it for firewood, and never let their camels ea… |
| 1:07 | eleven thousand | — |  | Between roughly eleven thousand and five thousand years ago, the Sahara was green. Ther… |
| 1:09 | five thousand | — |  | Between roughly eleven thousand and five thousand years ago, the Sahara was green. Ther… |
| 2:06 | thorn | thorne |  | Its species is known as the umbrella thorn acacia. It can handle drought, wind, salty s… |
| 2:11 | fifty | — |  | Its species is known as the umbrella thorn acacia. It can handle drought, wind, salty s… |
| 2:13 | a hundred and twenty | — |  | Its species is known as the umbrella thorn acacia. It can handle drought, wind, salty s… |
| 2:30 | pods | pots |  | And desert animals love its leaves and pods. So the fact that nobody ever let an animal… |
| 2:42 | three hundred | — |  | It's said to have been the last survivor of a vanished forest. And it was about three h… |
| 2:49 | azalai | azali |  | Caravans crossed the Ténéré. The most famous were the salt caravans, called the azalai. |
| 3:19 | azalai | azali |  | Every year, before facing the crossing of the Ténéré, the caravans gathered around the … |
| 3:38 | nineteen thirty-nine thirty-nine | — |  | In nineteen thirty-nine, Michel Lesourd came out to the tree himself. A well was being … |
| 3:47 | thirty | — |  | The diggers went down more than thirty meters. That's about a hundred feet into the gro… |
| 3:49 | a hundred | — |  | The diggers went down more than thirty meters. That's about a hundred feet into the gro… |
| 3:52 | thirty-three thirty-three | — |  | And at a depth of thirty-three to thirty-six meters, right where the water began, they … |
| 3:53 | thirty-six thirty-six | — |  | And at a depth of thirty-three to thirty-six meters, right where the water began, they … |
| 4:13 | Lesourd | lesord |  | Lesourd wrote: "One must see the Tree to believe its existence." |
| 4:42 | nineteen thirty-four thirty-four | — |  | In nineteen thirty-four, it was already old. Lhote described an acacia with a degenerat… |
| 4:55 | nineteen fifty-nine fifty-nine | — |  | Then, in nineteen fifty-nine, he came back, and he didn't recognize it. "Before, this t… |
| 5:16 | Times | tons |  | Times were changing. Camels were no longer the only travelers in the desert. Cars and t… |
| 5:37 | fourteen | — |  | The tree survived that first blow. Wounded, it stood for another fourteen years. |
| 5:39 | nineteen seventy-three seventy-three | — |  | Then, in nineteen seventy-three, it happened again. |
| 5:56 | three hundred | — |  | The loneliest tree on Earth had outlived an entire forest and three hundred years of de… |
| 6:07 | eighth | — |  | On the eighth of November, nineteen seventy-three, it was installed at the National Mus… |
| 6:08 | nineteen seventy-three seventy-three | — |  | On the eighth of November, nineteen seventy-three, it was installed at the National Mus… |
| 6:27 | the | — |  | Another replica, one that looks much more like a real tree, was later put up in the his… |
| 6:33 | one | — |  | And here's a remarkable detail. On maps of the Sahara at a scale of one to four million… |
| 6:34 | four | — |  | And here's a remarkable detail. On maps of the Sahara at a scale of one to four million… |
| 6:35 | one | — |  | And here's a remarkable detail. On maps of the Sahara at a scale of one to four million… |
| 6:36 | forty | — |  | And here's a remarkable detail. On maps of the Sahara at a scale of one to four million… |
| 7:07 | two hundred and twenty | — |  | It's called the Ranfurly tree. The nearest other tree grows more than two hundred and t… |
| 7:24 | Three hundred | — |  | Three hundred years of sun, wind and sand could not kill it. |
| 7:32 | thirty | — |  | It had roots that reached water more than thirty meters down. And it had people who pro… |
| 7:46 | three hundred | — |  | Nature gave it the strength to survive. People guarded it for three hundred years. And … |

Not listed: 0 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
