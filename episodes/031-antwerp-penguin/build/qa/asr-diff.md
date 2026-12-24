# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1390 words compared (numbers and punctuation ignored); **38 differences** to listen to, 9 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:47 | Scheldt | skelte | name | Antwerp is a big port city on the river Scheldt. And for fossil hunters, its harbor is … |
| 1:29 | Klaus | claus | name | In the spring of two thousand eight, a German amateur collector, Klaus Weiss, got hold … |
| 1:55 | Mayr | mayer | name | Gerald Mayr, from the Senckenberg Research Institute and Natural History Museum in Fran… |
| 1:56 | Senckenberg | sinkenberg | name | Gerald Mayr, from the Senckenberg Research Institute and Natural History Museum in Fran… |
| 3:58 | R st | rost | name | In nineteen thirty-six, nine king penguins arrived in Norway on a ship from the far sou… |
| 4:00 | at Gjesv r | jesphere | name | In nineteen thirty-six, nine king penguins arrived in Norway on a ship from the far sou… |
| 5:12 | Adrien | adrian | name | The Belgica had been built in Norway as a whaling ship, called Patria. In eighteen nine… |
| 5:13 | Gerlache | guerlache | name | The Belgica had been built in Norway as a whaling ship, called Patria. In eighteen nine… |
| 5:36 | Belgica | belgicas | name | The Belgica sailed south, past Madeira, Rio de Janeiro and Montevideo, through the Stra… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:00 | two thousand eight | — |  | In two thousand eight, in the port of Antwerp, in Belgium, machines were pulling mud an… |
| 1:15 | ten | — |  | Shells. Bones of ancient whales. Teeth of extinct sharks. Someone even found a megalodo… |
| 1:25 | two thousand eight | — |  | In the spring of two thousand eight, a German amateur collector, Klaus Weiss, got hold … |
| 1:43 | sand | — |  | At first, people assumed it was very old, like so many other things that come out of th… |
| 2:15 | vertebra | vertebrae |  | Then they found the match. This was the fifth neck vertebra of an emperor penguin. |
| 2:38 | one hundred and twenty | — |  | The emperor penguin is the largest of all eighteen living penguin species. It stands ab… |
| 2:41 | forty | — |  | The emperor penguin is the largest of all eighteen living penguin species. It stands ab… |
| 2:48 | five hundred and sixty-four sixty-four | — |  | It is an incredible diver. The deepest dive ever recorded for any bird is five hundred … |
| 3:11 | sixty-five sixty-five | — |  | The female lays a single egg, and goes to the sea to feed. The male keeps the egg on hi… |
| 3:12 | seventy-five seventy-five | — |  | The female lays a single egg, and goes to the sea to feed. The male keeps the egg on hi… |
| 3:18 | fifty | — |  | The temperature can fall to minus fifty degrees, and the wind can reach two hundred kil… |
| 3:20 | two hundred | — |  | The temperature can fall to minus fifty degrees, and the wind can reach two hundred kil… |
| 3:49 | nineteen thirty-six thirty-six | — |  | In nineteen thirty-six, nine king penguins arrived in Norway on a ship from the far sou… |
| 4:13 | nineteen forty-nine forty-nine | — |  | The islands were chosen because they had easy access to the sea, and no predators. For … |
| 4:50 | sixteenth | — |  | On the sixteenth of August, eighteen ninety-seven, a ship called the Belgica left Antwe… |
| 4:51 | eighteen ninety-seven ninety-seven | — |  | On the sixteenth of August, eighteen ninety-seven, a ship called the Belgica left Antwe… |
| 5:10 | eighteen ninety-six ninety-six | — |  | The Belgica had been built in Norway as a whaling ship, called Patria. In eighteen nine… |
| 5:23 | twenty-five twenty-five | — |  | His crew came from many countries. The first mate was a young Norwegian named Roald Amu… |
| 5:46 | fourth | — |  | And then, on the fourth of March, eighteen ninety-eight, the ice closed around the ship. |
| 5:47 | eighteen ninety-eight ninety-eight | — |  | And then, on the fourth of March, eighteen ninety-eight, the ice closed around the ship. |
| 6:36 | eighteen ninety-nine ninety-nine | — |  | By January eighteen ninety-nine, the ice around the ship was about two meters thick. |
| 6:39 | two | — |  | By January eighteen ninety-nine, the ice around the ship was about two meters thick. |
| 6:48 | fifteenth | — |  | On the fifteenth of February, the ship began to move along the channel. It took almost … |
| 6:54 | eleven | — |  | On the fifteenth of February, the ship began to move along the channel. It took almost … |
| 6:57 | fourteenth | — |  | And on the fourteenth of March, eighteen ninety-nine, the Belgica was finally free. It … |
| 6:58 | eighteen ninety-nine ninety-nine | — |  | And on the fourteenth of March, eighteen ninety-nine, the Belgica was finally free. It … |
| 7:05 | fifth | — |  | On the fifth of November, eighteen ninety-nine, the Belgica returned to Antwerp. More t… |
| 7:06 | eighteen ninety-nine ninety-nine | — |  | On the fifth of November, eighteen ninety-nine, the Belgica returned to Antwerp. More t… |
| 7:36 | remains | veins |  | The expedition studied penguins, and it ate penguins. Somewhere among the things the sh… |

Not listed: 0 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
