# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1432 words compared (numbers and punctuation ignored); **49 differences** to listen to, 17 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:54 | Salar | salad | name | Our story takes place in the Salar de Atacama, the largest salt flat in Chile. |
| 1:12 | Licancabur | la canquebur | name | Mountains close it in on every side. To the east rise the Andes, with volcanoes like Li… |
| 1:13 | L scar | laskar | name | Mountains close it in on every side. To the east rise the Andes, with volcanoes like Li… |
| 1:34 | Chaxa | chaixa | name | One of these places is Laguna Chaxa, inside the Los Flamencos National Reserve. |
| 1:36 | Flamencos | flamingos | name | One of these places is Laguna Chaxa, inside the Los Flamencos National Reserve. |
| 2:44 | Liolaemus | lialemus | name | For decades, this lizard had a name: Liolaemus fabiani. Fabian's lizard. |
| 2:52 | Y ez | yanez | name | That species was described in nineteen eighty-three by two scientists, Yáñez and Núñez. |
| 2:52 | N ez | nunez | name | That species was described in nineteen eighty-three by two scientists, Yáñez and Núñez. |
| 3:10 | Licancabur | la canquebur | name | They came from a place about ten kilometers east of the town of San Pedro de Atacama, o… |
| 3:31 | Abdala | abdallah | name | Cristian Abdala, from the National University of Tucumán in Argentina, was doing fieldw… |
| 3:36 | Chaxa | chaixa | name | Cristian Abdala, from the National University of Tucumán in Argentina, was doing fieldw… |
| 5:39 | Liolaemus | lylemus | name | So the salt flat lizard needed a new name. And the scientists chose Liolaemus lithium. |
| 5:50 | Salar de Atacama | salida adacama | name | And the Salar de Atacama is one of the richest sources of it on Earth. |
| 6:39 | Liolaemus | lialemus | name | And that group is huge. The genus Liolaemus has more than two hundred and twenty-five d… |
| 6:51 | Chachani | chichani | name | One of them was found at five thousand four hundred meters, on the Chachani volcano in … |
| 7:20 | Liolaemus | lialamus | name | The scientists estimate that the whole range of Liolaemus lithium covers about four hun… |
| 8:09 | Liolaemus | lilimus | name | It's not Fabian's lizard at all. It's Liolaemus lithium, a species of its own, found on… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:23 | nine hundred thousand | — |  | The BBC filmed it for a nature series. Scientists studied it. And a BBC Earth clip abou… |
| 0:29 | two thousand twenty-six twenty-six | — |  | In November two thousand twenty-six, scientists showed that this famous lizard is a new… |
| 0:58 | three thousand | — |  | It covers about three thousand square kilometers, and it lies at around two thousand th… |
| 1:02 | two thousand three hundred | — |  | It covers about three thousand square kilometers, and it lies at around two thousand th… |
| 1:18 | thirty | — |  | It's one of the driest places on Earth. On average, less than thirty millimeters of rai… |
| 1:48 | s | — |  | It's the easiest flamingo breeding site to reach in the reserve. Three kinds of flaming… |
| 2:13 | thirty-two thirty-two | — |  | It's active at midday, when the sun is at its hottest. Its body warms to about thirty-t… |
| 2:28 | two thousand seventeen | — |  | One study from two thousand seventeen called it "the salt flats fighter." On the shore … |
| 2:49 | nineteen eighty-three eighty-three | — |  | That species was described in nineteen eighty-three by two scientists, Yáñez and Núñez. |
| 3:05 | ten | — |  | They came from a place about ten kilometers east of the town of San Pedro de Atacama, o… |
| 3:15 | forty | — |  | Later, the lizards of the salt flat, more than forty kilometers to the southwest, were … |
| 3:50 | nineteen eighty-three eighty-three | — |  | There they found lizards that matched the old museum specimens from nineteen eighty-three. |
| 4:18 | thirteen percent | — |  | The answer was thirteen percent. Between species in this group of lizards, they found d… |
| 4:24 | six | — |  | The answer was thirteen percent. Between species in this group of lizards, they found d… |
| 4:24 | thirteen percent | — |  | The answer was thirteen percent. Between species in this group of lizards, they found d… |
| 4:33 | sixty-five sixty-five | — |  | They also counted scales. Around the middle of the body, the lizards from the hills hav… |
| 4:34 | seventy-seven seventy-seven | — |  | They also counted scales. Around the middle of the body, the lizards from the hills hav… |
| 4:39 | fifty-four fifty-four | — |  | The lizards from the salt flat have only fifty-four to fifty-eight. |
| 4:40 | fifty-eight fifty-eight | — |  | The lizards from the salt flat have only fifty-four to fifty-eight. |
| 4:50 | grey | gray |  | The real Fabian's lizard is grey, with a wide black band along each side and red spots. |
| 4:58 | two thousand three hundred and fifty | — |  | It lives among dry bushes in the hills, at about two thousand three hundred and fifty t… |
| 5:01 | two thousand five hundred and thirty | — |  | It lives among dry bushes in the hills, at about two thousand three hundred and fifty t… |
| 5:16 | grey | gray |  | The salt flat lizard is pale, yellowish-white to grey, with small black spots and orang… |
| 5:30 | eight | — |  | It's also a little bigger. It can reach about eight centimeters from snout to vent, not… |
| 6:03 | twelve | — |  | Under the crust lies salty water full of lithium. It's pumped into huge ponds, and the … |
| 6:03 | eighteen | — |  | Under the crust lies salty water full of lithium. It's pumped into huge ponds, and the … |
| 6:29 | fifty | — |  | The mother gives birth to live young, two or three at a time. One pregnant female kept … |
| 6:40 | two hundred and twenty-five twenty-five | — |  | And that group is huge. The genus Liolaemus has more than two hundred and twenty-five d… |
| 6:48 | five thousand four hundred | — |  | One of them was found at five thousand four hundred meters, on the Chachani volcano in … |
| 7:05 | two thousand twenty-six twenty-six | — |  | In two thousand twenty-six alone, members of this team also described two more new spec… |
| 7:22 | four hundred | — |  | The scientists estimate that the whole range of Liolaemus lithium covers about four hun… |
| 7:27 | twenty-four twenty-four | — |  | The scientists estimate that the whole range of Liolaemus lithium covers about four hun… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
