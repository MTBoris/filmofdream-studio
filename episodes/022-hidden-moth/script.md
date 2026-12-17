# 022 — Бабочка, 112 лет пролежавшая в музее под чужим именем (медведица Куберской, Россия)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** удивительное / смешное (новый вид, который век прятался в музейном ящике; гусеница-«синоптик» с фестивалями и гонками; моль, глушащая сонар летучих мышей). После 019 (загадочное), 020 (удивительное), 021 (трогательное). Без трагедий: судьба В. Ч. Дорогостайского (репрессирован) **не упоминается**; летучие мыши — только охота «мимо», без поедания крупным планом.
**Длина:** 1403 слова (021: 1387 слов = 8:51). После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** A Moth Sat in a Museum for 112 Years Under the Wrong Name. It Was a New Species
**Запасные:** «Hidden in a Museum Drawer Since 1914: Scientists Just Found a New Moth» · «The Bear Moth Nobody Noticed for 112 Years»
**Обложка (кодом):** реальное фото медведицы (Commons: Arctia lapponica или другой Arctia, с подписью в описании), крупно «HIDDEN / 112 YEARS», плашка «a new species in a museum drawer». Фото самой *A. kuberskayae* (пресс-служба Росзаповедцентра / ИВЭП ДВО РАН) — не под свободной лицензией, не использовать.

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников, которых англоязычный зритель не видел.
- Источник — **русский**: описание нового вида *Arctia (Pararctia) kuberskayae* Koshkin в журнале *Ecologica Montenegrina* (через «Наука Mail», Lenta.ru, Hi-Tech Mail — 25.11.2026, со ссылкой на ТАСС / ИА «Чукотка»), итоги года «Заповедного Приамурья» (Росзаповедцентр → Ведомости 15.12, «Поиск» 16.12, НИА «Экология» 17.12.2026), AmurMedia 6.12.2026. На английском новостей нет.
- Проверка YouTube 2026-12-17 — workflow **YouTube - topic search** (run 50109938737):
  - EN «Arctia kuberskayae», «tiger moth museum 1914 wrong name new species» — нет результатов; «new tiger moth species Russia 2026», «Lapland tiger moth new species Siberia» — ничего о находке (Shorts про бабочек вообще; индийский ролик 0:58 о другом роде из Кералы).
  - RU «медведица Куберской новый вид» — нет результатов.
  - Итог: **приоритет 1** — свежая находка, ни одного видео ни на одном языке.
