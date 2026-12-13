# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1430 words compared (numbers and punctuation ignored); **36 differences** to listen to, 11 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:10 | Gray | grey | name | In eighteen fifty, a gardener named John Gray moves here with his wife, Jess, and their… |
| 3:51 | Walley | wally | name | A professor from the Edinburgh Veterinary College, Thomas Walley, examined him and foun… |
| 4:14 | Brodie | brody | name | In eighteen seventy-three, across the street from the kirkyard, a small granite fountai… |
| 4:43 | Auld | old | name | The novel dressed the story up, and invented quite a lot. In the book, Bobby's master i… |
| 5:02 | Skye | sky | name | And in nineteen sixty-one, Disney made its own version, with a Skye terrier in the titl… |
| 5:42 | Bondeson | bonson | name | The historian Jan Bondeson, then a lecturer at Cardiff University, found more than sixt… |
| 5:57 | Bondeson | bonson | name | In Bondeson's view, Bobby wasn't mourning anybody. In his words, he was "a happy little… |
| 6:19 | Bondeson | bonson | name | And there's one more detail. Bondeson noticed that in the early drawings and descriptio… |
| 6:51 | Skye | sky | name | People even argue about the breed. Bobby is always called a Skye terrier, and that's th… |
| 7:03 | Dandie Dinmont | dandy dimmit | name | But in twenty twenty-two, a book came out with a different answer. Its author, Mike Mac… |
| 7:27 | Greyfriars | grayfriar s | name | A dog called Bobby really did live in Greyfriars Kirkyard. The Lord Provost really did … |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:34 | fourteen | — |  | They say he guarded his master's grave for fourteen years. But one historian is convinc… |
| 0:57 | nineteenth | — |  | Edinburgh, the middle of the nineteenth century. An old city built on a rock: narrow la… |
| 1:07 | eighteen fifty | — |  | In eighteen fifty, a gardener named John Gray moves here with his wife, Jess, and their… |
| 1:42 | eighteen fifty-eight fifty-eight | — |  | But John is sick with tuberculosis. In February eighteen fifty-eight, he dies. |
| 2:20 | eighteen sixty-one sixty-one | — |  | Then, in eighteen sixty-one, Edinburgh gets a new sound. A gun at the castle that fires… |
| 2:30 | harbor | harbour |  | Then, in eighteen sixty-one, Edinburgh gets a new sound. A gun at the castle that fires… |
| 3:00 | Eighteen sixty-seven sixty-seven | — |  | Eighteen sixty-seven. Edinburgh brings in a new rule: every dog must have a license. |
| 3:33 | eighteen sixty-seven sixty-seven | — |  | He gave the dog a collar with a brass plate. The inscription reads: "Greyfriars Bobby, … |
| 3:43 | eighteen seventy-two seventy-two | — |  | Bobby died in January eighteen seventy-two. He was about sixteen years old. |
| 3:46 | sixteen | — |  | Bobby died in January eighteen seventy-two. He was about sixteen years old. |
| 3:58 | eighteen seventy-three seventy-three | — |  | In eighteen seventy-three, across the street from the kirkyard, a small granite fountai… |
| 4:28 | nineteen twelve | — |  | But Bobby's worldwide fame didn't come from Edinburgh newspapers. It came from a book. … |
| 4:49 | nineteen forty-nine forty-nine | — |  | Then came the movies. First, in nineteen forty-nine, a film based on the book, in which… |
| 4:58 | nineteen sixty-one sixty-one | — |  | And in nineteen sixty-one, Disney made its own version, with a Skye terrier in the titl… |
| 5:17 | patina | patino |  | Under all those fingers, the bronze shines like gold, and the dark patina wears away. I… |
| 5:19 | twenty thirteen | — |  | Under all those fingers, the bronze shines like gold, and the dark patina wears away. I… |
| 5:21 | be | — |  | Under all those fingers, the bronze shines like gold, and the dark patina wears away. I… |
| 5:27 | nineteen eighty-one eighty-one | — |  | As for Bobby's own grave, it only got a headstone in nineteen eighty-one. It was put up… |
| 5:45 | sixty | — |  | The historian Jan Bondeson, then a lecturer at Cardiff University, found more than sixt… |
| 5:48 | nineteenth-century | — |  | The historian Jan Bondeson, then a lecturer at Cardiff University, found more than sixt… |
| 6:34 | eighteen sixty-seven sixty-seven | — |  | He suggests that the first Bobby died around eighteen sixty-seven, and was quietly repl… |
| 6:55 | twenty twenty-two twenty-two | — |  | But in twenty twenty-two, a book came out with a different answer. Its author, Mike Mac… |
| 7:07 | sixty | — |  | But in twenty twenty-two, a book came out with a different answer. Its author, Mike Mac… |
| 7:32 | collar | caller |  | A dog called Bobby really did live in Greyfriars Kirkyard. The Lord Provost really did … |
| 7:40 | was | — |  | But how many years he waited, whether there was one dog or two, and whether he was wait… |

Not listed: 5 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
