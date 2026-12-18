# 025 — Рыба в очках: студент Киотского университета доказал, что цихлиды видят расстояние двумя глазами

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** смешное / удивительное (после загадочных 023 и 024). Без трагедий; рыбам в опыте вреда нет (очки и корм).
**Длина:** 1388 слов. После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** A Student Put Prism Goggles on a Fish. Then It Started Missing Its Food
**Запасные:** «Scientists Gave a Fish Goggles to Find Out If It Sees in 3D» · «Mantis, Cuttlefish, and Now a Fish: Why Scientists Keep Putting Glasses on Animals»
**Обложка (кодом):** кадр с полосатой цихлидой (Commons или Pixabay), крупно «FISH IN / GOGGLES?», плашка «it missed its food». Фото Киотского университета (рыба в очках) — **не брать**: лицензия не указана.

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников. Источник — **японский**: пресс-релиз Киотского университета 14.12.2026 (страница + PDF), статья Oda & Satoh, *Journal of Comparative Psychology*, онлайн 10.12.2026 (doi:10.1037/com0000463). По-английски — только маленький сайт japan.co.jp (16.12) и агрегатор newsminimalist; крупной англоязычной прессы нет.
- Свежесть: статья 8 дней назад, пресс-релиз 4 дня назад — приоритет 1.
- Проверка YouTube 2026-12-18 — workflow **YouTube - topic search** (run 50376544349), запросы: «fish goggles depth perception», «cichlid binocular vision goggles», «fish prism goggles Kyoto», «fish 3D vision stereopsis», «convict cichlid distance experiment», «魚 ゴーグル 立体視»:
  - EN — **ни одного видео о рыбе в очках**; только 52-секундный дайджест «Asia Science in 60 Seconds | 14–20 Dec 2026». Много Shorts и роликов 2020 г. про каракатиц в 3D-очках — это другая (старая) история, у нас она — контекст.
  - JA — Shorts 0:56, 1:05, 1:03, 1:33 и ролик 6:33 (1 просмотр, новостной канал); ES — Short 0:24.
  - Итог: приоритет 1 (на английском видео нет).
- Отброшенные темы (тот же запуск):
  - Древнейшая окаменелость гребнистого крокодила на Тайване (N+1 18.12, *R. Soc. Open Sci.*) — уже английские ролики 8:59, 11:01, 8:30 (run 50376182175).
  - Рекордный выводок манула (7 котят, Тыва, сентябрь 2026) — не свежая, по самому выводку только новости 0:25–0:46; оставлена про запас.
  - Новая землеройка из Колорадо — широко в англ. прессе (CNN). Скорпион из Антофагасты — повтор темы 013. Глубоководная сифонофора (JAMSTEC/Schmidt Ocean) — нет статьи, съёмка апреля. Плоские черви Кореи, многоножка Окинавы — мало материала.

## Визуальные правила (для Claude Code)
- Фото из пресс-релиза Киото (рыба в очках, очки) — **не брать** (лицензия не указана). Очки на рыбе — только реконструкция с надписью RECONSTRUCTION; в описании так и написано.
- Commons: полосатая цихлида (*Amatitlania nigrofasciata*), Чарльз Уитстон (PD-портрет, `faces_ok`: исторический портрет), стереоскоп Уитстона (PD-гравюра), стереограмма из случайных точек, богомол, обыкновенная каракатица (*Sepia officinalis*), Вудс-Хол / MBL, Киотский университет (часовая башня), озёра Танганьика и Малави, призма, анаглифные очки.
- Pixabay: аквариумные рыбы, цихлиды, рыба ест корм, кормление в аквариуме, призма/свет, глаза рыбы крупно, богомол, каракатица, креветка, реки Центральной Америки, Япония/Киото (без людей крупно), очки 3D (без людей), подводные съёмки.
- **Нельзя:** лица людей крупно (зрители 3D-кино — нельзя); логотипы; кадры кинофильмов; рыбалка, рыба на крючке, мёртвая рыба, готовка; ИИ/CGI-клипы; бренды аквариумного оборудования.
- Под словами о convict cichlid — только полосатая цихлида (не другие цихлиды); другие рыбы — только в общих сценах.