- Проверено и отброшено 2026-12-17:
  - редкая акула *Carcharhinus leiodon*, найденная по роликам YouTube/Instagram (итал. scienzenotizie 16.12; англ. The Conversation) — уже 5+ английских Shorts и ролик 10:10 (yt-search run 50109938737); к тому же сюжет держится на рыбных рынках и мёртвых акулах;
  - выгребная яма в доме Королевы Каролины в Помпеях (Euronews 17.12.2026) — смешно, но сюжет Помпей неотделим от извержения с жертвами;
  - двустворка, живущая в пищеводе морского ежа (Киотский университет, ZooKeys 9.11.2026) — уже широко в англоязычной прессе (CSIRO, IFLScience, PopSci, Discover Wildlife), старше 3 недель;
  - «летающая» змея в Камеруне (Nefes 14.12) — англоязычный журнал и Short на английском;
  - улитки-«декораторы» Xenophoridae (Biology Letters, Gizmodo ES 9.12) — английский источник;
  - звери ломают фотоловушки в Хопёрском заповеднике, соболь «мышкует» в Тунгусском заповеднике, спирея цветёт в декабре в Каратау — по одной короткой заметке;
  - морской паук-«колыбель» для плоских червей (Хоккайдо, SPIXIANA 16.10) — старше 2 месяцев.

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото (Commons: PD / CC0 / CC BY / CC BY-SA, NASA) → Pixabay → реконструкции Omni Flash (таблица ниже).
- **Самой *A. kuberskayae* в кадре нет** (фото не свободные). Медведицы со стока/Commons — с подписью вида («Lapland tiger moth», «garden tiger moth», «a relative») или без подписи там, где речь о медведицах вообще. Никогда не подписывать сток как «Kuberskaya's bear moth».
- Pixabay, реальная съёмка: бабочки-медведицы (garden tiger, wood tiger), мохнатые гусеницы (woolly bear), ночные бабочки у света, летучие мыши в сумерках/ночью, горная тундра, лиственничная тайга, горы Сибири/Дальнего Востока, карликовая берёза, голубика, снег на гусенице, музейные коллекции насекомых (наколотые бабочки в ящиках, без людей), старые деревянные шкафы, микроскоп/пинцет (руки без лиц можно), лаборатория ДНК (пробирки, без лиц), осенние листья, иней.
- **Нельзя:** лица крупно; логотипы, вывески; бабочки-«живые» в руках детей; дохлые/раздавленные насекомые крупно; летучие мыши, поедающие добычу крупным планом; вампиры/Хеллоуин; ИИ/CGI-бабочки; тропические бабочки-парусники под словами о Сибири; гусеницы-вредители на овощах; фестивали с людьми (сцена `forecast` — только гусеницы, листья, осень).
- Графика кодом (надписи — английские):
  - `hook` / `drawer`: таймлайн «1914: collected on the Stanovoy Range → 112 years as "Lapland tiger moth" → 2026: a new species».
  - `find`: карта: Становой хребет (между Якутией и Амурской областью), Токинско-Становой нацпарк (типовое местонахождение), Буреинский заповедник (хребет Дуссе-Алинь), Хабаровск, Санкт-Петербург на врезке или подписью; «Stanovoy Range ≈ 700 km».
  - `doubt`: «≈ 4 years earlier · Bureya Nature Reserve · Dusse-Alin ridge · mountain tundra».
  - `drawer`: «Zoological Institute RAS · 60,000,000+ items» · «Kunstkamera · 1714» · «1914 · V. Dorogostaisky».
  - `name`: карточка «Arctia kuberskayae Koshkin, 2026 · Kuberskaya's bear moth» · «wingspan 5+ cm (≈ 2 in)» · «mountain tundra · up to ≈ 1,800 m»; карта ареала: Chukotka, Magadan, Yakutia, N. Transbaikalia, Amur, Khabarovsk.
  - `bears`: «Arctiinae · arktos = "bear"» · «≈ 11,000 species».
  - `bats`: «2009 · Wake Forest University» · «bats caught clicking moths ≈ 1 in 5 attempts» · «≈ 4,500 clicks per second».
  - `forecast`: «1948 · Howard Curran · 15 caterpillars» · «Vermilion, Ohio · since 1973».
  - `arctic`: «Arctic woolly bear · ≈ 7 years as a caterpillar · survives −70 °C».
  - `barcode`: «2004 · Costa Rica · 1 "species" → at least 10» · «new moth: ≈ 3% DNA difference».
  - `shelf`: «600 species · average ≈ 21 years from collection to name».
