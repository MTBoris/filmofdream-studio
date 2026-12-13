# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1414 words compared (numbers and punctuation ignored); **54 differences** to listen to, 5 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:52 | subscribe to Film of Dream | — | name | If you love the mysteries of nature that almost nobody is talking about yet, subscribe … |
| 1:31 | Gal pagos | galapagos | name | An American expedition was searching for warm springs on the ocean floor near the Galáp… |
| 4:27 | Chaetoderma shenloong | ketaderma shinlong | name | The new species was named Chaetoderma shenloong. In Chinese, shen means divine, and loo… |
| 4:33 | Chinese shen means divine and loong means dragon And that | — | name | The new species was named Chaetoderma shenloong. In Chinese, shen means divine, and loo… |
| 7:02 | Mereschkowski | marishkoski | name | Back in nineteen oh five, the biologist Konstantin Mereschkowski suggested that some pa… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:06 | three | — |  | Almost a mile beneath the surface of the South China Sea, there is black mud so starved… |
| 0:11 | forty | — |  | And forty centimeters down in that mud lives a dragon: a creature more than fifteen cen… |
| 0:16 | fifteen | — |  | And forty centimeters down in that mud lives a dragon: a creature more than fifteen cen… |
| 0:22 | twenty | — |  | And forty centimeters down in that mud lives a dragon: a creature more than fifteen cen… |
| 1:13 | twenty fifteen | — |  | This seep is called Haima. It was discovered in twenty fifteen, on the slope of the Sou… |
| 1:17 | one thousand three hundred and eighty | — |  | This seep is called Haima. It was discovered in twenty fifteen, on the slope of the Sou… |
| 1:24 | nineteen seventy-seven seventy-seven | — |  | To see why places like this excite biologists, we need to go back to nineteen seventy-s… |
| 1:42 | three thousand | — |  | A camera sled was towed over the bottom and took about three thousand photos. Only thir… |
| 1:44 | thirteen | — |  | A camera sled was towed over the bottom and took about three thousand photos. Only thir… |
| 1:55 | thirty centimeters | cm |  | Then the submersible Alvin went down. Clams up to thirty centimeters long. Crabs, an oc… |
| 1:57 | an | and |  | Then the submersible Alvin went down. Clams up to thirty centimeters long. Crabs, an oc… |
| 2:46 | nineteen eighty-one eighty-one | — |  | In nineteen eighty-one, her paper about bacteria inside the worm was published. The wor… |
| 2:56 | nineteen eighty-three eighty-three | — |  | Then, in nineteen eighty-three, similar oases of life were found at cold seeps too, in … |
| 3:00 | seeps too | seaps |  | Then, in nineteen eighty-three, similar oases of life were found at cold seeps too, in … |
| 3:03 | three | — |  | Then, in nineteen eighty-three, similar oases of life were found at cold seeps too, in … |
| 3:05 | Seeps | seaps |  | Seeps are calmer than hot vents. The gas leaks out slowly and steadily. So the animals … |
| 3:16 | two hundred and fifty | — |  | Seeps are calmer than hot vents. The gas leaks out slowly and steadily. So the animals … |
| 3:18 | twentieth | — |  | On the twentieth of September, twenty twenty-two, a Chinese research ship was working o… |
| 3:19 | twenty twenty-two twenty-two | — |  | On the twentieth of September, twenty twenty-two, a Chinese research ship was working o… |
| 3:25 | one thousand three hundred and eighty-five eighty-five | — |  | On the twentieth of September, twenty twenty-two, a Chinese research ship was working o… |
| 3:30 | sixty-centimeter | — |  | A remotely operated robot pushed a sixty-centimeter tube into the mud next to a colony … |
| 3:44 | a hundred and fifty-four fifty-four millimeters | mm |  | The biggest one was a hundred and fifty-four millimeters long and two centimeters wide.… |
| 3:46 | two centimeters | cm |  | The biggest one was a hundred and fifty-four millimeters long and two centimeters wide.… |
| 3:50 | mollusc | mollusk |  | It is a mollusc, but one without a shell. It belongs to a rare group called caudofoveat… |
| 3:54 | caudofoveates | caudophobiates |  | It is a mollusc, but one without a shell. It belongs to a rare group called caudofoveat… |
| 4:00 | a hundred and forty | — |  | Scientists know of about a hundred and forty species of caudofoveates. Most are only ab… |
| 4:02 | caudofoveates | caudophobiates |  | Scientists know of about a hundred and forty species of caudofoveates. Most are only ab… |
| 4:11 | forty | — |  | Scientists know of about a hundred and forty species of caudofoveates. Most are only ab… |
| 4:14 | caudofoveate | caudophovia |  | It is the first caudofoveate ever found in a place where life runs on chemosynthesis. A… |
| 4:23 | ten thousand | — |  | It is the first caudofoveate ever found in a place where life runs on chemosynthesis. A… |
| 4:43 | molluscs | mollusks |  | In Chinese legend, the divine dragon commands the clouds and the rain. It is also elusi… |
| 4:52 | twenty twenty-four twenty-four | — |  | The World Register of Marine Species picked it as one of the ten most remarkable new ma… |
| 4:56 | mollusc | mollusk |  | But the real mystery was inside. The mollusc's gut has almost disappeared. The radula, … |
| 5:01 | molluscs | mollusks |  | But the real mystery was inside. The mollusc's gut has almost disappeared. The radula, … |
| 5:17 | twenty twenty-six twenty-six | — |  | At the end of October twenty twenty-six, scientists from Hong Kong, mainland China and … |
| 5:29 | ten | — |  | Inside the cells of the gland there are little spheres, ten to fifteen micrometers acro… |
| 5:31 | fifteen | — |  | Inside the cells of the gland there are little spheres, ten to fifteen micrometers acro… |
| 5:35 | twenty | — |  | Inside the cells of the gland there are little spheres, ten to fifteen micrometers acro… |
| 5:44 | one thousand six hundred | — |  | Inside the cells of the gland there are little spheres, ten to fifteen micrometers acro… |
| 5:57 | dracosphera | dracospora |  | These spheres have no nucleus and no digestive vesicles. So they are not a separate cel… |
| 6:10 | mollusc | mollusk |  | There is almost no oxygen in the mud. The mollusc most likely reaches up for it with th… |
| 6:23 | mollusc | mollusk |  | The layers of membrane may slow the oxygen down, so the bacteria cannot grab it first. … |
| 6:25 | mollusc | mollusk |  | The mollusc probably also digests some of its bacteria. That way it gets what it cannot… |
| 6:59 | nineteen oh five | — |  | Back in nineteen oh five, the biologist Konstantin Mereschkowski suggested that some pa… |
| 7:07 | nineteen sixty-seven sixty-seven | — |  | In nineteen sixty-seven, Lynn Margulis developed the idea further. Her paper was reject… |
| 7:13 | fifteen | — |  | In nineteen sixty-seven, Lynn Margulis developed the idea further. Her paper was reject… |
| 7:25 | dracosphera | dracospora |  | The dracosphera is not a mitochondrion. It is a whole colony of bacteria living inside … |
| 8:01 | twenty | — |  | Maybe all of them at once. It is a farm behind twenty walls, where the mollusc grows it… |
| 8:03 | mollusc | mollusk |  | Maybe all of them at once. It is a farm behind twenty walls, where the mollusc grows it… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
