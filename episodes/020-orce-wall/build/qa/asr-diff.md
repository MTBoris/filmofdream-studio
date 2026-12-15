# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1430 words compared (numbers and punctuation ignored); **67 differences** to listen to, 33 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:47 | Orce | ors | name | The town is called Orce. It lies in the highlands of Granada, in Andalusia, more than n… |
| 1:01 | Orce | orse | name | Next to the town, a natural spur of land rises above the valley of the Orce River. Its … |
| 1:21 | Granada | grenada | name | This October, a team from the University of Granada came back. It is led by the archaeo… |
| 1:24 | Juli n Mart nez | julian martinez | name | This October, a team from the University of Granada came back. It is led by the archaeo… |
| 1:26 | C mara | camara | name | This October, a team from the University of Granada came back. It is led by the archaeo… |
| 1:49 | twenty-five twenty-five hundred B C | bc | name | According to the team, the wall was first built between twenty-five fifty and twenty-fi… |
| 1:54 | twenty-two twenty-two hundred B C | bc | name | And it did not stay the same. It was rebuilt around twenty-two hundred B.C., at the sta… |
| 1:59 | two thousand B C | bc | name | And it did not stay the same. It was rebuilt around twenty-two hundred B.C., at the sta… |
| 2:39 | Orce | ores | name | So for half a century, Bronze Age Orce had shown its graves, but not its kitchens. Unti… |
| 3:30 | Abercromby | abercrombie | name | Bell Beakers are cups shaped like an upside-down bell. The name was introduced in ninet… |
| 3:33 | twenty-eight twenty-eight hundred B C | bc | name | This style appeared as early as twenty-eight hundred B.C. The earliest so-called mariti… |
| 4:21 | Orce | morse | name | And here is my favorite detail from Orce. |
| 4:39 | Granada | grenada | name | In twenty eighteen, a team from Granada and Gothenburg looked at where this ivory came … |
| 4:59 | Granada | grenada | name | Asian elephant ivory, in the highlands of Granada, more than four thousand years ago. |
| 5:03 | Orce | orse | name | And Orce is not alone. Asian elephant ivory has turned up at other Copper Age sites in … |
| 5:10 | Millares | millars | name | And Orce is not alone. Asian elephant ivory has turned up at other Copper Age sites in … |
| 5:29 | two thousand B C | bc | name | Now, about those newcomers. Around two thousand B.C., when the wall was changed again, … |
| 5:32 | Argaric | argeric | name | Now, about those newcomers. Around two thousand B.C., when the wall was changed again, … |
| 5:36 | Argar | arger | name | It is named after El Argar, a site in Almería. It flourished from about twenty-two hund… |
| 5:37 | Almer a | almeria | name | It is named after El Argar, a site in Almería. It flourished from about twenty-two hund… |
| 5:41 | fifteen fifty B C | bc | name | It is named after El Argar, a site in Almería. It flourished from about twenty-two hund… |
| 5:54 | Argar | arger | name | Argaric people mined and worked bronze, silver and gold. Some researchers have even sug… |
| 5:57 | Orce | orse | name | And here is why Orce stands out. Most Argaric towns were built in new places, often on … |
| 5:58 | Argaric | argeric | name | And here is why Orce stands out. Most Argaric towns were built in new places, often on … |
| 6:18 | Orce | orse | name | And yet, that is not even the oldest story of Orce. |
| 6:22 | Josep Gibert | giuseppe gibbard | name | In nineteen eighty-three, a team led by Josep Gibert announced a skull fragment from a … |
| 6:25 | Orce | orse | name | In nineteen eighty-three, a team led by Josep Gibert announced a skull fragment from a … |
| 6:26 | Venta Micena | ventimicena | name | In nineteen eighty-three, a team led by Josep Gibert announced a skull fragment from a … |
| 6:32 | Orce Man | orseman | name | It became famous as Orce Man. But other scientists looked at the same bone and saw some… |
| 6:46 | Orce | orse | name | Today, most researchers think it belonged to an extinct kind of horse. One scientific p… |
| 6:55 | Orce | orse | name | At another site near Orce, called Barranco León, scientists found a milk tooth from a c… |
| 6:57 | Le n | leon | name | At another site near Orce, called Barranco León, scientists found a milk tooth from a c… |
| 8:22 | Argaric | argeric | name | And what was so special about this hill? It was a place people did not give up. Through… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:11 | forty-five forty-five | — |  | It is about four and a half thousand years old. It runs for more than forty-five meters… |
| 0:51 | nine hundred | — |  | The town is called Orce. It lies in the highlands of Granada, in Andalusia, more than n… |
| 0:54 | eleven hundred | — |  | The town is called Orce. It lies in the highlands of Granada, in Andalusia, more than n… |
| 1:10 | nineteen sixty-one sixty-one | — |  | Archaeologists first noticed the ancient site here in nineteen sixty-one. Today it is a… |
| 1:15 | twenty | — |  | And then, for more than twenty years, nobody dug here at all. |
| 1:29 | one | — |  | Spain's Ministry of Culture is giving nearly one million euros for this new stage. |
| 1:37 | forty-five forty-five | — |  | In December, the team announced its first big result. More than forty-five meters of pr… |
| 1:42 | three | — |  | In December, the team announced its first big result. More than forty-five meters of pr… |
| 1:47 | twenty-five twenty-five fifty | — |  | According to the team, the wall was first built between twenty-five fifty and twenty-fi… |
| 1:50 | did | — |  | And it did not stay the same. It was rebuilt around twenty-two hundred B.C., at the sta… |
| 3:05 | esparto | asparto |  | The fires preserved wood from the old defenses. They preserved seeds. And even pieces o… |
| 3:11 | long | lawn |  | But this hill was famous long before the new wall. Because of its pottery. |
| 3:27 | nineteen-oh-four nineteen-oh-four nineteen-oh-four | — |  | Bell Beakers are cups shaped like an upside-down bell. The name was introduced in ninet… |
| 3:58 | twenty eighteen | — |  | And then DNA added a twist. In twenty eighteen, a large genetic study found that the ea… |
| 4:16 | gene | jean |  | But in Britain, the Beaker style arrived together with new people. Within a few centuri… |
| 4:24 | nineteen sixty-three sixty-three | — |  | In the old excavations, from nineteen sixty-three to nineteen seventy, archaeologists f… |
| 4:25 | nineteen seventy | — |  | In the old excavations, from nineteen sixty-three to nineteen seventy, archaeologists f… |
| 4:28 | thirty-one thirty-one | — |  | In the old excavations, from nineteen sixty-three to nineteen seventy, archaeologists f… |
| 4:34 | wear | where |  | In the old excavations, from nineteen sixty-three to nineteen seventy, archaeologists f… |
| 4:35 | to | — |  | In the old excavations, from nineteen sixty-three to nineteen seventy, archaeologists f… |
| 4:37 | twenty eighteen | — |  | In twenty eighteen, a team from Granada and Gothenburg looked at where this ivory came … |
| 5:00 | four thousand | — |  | Asian elephant ivory, in the highlands of Granada, more than four thousand years ago. |
| 5:06 | has | is |  | And Orce is not alone. Asian elephant ivory has turned up at other Copper Age sites in … |
| 5:39 | twenty-two twenty-two hundred | — |  | It is named after El Argar, a site in Almería. It flourished from about twenty-two hund… |
| 5:47 | Argaric | argeric |  | Argaric people mined and worked bronze, silver and gold. Some researchers have even sug… |
| 6:18 | nineteen eighty-three eighty-three | — |  | In nineteen eighty-three, a team led by Josep Gibert announced a skull fragment from a … |
| 7:00 | ten | — |  | At another site near Orce, called Barranco León, scientists found a milk tooth from a c… |
| 7:02 | one point four | — |  | At another site near Orce, called Barranco León, scientists found a milk tooth from a c… |
| 7:31 | twenty twenty-seven twenty-seven | — |  | The current dig runs until March twenty twenty-seven. Next summer, the team will move i… |
| 7:41 | that | — |  | The current dig runs until March twenty twenty-seven. Next summer, the team will move i… |
| 7:42 | fifty | — |  | The current dig runs until March twenty twenty-seven. Next summer, the team will move i… |
| 7:44 | nine hundred and forty | — |  | A fence about nine hundred and forty meters long will protect the hill. And new roads, … |
| 8:04 | hut | hunt |  | The honest answer is, we don't know yet. The archaeologists say the hut helps them unde… |
| 8:08 | — | but |  | The honest answer is, we don't know yet. The archaeologists say the hut helps them unde… |

Not listed: 1 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