## Графика кодом (надписи — английские)
- `hook`: «Kyoto University · 2026» · «a fish in prism goggles».
- `cichlid`: «Convict cichlid · Amatitlania nigrofasciata» · «≈ 12 cm · 8–9 black stripes» · карта Центральной Америки (Guatemala → Panama), приблизительно.
- `depth`: «≈ 6.5 cm between your eyes» · «stereopsis = depth from two eyes».
- `wheatstone`: «1838 · Charles Wheatstone · the stereoscope».
- `julesz`: «≈ 1956 · Béla Julesz · Bell Labs».
- `animals`: «1960s: depth cells in cats, then monkeys».
- `mantis`: «2016 · Newcastle University» · «blue + green lenses · beeswax».
- `cuttlefish`: «2020 · University of Minnesota · Woods Hole» · «Velcro + red/blue glasses».
- `fish_question`: «each eye → opposite half of the brain».
- `student`: «Taichiro Oda · 3rd-year student» · «Shun Satoh · Hakubi Center».
- `goggles`: «prism goggles vs. flat acrylic plates» · «fish ≈ 6 cm».
- `experiment`: «plain goggles: 1 miss in 64 (1.5 %)» · «prism goggles: 13 misses in 72 (18.1 %)» · «mouth opened 9.7 mm too far».
- `meaning`: «Journal of Comparative Psychology · 10 Dec 2026».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| cichlid | полосатая цихлида | Amatitlania nigrofasciata | |
| cichlid | полосатая цихлида (пара / мальки) | convict cichlid | |
| wheatstone | портрет Уитстона | Charles Wheatstone | |
| wheatstone | стереоскоп Уитстона | Wheatstone stereoscope | |
| julesz | стереограмма из случайных точек | random dot stereogram | |
| mantis | богомол | praying mantis | |
| cuttlefish | обыкновенная каракатица | Sepia officinalis | |
| cuttlefish | Вудс-Хол | Woods Hole Marine Biological Laboratory | |
| student | Киотский университет | Kyoto University clock tower | |
| student | озеро Танганьика | Lake Tanganyika | |
| goggles | призма | prism light | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| goggles | A small grey-blue fish with black vertical stripes swims in a clean laboratory aquarium wearing tiny clear goggles with small glass prisms in front of its eyes, it approaches a single food pellet sinking in the water, plain background, macro, slow motion, no people, no text, no logos, documentary style | 8 | фото опыта не под свободной лицензией |
| wheatstone | A Victorian scientist's wooden desk in 1838, an early mirror stereoscope made of wood and brass with two hand-drawn geometric line drawings on stands on either side, candlelight and window light, slow push-in, no people, no text, no logos, documentary style | 7 | 1838, съёмок быть не может |
| cuttlefish | A cuttlefish in a laboratory aquarium wearing small red and blue 3D glasses attached between its eyes, facing a bright screen outside the glass that shows a small walking shrimp, dim lab light, slow push-in, no people, no text, no logos, documentary style | 7 | фото опыта 2020 г. не под свободной лицензией |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «student in Japan built goggles for a fish» · «it missed» | Kyoto Univ. PR 14.12.2026; PDF |
| cichlid | «Central America (Guatemala → Panama); ≈ 12 cm total length; grey-blue, 8–9 black bars; name from striped uniforms of British convicts; aggressive territorial pairs; both parents guard fry; popular aquarium fish» · «easy to keep, quick to eat → good for study» | Wikipedia: Convict cichlid; Kyoto PDF (glossary) |
| depth | «eyes ≈ 6.5 cm apart; horizontal disparity; stereopsis» | Wikipedia: Stereopsis |
| wheatstone | «1838: two flat drawings differing only in horizontal disparity → depth; invented the stereoscope» | Wikipedia: Stereopsis |
| julesz | «Bell Labs, project ≈ 1956; random dots; shifted square floats; Magic Eye = autostereogram form» | Wikipedia: Random dot stereogram |
| animals | «1960s: cells in cat visual cortex (Barlow, Blakemore, Pettigrew); later monkeys (Hubel & Wiesel)» · «stereopsis shown in mammals, birds, amphibians, some invertebrates» | Wikipedia: Stereopsis; Kyoto PDF |
| mantis | «2016, Newcastle, Scientific Reports; blue + green lenses (red poorly visible); beeswax; simulated bugs; struck only at 3D» · «Rossel 1980s, prisms» | Newcastle Univ. PR 07.01.2016 |
| cuttlefish | «2020, Univ. of Minnesota-led, MBL Woods Hole, Science Advances; Velcro superglued between eyes; red/blue glasses; most pulled them off at first; grass shrimp treats; walking shrimp; struck too close/too far; one eye → slower» | EurekAlert 08.01.2020; Smithsonian |
| fish_question | «fish = most basal vertebrate group, most diverse; direct behavioural evidence limited, mostly anatomy» · «in most fish each eye → different hemisphere» | Kyoto PDF |
| student | «Taichiro Oda, 3rd-year Faculty of Science; curious how familiar fish judge distance; approached Satoh wanting behaviour study» · «Satoh: Hakubi Center (特定助教 = assistant professor); filmed juvenile cichlids underwater in Tanganyika and Malawi» | Kyoto PDF; Kyoto «Fishy sibling rivalry» 19.11.2026 |
| goggles | «light prism goggles; fish ≈ 6 cm; food looks closer» · «control: flat acrylic plates, same size and weight» | Kyoto PDF; japan.co.jp |
| experiment | «8 fish» (japan.co.jp, со ссылкой на аннотацию) · «1/64 = 1.5 %; 13/72 = 18.1 % (≈ 12×)» · «failed: mouth opened 9.7 mm farther than in successful prism bites» | Kyoto PR; Kyoto PDF; japan.co.jp |
| meaning | «can use binocular cues; hemispheres combine; may be older/more widespread in vertebrates» · «J. Comp. Psychol., 10 Dec 2026» | Kyoto PDF |
| open_questions | «Oda: first step, many open questions» · «plan: species with different ecologies; link anatomy and behaviour» · «Satoh: one of the hardest topics» | Kyoto PDF (комментарии — пересказ) |

