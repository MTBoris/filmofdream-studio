# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1352 words compared (numbers and punctuation ignored); **30 differences** to listen to, 8 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 2:32 | Ischyropsalis | ischoropsilus | name | But our hunters belong to a very special group: the genus Ischyropsalis. |
| 4:55 | L pez-Alonso | lopez | name | Then a team from the University of Oviedo, led by Ricardo López-Alonso, decided to sort… |
| 5:30 | Ischyropsalis | ischoropsilus | name | The first is Ischyropsalis impressa. |
| 6:00 | Ischyropsalis aguerana | ischiropsalis agarana | name | The second is Ischyropsalis aguerana, named after the Agüera valley. |
| 6:03 | Ag era | aguirre | name | The second is Ischyropsalis aguerana, named after the Agüera valley. |
| 6:25 | Ag era | aguera | name | It lives only in deep caves, in a tiny area of the middle Agüera valley. |
| 6:40 | Ischyropsalis | ischoropsilus | name | The third is the newest find, Ischyropsalis damiani, from the region of Asturias. |
| 6:52 | Somines | samines | name | The team collected it themselves on October second, twenty twenty-three, in Elvira Cave… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:15 | nineteen ninety-three ninety-three | — |  | And one of them was caught in a cave back in nineteen ninety-three. It waited more than… |
| 0:18 | thirty | — |  | And one of them was caught in a cave back in nineteen ninety-three. It waited more than… |
| 1:22 | bite | — |  | There's a famous story about them. Daddy longlegs, it says, have the strongest venom in… |
| 1:49 | attacker | the hacker |  | The lost leg keeps jumping around for a while, because its nerves keep firing. While th… |
| 2:05 | four hundred and five | — |  | The first known harvestman fossils are about four hundred and five million years old. T… |
| 2:24 | six thousand seven hundred | — |  | Today, scientists know more than six thousand seven hundred species of harvestmen. |
| 2:41 | four | — |  | Their bodies are small, only about four to eight and a half millimeters long. But their… |
| 2:42 | eight | — |  | Their bodies are small, only about four to eight and a half millimeters long. But their… |
| 2:45 | pincer-like | genus are |  | Their bodies are small, only about four to eight and a half millimeters long. But their… |
| 2:46 | chelicerae | calisseri |  | Their bodies are small, only about four to eight and a half millimeters long. But their… |
| 3:35 | twenty thousand | — |  | Along the north coast of Spain rise the Cantabrian Mountains. Huge parts of them are ma… |
| 3:52 | twenty thousand | — |  | In just two Spanish regions, Cantabria and Asturias, about twenty thousand caves have b… |
| 5:00 | fifteen | — |  | They studied harvestmen from fifteen caves in the Cantabrian region. They looked at the… |
| 5:37 | two thousand four | — |  | Its type specimen, the one that officially carries the name, was collected in two thous… |
| 6:10 | nineteen ninety-three ninety-three | — |  | This is the one that waited. Its type specimen was collected in La Pasada Cave in April… |
| 6:13 | five | — |  | Its body is just over five millimeters long. Yet the first segment of its jaws alone is… |
| 6:18 | a | — |  | Its body is just over five millimeters long. Yet the first segment of its jaws alone is… |
| 6:36 | fifteen fifty-two fifty-two | — |  | And here's a funny detail from the paper: the ownership of this little area was dispute… |
| 6:47 | second twenty twenty-three twenty-three | — |  | The team collected it themselves on October second, twenty twenty-three, in Elvira Cave… |
| 7:20 | Ischyropsalis | ischoropsilus |  | Ischyropsalis damiani joins a group of species that live on the surface. The other two … |
| 7:30 | sixteen | — |  | Today, sixteen species of these harvestmen are recognized in northern Spain. Seven live… |
| 7:57 | two thousand | — |  | So far, only two of these cave harvestmen live inside protected areas of the European N… |

Not listed: 11 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
