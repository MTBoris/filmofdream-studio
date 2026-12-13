# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1423 words compared (numbers and punctuation ignored); **37 differences** to listen to, 15 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 1:44 | Lisha | leisha | name | The two heroines of our story are adult females named Amelia and Lisha. They are half-s… |
| 2:00 | Lisha | leisha | name | They're not exactly friends. They rarely spend time together, they hardly ever groom ea… |
| 2:23 | Lisha | leisha | name | Amelia walked over and climbed onto a rock under the tree. Lisha joined her on the rock… |
| 2:49 | Lisha | leisha | name | Every time, the roles were the same. Lisha was the base. Amelia was the climber. |
| 2:57 | Lisha | leesha | name | The most interesting video was filmed in June twenty twenty-five. In it, Lisha walks up… |
| 3:47 | Levitzky | levitsky | name | The study's lead author, Michael Levitzky of Tel Aviv University, says that Lisha seems… |
| 4:06 | Levitzky | levitsky | name | And for gorillas, that matters a lot. As Levitzky points out, for many years gorillas w… |
| 4:23 | Mbeli Bai | mbele bay | name | It happened at a forest clearing called Mbeli Bai, in the north of the Republic of the … |
| 4:48 | Efi | effie | name | A month and a half later, another female, Efi, pushed a dry shrub trunk into the ground… |
| 5:12 | K hler | kohler | name | From nineteen fourteen to nineteen twenty, German psychologist Wolfgang Köhler ran a ch… |
| 5:36 | K hler | kohler | name | But in Köhler's experiments, each ape solved the problem alone. Working as a pair is an… |
| 6:16 | Bwambale | womble | name | They also chose whom to call. The top male, Mawa, was a bad partner: he often didn't wa… |
| 6:22 | Bwambale | womble | name | They also chose whom to call. The top male, Mawa, was a bad partner: he often didn't wa… |
| 7:23 | Lisha | lesha | name | The scientists in Tel Aviv think it was a team. Lisha didn't just stand under her siste… |
| 8:03 | Lisha | leisha | name | If you were Lisha, would you offer your back, knowing that your sister might not share … |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:49 | nineteen seventy-four seventy-four | — |  | This story takes place in Israel, at the Ramat Gan Safari, a park right next to Tel Avi… |
| 0:52 | fifteen hundred | — |  | Today, about fifteen hundred animals of some two hundred species live here, on a hundre… |
| 0:54 | two hundred | — |  | Today, about fifteen hundred animals of some two hundred species live here, on a hundre… |
| 0:55 | a hundred | — |  | Today, about fifteen hundred animals of some two hundred species live here, on a hundre… |
| 1:01 | nineteen ninety-seven ninety-seven | — |  | Today, about fifteen hundred animals of some two hundred species live here, on a hundre… |
| 1:16 | seventy | — |  | An adult gorilla weighs somewhere between seventy and a hundred and eighty kilograms. T… |
| 1:17 | a hundred and eighty | — |  | An adult gorilla weighs somewhere between seventy and a hundred and eighty kilograms. T… |
| 1:20 | thirty | — |  | An adult gorilla weighs somewhere between seventy and a hundred and eighty kilograms. T… |
| 2:02 | twenty twenty-four twenty-four | — |  | In September twenty twenty-four, the keepers noticed something odd. The sisters were ea… |
| 2:43 | twenty twenty-one twenty-one | — |  | And it turned out this was no accident. The cameras had already caught the same trick b… |
| 2:45 | twenty twenty-five twenty-five | — |  | And it turned out this was no accident. The cameras had already caught the same trick b… |
| 2:54 | twenty twenty-five twenty-five | — |  | The most interesting video was filmed in June twenty twenty-five. In it, Lisha walks up… |
| 3:14 | twenty twenty-four twenty-four | — |  | Sharing the prize, though, is a different story. After the twenty twenty-four episode, … |
| 3:19 | twenty twenty-five twenty-five | — |  | Sharing the prize, though, is a different story. After the twenty twenty-four episode, … |
| 3:27 | seem | seemed |  | The scientists' conclusion: getting food together and sharing it seem to be two separat… |
| 4:19 | two thousand five | — |  | For a long time, nobody had seen wild gorillas use tools. Scientists described the firs… |
| 5:07 | nineteen fourteen | — |  | From nineteen fourteen to nineteen twenty, German psychologist Wolfgang Köhler ran a ch… |
| 5:09 | nineteen twenty | — |  | From nineteen fourteen to nineteen twenty, German psychologist Wolfgang Köhler ran a ch… |
| 5:29 | K hler | kohler |  | Köhler concluded that chimpanzees could do more than just try things at random until so… |
| 5:41 | two thousand six | — |  | In two thousand six, scientists from the Max Planck Institute tested this with chimpanz… |
| 6:27 | twenty eleven | — |  | A similar experiment was done with elephants, in Thailand, in twenty eleven. Twelve ele… |
| 6:40 | forty-five forty-five | — |  | The elephants learned to wait for a partner, for up to forty-five seconds. And one youn… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
