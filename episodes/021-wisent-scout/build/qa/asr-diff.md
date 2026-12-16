# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1408 words compared (numbers and punctuation ignored); **96 differences** to listen to, 23 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:03 | Mavrikoshka | mavrakashka | name | This summer, tourists photographed a male wisent on the slope of a mountain called Mavr… |
| 1:20 | Guzeripl | guzerapal | name | He was standing next to a famous hiking trail, route number thirty. Its name is simple.… |
| 1:26 | Khuko | cucco | name | Then three camera traps along a ridge called Khuko recorded wisent passing by, several … |
| 1:34 | Khuko | cucco | name | Then three camera traps along a ridge called Khuko recorded wisent passing by, several … |
| 1:38 | Sergei Trepet | sergey treypet | name | A leading researcher at the reserve, Sergei Trepet, did the math. In a straight line fr… |
| 1:41 | Guzeripl | guzerapal | name | A leading researcher at the reserve, Sergei Trepet, did the math. In a straight line fr… |
| 3:27 | Kaukasus | caucasus | name | He was born in the Caucasus Mountains in nineteen-oh-seven. A year later, he was taken … |
| 3:41 | Kaukasus | caucasus | name | Today, every wisent in the world comes from just twelve ancestors. And Kaukasus is one … |
| 4:13 | Askania-Nova Askania-Nova | iskanyinova | name | In June nineteen forty, an expedition chose animals at Askania-Nova, a famous steppe re… |
| 4:21 | Zhuravl | zirvil | name | In June nineteen forty, an expedition chose animals at Askania-Nova, a famous steppe re… |
| 4:25 | Zhanka | janka | name | In June nineteen forty, an expedition chose animals at Askania-Nova, a famous steppe re… |
| 4:27 | Yerunya | yarunia | name | In June nineteen forty, an expedition chose animals at Askania-Nova, a famous steppe re… |
| 4:44 | Valkiriya | valkyria | name | On the seventh of October, nineteen forty, the first calf was born in the reserve. The … |
| 6:00 | Khamyshki Dakhovskaya | kamishki dachovskaya | name | About two hundred years ago, wisent herds made long seasonal journeys. In winter, they … |
| 6:02 | Psebay | seabay | name | About two hundred years ago, wisent herds made long seasonal journeys. In winter, they … |
| 6:10 | Belaya | belia | name | In the nineteen eighties, when there were many wisent again, the zoologist Nemtsev reco… |
| 6:27 | Belaya | belia | name | And in January twenty twenty-six, a camera trap in the Belaya River valley, near Guzeri… |
| 6:28 | Guzeripl | guzeripel | name | And in January twenty twenty-six, a camera trap in the Belaya River valley, near Guzeri… |
| 6:54 | Belaya | bellia | name | And for the first time, wisent were confirmed on the left bank of the Belaya. Exactly w… |
| 7:17 | Lagonaki | laginaki | name | In September and October, camera traps caught the wisent again. This time near the Lago… |
| 7:24 | Lagonaki | laginaki | name | And this matters. According to the scientists, the Lagonaki area could one day hold a l… |
| 7:35 | Lagonaki | laginaki | name | But there is a problem. Farm animals graze on Lagonaki and on the slopes of Mount Fisht… |
| 7:44 | Trepet | treypet | name | But there is a problem. Farm animals graze on Lagonaki and on the slopes of Mount Fisht… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:07 | wisent | wiscent |  | A wisent. A European bison. Standing on a high slope, far from where any bison had been… |
| 0:18 | wisent | wiscent |  | Then, along a quiet ridge, hidden cameras caught wisent passing again and again. Scient… |
| 0:31 | wisent | wissink |  | Why would one of the heaviest animals in Europe climb across a mountain range, toward t… |
| 0:53 | two thousand eight hundred | — |  | The place is the Caucasus Nature Reserve, in the south of Russia. It covers about two t… |
| 1:01 | wisent | wiscent |  | This summer, tourists photographed a male wisent on the slope of a mountain called Mavr… |
| 1:10 | thirty | — |  | He was standing next to a famous hiking trail, route number thirty. Its name is simple.… |
| 1:42 | twenty-five twenty-five | — |  | A leading researcher at the reserve, Sergei Trepet, did the math. In a straight line fr… |
| 1:48 | forty Trepet | trapet |  | A leading researcher at the reserve, Sergei Trepet, did the math. In a straight line fr… |
| 2:06 | nine hundred and twenty | — |  | The European bison is the heaviest wild land animal still living in Europe. A big bull … |
| 2:08 | two thousand | — |  | The European bison is the heaviest wild land animal still living in Europe. A big bull … |
| 2:11 | two | — |  | The European bison is the heaviest wild land animal still living in Europe. A big bull … |
| 2:15 | s | — |  | They look heavy and slow. But the reserve's scientists describe something else. An adul… |
| 2:18 | wisent | wiscent |  | They look heavy and slow. But the reserve's scientists describe something else. An adul… |
| 2:23 | two point two | — |  | They look heavy and slow. But the reserve's scientists describe something else. An adul… |
| 2:26 | eleven | — |  | They look heavy and slow. But the reserve's scientists describe something else. An adul… |
| 2:36 | wisent | wiscent |  | But for a while, there were no wild wisent left anywhere on Earth. |
| 2:39 | eighteen sixties | — |  | In the eighteen sixties, the Caucasus still had about two thousand of them. By nineteen… |
| 2:42 | two thousand | — |  | In the eighteen sixties, the Caucasus still had about two thousand of them. By nineteen… |
| 2:43 | nineteen seventeen | — |  | In the eighteen sixties, the Caucasus still had about two thousand of them. By nineteen… |
| 2:47 | nineteen twenty-one twenty-one | — |  | In the eighteen sixties, the Caucasus still had about two thousand of them. By nineteen… |
| 2:52 | nineteen twenty-seven twenty-seven | — |  | Hunters and poachers did the rest. By nineteen twenty-seven, the last wild wisent of th… |
| 2:55 | wisent | wiscent |  | Hunters and poachers did the rest. By nineteen twenty-seven, the last wild wisent of th… |
| 3:02 | nineteen twenty-seven twenty-seven | — |  | In Poland, the last wild one had disappeared a few years earlier. In nineteen twenty-se… |
| 3:04 | forty-eight forty-eight wisent | wiscent |  | In Poland, the last wild one had disappeared a few years earlier. In nineteen twenty-se… |
| 3:10 | one hundred | — |  | Next year, it will be exactly one hundred years since that moment. |
| 3:20 | nineteen-oh-seven nineteen-oh-seven nineteen-oh-seven | — |  | He was born in the Caucasus Mountains in nineteen-oh-seven. A year later, he was taken … |
| 3:30 | nineteen twenty-five twenty-five | — |  | He lived in Germany until nineteen twenty-five. There, he had calves with wisent cows f… |
| 3:33 | wisent | wiscent |  | He lived in Germany until nineteen twenty-five. There, he had calves with wisent cows f… |
| 3:37 | wisent | wiscent |  | Today, every wisent in the world comes from just twelve ancestors. And Kaukasus is one … |
| 3:39 | twelve | — |  | Today, every wisent in the world comes from just twelve ancestors. And Kaukasus is one … |
| 3:47 | wisent | wiscent |  | So when the wild wisent of the Caucasus disappeared, a part of them was still alive. In… |
| 3:56 | wisent | wiscent |  | The plan to bring wisent back to the Caucasus started in the nineteen thirties. |
| 3:58 | nineteen thirties | — |  | The plan to bring wisent back to the Caucasus started in the nineteen thirties. |
| 4:00 | nineteen thirty-three thirty-three | — |  | In nineteen thirty-three, a purebred bull named Bodo was bought in Germany. According t… |
| 4:10 | nineteen forty | — |  | In June nineteen forty, an expedition chose animals at Askania-Nova, a famous steppe re… |
| 4:16 | first | — |  | In June nineteen forty, an expedition chose animals at Askania-Nova, a famous steppe re… |
| 4:18 | let | led |  | In June nineteen forty, an expedition chose animals at Askania-Nova, a famous steppe re… |
| 4:30 | wisent | wiscent |  | But these were not pure wisent. They were hybrids, crossed with American bison. |
| 4:35 | seventh | — |  | On the seventh of October, nineteen forty, the first calf was born in the reserve. The … |
| 4:35 | nineteen forty | — |  | On the seventh of October, nineteen forty, the first calf was born in the reserve. The … |
| 4:55 | nineteen fifty-two fifty-two | — |  | By nineteen fifty-two, there were about fifty animals. By nineteen sixty, more than two… |
| 4:57 | fifty | — |  | By nineteen fifty-two, there were about fifty animals. By nineteen sixty, more than two… |
| 4:59 | nineteen sixty | — |  | By nineteen fifty-two, there were about fifty animals. By nineteen sixty, more than two… |
| 5:01 | two hundred | — |  | By nineteen fifty-two, there were about fifty animals. By nineteen sixty, more than two… |
| 5:02 | nineteen eighty-six eighty-six | — |  | By nineteen fifty-two, there were about fifty animals. By nineteen sixty, more than two… |
| 5:03 | thirteen hundred and seventy | — |  | By nineteen fifty-two, there were about fifty animals. By nineteen sixty, more than two… |
| 5:19 | wisent | wiscent |  | Here, wisent live from about six or seven hundred meters up to about two thousand seven… |
| 5:20 | six | — |  | Here, wisent live from about six or seven hundred meters up to about two thousand seven… |
| 5:21 | seven hundred | — |  | Here, wisent live from about six or seven hundred meters up to about two thousand seven… |
| 5:22 | two thousand seven hundred | — |  | Here, wisent live from about six or seven hundred meters up to about two thousand seven… |
| 5:42 | three hundred and fifty | — |  | In spring, they follow the fresh green grass up the mountains. Their menu has about thr… |
| 5:46 | licks | lakes |  | In spring, they follow the fresh green grass up the mountains. Their menu has about thr… |
| 5:48 | wisent seem | wiscent seemed |  | And the wisent seem to remember something that people forgot. |
| 5:51 | two hundred | — |  | About two hundred years ago, wisent herds made long seasonal journeys. In winter, they … |
| 5:53 | wisent | wiscent |  | About two hundred years ago, wisent herds made long seasonal journeys. In winter, they … |
| 6:03 | nineteen eighties | — |  | In the nineteen eighties, when there were many wisent again, the zoologist Nemtsev reco… |
| 6:05 | wisent | wiscent |  | In the nineteen eighties, when there were many wisent again, the zoologist Nemtsev reco… |
| 6:16 | twenty twenty-five twenty-five | — |  | Then, in summer twenty twenty-five, the reserve counted more than fourteen hundred wise… |
| 6:20 | fourteen hundred wisent | wiscent |  | Then, in summer twenty twenty-five, the reserve counted more than fourteen hundred wise… |
| 6:21 | forty | — |  | Then, in summer twenty twenty-five, the reserve counted more than fourteen hundred wise… |
| 6:24 | twenty twenty-six twenty-six | — |  | And in January twenty twenty-six, a camera trap in the Belaya River valley, near Guzeri… |
| 6:43 | nine hundred and twenty wisent | wiscent |  | This July, scientists counted again. In one week, they saw about nine hundred and twent… |
| 6:47 | thirteen hundred and fifty | — |  | This July, scientists counted again. In one week, they saw about nine hundred and twent… |
| 6:48 | fourteen hundred | — |  | This July, scientists counted again. In one week, they saw about nine hundred and twent… |
| 6:52 | wisent | wiscent |  | And for the first time, wisent were confirmed on the left bank of the Belaya. Exactly w… |
| 7:15 | wisent | wiscent |  | In September and October, camera traps caught the wisent again. This time near the Lago… |
| 7:28 | wisent | wiscent |  | And this matters. According to the scientists, the Lagonaki area could one day hold a l… |
| 7:30 | wisent | wiscent |  | And this matters. According to the scientists, the Lagonaki area could one day hold a l… |
| 7:37 | of | — |  | But there is a problem. Farm animals graze on Lagonaki and on the slopes of Mount Fisht… |
| 7:45 | wisent | wiscent |  | But there is a problem. Farm animals graze on Lagonaki and on the slopes of Mount Fisht… |
| 8:04 | wisent | wiscent |  | So, why would a wisent walk forty kilometers across the mountains? |
| 8:04 | forty | — |  | So, why would a wisent walk forty kilometers across the mountains? |
| 8:23 | wisent | wiscent |  | A hundred years ago, the wild wisent of the Caucasus were gone. Today, more than a thou… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