## Проверено Claude (2026-12-18)
- Все факты — из открытых источников (WebFetch 2026-12-18), список — в `meta.json`.
- **9,7 мм**: в PDF Киото — при неудачах (призмы) рыба начинала открывать рот в среднем на 9,7 мм дальше от корма, чем при удачных попытках с призмами. japan.co.jp формулирует путано («successful captures opened closer») — смысл тот же; в тексте — по PDF.
- **8 рыб** есть только у japan.co.jp (со ссылкой на аннотацию), в пресс-релизе числа нет → в тексте «According to a summary of the study, eight fish».
- «≈ 12 раз чаще» — расчёт 18,1 / 1,5 ≈ 12 (так же в японских Shorts).
- Длина цихлиды: Википедия — до 10 см стандартной, ≈ 12 см полной длины → «about twelve centimeters».
- Уитстон: Википедия (Stereopsis) — 1838; в одном месте статьи противоречивая фраза про «конец XIX века» — взята дата 1838.
- Julesz: проект в Bell Labs «около 1956», случайно-точечные стереограммы известны с 1919 → в тексте «around 1956 … played with images made of random dots» (не «изобрёл»).
- Каракатицы: число 11 (Smithsonian) в текст не вошло; «most pulled them off at first» — Smithsonian.
- Мнения Оды и Сато — пересказ из PDF, без кавычек.
- Произношение (Andrew, en-US): cichlid («SIK-lid»), Amatitlania, Wheatstone, Béla Julesz, Rossel, Taichiro Oda, Shun Satoh, Hakubi, Tanganyika, Malawi — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-18)
- Загружено unlisted: https://youtu.be/g82oT8jXuqI (сборка 50392931796, 8:34). Подробности — `docs/HANDOFF.md`.
- Реконструкции: стол Уитстона 1838 (wheatstone-02), каракатица в 3D-очках (cuttlefish-03), цихлида в очках с призмами (goggles-03) — $1.54.
- Сцена Юлеса — 5 картинок из случайных точек, нарисованных кодом (`assets/random_dot_*.png`).
