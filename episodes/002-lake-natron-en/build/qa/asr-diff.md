# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1386 words compared (numbers and punctuation ignored); **16 differences** to listen to, 4 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 4:21 | Brandt | brand | name | So how exactly do these birds die? Nobody knows for sure. Brandt himself said so. |
| 4:41 | Ol Doinyo Lengai | oel doinyolngi | name | Right next to the lake stands a volcano, Ol Doinyo Lengai. In the Maasai language, the … |
| 6:57 | Ewaso Ng iro | iweso ngairo | name | And that balance is very fragile. Most of the lake's water comes from one river, the Ew… |
| 8:13 | Film | — | name | And if you want more true stories that are stranger than any legend, subscribe to Film … |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:18 | twenty thirteen | — |  | In twenty thirteen, these photos went around the world. The headlines said it plainly: … |
| 1:05 | fifteen | — |  | But it is wide. About fifteen kilometers across, roughly nine miles. In the rainy seaso… |
| 1:07 | nine | — |  | But it is wide. About fifteen kilometers across, roughly nine miles. In the rainy seaso… |
| 1:46 | ten | — |  | Scientists measure how alkaline water is on the pH scale. Pure water sits at seven. Lak… |
| 2:07 | a hundred and six | — |  | On top of that, it is hot. In the hot season, the shallow water can reach a hundred and… |
| 2:10 | forty-one forty-one | — |  | On top of that, it is hot. In the hot season, the shallow water can reach a hundred and… |
| 2:32 | haloarchaea | halorchaea |  | Tiny salt-loving organisms called haloarchaea and cyanobacteria. Their cells carry brig… |
| 3:18 | Brandt | brant |  | Brandt was honest about what he did next. He picked them up from the shore and placed t… |
| 3:35 | twenty thirteen | — |  | Those pictures went into his book, Across the Ravaged Land, published in twenty thirtee… |
| 4:56 | five hundred | — |  | By volcano standards, that lava is cold: about five hundred to six hundred degrees Cels… |
| 4:57 | six hundred | — |  | By volcano standards, that lava is cold: about five hundred to six hundred degrees Cels… |
| 6:54 | — | well |  | And that balance is very fragile. Most of the lake's water comes from one river, the Ew… |

Not listed: 0 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
