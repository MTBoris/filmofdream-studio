# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1309 words compared (numbers and punctuation ignored); **46 differences** to listen to, 12 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:50 | Cad Moixer | cati moixero | name | The place is the Cadí-Moixeró Natural Park, in Catalonia, close to the border with Ando… |
| 1:09 | Bergued | burgeida | name | It was created in nineteen eighty-three. It covers about forty-one thousand hectares of… |
| 1:10 | Cerdanya | sardania | name | It was created in nineteen eighty-three. It covers about forty-one thousand hectares of… |
| 1:13 | Vultur | volturo | name | Its highest peak, the Vulturó, rises to two thousand six hundred and forty-eight meters. |
| 1:25 | BiBio | baibayo | name | The team came from the BiBio research group, part of the BETA Technology Centre and the… |
| 1:28 | Centre | center | name | The team came from the BiBio research group, part of the BETA Technology Centre and the… |
| 1:29 | Granollers | granola s | name | The team came from the BiBio research group, part of the BETA Technology Centre and the… |
| 1:37 | Bag | baga | name | On the night of the twentieth of July, twenty twenty-six, near the town of Bagà, they c… |
| 2:12 | Carles Flaquer | karls flacker | name | The coordinator of the team, Carles Flaquer, said the find extends the known range of t… |
| 4:12 | Nathusius pipistrelle | nethusias pipistrel | name | And a tiny bat called Nathusius' pipistrelle holds a record. It was ringed in Russia, i… |
| 4:17 | Vologda | volgdor | name | And a tiny bat called Nathusius' pipistrelle holds a record. It was ringed in Russia, i… |
| 6:08 | Bechstein s | bexteens | name | And there is one more puzzle from this park. In September twenty twenty-five, the same … |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:05 | two hundred and thirty-one thirty-one | — |  | On a July night in the Pyrenees, in northern Spain, a team of scientists caught two hun… |
| 0:57 | nineteen eighty-three eighty-three | — |  | It was created in nineteen eighty-three. It covers about forty-one thousand hectares of… |
| 0:59 | forty-one forty-one thousand | — |  | It was created in nineteen eighty-three. It covers about forty-one thousand hectares of… |
| 1:04 | thirty | — |  | It was created in nineteen eighty-three. It covers about forty-one thousand hectares of… |
| 1:15 | two thousand six hundred and forty-eight forty-eight | — |  | Its highest peak, the Vulturó, rises to two thousand six hundred and forty-eight meters. |
| 1:33 | twentieth | — |  | On the night of the twentieth of July, twenty twenty-six, near the town of Bagà, they c… |
| 1:34 | twenty twenty-six twenty-six | — |  | On the night of the twentieth of July, twenty twenty-six, near the town of Bagà, they c… |
| 1:38 | two hundred and thirty-one thirty-one | — |  | On the night of the twentieth of July, twenty twenty-six, near the town of Bagà, they c… |
| 1:39 | twelve | — |  | On the night of the twentieth of July, twenty twenty-six, near the town of Bagà, they c… |
| 1:56 | nilssonii | nelsonii |  | It was a northern bat. Its scientific name is Eptesicus nilssonii. |
| 2:00 | five | — |  | It is a small bat. Its body is about five to six centimeters long, and its wings span a… |
| 2:00 | six | — |  | It is a small bat. Its body is about five to six centimeters long, and its wings span a… |
| 2:06 | eight | — |  | It weighs only eight to sixteen grams, depending on the season. |
| 2:07 | sixteen | — |  | It weighs only eight to sixteen grams, depending on the season. |
| 4:04 | parti-coloured parti-coloured | party colored |  | That is not impossible. Bats can fly astonishing distances. Its relative, the parti-col… |
| 4:06 | one thousand seven hundred and eighty | — |  | That is not impossible. Bats can fly astonishing distances. Its relative, the parti-col… |
| 4:18 | two thousand nine | — |  | And a tiny bat called Nathusius' pipistrelle holds a record. It was ringed in Russia, i… |
| 4:23 | two thousand four hundred and eighty-six eighty-six | — |  | And a tiny bat called Nathusius' pipistrelle holds a record. It was ringed in Russia, i… |
| 4:32 | three thousand | — |  | And a tiny bat called Nathusius' pipistrelle holds a record. It was ringed in Russia, i… |
| 4:39 | four hundred and fifty | — |  | Northern bat colonies are also known to move. Some have shifted as much as four hundred… |
| 4:53 | two hundred | — |  | Northern bats like forested uplands, from about two hundred up to two thousand meters. … |
| 4:54 | two thousand | — |  | Northern bats like forested uplands, from about two hundred up to two thousand meters. … |
| 5:26 | relicts | relics |  | Biologists call such survivors glacial relicts. So maybe, just maybe, northern bats hav… |
| 5:42 | parti-coloured parti-coloured | party colored |  | There is another clue. The same team recently found another northern visitor in this sa… |
| 6:05 | twenty twenty-five twenty-five | — |  | And there is one more puzzle from this park. In September twenty twenty-five, the same … |
| 6:10 | one thousand eight hundred and seventy | — |  | And there is one more puzzle from this park. In September twenty twenty-five, the same … |
| 6:19 | one thousand nine hundred and seven | — |  | That was the highest record of this species in the Iberian Peninsula, and the second hi… |
| 6:26 | twenty | — |  | That was the highest record of this species in the Iberian Peninsula, and the second hi… |
| 6:40 | twenty-seven twenty-seven | — |  | In Sweden, scientists surveyed the same twenty-seven kilometer stretch of road at night… |
| 6:44 | nineteen eighties | — |  | In Sweden, scientists surveyed the same twenty-seven kilometer stretch of road at night… |
| 6:45 | twenty sixteen | — |  | In Sweden, scientists surveyed the same twenty-seven kilometer stretch of road at night… |
| 6:46 | twenty seventeen | — |  | In Sweden, scientists surveyed the same twenty-seven kilometer stretch of road at night… |
| 6:52 | fifty-nine fifty-nine percent | — |  | Overall, the bats had dropped by fifty-nine percent. Along the stretches with streetlig… |
| 6:56 | eighty-five eighty-five percent | — |  | Overall, the bats had dropped by fifty-nine percent. Along the stretches with streetlig… |

Not listed: 3 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