- Финальный кадр: горная тундра в сумерках / ночная бабочка у фонаря.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| find | Становой хребет | Stanovoy Range | |
| name | Токинский Становик | Toko-Stanovik | |
| doubt | Буреинский заповедник, горная тундра | Bureya Nature Reserve | |
| doubt | хребет Дуссе-Алинь | Dusse-Alin | |
| drawer | Зоологический институт РАН / Зоологический музей, здание | Zoological Museum Saint Petersburg | |
| drawer | Кунсткамера | Kunstkamera Saint Petersburg | |
| drawer | ящик коллекции бабочек | Lepidoptera collection drawer | |
| find | лапландская медведица | Arctia lapponica | |
| bears | садовая медведица | Arctia caja | |
| bats | Bertholdia trigona | Bertholdia trigona | |
| bats | большой бурый кожан | Eptesicus fuscus | |
| forecast | гусеница Isabella tiger moth (woolly bear) | Pyrrharctia isabella caterpillar | |
| forecast | бабочка Isabella tiger moth | Pyrrharctia isabella | |
| forecast | Американский музей естественной истории | American Museum of Natural History building | |
| arctic | арктическая гусеница-медведица | Gynaephora groenlandica | |
| arctic | остров Врангеля | Wrangel Island | |
| arctic | карликовая берёза | Betula nana | |
| barcode | Astraptes fulgerator | Astraptes fulgerator | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| drawer | Summer 1914 in remote Siberian mountains: a simple canvas expedition tent on stony mountain tundra with low dwarf birch, a wooden specimen box and an old butterfly net leaning against a rock, larch forest in the valley below, soft evening light, no people, no text, no logos, documentary style, slow push-in | 7 | прошлое: сбор 1914 года на Становом хребте |
| drawer | Early 20th century natural history museum storeroom: tall dark wooden cabinets with many shallow drawers, one drawer pulled out showing neat rows of pinned brown and orange moths with small handwritten paper labels, dust in a beam of window light, no people, no text, no logos, documentary style, slow push-in | 7 | прошлое: экземпляр в коллекции в начале XX века |

## Сцены, факты и источники

| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «1914: collected in the mountains» · «112 years under the wrong name» · «2026: new species» | Наука Mail 25.11.2026; Поиск 16.12.2026; НИА «Экология» 17.12.2026 |
| hook_question | — | — |
| find | «Olga Kuberskaya, entomologist» · «Stanovoy Range ≈ 700 km, Yakutia / Amur Oblast» · «2 males, looked like Lapland tiger moth, unusual pattern» · «Evgeny Koshkin, Institute of Water and Ecological Problems, FEB RAS» | Наука Mail; Lenta.ru; AmurMedia; Wikipedia: Stanovoy Range |
| doubt | «≈ 4 years earlier: similar moth, Bureya Reserve, Dusse-Alin ridge, mountain tundra» · «thought: individual variation» · «compared → "amazed", hypothesis confirmed» | Поиск; AmurMedia; Ведомости 15.12.2026 (цитата Кошкина); Wikipedia: Bureya Nature Reserve |
| drawer | «collections of ZIN RAS and Moscow State University» · «ZIN: 60 million+ storage units; Kunstkamera 1714» · «1914: Vitaly Dorogostaisky, Stanovoy Range; listed as Lapland tiger moth» · «others misidentified» · «high variability + rarity» | Наука Mail; Поиск; Ведомости; zin.ru |
| name | «Arctia (Pararctia) kuberskayae Koshkin» · «wingspan > 5 cm» · «light band at base of forewing → double loop» · «mountain tundra up to 1,800 m» · «Chukotka, Magadan, Yakutia, N. Transbaikalia, Amur, Khabarovsk» · «shares range with A. lapponica lemniscata, different habitats» · «type locality: Toko-Stanovik, Tokinsko-Stanovoy NP» | Наука Mail; Lenta.ru; mosregtoday; Hi-Tech Mail |
| bears | «Arctiinae from Greek arktos = bear (hairy caterpillars = woolly bears)» · «≈ 11,000 species» · «garden tiger: brown-white forewings, orange hindwings with blue-black spots; caterpillars convert plant pyrrolizidine alkaloids; warning colours» | Wikipedia: Arctiinae; Garden tiger moth |
| bats | «clicks known for decades; warning idea» · «2009, Wake Forest, Science; Bertholdia trigona (Arizona)» · «big brown bats; flying moths caught ≈ 1 in 5; tymbals removed → mostly eaten; bats confused» · «first conclusive evidence of jamming» · «≈ 4,500 clicks/s (2013)» | National Geographic 2009; Smithsonian 2013; Wikipedia: Bertholdia trigona |
| forecast | «Isabella tiger moth caterpillar» · «wide brown band = mild winter (folklore)» · «1948 Howard Curran, AMNH, Bear Mountain, 15 caterpillars; Herald Tribune» · «Vermilion, Ohio since 1973, parade, races» · «no evidence; band widens with molts; siblings differ» · «most of body freezes, heart stops, thaws in spring» | NWS La Crosse; National Geographic; Wikipedia: Pyrrharctia isabella |
| arctic | «Arctic woolly bear moth: Canadian Arctic, Greenland, Wrangel Island» · «≈ 7 years as caterpillar; −70 °C» · «Lapland tiger moth: tundra; dwarf birch, bog bilberry, cloudberry; hibernates at least twice» · «new species: biology still studied» | Wikipedia: Gynaephora groenlandica; Arctia lapponica; pyrgus.de; Hi-Tech Mail / runews24 (TASS) |
| barcode | «DNA barcode: part of one gene (COI)» · «2004, Costa Rica (ACG), 484 Astraptes fulgerator → at least 10 species» · «new moth: ≈ 3% barcode difference + anatomy» | PNAS 2004 (PMC522015); Наука Mail |
| shelf | «2012 Current Biology: 600 species described in 2007; mean 20.7 years (median 12)» · «reasons: rare, single specimens, waiting for material, too few experts» · «"almost never recognized as such in the field"» | ScienceDaily 19.11.2012 |
| finale | — | — |

