# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1415 words compared (numbers and punctuation ignored); **41 differences** to listen to, 14 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:58 | Fordata | ferdata | name | The island is called Fordata. It belongs to the Tanimbar archipelago in eastern Indones… |
| 1:18 | Hendri Kaharudin | hendry carruden | name | In 2022, a team led by archaeologist Hendri Kaharudin from the Australian National Univ… |
| 1:24 | Elivavan | elavaven | name | Under a rock overhang called Elivavan, they dug a small test pit, just one square meter… |
| 1:51 | Shimona Kealy | shermona keeley | name | Remember the goat? That really was the team's first guess. But when the teeth started t… |
| 2:01 | Elivavan | el avaven | name | Kaharudin later admitted: "We did not expect to find wallabies at Elivavan. There are n… |
| 2:51 | Aru | uru | name | Australia, New Guinea and the Aru Islands were joined into one big landmass. Scientists… |
| 3:57 | Kris | chris | name | So could the wallabies have swum there by themselves? The researchers are almost certai… |
| 4:17 | Dawny | donnie | name | In Australia, a wallaby was once spotted more than six kilometers off the coast of Quee… |
| 4:19 | Dawn | don | name | In Australia, a wallaby was once spotted more than six kilometers off the coast of Quee… |
| 5:13 | Timor | to more | name | Later, cuscuses also turned up in the Solomon Islands and on Timor, and scientists thin… |
| 5:50 | Fordata | ferdata | name | The first idea is a practical one. Fordata had almost no large animals, mostly lizards … |
| 6:25 | Shimona Kealy | sharmona keeley | name | Something similar is known about cuscuses. Co-author Shimona Kealy says they seem to li… |
| 7:57 | Ceri | kerry | name | Most likely, people brought them. On purpose, alive, across a hundred kilometers of wat… |
| 8:28 | Sahul | seoul | name | The direction is interesting too. We usually say that people sailed from Asia toward Au… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:00 | Forty-two Forty-two thousand | — |  | Forty-two thousand years ago, somebody took a very strange passenger out to sea. |
| 0:34 | forty-two forty-two thousand | — |  | These were the bones of wallabies, small cousins of the kangaroo. But wallabies could n… |
| 1:04 | sixty-five sixty-five | — |  | The island is called Fordata. It belongs to the Tanimbar archipelago in eastern Indones… |
| 1:09 | Fordata | ferdata |  | Fordata lies roughly five hundred and fifty kilometers north of the Australian city of … |
| 1:10 | five hundred and fifty | — |  | Fordata lies roughly five hundred and fifty kilometers north of the Australian city of … |
| 1:33 | describe | described |  | Under a rock overhang called Elivavan, they dug a small test pit, just one square meter… |
| 1:39 | two thousand | — |  | And that one little pit held nearly two thousand bones of vertebrate animals. More than… |
| 1:42 | nine hundred | — |  | And that one little pit held nearly two thousand bones of vertebrate animals. More than… |
| 2:11 | twenty-seven twenty-seven | — |  | The bones came from two different species. The first is the agile wallaby. Males weigh … |
| 2:21 | pademelon | pedemaline |  | The second is the pademelon, an even smaller relative of the kangaroo. The red-legged p… |
| 2:25 | pademelon | pedemaline |  | The second is the pademelon, an even smaller relative of the kangaroo. The red-legged p… |
| 2:47 | one hundred and twenty | — |  | To understand where they came from, we have to go back to the Ice Age. Back then, sea l… |
| 2:58 | sixty-five sixty-five thousand | — |  | People reached Sahul from Asia at least sixty-five thousand years ago, crossing the sea… |
| 3:33 | thirty-five thirty-five | — |  | West of that line, the animals look Asian. East of it, you find a mix of Asian and Aust… |
| 4:01 | ten | — |  | So could the wallabies have swum there by themselves? The researchers are almost certai… |
| 4:34 | forty-two forty-two thousand | — |  | Radiocarbon dating showed that the bones lie in the very oldest layers, about forty-two… |
| 4:43 | thirty-four thirty-four thousand | — |  | People kept coming back to this shelter until about thirty-four thousand years ago. Rig… |
| 4:56 | twenty thousand | — |  | This is the oldest known case of people moving animals across the sea. The previous rec… |
| 5:00 | cuscuses | cuscus |  | Back then, people carried cuscuses, small marsupials, from New Guinea to the island of … |
| 5:10 | cuscuses | cuscus |  | Later, cuscuses also turned up in the Solomon Islands and on Timor, and scientists thin… |
| 5:37 | forty-two forty-two thousand | — |  | If the researchers are right, then forty-two thousand years ago people were already bui… |
| 6:23 | cuscuses | cuscus |  | Something similar is known about cuscuses. Co-author Shimona Kealy says they seem to li… |
| 6:29 | semi-tame | tamed |  | Something similar is known about cuscuses. Co-author Shimona Kealy says they seem to li… |
| 6:44 | a hundred | — |  | In that case, the swim could have been a lot shorter than a hundred kilometers, and the… |
| 7:03 | seventeenth | — |  | And they vanished only quite recently, probably sometime between the seventeenth and th… |
| 7:04 | nineteenth | — |  | And they vanished only quite recently, probably sometime between the seventeenth and th… |
| 7:47 | forty-two forty-two thousand | — |  | So how did wallabies end up across the sea forty-two thousand years ago? |

Not listed: 3 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
