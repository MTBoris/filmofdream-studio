# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1408 words compared (numbers and punctuation ignored); **35 differences** to listen to, 6 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:07 | four thousand B C | bc | name | Experts at the British Museum recognized it as Mesolithic, from the Middle Stone Age. S… |
| 2:55 | Colinda | kalinda | name | The Colinda harpoon was not the sea's first gift. Dutch fishermen have been hauling anc… |
| 5:47 | Storegga | steregus | name | About eight thousand one hundred and fifty years ago, off the coast of Norway, a gigant… |
| 7:05 | Two hundred and fifty-two fifty-two | — | name | They studied ancient DNA straight from the seabed sediments. Two hundred and fifty-two … |
| 7:22 | Lime | lawn | name | It turned out that oak, elm, and hazel were growing here more than sixteen thousand yea… |
| 7:45 | Colinda | kalinda | name | So how did a harpoon end up in the Colinda's net? |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:00 | nineteen thirty-one thirty-one | — |  | In nineteen thirty-one, a fishing boat pulled a chunk of swamp up from the bottom of th… |
| 0:11 | twenty-five twenty-five | — |  | September. Night. About twenty-five miles off the coast of Norfolk, in eastern England. |
| 0:22 | a hundred and twenty | — |  | The trawler Colinda hauls in its net. Instead of fish: a dark, heavy lump of peat, from… |
| 1:04 | ten thousand | — |  | Experts at the British Museum recognized it as Mesolithic, from the Middle Stone Age. S… |
| 1:33 | three hundred | — |  | Huge ice sheets locked up so much water that the sea level here was more than a hundred… |
| 1:35 | twenty thousand | — |  | About twenty thousand years ago, Britain was not an island at all. Dry land connected i… |
| 1:54 | nineteen ninety-eight ninety-eight | — |  | The name was coined in nineteen ninety-eight by the British archaeologist Bryony Coles.… |
| 2:10 | sixty | — |  | The Dogger Bank lies about sixty miles off the English coast. In places, the water abov… |
| 2:15 | fifty | — |  | The Dogger Bank lies about sixty miles off the English coast. In places, the water abov… |
| 2:28 | twelve thousand | — |  | But about twelve thousand years ago, this place had gentle hills, marshes, wooded valle… |
| 3:02 | eighteen seventy-four seventy-four | — |  | The Colinda harpoon was not the sea's first gift. Dutch fishermen have been hauling anc… |
| 3:13 | twenty | — |  | One place is especially generous. The Brown Bank, a long underwater ridge far out to se… |
| 3:24 | thirteen thousand | — |  | Near there, someone found the bone of an aurochs or a bison, carved with a zigzag patte… |
| 3:46 | two thousand barbed | barb |  | Almost two thousand barbed points made of bone and antler have been found, most of them… |
| 4:09 | forty thousand | — |  | Scientists identified it as part of the forehead of a young adult male. A Neanderthal. … |
| 4:59 | seventeen thousand | — |  | Today, the map of Doggerland covers more than seventeen thousand square miles. Thousand… |
| 5:08 | ten thousand | — |  | About ten thousand years ago, the sea started to advance. Not overnight. For three thou… |
| 5:13 | three thousand | — |  | About ten thousand years ago, the sea started to advance. Not overnight. For three thou… |
| 5:16 | six | — |  | About ten thousand years ago, the sea started to advance. Not overnight. For three thou… |
| 5:30 | nine thousand | — |  | By about nine thousand years ago, all that was left of Doggerland was a scatter of isla… |
| 5:38 | eight thousand one hundred and fifty | — |  | About eight thousand one hundred and fifty years ago, off the coast of Norway, a gigant… |
| 5:49 | eighty thousand | — |  | Around eighty thousand square kilometers of seabed moved. That is roughly the size of S… |
| 5:56 | three thousand two hundred | — |  | Around eighty thousand square kilometers of seabed moved. That is roughly the size of S… |
| 6:47 | seven thousand | — |  | Nature there seems to have recovered fairly quickly. And some patches of land held on a… |
| 6:58 | twenty twenty-six twenty-six | — |  | And in March twenty twenty-six, Doggerland surprised scientists again. |
| 7:08 | forty-one forty-one | — |  | They studied ancient DNA straight from the seabed sediments. Two hundred and fifty-two … |
| 7:16 | sixteen thousand | — |  | It turned out that oak, elm, and hazel were growing here more than sixteen thousand yea… |
| 7:23 | two thousand | — |  | It turned out that oak, elm, and hazel were growing here more than sixteen thousand yea… |
| 7:31 | four hundred thousand | — |  | And there were traces of wingnut, a relative of the walnut. It was thought to have vani… |

Not listed: 3 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
