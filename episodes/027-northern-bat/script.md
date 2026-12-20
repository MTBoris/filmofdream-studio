# 027 — Северный кожанок в Пиренеях: летучая мышь из Арктики, которую никто не ждал в Испании

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** загадочное (после удивительного/трогательного 026 и смешного 025). Без трагедий.
**Длина:** 1341 слово (первая версия 1285 слов дала 7:58 голоса — дописано 56 слов из тех же источников).
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Scientists Caught 231 Bats in Spain. One of Them Came From the Arctic
**Запасные:** «An Arctic Bat Turned Up in Spain. Nobody Knows How It Got There» · «This Bat Lives Above the Arctic Circle. So Why Was It Found in the Pyrenees?»
**Обложка (кодом):** фото Commons северного кожанка (*Eptesicus nilssonii*, свободная лицензия, без людей) крупно, текст «ARCTIC BAT / IN SPAIN?», плашка «231 bats · 1 surprise». В `note` thumbnail.json — честно: это фото вида, не та самая особь из Каталонии.

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников. Источник — **каталанский/испанский**: блог Музея естественных наук Гранольерса (BiBio, 10.08.2026), пресс-релиз правительства Каталонии, EFE (Infobae, Telemadrid 09.08.2026), elDiario.es и ECOticias (11.08.2026). По-английски — ни одной публикации не нашёл.
- Это **приоритет 2** (находка 20.07.2026, публикации — август; статья учёных ещё готовится).
- **Проверка YouTube 2026-12-20** — workflow **YouTube - topic search** run 50676371945, запросы «northern bat Pyrenees Catalonia first Iberian», «Eptesicus nilssonii Cadí-Moixeró»: **ни одного видео ни на одном языке**. Дополнительно — run 50677420362 («Arctic bat found in Spain Pyrenees», «northern bat first record Iberian Peninsula», «murciélago del norte Pirineo Cadí-Moixeró», «murciélago ártico Pirineos Cataluña», «ratpenat del nord Cadí-Moixeró»): о находке **ничего**; единственный каталанский ролик 1:34 от 06.08.2024 — о другом виде, найденном в парке в 2024 году.
- Отброшенные темы (этот запуск, по yt-search):
  - **«Птичья упряжка» из Дашево** (Польша, бронзовый сосуд-двойник с птицами, *Praehistorische Zeitschrift* 02.12.2026) — уже английские видео 9:21 («What History Buried»), 4:56, 4:23 + польское 14:09 (run 50675816056). Текст был написан (PR #290 закрыт без merge).
  - **Крупнейшее поселение майкопской культуры** под будущим аэропортом «Архыз» (ИА РАН, 18.12.2026) — английское видео 18:38 «5,500-Year-Old Lost City Discovered!» (run 50676063839).
  - **Краб-крот *Hippa truncatifrons*** — впервые в Корее (Чеджу, NIBR, 17.12.2026) — десятки корейских новостных роликов и Shorts, 2 английских Shorts (run 50676371945). Нарушает правило «не больше 1–2 видео на других языках».
  - Изопод *Baeticoniscus carmonaensis* из римской водной галереи Кармоны — английское видео 10:01.
  - Новый вид землеройки в Колорадо, сеq. генома приапулид, «бессмертная» медуза — широко в англ. прессе.

## Визуальные правила (для Claude Code)
- **Самой пойманной особи в кадре нет** (фото BiBio/музея без лицензии) — под словами о ней только фото Commons вида *Eptesicus nilssonii* с подписью «northern bat · photo of the species» или сток летучих мышей **без подписи вида**.
- Commons: северный кожанок (*Eptesicus nilssonii*), двухцветный кожан (*Vespertilio murinus*), ночница Бехштейна (*Myotis bechsteinii*), лесной нетопырь (*Pipistrellus nathusii*), Серра-дель-Кади / Вультуро / Педрафорка, Бага, Лапландия (полуночное солнце), ртутная и натриевая уличные лампы.
- Pixabay: летучие мыши в полёте ночью/в сумерках, Пиренеи (горы, леса, луга, скалы), ночное небо, луна, мотыльки, полуночное солнце, Скандинавия (леса, озёра), снег, пещеры (без людей), уличные фонари ночью, дорога ночью.
- **Нельзя:** лица людей крупно; логотипы; вампиры, Хэллоуин, Бэтмен, мультяшные летучие мыши; «летучие мыши и болезни» (COVID, бешенство); мёртвые животные; летучие мыши в руках с кровью/укусами; летучие лисицы (крыланы) под словами о северном кожанке; ИИ/CGI-клипы; кадры фильмов.
- Под словами «northern bat» — только *Eptesicus nilssonii* (Commons) или нейтральный сток без подписи; другие виды — **с подписью вида**.

## Графика кодом (надписи — английские)
- `hook`: «Pyrenees · Catalonia, Spain» · «20 July 2026».
- `hook_question`: «first record in Spain and Portugal».
- `park`: карта: Каталония, Андорра, Cadí-Moixeró, Bagà (приблизительно) · «created 1983 · ≈ 41,000 ha» · «Vulturó · 2,648 m».
- `survey`: «231 bats · 12 species · one night» · «BiBio · BETA Technology Centre · Granollers Museum».
- `the_bat`: «northern bat · Eptesicus nilssonii» · «8–16 g · wingspan 24–28 cm».
- `arctic`: карта ареала (Скандинавия, Финляндия, Россия, Альпы, Северная Япония — схематично) · «Arctic Circle».
- `midnight_sun`: «torpor · less than 24 hours» · «hibernation · Nov/Dec – April».
- `hunting`: «≈ 30–40 kHz · every 200 ms».
- `far_away`: «1 · a traveller» / «2 · a hidden population» / «3 · an Ice Age survivor».
- `traveller`: карта: Vologda → Lully (French Alps) «≥ 2,486 km» · «parti-coloured bat · 1,780 km» · «colonies shift up to 450 km».
- `hidden`: «forest uplands · 200–2,000 m».
- `ice_age`: «glacial relict».
- `warm_nights`: «Bechstein's bat · 1,870 m · Sept 2025».
- `sweden`: «−59 % overall · −85 % under streetlights» · «1988–1990 vs 2016–2017».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| the_bat | северный кожанок | Eptesicus nilssonii | |
| arctic | северный кожанок | Northern bat Eptesicus | |
| park | Серра-дель-Кади | Serra del Cadí | |
| park | Вультуро | Vulturó | |
| survey | Бага | Bagà | |
| second_northerner | двухцветный кожан | Vespertilio murinus | |
| warm_nights | ночница Бехштейна | Myotis bechsteinii | |
| traveller | лесной нетопырь | Pipistrellus nathusii | |
| midnight_sun | полуночное солнце в Лапландии | midnight sun Lapland | |
| sweden | натриевый уличный фонарь | sodium vapor street light | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| ice_age | Slow aerial flight over a mountain valley in the Pyrenees during the last Ice Age, glaciers filling the upper valleys, snow on the ridges, sparse dark pine forest and tundra on the lower slopes, cold blue dusk light, a few small bats flying far away over the trees, no people, no text, no logos, documentary style | 7 | последнее оледенение |
| midnight_sun | A small dark bat flying low over a calm forest lake in northern Lapland in summer, the low golden midnight sun near the horizon, birch and pine trees, mosquitoes and moths over the water, slow tracking shot, no people, no text, no logos, documentary style | 6 | дневная охота в Арктике — подходящих свободных съёмок нет |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «ночь 20.07.2026, Пиренеи; 231 летучая мышь» · «вид Скандинавии, Финляндии, России; за полярным кругом» | MCNG; Infobae (EFE) |
| hook_question | «первая документированная находка на Пиренейском п-ове» · «3 гипотезы» | MCNG; ECOticias |
| park | «парк с 1983; 41 060 га; > 30 км хребтов Кади и Моишеро; комарки Альт-Уржель, Бергеда, Сердань; у границы с Андоррой; Вультуро 2648 м» | Wikipedia: Cadí-Moixeró |
| survey | «кампания по заказу парка; BiBio (BETA + музей Гранольерса)» · «20.07, у Баги; 231 особь, 12 видов, одна ночь» · «взрослый самец» | MCNG; Infobae; ECOticias |
| the_bat | «*Eptesicus nilssonii* (в прессе — *Cnephaeus nilssonii*)» · «тело 54–64 мм, размах 240–280 мм, 8–16 г» · Флакер: «значительно расширяет известный ареал» | Wikipedia: Northern bat; MCNG |
| arctic | «Евразия: Скандинавия → Россия → север Японии; самая многочисленная летучая мышь северной Евразии» · «одна из самых северных; единственная, размножающаяся за полярным кругом» | Wikipedia; MCNG; Infobae |
| midnight_sun | «на высоких широтах самки летают днём (короткие ночи), пик — после заката и до рассвета» · «торпор < 24 ч» · «спячка ноябрь/декабрь – апрель, в домах и подземельях» | Wikipedia; Infobae |
| hunting | «быстрый полёт, ловит насекомых в воздухе, часто моли-тонкопряды» · «сигналы ≈ 30–40 кГц, каждые ≈ 200 мс» | Wikipedia; Rydell 2020 (моль — предпочтительная добыча) |
| far_away | «ближайшие известные — Альпы, сотни км» · «3 гипотезы, ни одна не доказана» | MCNG; ECOticias |
| traveller | «двухцветный кожан — до 1780 км» · «нетопырь Натузиуса: окольцован 2009 в Дарвинском заповеднике (Вологодская обл.), найден у Люлли (франц. Альпы), ≥ 2486 км по прямой, вдоль Балтики — возможно > 3000 км» · «колонии смещались до 450 км за несколько лет» | Wikipedia: Parti-coloured bat; Phys.org 2022; Wikipedia: Northern bat |
| hidden | «лесистые возвышенности 200–2000 м» · «нужны самки или молодые» | Wikipedia; ECOticias |
| ice_age | «реликтовые популяции, пережившие последнее оледенение в изолированных благоприятных местах» · «glacial relict — определение» | Infobae; ECOticias; Wikipedia: Glacial relict |
| second_northerner | «та же группа недавно нашла в парке двухцветного кожана» · «серебристо-белые кончики шерсти; осенью — щебечущие крики» · «изучают, связаны ли находки» | MCNG; Infobae; Wikipedia: Parti-coloured bat |
| warm_nights | «17.09.2025, ночница Бехштейна, 1870 м — рекорд Пиренейского п-ова, 2-й в Европе (после 1907 м в Польше)» · «тёплые ночи ≈ 20 °C, возможная связь с изменением климата» | Segre 06.10.2025 |
| sweden | «27-км участок дороги; 1988–1990 и 2016–2017» · «−59 % в целом, −85 % на участках с фонарями; согласуется с долгим учётом на Готланде» · «замена ртутных ламп натриевыми → меньше моли» | Rydell et al. 2020 (Lund Univ. record) |
| next | «морфологический и генетический анализ; готовится научная статья» | MCNG; Infobae |
| finale | ответ: пока неизвестно, 3 гипотезы | все выше |

## Проверено Claude (2026-12-20)
- Все факты — из открытых источников (WebFetch 2026-12-20), список — в `meta.json`.
- **Название вида**: в каталанской/испанской прессе — *Cnephaeus nilssonii* (новое родовое название, которое используют часть систематиков), в Wikipedia — *Eptesicus nilssonii*. В тексте — *Eptesicus nilssonii* (узнаваемо для англоязычного зрителя).
- **«Единственная летучая мышь, размножающаяся за полярным кругом»** — так в пресс-материалах музея и EFE; Wikipedia этого прямо не утверждает (пишет, что вид встречается за полярным кругом и самки там летают днём) → в тексте «as far as we know».
- **Высота находки** в источниках не указана — в тексте её нет. Сеть/ловушки как метод отлова в источниках не названы — в тексте «caught», без деталей.
- **Швеция**: в тексте — данные Rydell et al. 2020 (дорожный трансект). Не путать с работой Rydell 2017 о церквях (ушан, −38 % колоний) — в текст не вошла.
- **Нетопырь Натузиуса**: ≥ 2486 км по прямой (Phys.org; журнал *Mammalia*).
- Произношение (Andrew, en-US): Cadí-Moixeró, Vulturó, Bagà, Granollers, Carles Flaquer, Eptesicus nilssonii, Nathusius, Vologda, Bechstein — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-20)
- Загружено unlisted: https://youtu.be/d0YA8KqR2r8 (сборка 50688389300, 8:19). Подробности — `docs/HANDOFF.md`.
- Реконструкции: Пиренеи в ледниковый период (ice_age-02), летучая мышь над озером под полуночным солнцем (midnight_sun-03) — $0.91.
- Фото двухцветного кожана на Commons не нашлось — в сцене second_northerner пейзажи, в подписи «no photo here».
- Настоящих съёмок летучих мышей на Pixabay почти нет (одна спящая, pix:382639); остальное — фото Commons и пейзажи.
