# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1331 words compared (numbers and punctuation ignored); **58 differences** to listen to, 21 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:44 | Seyhan | sehan | name | The lake is the reservoir of the Seyhan Dam, just north of the city of Adana. |
| 0:46 | Adana | arana | name | The lake is the reservoir of the Seyhan Dam, just north of the city of Adana. |
| 1:06 | G be | giub | name | Behind it, the water covers about sixty-eight square kilometers. Under that water lie t… |
| 1:08 | G be | giub | name | And under Gübe, there is something much older. A Roman city called Augusta. |
| 3:19 | G be | giub | name | In nineteen fifty-three, while he was scouting the valley for the new dam, he noticed r… |
| 3:26 | Anazarbus | anasarbis | name | He told a British couple who had worked at Anazarbus, another ancient city of the regio… |
| 3:30 | Gough | goff | name | He told a British couple who had worked at Anazarbus, another ancient city of the regio… |
| 3:35 | Goughs | goffs | name | On the tenth of September, nineteen fifty-five, the Goughs came to see the site. They h… |
| 3:50 | Gough | goff | name | Michael Gough wrote that the credit for the discovery belonged to Mister Mitchell and h… |
| 3:53 | Mister | mr | name | Michael Gough wrote that the credit for the discovery belonged to Mister Mitchell and h… |
| 4:03 | Ciliciae | selissii | name | The next year, his article came out in the journal Anatolian Studies. Its title was sim… |
| 4:05 | in Cilicia | and selissia | name | The next year, his article came out in the journal Anatolian Studies. Its title was sim… |
| 4:19 | Mahmut | mamed | name | In September nineteen fifty-five, the Turkish authorities sent an architect and archaeo… |
| 5:21 | Mahmut Akok | mamedaqq | name | Coins from the city are kept there too. And Mahmut Akok left his drawings, notes and ph… |
| 5:40 | Kara | karo | name | In September twenty twenty-one, after a dry year, the lake dropped, and part of Augusta… |
| 6:45 | Seyhan | sehan | name | Then, on the eleventh of January, twenty twenty-six, Turkey's Official Gazette publishe… |
| 6:53 | Seventy-one Seventy-one | — | name | A local historian called the decision important, but late. Seventy-one years late. He w… |
| 7:06 | Birecik | byersik | name | In the year two thousand, the Birecik Dam flooded part of Zeugma, on the Euphrates. Arc… |
| 7:08 | Zeugma | zyugma | name | In the year two thousand, the Birecik Dam flooded part of Zeugma, on the Euphrates. Arc… |
| 7:31 | Goughs | goths | name | Augusta was not so lucky. It had one day with the Goughs, and ten days with Mahmut Akok. |
| 7:32 | Mahmut Akok | mama de coq | name | Augusta was not so lucky. It had one day with the Goughs, and ten days with Mahmut Akok. |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:17 | nineteen fifty-five fifty-five | — |  | The city was drowned on purpose, in nineteen fifty-five. And it keeps coming back. |
| 0:49 | nineteen fifties | — |  | The dam was built in the nineteen fifties, with money from the World Bank. Construction… |
| 0:53 | nineteen fifty-three fifty-three | — |  | The dam was built in the nineteen fifties, with money from the World Bank. Construction… |
| 0:56 | nineteen fifty-six fifty-six | — |  | The dam was built in the nineteen fifties, with money from the World Bank. Construction… |
| 1:00 | sixty-eight sixty-eight | — |  | Behind it, the water covers about sixty-eight square kilometers. Under that water lie t… |
| 1:20 | fifty-one fifty-one | — |  | She was married to him for fifty-one years. Her son, Tiberius, became the next emperor. |
| 1:28 | fourteen | — |  | When Augustus died, in the year fourteen, his will gave Livia a new name. Julia Augusta. |
| 1:40 | twenty | — |  | In this valley, a new town was named in her honor. The oldest coins of Augusta date to … |
| 1:57 | nineteen fifty-five fifty-five | — |  | What did the city look like? We know it mostly from a few days in nineteen fifty-five. |
| 2:17 | a | — |  | The Turkish archaeologist who mapped it later measured the city at about one to one and… |
| 2:22 | sixty-two sixty-two | — |  | The Turkish archaeologist who mapped it later measured the city at about one to one and… |
| 2:38 | four hundred thirty-one thirty-one | — |  | The Roman writer Pliny the Elder already knew the name Augusta, in the first century. L… |
| 2:50 | seventh | — |  | Then, slowly, the city faded. After the Arab conquests of the seventh century, it proba… |
| 3:00 | eighteenth | — |  | In the eighteenth and nineteenth centuries, scholars searched for Augusta, and could no… |
| 3:01 | nineteenth | — |  | In the eighteenth and nineteenth centuries, scholars searched for Augusta, and could no… |
| 3:13 | nineteen fifty-three fifty-three | — |  | In nineteen fifty-three, while he was scouting the valley for the new dam, he noticed r… |
| 3:32 | tenth | — |  | On the tenth of September, nineteen fifty-five, the Goughs came to see the site. They h… |
| 3:32 | nineteen fifty-five fifty-five | — |  | On the tenth of September, nineteen fifty-five, the Goughs came to see the site. They h… |
| 4:13 | nineteen fifty-five fifty-five | — |  | In September nineteen fifty-five, the Turkish authorities sent an architect and archaeo… |
| 4:22 | ten | — |  | He had about ten days. |
| 4:24 | ten | — |  | In ten days, his team cleared parts of the colonnaded streets and the theater, measured… |
| 4:49 | nine | — |  | Since then, the main buildings of Augusta are under water about nine months of the year. |
| 4:51 | twenty twenty-two twenty-two | — |  | In twenty twenty-two, an underwater camera showed walls and columns about three meters … |
| 4:55 | three | — |  | In twenty twenty-two, an underwater camera showed walls and columns about three meters … |
| 5:11 | second | — |  | In the Adana Museum, there is a marble coffin from the area, decorated with the face of… |
| 5:33 | twenty twenty-one twenty-one | — |  | In September twenty twenty-one, after a dry year, the lake dropped, and part of Augusta… |
| 5:57 | twenty twenty-three twenty-three | — |  | In twenty twenty-three, it happened again. |
| 6:00 | twenty twenty-five twenty-five | — |  | And in twenty twenty-five, Turkey had its driest water year in fifty-two years. Rainfal… |
| 6:04 | fifty-two fifty-two | — |  | And in twenty twenty-five, Turkey had its driest water year in fifty-two years. Rainfal… |
| 6:06 | twenty-seven twenty-seven percent | — |  | And in twenty twenty-five, Turkey had its driest water year in fifty-two years. Rainfal… |
| 6:14 | twenty twenty-three twenty-three | — |  | In twenty twenty-three, treasure hunters came to dig among the ruins. The local headman… |
| 6:19 | headman | headmen |  | In twenty twenty-three, treasure hunters came to dig among the ruins. The local headman… |
| 6:38 | eleventh | — |  | Then, on the eleventh of January, twenty twenty-six, Turkey's Official Gazette publishe… |
| 6:39 | twenty twenty-six twenty-six | — |  | Then, on the eleventh of January, twenty twenty-six, Turkey's Official Gazette publishe… |
| 7:05 | two thousand | — |  | In the year two thousand, the Birecik Dam flooded part of Zeugma, on the Euphrates. Arc… |
| 7:16 | in | — |  | In the year two thousand, the Birecik Dam flooded part of Zeugma, on the Euphrates. Arc… |
| 7:19 | twenty ten | — |  | In twenty ten, the Roman spa town of Allianoi was buried under sand, to protect it from… |

Not listed: 4 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
