# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1412 words compared (numbers and punctuation ignored); **39 differences** to listen to, 14 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:44 | Kuberskaya | kuburskaya | name | Our story starts in the Russian Far East, with an entomologist named Olga Kuberskaya. |
| 0:47 | Stanovoy | stanovoi | name | On a survey trip to the Stanovoy Range, a long chain of mountains between Yakutia and t… |
| 1:06 | Evgeny | yevgeny | name | So she gave them to her colleague, Evgeny Koshkin, a fellow entomologist at the Russian… |
| 1:20 | Bureya | burya | name | About four years earlier, he had caught a very similar moth himself. It was in the Bure… |
| 1:23 | Dusse-Alin Dusse-Alin | dus alan | name | About four years earlier, he had caught a very similar moth himself. It was in the Bure… |
| 1:27 | Koshkin | kashkin | name | Back then, Koshkin decided that his moth was just an unusual Lapland tiger moth. Moths … |
| 1:48 | Saint | st | name | Then the researchers went to the big collections. To the Zoological Institute in Saint … |
| 2:12 | Stanovoy | stanovoj | name | And there, in the drawers, they found it. A moth with the same strange pattern, collect… |
| 2:15 | Dorogostaisky | dorogostesky | name | And there, in the drawers, they found it. A moth with the same strange pattern, collect… |
| 2:42 | Arctia kuberskayae | arktia kuburskaya | name | So Koshkin described a new species. He named it after the colleague who brought the fir… |
| 2:45 | Kuberskaya s | kuburskaya is | name | So Koshkin described a new species. He named it after the colleague who brought the fir… |
| 3:05 | Chukotka | chicaca | name | It lives in mountain tundra, up to about eighteen hundred meters. From Chukotka and Mag… |
| 3:25 | Arctiinae | arctini | name | The scientific name of the whole group, Arctiinae, comes from the Greek word arktos. It… |
| 6:25 | Wrangel | rangel | name | And the far north has another hairy caterpillar with the same nickname. The Arctic wool… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:00 | nineteen fourteen | — |  | In nineteen fourteen, a scientist collected a bright moth in the remote mountains of ea… |
| 0:23 | a hundred and twelve | — |  | How can a new animal hide in a museum for a hundred and twelve years? And who finally c… |
| 1:54 | sixty | — |  | The Zoological Institute keeps more than sixty million collection items. Its history go… |
| 2:02 | seventeen fourteen | — |  | The Zoological Institute keeps more than sixty million collection items. Its history go… |
| 2:10 | nineteen fourteen | — |  | And there, in the drawers, they found it. A moth with the same strange pattern, collect… |
| 3:03 | eighteen hundred | — |  | It lives in mountain tundra, up to about eighteen hundred meters. From Chukotka and Mag… |
| 3:27 | arktos | arctos |  | The scientific name of the whole group, Arctiinae, comes from the Greek word arktos. It… |
| 3:38 | eleven thousand | — |  | There are about eleven thousand species of these moths around the world. And many of th… |
| 4:28 | two thousand nine | — |  | Then, in two thousand nine, a team at Wake Forest University, in the United States, tes… |
| 5:00 | forty-five forty-five hundred | — |  | Later work found that this little moth makes about forty-five hundred clicks per second. |
| 5:24 | nineteen forty-eight forty-eight | — |  | In nineteen forty-eight, Howard Curran, a curator of insects at the American Museum of … |
| 5:33 | fifteen | — |  | In nineteen forty-eight, Howard Curran, a curator of insects at the American Museum of … |
| 5:48 | nineteen seventy-three seventy-three | — |  | Today, there are whole woolly bear festivals. In Vermilion, Ohio, people have held one … |
| 6:37 | seventy | — |  | Summers there are so short that its caterpillar can live for about seven years before i… |
| 7:13 | two thousand four | — |  | In two thousand four, this method showed its power. Researchers in Costa Rica checked t… |
| 7:20 | four hundred | — |  | In two thousand four, this method showed its power. Researchers in Costa Rica checked t… |
| 7:25 | ten | — |  | In two thousand four, this method showed its power. Researchers in Costa Rica checked t… |
| 7:32 | three percent | — |  | For the new bear moth, the DNA barcode differs from its closest relatives by about thre… |
| 7:41 | two thousand twelve | — |  | In two thousand twelve, researchers took a random sample of six hundred species describ… |
| 7:44 | six hundred | — |  | In two thousand twelve, researchers took a random sample of six hundred species describ… |
| 7:46 | two thousand seven | — |  | In two thousand twelve, researchers took a random sample of six hundred species describ… |
| 7:49 | twenty-one twenty-one | — |  | In two thousand twelve, researchers took a random sample of six hundred species describ… |
| 8:16 | a hundred and twelve | — |  | So, how can a new animal hide in a museum for a hundred and twelve years? |
| 8:32 | nineteen fourteen | — |  | The moth from nineteen fourteen never changed. Only the people looking at it did. And s… |
| 9:02 | — | thank you |  | And if you want more true stories about small discoveries with big histories, subscribe… |

Not listed: 3 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
