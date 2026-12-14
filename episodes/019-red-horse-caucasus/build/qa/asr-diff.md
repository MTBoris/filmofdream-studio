# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1419 words compared (numbers and punctuation ignored); **53 differences** to listen to, 22 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:45 | Karachay-Cherkessia Karachay-Cherkessia | karakachurkessia | name | This is Karachay-Cherkessia, a small republic in the south of Russia, in the North Cauc… |
| 1:05 | Kumysh | kyumish | name | On the left bank of the Kuban, near a village called Kumysh, a side ravine cuts into th… |
| 1:09 | Andrikota | andrakoda | name | On the left bank of the Kuban, near a village called Kumysh, a side ravine cuts into th… |
| 1:31 | Karachay-Cherkessia Karachay-Cherkessia | karakacherkessia | name | Archaeologists from the Institute of Archaeology of the Russian Academy of Sciences cam… |
| 1:44 | Kumysh | kyumysh | name | They were looking for something else. Medieval engravings, scratched into the rock, whi… |
| 1:54 | Kochkarov | kachkarov | name | The head of the expedition, Umar Kochkarov, says something surprising about this region… |
| 2:47 | Jon Harman | john harmon | name | Around two thousand and five, a rock art enthusiast named Jon Harman saw NASA pictures … |
| 4:49 | Novosvobodnaya | novosibirsk | name | The researchers have a careful guess. The style reminds them of the Maykop and Novosvob… |
| 5:04 | Nikolay | nikolai | name | They are famous because of one huge burial mound. In eighteen ninety-seven, the archaeo… |
| 5:22 | Saint | st | name | Inside was the grave of a powerful man, perhaps a priest and king at once, with gold an… |
| 5:40 | Adygea | adygia | name | But the most important clue is a tomb not far away, in the republic of Adygea. A place … |
| 5:41 | Klady | clady | name | But the most important clue is a tomb not far away, in the republic of Adygea. A place … |
| 5:43 | Novosvobodnaya | novosvobodnia | name | But the most important clue is a tomb not far away, in the republic of Adygea. A place … |
| 6:26 | Klady | clady | name | According to the researchers, the horse in the Klady tomb is the closest match to the n… |
| 6:30 | Andrikota | andrakoda | name | According to the researchers, the horse in the Klady tomb is the closest match to the n… |
| 6:44 | Botai | boitai | name | For a long time, the oldest evidence of horse taming came from a culture called Botai, … |
| 6:52 | Botai | boitai | name | For a long time, the oldest evidence of horse taming came from a culture called Botai, … |
| 7:04 | Botai | boitai | name | But in twenty eighteen, DNA brought a surprise. The Botai horses are not the ancestors … |
| 7:08 | Przewalski | prowalski | name | But in twenty eighteen, DNA brought a surprise. The Botai horses are not the ancestors … |
| 7:43 | Andrikota | andrakota | name | So, who painted the red horse of Andrikota? |
| 7:49 | Novosvobodnaya | novos vobodna | name | We don't know for sure. The best guess is people of the Maykop and Novosvobodnaya world… |
| 8:19 | Klady | clady | name | Now the team wants to study the grotto in the ravine, search for more paintings nearby,… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:57 | eight hundred and seventy | — |  | This is Karachay-Cherkessia, a small republic in the south of Russia, in the North Cauc… |
| 2:00 | a hundred and thirty | — |  | The head of the expedition, Umar Kochkarov, says something surprising about this region… |
| 2:10 | from | for |  | The team made a three-dimensional model of the rock surface, from many high-resolution … |
| 2:28 | nineteen ninety-six ninety-six | — |  | In nineteen ninety-six, Ronald Alley at NASA's Jet Propulsion Laboratory described a tr… |
| 2:44 | two thousand and five | — |  | Around two thousand and five, a rock art enthusiast named Jon Harman saw NASA pictures … |
| 3:06 | two hundred | — |  | Since then, it has revealed paintings all over the world. At Angkor Wat in Cambodia, an… |
| 3:15 | twenty-one twenty-one | — |  | It is small. About twenty-one centimeters long, roughly eight inches, and about thirtee… |
| 3:17 | eight | — |  | It is small. About twenty-one centimeters long, roughly eight inches, and about thirtee… |
| 3:19 | thirteen | — |  | It is small. About twenty-one centimeters long, roughly eight inches, and about thirtee… |
| 3:43 | thirty | — |  | About thirty centimeters to the left, there is a second figure. A trapezoid. It is so b… |
| 4:15 | — | day |  | It is simply clay colored by hematite, a red mineral that contains iron oxide. It does … |
| 4:29 | a hundred thousand | — |  | In Blombos Cave in South Africa, archaeologists found an abalone shell with ochre, char… |
| 4:35 | seventy-three seventy-three thousand | — |  | And in the same cave lies a red mark on a flake of stone, about seventy-three thousand … |
| 5:02 | eighteen ninety-seven ninety-seven | — |  | They are famous because of one huge burial mound. In eighteen ninety-seven, the archaeo… |
| 5:07 | kurgan | kergon |  | They are famous because of one huge burial mound. In eighteen ninety-seven, the archaeo… |
| 5:09 | ten | — |  | They are famous because of one huge burial mound. In eighteen ninety-seven, the archaeo… |
| 5:26 | thirty-seven thirty-seven hundred | — |  | The archaeologist David Anthony dates this burial to about thirty-seven hundred to thir… |
| 5:28 | thirty-one thirty-one hundred | — |  | The archaeologist David Anthony dates this burial to about thirty-seven hundred to thir… |
| 5:45 | thirty | — |  | For about thirty years, the archaeologist Alexei Rezepkin excavated the burial mounds t… |
| 5:52 | mound number twenty-eight twenty-eight | mount no |  | For about thirty years, the archaeologist Alexei Rezepkin excavated the burial mounds t… |
| 6:47 | fifty-five fifty-five hundred | — |  | For a long time, the oldest evidence of horse taming came from a culture called Botai, … |
| 6:50 | ninety-five ninety-five percent | — |  | For a long time, the oldest evidence of horse taming came from a culture called Botai, … |
| 6:57 | were | — |  | For a long time, the oldest evidence of horse taming came from a culture called Botai, … |
| 6:58 | pens | pins |  | For a long time, the oldest evidence of horse taming came from a culture called Botai, … |
| 7:00 | twenty eighteen | — |  | But in twenty eighteen, DNA brought a surprise. The Botai horses are not the ancestors … |
| 7:14 | twenty twenty-one twenty-one | — |  | In twenty twenty-one, a team of one hundred sixty-two scientists studied two hundred se… |
| 7:16 | one hundred sixty-two sixty-two | — |  | In twenty twenty-one, a team of one hundred sixty-two scientists studied two hundred se… |
| 7:18 | two hundred seventy-three seventy-three | — |  | In twenty twenty-one, a team of one hundred sixty-two scientists studied two hundred se… |
| 7:26 | steppes | steps |  | The steppes north of the Black Sea and the Caspian, and the northern Caucasus. About tw… |
| 7:31 | twenty-two twenty-two hundred | to |  | The steppes north of the Black Sea and the Caspian, and the northern Caucasus. About tw… |
| 7:51 | six thousand | — |  | We don't know for sure. The best guess is people of the Maykop and Novosvobodnaya world… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