## Проверено Claude (2026-12-17)
- Все факты — из открытых источников (WebFetch 2026-12-17), список — в `meta.json`.
- **Расхождение по датам сбора:** Lenta.ru / Hi-Tech Mail / runews24 (ТАСС): Куберская привезла два экземпляра со Станового хребта «в июле 2026»; «Наука Mail»: «за несколько лет до описания». В тексте дата её поездки не называется. «Около четырёх лет назад» — про собственный экземпляр Кошкина из Буреинского заповедника (Поиск, AmurMedia: «четыре года назад»).
- **Расхождение по месту работы Куберской:** Комсомольский заповедник (AmurMedia, Поиск, НИА «Экология») / ИВЭП ДВО РАН (Lenta, Hi-Tech Mail). В тексте — только «entomologist».
- **Ареал:** часть СМИ пишет «на Чукотке», другие — Становой хребет. По «Наука Mail» (со ссылкой на статью): ареал от Чукотки и Магаданской области через Якутию, север Забайкалья и Амурскую область до центра Хабаровского края; типовое местонахождение — Токинский Становик. В тексте — весь ареал.
- 112 лет = 2026 − 1914. «Коллекции ЗИН и МГУ» — «Наука Mail». «60 миллионов единиц хранения» — сайт ЗИН («storage units» → «collection items»).
- Bertholdia: «≈ 1 из 5» — National Geographic о свободно летающих бабочках; «≈ 4500 щелчков/с» — Smithsonian (2013). «First conclusive evidence» — NatGeo.
- Woolly bear: Curran 1948 и Bear Mountain — NWS; фестиваль в Вермилионе с 1973 — NWS и Википедия. «Сердце останавливается, большая часть тела замерзает» — Википедия; NatGeo: «не замерзает целиком» → в тексте «much of the caterpillar's body freezes».
- Gynaephora: ≈ 7 лет в высокой Арктике, до −70 °C — Википедия.
- Штрихкод: «≈ 3 %» — «Наука Mail»; Astraptes — PNAS 2004 (484 бабочки пытались секвенировать; «more than four hundred»).
- «21 год» — среднее 20,7 (ScienceDaily / Current Biology 2012).
- Произношение (Andrew, en-US): Kuberskaya, Koshkin, Stanovoy, Bureya, Dusse-Alin, Kunstkamera, Dorogostaisky, Arctia kuberskayae, Arctiinae, arktos, Bertholdia trigona, Vermilion, Gynaephora (не в тексте), Transbaikalia — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-17)
- Загружено unlisted: https://youtu.be/QMO1cTKi2w4 (сборка 50143943978, 9:02). Подробности и мелкие недочёты — `docs/HANDOFF.md`.
- Реконструкции: лагерь экспедиции 1914 (drawer-06), музейный ящик начала XX века (drawer-07) — $0.98.
- Правило этого выпуска: другие виды бабочек не стоят под названием и фактами нового вида (титр, размах крыльев, «double loop», 3 %).
