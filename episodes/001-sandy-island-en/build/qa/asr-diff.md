# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1392 words compared (numbers and punctuation ignored); **37 differences** to listen to, 4 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 5:21 | Agloe | aglo | name | In the nineteen thirties, American mapmakers added a town that did not exist to their m… |
| 5:34 | Agloe | aglo | name | And here is the strangest part. Later, a little store actually opened at that crossroad… |
| 5:44 | Bermeja | bermagia | name | Then there is the Gulf of Mexico, where for centuries maps showed an island called Berm… |
| 7:13 | Havre | haver | name | This is not just a theory. In twenty twelve, the same year Sandy Island was un-discover… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:02 | twenty-five twenty-five | — |  | The map shows an island, about twenty-five kilometers long. A ship sails to that exact … |
| 0:08 | fourteen hundred | — |  | The echo sounder reads more than fourteen hundred meters of water under the keel. Almos… |
| 0:20 | twenty twelve | — |  | This is the Coral Sea, late in twenty twelve, somewhere between Australia and New Caled… |
| 0:35 | a hundred and thirty-six thirty-six | — |  | So how did a piece of land that does not exist survive on the maps of the world for a h… |
| 0:56 | four hundred | — |  | It sat more than four hundred kilometers northwest of New Caledonia, between the Cheste… |
| 1:09 | twenty twelve | — |  | If you had opened Google Earth in twenty twelve and zoomed in on that spot, you would h… |
| 1:35 | eighteen seventy-six seventy-six | — |  | It all started in eighteen seventy-six. A whaling ship called the Velocity was crossing… |
| 2:05 | nineteen oh eight | — |  | A few years later, the island showed up in an Australian naval directory. And in ninete… |
| 2:46 | nineteen seventy-four seventy-four | — |  | The French Hydrographic Service took Sandy Island off its charts in nineteen seventy-fo… |
| 2:50 | nineteen eighty-five eighty-five | — |  | The French Hydrographic Service took Sandy Island off its charts in nineteen seventy-fo… |
| 2:57 | two thousand | — |  | Its surveys in the area found depths of roughly one and a half to more than two thousan… |
| 3:11 | twentieth | — |  | In the late twentieth century, the world's maps were being turned into digital data. |
| 3:53 | twenty twelve | — |  | In October twenty twelve, the Australian research vessel Southern Surveyor set out on a… |
| 3:58 | twenty-five-day twenty-five-day | — |  | In October twenty twelve, the Australian research vessel Southern Surveyor set out on a… |
| 4:06 | And | — |  | And the scientists noticed something odd. On the ship's navigation chart, there was no … |
| 4:28 | fourteen hundred | — |  | The echo sounder showed more than fourteen hundred meters of water. |
| 4:47 | eighteen seventy-six seventy-six | — |  | Within a week, librarians and map lovers had tracked down the Velocity's report from ei… |
| 4:50 | nineteen oh eight | — |  | Within a week, librarians and map lovers had tracked down the Velocity's report from ei… |
| 5:01 | A hundred and thirty-six thirty-six | — |  | A hundred and thirty-six years of existence, gone in a couple of weeks. |
| 5:13 | nineteen thirties | — |  | In the nineteen thirties, American mapmakers added a town that did not exist to their m… |
| 5:49 | two thousand nine | — |  | In two thousand nine, an expedition went looking for it, and found nothing. |
| 6:03 | eighteen seventy-six seventy-six | — |  | So what did the crew of the Velocity actually see back in eighteen seventy-six? There a… |
| 6:24 | more | — |  | If that clock was off by just one minute, the position on the chart could slide by more… |
| 6:25 | twenty-five twenty-five | — |  | If that clock was off by just one minute, the position on the chart could slide by more… |
| 6:31 | words | word |  | So the words sandy islets could have been true, while the coordinates were not. |
| 7:05 | sandbank | sandbag |  | From a distance, a raft like that can look like a sandbank. And the waves break around it. |
| 7:09 | twenty twelve | — |  | This is not just a theory. In twenty twelve, the same year Sandy Island was un-discover… |
| 7:16 | four hundred sixty-three sixty-three | — |  | This is not just a theory. In twenty twelve, the same year Sandy Island was un-discover… |
| 7:19 | two thousand one | — |  | And in two thousand one and two thousand two, pumice rafts from an eruption near Tonga … |
| 7:20 | two thousand two | — |  | And in two thousand one and two thousand two, pumice rafts from an eruption near Tonga … |
| 7:27 | twenty | — |  | And in two thousand one and two thousand two, pumice rafts from an eruption near Tonga … |
| 7:31 | eighteen seventy-six seventy-six | — |  | So the sailors of eighteen seventy-six may really have seen an island. A real one. |
| 7:53 | a hundred and thirty-six thirty-six | — |  | And sometimes a mistake gets copied for a hundred and thirty-six years, until someone d… |

Not listed: 4 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
