# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1410 words compared (numbers and punctuation ignored); **19 differences** to listen to, 1 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 2:02 | Ground | brown | name | A nest has plenty of enemies. Jays that steal eggs. Ground squirrels. And cowbirds, whi… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:06 | eighty | — |  | A few small birds dive at a snake many times their own length. Again and again. More th… |
| 0:31 | ones | one |  | If you love nature's little mysteries, the ones science still can't fully explain, subs… |
| 0:58 | epaulets | epaulettes |  | The male is coal black, with bright red patches on his shoulders, edged in yellow. When… |
| 1:04 | one hundred and fifty | — |  | It's one of the most numerous birds in North America. Recent estimates put the populati… |
| 1:17 | conk-la-ree conk-la-ree conk-la-ree | conch lorry |  | In spring the males reach the breeding grounds first. The females can arrive up to a mo… |
| 1:30 | epaulets | epaulettes |  | The females tend to choose the males with the most brilliant epaulets. Usually those ar… |
| 1:35 | fifteen | — |  | Up to fifteen females have been found nesting on a single male's territory. And he guar… |
| 2:48 | eighteen hundreds | — |  | Rattlesnakes are native here. But in the eighteen hundreds, west of the Cascade Range, … |
| 3:08 | out | — |  | Biologist Shelby Lawson and her colleagues at Oregon State University wanted to find ou… |
| 3:14 | twenty twenty-six twenty-six | — |  | Their results came out in the summer of twenty twenty-six, in the scientific journal Be… |
| 4:40 | eighty | — |  | And here is what the scientists saw. The blackbirds struck the gopher snake models more… |
| 4:52 | in | an |  | And it's not that they ignored the rattlesnake. The birds circled over it just the same… |
| 5:02 | nest | nests |  | There was another pattern too. While the nest still held eggs, the birds didn't strike … |
| 5:46 | recognized | recognize |  | Lawson is honest about it: the scientists don't know yet. Maybe the birds recognized th… |
| 6:52 | two thousand seven | — |  | In two thousand seven, scientists at the University of California, Davis, tested this w… |
| 7:02 | rattlesnakes | rattlesnake |  | When the rattlesnakes saw that warm tail, they became more cautious. They stayed coiled… |
| 7:46 | birds | bird |  | Maybe the birds somehow recognize the danger. Or maybe it's the features of a venomous … |
| 7:47 | recognize | recognized |  | Maybe the birds somehow recognize the danger. Or maybe it's the features of a venomous … |

Not listed: 1 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
