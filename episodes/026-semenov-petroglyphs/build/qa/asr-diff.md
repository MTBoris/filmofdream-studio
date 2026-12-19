# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1426 words compared (numbers and punctuation ignored); **66 differences** to listen to, 29 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:54 | Saint | st | name | The traveller was Pyotr Semyonov. He was born in eighteen twenty-seven, and studied at … |
| 1:40 | Zhetysu | zetisu | name | He passed through the Altai mountains and came south into a land of steppes and snowy r… |
| 1:48 | Verny | verni | name | He followed the postal road between two small settlements, Kopal and Verny. Today, Kopa… |
| 1:51 | Verny | verni | name | He followed the postal road between two small settlements, Kopal and Verny. Today, Kopa… |
| 1:57 | Koksu | kaxu | name | On the way, in the valley of the Koksu River, he noticed the carvings. Deer, and wild g… |
| 2:28 | Issyk-Kul | issac | name | Further on, he reached Lake Issyk-Kul, a great mountain lake in what is now Kyrgyzstan. |
| 2:52 | Khan Tengri And | kontingri in | name | The next summer, in eighteen fifty-seven, he came back. He became the first European to… |
| 3:22 | Semyonov-Tyan-Shansky Semyonov-Tyan-Shansky | tychanskiy | name | And in nineteen oh six, fifty years after the journey, the Emperor allowed him to add a… |
| 3:53 | Tamgaly | tamgoli | name | At one famous site, Tamgaly, also called Tanbaly, northwest of Almaty, there are about … |
| 3:55 | Tanbaly | tamboli | name | At one famous site, Tamgaly, also called Tanbaly, northwest of Almaty, there are about … |
| 4:47 | Alexey Rogozhinsky | alexei rogozinsky | name | The archaeologists were led by Elena Levanova, from the Institute of Archaeology of the… |
| 4:50 | Tamgaly | tangaly | name | The archaeologists were led by Elena Levanova, from the Institute of Archaeology of the… |
| 5:00 | Kapal | capel | name | They rebuilt his route, from the Gasfort Pass, past the village of Kapal, along the val… |
| 5:02 | Koksu | kaksu | name | They rebuilt his route, from the Gasfort Pass, past the village of Kapal, along the val… |
| 5:13 | Koksu | kaksu | name | They read his diaries and his memoirs. They studied the artist's drawings. Then, near t… |
| 5:22 | Rudnichny | rudnikny | name | On the thirteenth of October, twenty twenty-six, near a village called Rudnichny, they … |
| 6:04 | Levanova | levonova | name | The most striking one is a large deer with tall, branching antlers. Levanova says it is… |
| 6:23 | Kazakhstan | kazakhsdon | name | The Saka were peoples of the great steppe. Their burial mounds in eastern Kazakhstan da… |
| 6:26 | two hundred B C | bc | name | The Saka were peoples of the great steppe. Their burial mounds in eastern Kazakhstan da… |
| 6:33 | Eleke Sazy | alik sezi | name | And they were superb goldsmiths. At one site, called Eleke Sazy, an archer's shoes alon… |
| 6:58 | Zhalauly | zalali | name | Around Almaty, a hoard called the Zhalauly treasure, from the fifth to the third centur… |
| 7:12 | Arzhan | arzen | name | Levanova suggests that whoever carved the big deer knew golden deer like these, and lik… |
| 7:17 | Levanova | levenova | name | So what was this stone? Levanova thinks it was probably a sacred place. A cult stone of… |
| 7:21 | Saka | soka | name | So what was this stone? Levanova thinks it was probably a sacred place. A cult stone of… |
| 7:49 | Shoqan Walikhanov | shokin walikanov | name | There is one more person in this story. Some of the places Semyonov described, he knew … |
| 7:55 | Manas | manus | name | He made the first known written record of the great Kyrgyz epic, Manas. Today, the Kaza… |
| 7:57 | Kazakh | kazak | name | He made the first known written record of the great Kyrgyz epic, Manas. Today, the Kaza… |
| 8:04 | Tamgaly-Tas Tamgaly-Tas | tambalitaz | name | The expedition's route ended on the Ili River, at a place called Tamgaly-Tas. |
| 8:43 | Semyonov | see my anove | name | You trust the notebook. You walk the same road, you read the same words, and you check … |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:00 | twenty-sixth twenty-sixth | — |  | On the twenty-sixth of August, eighteen fifty-six, a young traveller stopped beside a r… |
| 0:01 | eighteen fifty-six fifty-six | — |  | On the twenty-sixth of August, eighteen fifty-six, a young traveller stopped beside a r… |
| 0:16 | rode | wrote |  | Someone, long ago, had carved deer and wild goats into that rock. The traveller drew th… |
| 0:18 | one hundred and seventy | — |  | For the next one hundred and seventy years, nobody could say exactly where that rock was. |
| 0:27 | notebook one hundred and seventy years old | — |  | So how do you find one stone, using only a sketch in a notebook one hundred and seventy… |
| 0:51 | eighteen twenty-seven twenty-seven | — |  | The traveller was Pyotr Semyonov. He was born in eighteen twenty-seven, and studied at … |
| 0:56 | eighteen fifties | — |  | In the eighteen fifties, he went to Berlin to study geography and geology. One of his t… |
| 1:22 | fifteenth | — |  | On the fifteenth of May, eighteen fifty-six, he crossed the Volga in a small carriage w… |
| 1:23 | eighteen fifty-six fifty-six | — |  | On the fifteenth of May, eighteen fifty-six, he crossed the Volga in a small carriage w… |
| 1:30 | thirty | — |  | On the fifteenth of May, eighteen fifty-six, he crossed the Volga in a small carriage w… |
| 1:38 | steppes | steps |  | He passed through the Altai mountains and came south into a land of steppes and snowy r… |
| 2:46 | eighteen fifty-seven fifty-seven | — |  | The next summer, in eighteen fifty-seven, he came back. He became the first European to… |
| 3:08 | forty | — |  | Back home, he published the first systematic description of the Tian Shan. Later, he le… |
| 3:13 | nineteen oh six | — |  | And in nineteen oh six, fifty years after the journey, the Emperor allowed him to add a… |
| 3:38 | three hundred | — |  | About three hundred large clusters of carvings are registered there, and archaeologists… |
| 3:47 | three hundred thousand | — |  | About three hundred large clusters of carvings are registered there, and archaeologists… |
| 3:57 | five thousand | — |  | At one famous site, Tamgaly, also called Tanbaly, northwest of Almaty, there are about … |
| 3:59 | two thousand four | — |  | At one famous site, Tamgaly, also called Tanbaly, northwest of Almaty, there are about … |
| 4:05 | three thousand | — |  | The oldest are about three thousand years old, pecked into the rock blow after blow. So… |
| 4:13 | And | in |  | And just this December, a news report on the rock art of Central Asia said that thousan… |
| 4:28 | twenty twenty-six twenty-six | — |  | In twenty twenty-six, a team of Kazakh and Russian researchers decided to look for it, … |
| 4:35 | two hundredth | — |  | In twenty twenty-six, a team of Kazakh and Russian researchers decided to look for it, … |
| 4:36 | twenty twenty-seven twenty-seven | — |  | In twenty twenty-six, a team of Kazakh and Russian researchers decided to look for it, … |
| 5:18 | thirteenth | — |  | On the thirteenth of October, twenty twenty-six, near a village called Rudnichny, they … |
| 5:19 | twenty twenty-six twenty-six | — |  | On the thirteenth of October, twenty twenty-six, near a village called Rudnichny, they … |
| 5:34 | Rogozhinsky | rogozinski |  | Rogozhinsky said the old sketches were very accurate, compared with the originals. |
| 5:40 | one hundred and seventy | — |  | After one hundred and seventy years, the rock from the diary had been found again. |
| 6:25 | nine hundred | — |  | The Saka were peoples of the great steppe. Their burial mounds in eastern Kazakhstan da… |
| 6:37 | two thousand | — |  | And they were superb goldsmiths. At one site, called Eleke Sazy, an archer's shoes alon… |
| 6:57 | hoard | horde |  | Around Almaty, a hoard called the Zhalauly treasure, from the fifth to the third centur… |
| 6:59 | fifth | — |  | Around Almaty, a hoard called the Zhalauly treasure, from the fifth to the third centur… |
| 7:00 | third | — |  | Around Almaty, a hoard called the Zhalauly treasure, from the fifth to the third centur… |
| 7:05 | Levanova | levenova |  | Levanova suggests that whoever carved the big deer knew golden deer like these, and lik… |
| 8:13 | seventeenth | — |  | There, on the rocks, are images of Buddhas with Tibetan inscriptions, made by Oirat nom… |
| 8:14 | eighteenth | — |  | There, on the rocks, are images of Buddhas with Tibetan inscriptions, made by Oirat nom… |
| 8:33 | one hundred and seventy | — |  | So, how do you find one single stone, one hundred and seventy years later? |
| 8:46 | one hundred and seventy | — |  | You trust the notebook. You walk the same road, you read the same words, and you check … |

Not listed: 6 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
