# ASR check: what the recogniser heard vs narration.txt

Audio `out/narration.wav`, faster-whisper `medium`, en. 1425 words compared (numbers and punctuation ignored); **29 differences** to listen to, 11 of them in names / stress-marked words / homographs.

Recognition shows wrong words and mangled names, **not stress**: рóга / рогá look the same in text. A difference is a place to LISTEN to, not always an error (Whisper also mishears).

## Names, stress-marked words, homographs

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:29 | Betelgeuse | beetlejuice | name | Why did Betelgeuse fade? Who is hiding right next to it? And when will it finally blow up? |
| 4:35 | Betelgeuse | beetlejuice | name | The companion is about two hundred fifty times fainter than Betelgeuse. And it sits ver… |
| 5:04 | Alopeke | allopeak | name | The trick was a special camera built by NASA, called 'Alopeke. It takes thousands of ve… |
| 5:31 | Siwarha | suwara | name | It was given the name Siwarha. In Arabic, that means "her bracelet." It's a lovely fit:… |
| 5:37 | Betelgeuse | beetlejuice | name | It was given the name Siwarha. In Arabic, that means "her bracelet." It's a lovely fit:… |
| 6:05 | Betelgeuse | beetlejuice | name | Then, in January 2026, came new support. Using years of data from Hubble and from teles… |
| 6:17 | Betelgeuse | beetlejuice | name | And this discovery may explain more than just Betelgeuse. Many other red supergiants ha… |
| 6:36 | Siwarha | saguaro | name | So what kind of star is Siwarha? By estimates, it's about one and a half times as massi… |
| 6:52 | Betelgeuse | beetle juice | name | Here's the amazing part. Both stars were born together, about ten million years ago. Bu… |
| 8:04 | Siwarha | saguaro | name | And that six-year rhythm is most likely explained by a small companion star named Siwar… |
| 8:39 | Betelgeuse | beetlejuice | name | And subscribe to Film of Dream, so you won't miss what astronomers see when they look a… |

## Other differences

| time | expected | heard | flags | sentence |
|---|---|---|---|---|
| 0:44 | Betelgeuse | beetlejuice |  | Betelgeuse is easy to find. On a winter evening, look for the constellation Orion: thre… |
| 1:09 | al-Jawza | jazza |  | Its name comes from Arabic. It's usually translated as "the hand of al-Jawza'," a femal… |
| 1:20 | seven hundred | — |  | So how big is it? By some estimates, its radius is about seven hundred times the radius… |
| 1:36 | four hundred | — |  | More than four hundred million Suns could fit inside it. |
| 1:40 | six hundred fifty | — |  | And it's far away. Roughly six hundred fifty to seven hundred twenty-five light-years f… |
| 1:41 | seven hundred twenty-five twenty-five | — |  | And it's far away. Roughly six hundred fifty to seven hundred twenty-five light-years f… |
| 1:55 | thirteen hundred | — |  | But even so, here is something strange. The light that showed us the Great Dimming left… |
| 2:47 | two hundred thousand | — |  | Between September and November 2019, Hubble saw material rushing up from the star's sur… |
| 2:58 | two | — |  | The lead scientist, Andrea Dupree, said this material was two to four times more lumino… |
| 2:58 | four | — |  | The lead scientist, Andrea Dupree, said this material was two to four times more lumino… |
| 3:21 | thirty | — |  | This star loses material thirty million times faster than our Sun. And during that thre… |
| 3:45 | four hundred twenty | — |  | Its brightness changes in two rhythms. The short one lasts about four hundred twenty da… |
| 4:33 | two hundred fifty | — |  | The companion is about two hundred fifty times fainter than Betelgeuse. And it sits ver… |
| 4:56 | eight-meter | — |  | Then Steve Howell, a senior research scientist at NASA's Ames Research Center in Califo… |
| 6:49 | ten | — |  | Here's the amazing part. Both stars were born together, about ten million years ago. Bu… |
| 6:52 | raced | race |  | Here's the amazing part. Both stars were born together, about ten million years ago. Bu… |
| 7:08 | ten thousand | — |  | According to the calculations, in about ten thousand years, Betelgeuse will swallow it. |
| 7:16 | hundred thousand | — |  | As for Betelgeuse itself, it could explode at any moment within the next hundred thousa… |

Not listed: 2 places where only the recogniser's spelling differs but the sound is the same (гарпун/горпун, доггер-банка/доггер банка) - see the json.
