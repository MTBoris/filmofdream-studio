# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1353 words compared (numbers and punctuation ignored); **46 differences** to listen to, 13 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:11 | Thingeyrar | ingrar | name | In the north of the island, near the sea, stands a monastery called Thingeyrar. |
| 1:24 | Thingeyrar | ingirar | name | Many of the old Icelandic sagas were probably written or copied here. Thingeyrar is one… |
| 1:56 | Thingeyrar | ingarar | name | Around thirteen fifty, at Thingeyrar, a very special book was made. Its name is Stjórn. |
| 1:59 | Stj rn | sjorn | name | Around thirteen fifty, at Thingeyrar, a very special book was made. Its name is Stjórn. |
| 2:11 | Hakon | hakken | name | According to its preface, the king of Norway, Hakon Magnusson, ordered the translation … |
| 2:30 | Thingeyrar | thingarar | name | Two scribes wrote it. Three artists painted it. The main artist was the leading illumin… |
| 2:43 | rni Magn sson | arne magnusson | name | In sixteen ninety-nine, a bishop gave it to a man named Árni Magnússon, an Icelander wh… |
| 3:19 | Stj rn | storn | name | They wanted to know one thing. What were the colors of Stjórn made of? |
| 4:42 | Kerria | carry a | name | These molecules are the fingerprint of lac dye. And lac dye comes from an insect. The l… |
| 6:51 | Stj rn | sjorn | name | The pink of Stjórn is the first insect dye ever found in old Icelandic art. And it is t… |
| 7:45 | Stj rn | sjorn | name | By nineteen ninety-seven, one thousand six hundred and sixty-six manuscripts had gone h… |
| 7:47 | rni Magn sson | arnie magnusson | name | By nineteen ninety-seven, one thousand six hundred and sixty-six manuscripts had gone h… |
| 8:05 | Thingeyrar | thingarar | name | Most likely, step by step. From the lac trees of Asia, along the trade routes into Euro… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:02 | seven hundred | — |  | In Iceland, there is a book that is almost seven hundred years old. Its pages are made … |
| 0:18 | eight thousand | — |  | Scientists have just found out what that pink was made of. Tiny insects. Insects that l… |
| 0:31 | seven hundred | — |  | So how did a color from India end up in a monastery in the far north, almost seven hund… |
| 0:50 | thirteen fifty | — |  | Let's go back to Iceland, around the year thirteen fifty. |
| 0:52 | twelve sixties | — |  | Since the twelve sixties, Iceland has been under the king of Norway. Part of that deal … |
| 1:17 | eleven thirty-three thirty-three | — |  | It was the first monastery in Iceland. Its first abbot was installed in eleven thirty-t… |
| 1:54 | thirteen fifty | — |  | Around thirteen fifty, at Thingeyrar, a very special book was made. Its name is Stjórn. |
| 2:20 | thirty-five thirty-five centimeters | cm |  | The book is big, about thirty-five centimeters tall. It has one hundred and twenty-eigh… |
| 2:22 | one hundred and twenty-eight twenty-eight | — |  | The book is big, about thirty-five centimeters tall. It has one hundred and twenty-eigh… |
| 2:39 | sixteen ninety-nine ninety-nine | — |  | In sixteen ninety-nine, a bishop gave it to a man named Árni Magnússon, an Icelander wh… |
| 2:53 | seventeen twenty-eight twenty-eight | — |  | In seventeen twenty-eight, a great fire reached his house. Friends helped him carry mos… |
| 3:02 | seven hundred | — |  | Now, almost seven hundred years after it was made, the book met a team of Italian and I… |
| 3:10 | twenty-second twenty-second twenty twenty-six twenty-six | — |  | Their study came out on December twenty-second, twenty twenty-six, in the journal N P J… |
| 3:38 | orpiment | opament |  | The blue was azurite, a copper mineral. The reds were cinnabar, made with mercury, and … |
| 4:07 | colors | color |  | The light said these colors were made from insects. But the pattern was unusual. It did… |
| 5:14 | twenty twenty-five twenty-five | — |  | The red color comes from the insects themselves, from their body fluid. In twenty twent… |
| 5:16 | — | it s |  | The red color comes from the insects themselves, from their body fluid. In twenty twent… |
| 5:22 | Lac | lack |  | Lac comes from the Sanskrit word laksha, which means one hundred thousand. The name poi… |
| 5:25 | one hundred thousand | — |  | Lac comes from the Sanskrit word laksha, which means one hundred thousand. The name poi… |
| 5:33 | shellac | shalak |  | Today, the purified resin is called shellac. It is used as a varnish, even on violins. … |
| 5:38 | lac | lack |  | Today, the purified resin is called shellac. It is used as a varnish, even on violins. … |
| 5:56 | harbour | harbor |  | Bergen was the most important market harbour of medieval Norway, and a great trading ce… |
| 6:06 | there | their |  | Its old wharf, Bryggen, is now a World Heritage Site. Warehouses there held dried fish … |
| 6:15 | fourteen hundreds | — |  | And there is one more clue. Another Icelandic manuscript, from the fourteen hundreds, l… |
| 6:26 | Lac had | lakhat |  | Lac had reached Norway before. It was found in a few Norwegian church paintings from th… |
| 6:31 | twelve hundreds | — |  | Lac had reached Norway before. It was found in a few Norwegian church paintings from th… |
| 7:13 | nineteen sixty-five sixty-five | — |  | In nineteen sixty-five, the Danish parliament decided to send Iceland's manuscripts back. |
| 7:20 | twenty-first twenty-first nineteen seventy-one seventy-one | — |  | On April twenty-first, nineteen seventy-one, a Danish navy ship sailed into Reykjavik w… |
| 7:28 | fifteen thousand | — |  | On April twenty-first, nineteen seventy-one, a Danish navy ship sailed into Reykjavik w… |
| 7:30 | harbour | harbor |  | On April twenty-first, nineteen seventy-one, a Danish navy ship sailed into Reykjavik w… |
| 7:39 | nineteen ninety-seven ninety-seven one thousand six hundred and sixty-six sixty-six | — |  | By nineteen ninety-seven, one thousand six hundred and sixty-six manuscripts had gone h… |
| 7:57 | lac | lack |  | Most likely, step by step. From the lac trees of Asia, along the trade routes into Euro… |
| 8:14 | seven hundred | — |  | Almost seven hundred years later, two specks of paint, almost too small to see, told us… |

Not listed: 3 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
