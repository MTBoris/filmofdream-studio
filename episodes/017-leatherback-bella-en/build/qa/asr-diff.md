# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1378 words compared (numbers and punctuation ignored); **38 differences** to listen to, 8 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:12 | Crucita | crisita | name | It's January 2026, on Crucita beach. A giant turtle drags herself out of the surf. |
| 4:24 | Baulas | balas | name | In Las Baulas National Park, in Costa Rica, more than a thousand nestings were counted … |
| 4:53 | Chelonian | colonial | name | That is the backdrop for some surprising news. In October 2026, a new study came out in… |
| 4:59 | Jos | jose | name | That is the backdrop for some surprising news. In October 2026, a new study came out in… |
| 5:24 | Crucita | cressida | name | And here is what they found. In the 2025 to 2026 nesting season, leatherbacks laid a re… |
| 5:26 | Manab | manabi | name | And here is what they found. In the 2025 to 2026 nesting season, leatherbacks laid a re… |
| 6:18 | Ni a | nina | name | So why are leatherbacks coming to Ecuador? The scientists noticed a pattern. Over the l… |
| 6:51 | Dari n | darien | name | And Ecuador is not the only good sign. In August 2026, three leatherbacks laid one hund… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:29 | forty-seven forty-seven | — |  | Two nights later, she comes back to a quieter stretch of the beach, and lays forty-seve… |
| 0:39 | sixteen hundred | — |  | But Ecuador is not where turtles like her usually nest. Their usual beaches are in Mexi… |
| 1:04 | two thousand | — |  | Our heroine is a leatherback sea turtle. It is the largest turtle alive today. Adults g… |
| 1:06 | nine hundred | — |  | Our heroine is a leatherback sea turtle. It is the largest turtle alive today. Adults g… |
| 1:24 | four centimeters | cm |  | And unlike every other sea turtle, she has no hard shell. Her back is covered with thic… |
| 1:31 | four thousand | — |  | And this turtle is a record-breaker. She can dive more than a kilometer down, about fou… |
| 1:35 | eighty-five eighty-five | — |  | And this turtle is a record-breaker. She can dive more than a kilometer down, about fou… |
| 1:42 | eighteen | — |  | Her body also stays warmer than the water around her. By some estimates, it can be as m… |
| 2:10 | ninety-five ninety-five percent | — |  | A jellyfish is almost entirely water, about ninety-five percent. So a leatherback has t… |
| 2:34 | ten thousand | — |  | Chasing those jellyfish, leatherbacks make enormous journeys. Some swim more than ten t… |
| 2:36 | sixteen thousand | — |  | Chasing those jellyfish, leatherbacks make enormous journeys. Some swim more than ten t… |
| 2:42 | seven thousand | — |  | Turtles from the western Pacific cross the entire ocean, about seven thousand miles, or… |
| 2:44 | eleven thousand | — |  | Turtles from the western Pacific cross the entire ocean, about seven thousand miles, or… |
| 3:05 | one hundred fifty | — |  | And scientists have spotted them as far north as British Columbia, in Canada. More than… |
| 3:18 | eight | — |  | Every two to four years, a female returns to a tropical beach to nest. Each season she … |
| 3:19 | twelve | — |  | Every two to four years, a female returns to a tropical beach to nest. Each season she … |
| 3:22 | a hundred | — |  | In the sand she digs a pit and lays about a hundred eggs on average. Then she covers th… |
| 4:22 | ninety percent | — |  | The eastern Pacific leatherbacks are going through hard times. Since the 1980s, their n… |
| 4:32 | twenty | — |  | In Las Baulas National Park, in Costa Rica, more than a thousand nestings were counted … |
| 4:56 | twenty-one twenty-one | — |  | That is the backdrop for some surprising news. In October 2026, a new study came out in… |
| 5:04 | forty-five forty-five | — |  | The team pulled together more than forty-five years of records from the coast of Ecuado… |
| 5:14 | is | s |  | And here is what they found. In the 2025 to 2026 nesting season, leatherbacks laid a re… |
| 5:34 | hatch | hatched |  | And these nests are doing well. The clutches hold about as many eggs as on the usual no… |
| 6:02 | one hundred forty-six forty-six | — |  | Over the season, Bella laid one hundred forty-six eggs. From them, one hundred thirty-f… |
| 6:05 | one hundred thirty-four thirty-four | — |  | Over the season, Bella laid one hundred forty-six eggs. From them, one hundred thirty-f… |
| 6:08 | ninety-two ninety-two | — |  | Over the season, Bella laid one hundred forty-six eggs. From them, one hundred thirty-f… |
| 6:16 | ten | — |  | So why are leatherbacks coming to Ecuador? The scientists noticed a pattern. Over the l… |
| 6:48 | one hundred seventy-eight seventy-eight | — |  | And Ecuador is not the only good sign. In August 2026, three leatherbacks laid one hund… |
| 6:56 | ten | — |  | And Ecuador is not the only good sign. In August 2026, three leatherbacks laid one hund… |
| 7:50 | one hundred thirty-four thirty-four | — |  | From Bella's nests, one hundred thirty-four hatchlings made it out of the sand, and the… |

Not listed: 0 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
