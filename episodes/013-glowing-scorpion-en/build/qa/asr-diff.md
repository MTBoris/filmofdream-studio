# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1431 words compared (numbers and punctuation ignored); **33 differences** to listen to, 9 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:18 | Salar de Ascot n | saladuascoten | name | Here lies the Salar de Ascotán. It's a white plain of salt, nearly two hundred and fift… |
| 1:46 | Mi o | mino | name | It begins at the foot of the Miño volcano, right by the Bolivian border. Its upper reac… |
| 2:15 | Salar de Ascot n | saladoa scotum | name | And near the Salar de Ascotán, at two sites between three thousand seven hundred and ju… |
| 2:37 | Brachistosternus | brachystostornus | name | It belongs to a genus called Brachistosternus. There are about fifty species in this ge… |
| 3:20 | ONE | — | name | On the second of December, twenty twenty-six, the species was described in the scientif… |
| 3:22 | Brachistosternus ascotan | brachystostornis ascotin | name | On the second of December, twenty twenty-six, the species was described in the scientif… |
| 3:30 | Salar de Ascot n | salidae ascotin | name | So far, this scorpion is known only from the area around the Salar de Ascotán and the v… |
| 3:32 | Ollag e | olig | name | So far, this scorpion is known only from the area around the Salar de Ascotán and the v… |
| 6:26 | Carl Kloock | karl kluc | name | There was another experiment, too. Biologist Carl Kloock exposed scorpions to ultraviol… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:02 | four | for |  | Night in the Atacama Desert, four kilometers above the sea. A team of scientists switch… |
| 0:53 | ten | — |  | It's thought to be ten to fifteen million years old, which would make it the oldest des… |
| 0:53 | fifteen | — |  | It's thought to be ten to fifteen million years old, which would make it the oldest des… |
| 1:21 | two hundred and fifty | — |  | Here lies the Salar de Ascotán. It's a white plain of salt, nearly two hundred and fift… |
| 1:29 | thirty-five thirty-five | — |  | Along its western edge, a railway runs for more than thirty-five kilometers. And behind… |
| 1:34 | twenty twenty-six twenty-six | — |  | In April twenty twenty-six, scientists from Chile and Argentina came up here. They were… |
| 2:17 | three thousand seven hundred | — |  | And near the Salar de Ascotán, at two sites between three thousand seven hundred and ju… |
| 2:20 | four thousand | — |  | And near the Salar de Ascotán, at two sites between three thousand seven hundred and ju… |
| 2:27 | three | — |  | It was a small scorpion, just three to four centimeters long. Yellowish, with a dark br… |
| 2:28 | four | — |  | It was a small scorpion, just three to four centimeters long. Yellowish, with a dark br… |
| 2:39 | fifty | — |  | It belongs to a genus called Brachistosternus. There are about fifty species in this ge… |
| 3:14 | second | — |  | On the second of December, twenty twenty-six, the species was described in the scientif… |
| 3:15 | twenty twenty-six twenty-six | — |  | On the second of December, twenty twenty-six, the species was described in the scientif… |
| 3:39 | name | named |  | And they name the possible threats to that tiny home directly: mining, and the pumping … |
| 4:46 | twenty-five twenty-five | — |  | Scorpions give birth to live young, an average of twenty-five at a time. The babies cli… |
| 4:52 | one | — |  | Scorpions give birth to live young, an average of twenty-five at a time. The babies cli… |
| 4:52 | fifty | — |  | Scorpions give birth to live young, an average of twenty-five at a time. The babies cli… |
| 5:26 | of | — |  | And some experts think the glow is simply a side effect of a special kind of shell, wit… |
| 6:54 | four hundred and thirty-seven thirty-seven | — |  | Scorpions have been on Earth for a very long time. The oldest known scorpions are about… |
| 7:02 | nineteen eighty-five eighty-five | — |  | Those fossils were dug up back in nineteen eighty-five. For more than thirty years they… |
| 7:04 | thirty | — |  | Those fossils were dug up back in nineteen eighty-five. For more than thirty years they… |
| 7:19 | — | well |  | Scorpions are masters of survival. Some of them have a metabolism ten times slower than… |
| 7:31 | five thousand | — |  | They live everywhere from sea coasts to snowy mountains, as high as five thousand meter… |
| 7:34 | four | for |  | They live everywhere from sea coasts to snowy mountains, as high as five thousand meter… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
