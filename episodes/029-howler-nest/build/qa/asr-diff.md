# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1343 words compared (numbers and punctuation ignored); **27 differences** to listen to, 2 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 6:17 | Tambopata | tombopada | name | In the Tambopata reserve, hundreds of macaws and parrots gather on river banks to eat c… |
| 6:22 | Tambopata | tombopida | name | In the Tambopata reserve, hundreds of macaws and parrots gather on river banks to eat c… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:28 | thirty | — |  | So why would a monkey eat a house made of mud? And why has this been seen in these monk… |
| 0:50 | thirty thousand | — |  | The town is called Pilar. It is in the south-west of Paraguay, the capital of a region … |
| 0:55 | forty | — |  | Summers are hot, up to forty degrees. But in winter, the temperature can drop to just t… |
| 0:59 | two | — |  | Summers are hot, up to forty degrees. But in winter, the temperature can drop to just t… |
| 1:07 | fifteen | — |  | Scientists counted about fifteen groups living in the town, between sixty-nine and one … |
| 1:10 | sixty-nine sixty-nine | — |  | Scientists counted about fifteen groups living in the town, between sixty-nine and one … |
| 1:11 | one hundred | — |  | Scientists counted about fifteen groups living in the town, between sixty-nine and one … |
| 2:19 | two | — |  | Howlers have an enlarged bone in the throat that helps them make their calls. The howl … |
| 2:37 | sixty | — |  | They live mostly on leaves. And they take life slowly. Black-and-gold howlers spend up … |
| 2:37 | seventy | — |  | They live mostly on leaves. And they take life slowly. Black-and-gold howlers spend up … |
| 2:38 | the day resting | — |  | They live mostly on leaves. And they take life slowly. Black-and-gold howlers spend up … |
| 2:54 | twenty | — |  | It is a small reddish-brown bird, about twenty centimeters long, called the rufous horn… |
| 2:56 | rufous | rufus |  | It is a small reddish-brown bird, about twenty centimeters long, called the rufous horn… |
| 3:17 | five | — |  | A finished nest weighs, on average, about five kilograms. That is about a hundred times… |
| 3:33 | horneros | jorneros |  | They build on trees, fence posts, poles, even buildings. And many horneros live happily… |
| 3:38 | nineteen twenty-eight twenty-eight | — |  | People love this little builder. Since nineteen twenty-eight, it has been the national … |
| 4:02 | twenty twenty-six twenty-six | — |  | In December twenty twenty-six, the journal Primates published a short report from the P… |
| 4:42 | eleven | — |  | About three minutes later, a second monkey joined her. A baby female, around eleven mon… |
| 5:07 | ninth | — |  | On the ninth of September, nineteen eighty-nine, in the south of Brazil, a young female… |
| 5:08 | nineteen eighty-nine eighty-nine | — |  | On the ninth of September, nineteen eighty-nine, in the south of Brazil, a young female… |
| 5:21 | ten | — |  | That nest was unfinished and deserted. It sat about ten meters up, in the fork of a tree. |
| 5:26 | nineteen ninety-four ninety-four | — |  | Two Brazilian scientists described it in nineteen ninety-four. They noticed something p… |
| 5:44 | one hundred and thirty-six thirty-six | — |  | It is not rare in nature. It has been recorded in one hundred and thirty-six species of… |
| 7:39 | hornero | horn arrow |  | For a monkey that lives in the treetops, a hornero nest is a lump of clay already waiti… |
| 8:26 | animals | animal |  | And if you want more true stories about animals surprising scientists, subscribe to Fil… |

Not listed: 4 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
