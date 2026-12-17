# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1407 words compared (numbers and punctuation ignored); **63 differences** to listen to, 12 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:29 | subscribe to Film of Dream | — | name | If you like true stories about nature that you won't find in the news, subscribe to Fil… |
| 1:14 | Veredas | vareda s | name | The park is called Veredas do Peruassu. It lies in the north of Minas Gerais, and cover… |
| 1:15 | Peruassu | pero assu | name | The park is called Veredas do Peruassu. It lies in the north of Minas Gerais, and cover… |
| 1:34 | Veredas | veritas | name | But the park is named after something wetter. Veredas. Wet, green places inside the sav… |
| 1:48 | Peruassu | peroacea | name | The park also overlaps a protected area named after a famous neighbor, the Peruassu caves. |
| 2:04 | Peruassu | peroassu | name | The name Peruassu comes from the Xakriaba people. It is said to mean "big hole". |
| 2:05 | Xakriaba | zacriaba | name | The name Peruassu comes from the Xakriaba people. It is said to mean "big hole". |
| 2:54 | Tapir | taper | name | Even the name is old. "Tapir" comes from the Tupi language of Brazil, from a word meani… |
| 3:35 | Peruassu | paroassu | name | Around that time, people were already living in the Peruassu valley. |
| 5:27 | Leucistic tapirs | lecystic tapers | name | Pale tapirs have been seen before. Leucistic tapirs in Ecuador and Colombia. An albino … |
| 5:30 | An | and | name | Pale tapirs have been seen before. Leucistic tapirs in Ecuador and Colombia. An albino … |
| 5:41 | Cerrado | serrato | name | But according to the scientists, this is the first time a tapir with a pigmentation ano… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:05 | tapir | taper |  | At dusk, in a dry corner of Brazil, a hidden camera clicked. A tapir walked out of the … |
| 0:14 | tapir | taper |  | Scientists had never recorded a tapir like this one before. |
| 0:18 | an | in |  | So what happened to her? Is she an albino? Is she sick? And does a white coat put her i… |
| 0:39 | twenty twenty-four twenty-four | — |  | From September to the middle of December twenty twenty-four, scientists from a Brazilia… |
| 0:46 | thirty-nine thirty-nine | — |  | From September to the middle of December twenty twenty-four, scientists from a Brazilia… |
| 0:52 | three thousand | — |  | Together, they watched for more than three thousand camera-days. |
| 0:56 | tapirs three hundred and seven | tapers |  | The cameras recorded tapirs three hundred and seven times. Almost every time, it was an… |
| 1:01 | tapir | taper |  | The cameras recorded tapirs three hundred and seven times. Almost every time, it was an… |
| 1:03 | twenty-one twenty-one | — |  | But twenty-one times, it was her. Always at two cameras, about one and a half kilometer… |
| 1:19 | three hundred and ten | — |  | The park is called Veredas do Peruassu. It lies in the north of Minas Gerais, and cover… |
| 1:42 | tapir | taper |  | But the park is named after something wetter. Veredas. Wet, green places inside the sav… |
| 1:50 | twenty twenty-five twenty-five | — |  | In twenty twenty-five, they became a UNESCO World Heritage Site. Almost five hundred ca… |
| 1:55 | five hundred | — |  | In twenty twenty-five, they became a UNESCO World Heritage Site. Almost five hundred ca… |
| 2:01 | twelve thousand | — |  | In twenty twenty-five, they became a UNESCO World Heritage Site. Almost five hundred ca… |
| 2:12 | tapir | taper |  | The South American tapir is the largest native land mammal still living in the Amazon. … |
| 2:21 | one hundred and fifty | — |  | The South American tapir is the largest native land mammal still living in the Amazon. … |
| 2:22 | three hundred and twenty | — |  | The South American tapir is the largest native land mammal still living in the Amazon. … |
| 2:25 | seven hundred | — |  | The South American tapir is the largest native land mammal still living in the Amazon. … |
| 3:26 | twelve thousand | — |  | In North America, tapirs died out about twelve thousand years ago. In South America, th… |
| 3:41 | tapir | taper |  | A tapir eats leaves, fruit and seeds, then walks on, and drops the seeds far away, in a… |
| 3:52 | tapirs | tapers |  | In one study in Brazil, tapirs in a forest plot that had been burned every year dropped… |
| 3:56 | sixty-two sixty-two thousand | — |  | In one study in Brazil, tapirs in a forest plot that had been burned every year dropped… |
| 3:58 | one percent | — |  | In one study in Brazil, tapirs in a forest plot that had been burned every year dropped… |
| 4:02 | tapirs | tapers |  | And tapirs have been documented walking as far as twelve miles. That is about nineteen … |
| 4:04 | twelve | — |  | And tapirs have been documented walking as far as twelve miles. That is about nineteen … |
| 4:06 | nineteen | — |  | And tapirs have been documented walking as far as twelve miles. That is about nineteen … |
| 4:13 | tapir | taper |  | Now, back to our tapir. |
| 4:30 | tapir | taper |  | There is one more, smaller white patch, low on her left front leg. The rest of her has … |
| 4:31 | — | and |  | There is one more, smaller white patch, low on her left front leg. The rest of her has … |
| 4:46 | tapir | taper |  | In five of the recordings, she was not alone. Walking beside her was a calf. A perfectl… |
| 4:48 | tapir | taper |  | In five of the recordings, she was not alone. Walking beside her was a calf. A perfectl… |
| 5:19 | normal eyes | normalize |  | And the third is piebaldism. Sharp, uneven white patches. Different on the left side an… |
| 5:26 | tapirs | tapers |  | Pale tapirs have been seen before. Leucistic tapirs in Ecuador and Colombia. An albino … |
| 5:31 | tapir | taper |  | Pale tapirs have been seen before. Leucistic tapirs in Ecuador and Colombia. An albino … |
| 5:38 | tapir | taper |  | But according to the scientists, this is the first time a tapir with a pigmentation ano… |
| 5:54 | neural crest | neurocrest |  | In a very young embryo, the cells that will later make color are born in one place, cal… |
| 6:38 | tapir | taper |  | Here in South America, scientists have recorded piebaldism in several kinds of deer, in… |
| 6:40 | tapir Tapirs | taper tapers |  | But is it dangerous to be a white tapir? |
| 6:47 | tapirs | tapers |  | Tapirs are mostly active at night and at dusk. And jaguars and pumas are known to attac… |
| 7:08 | thirteen | — |  | That matters, because tapirs have very few babies. A pregnancy lasts about thirteen mon… |
| 7:20 | tapir | taper |  | Could one white tapir be a warning sign? The researchers mention one possibility. If gr… |
| 7:24 | tapirs | tapers |  | Could one white tapir be a warning sign? The researchers mention one possibility. If gr… |
| 7:37 | tapirs | tapers |  | The scientists are careful here. They think this is most likely a rare, random event. O… |
| 7:45 | tapirs | tapers |  | Only genetic studies can tell for sure. Earlier big surveys here had found no tapirs li… |
| 7:54 | twenty seventeen | — |  | In this protected landscape, it is only the second rare color case documented in mammal… |
| 8:01 | twenty twenty-four twenty-four | — |  | And the park has its problems. A water source is drying up. And in twenty twenty-four, … |
| 8:03 | veredas | veritas |  | And the park has its problems. A water source is drying up. And in twenty twenty-four, … |
| 8:10 | tapirs | tapers |  | That is why the researchers stress one thing. Healthy tapirs need connected land, and o… |
| 8:12 | tapirs | tapers |  | That is why the researchers stress one thing. Healthy tapirs need connected land, and o… |
| 8:15 | tapir | taper |  | So, what happened to the white tapir? |
| 8:29 | tapir | taper |  | She is a piebald tapir. According to the researchers, the first documented one. And she… |

Not listed: 0 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
