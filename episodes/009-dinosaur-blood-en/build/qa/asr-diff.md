# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1380 words compared (numbers and punctuation ignored); **25 differences** to listen to, 7 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:56 | Cear | serra | name | Our story starts in 2008, in northeastern Brazil. In the state of Ceará there is a gyps… |
| 1:37 | Aratasaurus | erratosaurus | name | In 2020, the dinosaur was described and given its name: Aratasaurus. In the Tupi langua… |
| 1:54 | Aratasaurus | erratosaurus | name | So what was it like? Aratasaurus was a theropod, the same big group that includes Tyran… |
| 2:28 | Kliti | cliddy | name | A team led by geochemist Kliti Grice of Curtin University in Australia decided to look … |
| 5:30 | T | tea | name | In the same bone she found a special tissue that female birds build up before they lay … |
| 6:32 | Kliti | cliddy | name | And the cells could have changed shape after death. Kliti Grice points out that nobody … |
| 7:54 | Kliti | cliddy | name | And the most exciting part may still be ahead. Kliti Grice says the team now has method… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:00 | One hundred fifteen | — |  | One hundred fifteen million years ago, a small meat-eating dinosaur died in what is now… |
| 0:31 | a hundred and fifteen | — |  | Can anything from blood really survive a hundred and fifteen million years? And why doe… |
| 1:22 | second | — |  | On September second, 2018, a huge fire broke out in the museum, and most of its collect… |
| 1:40 | ara | era |  | In 2020, the dinosaur was described and given its name: Aratasaurus. In the Tupi langua… |
| 2:02 | three | — |  | About three meters long, roughly ten feet, and around thirty-four kilograms, about seve… |
| 2:04 | ten | — |  | About three meters long, roughly ten feet, and around thirty-four kilograms, about seve… |
| 2:06 | thirty-four thirty-four | — |  | About three meters long, roughly ten feet, and around thirty-four kilograms, about seve… |
| 2:08 | seventy-five seventy-five | — |  | About three meters long, roughly ten feet, and around thirty-four kilograms, about seve… |
| 2:12 | four | — |  | About three meters long, roughly ten feet, and around thirty-four kilograms, about seve… |
| 4:14 | hausmannite | cosmonite |  | Decay slowed down. Then the structures began to fill with minerals. Inside them, the te… |
| 4:41 | thirty | — |  | She is an American scientist who has spent more than thirty years searching dinosaur bo… |
| 4:48 | Twenty | — |  | Twenty years ago, Schweitzer became famous for a discovery much like this one. In Monta… |
| 4:57 | sixty-eight sixty-eight | — |  | Twenty years ago, Schweitzer became famous for a discovery much like this one. In Monta… |
| 5:05 | nine hundred | — |  | To fly its bones out by helicopter, they had to break apart a huge block of rock weighi… |
| 6:09 | hausmannite | hosmonite |  | She also says the heme signal comes from the whole bone, not only from the oval structu… |
| 6:23 | hausmannite | hosmonite |  | The authors have an answer. In their view, the hausmannite formed later, while the bone… |
| 6:36 | hundred-and-fifteen-million-year-old hundred-and-fifteen-million-year-old hundred-and-fifteen-million-year-old | — |  | And the cells could have changed shape after death. Kliti Grice points out that nobody … |
| 7:51 | — | and |  | And the most exciting part may still be ahead. Kliti Grice says the team now has method… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
