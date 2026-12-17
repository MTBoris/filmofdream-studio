# 023 — Пегая тапирша из Серрадо (Бразилия, Минас-Жерайс)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** загадочное (белое «привидение» у пальм на фотоловушке: альбинос? больна? в опасности? — разгадка в конце). После 020 (удивительное), 021 (трогательное), 022 (удивительное/смешное). Без трагедий: история про фермера и тапира (Википедия) **не упоминается**; ягуары и пумы — одной фразой без охоты в кадре; пожар 2024 г. — одной фразой, без жертв.
**Длина:** 1398 слов (021: 1387 слов = 8:51). После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов). «Peruaçu» в тексте озвучки написано как «Peruassu», «Xacriabá» — «Xakriaba», «Biotrópicos» — «Biotropicos» (чтобы голос прочитал правильно); на экране — правильное написание.
**Название:** A Camera in Brazil Caught a Tapir With White Patches. Scientists Had Never Recorded One Like Her
**Запасные:** «The Piebald Tapir: Why Is This Tapir Half White?» · «A "Painted" Tapir Appeared on a Camera Trap in Brazil. Here's What Happened to Her»
**Обложка (кодом):** реальный кадр фотоловушки из статьи (*Biota Neotropica*, рис. 2, CC BY 4.0), крупно «THE WHITE / TAPIR», плашка «first piebald tapir on record».

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников, которых англоязычный зритель не видел.
- Источник — **португальский (Бразилия)**: пресс-релиз правительства Минас-Жерайс (Agência Minas, 16.12.2026; перепечатки Portal Carlos Souto, Portal de Lauro 16.12.2026), ((o))eco 16.09.2026; статья Pinho et al., *Biota Neotropica* 26(3), 2026 (открытый доступ, **CC BY 4.0** — кадры фотоловушки из статьи можно показывать с указанием авторов). В английских СМИ — ничего (поиск новостей 2026-12-17).
- Проверка YouTube 2026-12-17 — workflow **YouTube - topic search** (run 50146092369) + WebSearch по youtube.com:
  - EN «piebald tapir» — только игровые ролики (theHunter: Call of the Wild, «piebald tapir» — игровой зверь) и один **Short 0:23** «Why Does a Tapir in Brazil Have White Patches?» (Brazil Minute, 17.12.2026, 180 просмотров). Длинных видео о находке нет.
  - EN «white tapir Brazil camera trap», «tapir pigmentation anomaly Cerrado», «lowland tapir white patches» — ничего о находке (обычные фотоловушки, «детёныш-арбуз»).
  - PT «anta malhada Peruaçu», «anta piebaldismo» — ничего о находке; сборник «Animais do Brasil Que Nasceram MUTANTES» 10:47 (09.12.2026, до пресс-релиза), Short «7 antas brancas na mesma região de SP» 0:51.
  - Итог: **приоритет 2** (неанглийский источник; на английском — один Short 0:23, длинных видео нет ни на одном языке).
- Проверено и отброшено 2026-12-17:
  - водяной олень («вампир» с клыками) на мысе Островок Фальшивый, Дальневосточный морской заповедник (Вокруг света 4.12.2026) — по водяным оленям много английских видео;
  - семь серых китов в Охотском море впервые за 12 лет (АиФ/Правда 15.12.2026) — одна экспедиция, мало материала;
  - каменный диск из дольмена Колихо (ИИМК РАН, ТАСС 27.11.2026) — уже на английском (The Debrief), 019 и 021 тоже о Кавказе, гробница с останками ~80 человек;
  - замок с кодом ANCE с корабля «Anne Francis» 1583 г. (Уэльс) — английский источник;
  - кормление удильщика *Melanocetus johnsonii* (Revista Lynx 17.12.2026, *Marine Biodiversity*) — английский источник, съёмка 2021 г.;
  - берестяная грамота «Дай моему брату печку» (Новгород) — август 2026, старая;
  - древнейшие благовония в Аравии (Griffith University) — английский источник.

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото (Commons: PD / CC0 / CC BY / CC BY-SA, NASA; **кадры фотоловушки из статьи Biota Neotropica — CC BY 4.0**) → Pixabay → реконструкции Omni Flash (таблица ниже).
- **Сама пегая тапирша** — только кадры из статьи (рис. 2: https://minio.scielo.br/documentstore/1676-0611/t3V7BRpzz74bCb46GhPy8sd/11ab53aca9619e213772582b4a66c9826bac8e6a.jpg; рис. 1 — карта фотоловушек: https://minio.scielo.br/documentstore/1676-0611/t3V7BRpzz74bCb46GhPy8sd/4ab35c2d87768b35abd3c798070ab7ab825eaf73.jpg; скачиваются workflow «Fetch an open-access figure» в `build/figures/`, кадрирование — в `assets/`), с подписью «Camera trap · Veredas do Peruaçu State Park · Pinho et al. 2026, CC BY 4.0». Фото из прессы («Câmera de Monitoramento / Instituto Biotrópicos» без лицензии) — не использовать. Стоковых/Commons тапиров никогда не подписывать как «the piebald tapir».
- Pixabay, реальная съёмка: тапиры (лучше в природе; в зоопарке — без вольеров, решёток, табличек и людей), саванна Серрадо, пальмы бурити (*Mauritia flexuosa*), болотистые луга, ручьи, сумерки/рассвет в саванне, пещеры (без людей), лес, семена/плоды, следы на грязи, сороки, пегие коровы и лошади, олени, ночное небо.
- **Нельзя:** лица людей; логотипы, вывески; ягуар/пума, нападающие или с добычей; мёртвые животные; охота; пожары с горящими животными (пожар — только без кадров огня или дальний дым); туристы в пещерах; малайский тапир (чёрно-белый от природы!) — **никогда** под словами о пегой тапирше и белых пятнах; можно только под «four species» с подписью «Malayan tapir (naturally black and white)», лучше не использовать вовсе; мультяшные/CGI животные; домашние свиньи под «looks like a pig» — допустимо только с подписью «not a relative».
- Графика кодом (надписи — английские):
  - `camera`: «39 camera traps · Sept–Dec 2024» · «3,127 camera-days» · «307 tapir records → 21 of them: her» · «2 cameras · 1.5 km apart».
  - `park`: карта: Бразилия → север Минас-Жерайс; точки Veredas do Peruaçu State Park, Cavernas do Peruaçu NP, Belo Horizonte, Brasília; «≈ 310 km²»; «Cerrado · ≈ 21% of Brazil»; «Peruaçu Caves · UNESCO 2025 · ≈ 500 caves · 12,000+ years of people».
  - `tapir`: «South American tapir · Tapirus terrestris» · «up to 2.5 m · 150–320 kg» · «closest relatives: horses, zebras, rhinos» · «4 toes front · 3 toes back» (если нет фото ноги — пропустить) · «tapi'ira (Old Tupi) ≈ "thick"».
  - `ancient`: таймлайн «Eocene: tapiroids (N. America, Asia) → mid-Miocene: Tapirus in Europe → Pleistocene: into South America → ≈ 12,000 years ago: gone from North America».
  - `gardener`: «62,330 seeds · plot burned every year» · «< 1% damaged» · «up to 12 miles ≈ 19 km».
  - `white`: подписи-метки к кадру из статьи: «white patch: belly, lower sides, whole left hind leg» · «normal dark eyes» · «calf: no white patches».
  - `three_whites`: три карточки «ALBINISM — no melanin at all» / «LEUCISM — pigment lost, eyes dark» / «PIEBALDISM — sharp, uneven patches, normal eyes»; предыдущие случаи: «leucistic: Ecuador, Colombia · albino: Atlantic Forest, Brazil».
  - `pied`: схема «neural crest → color cells travel → some never arrive → white patch»; «pie (magpie) + bald (white patch)».
  - `danger`: «pregnancy ≈ 13 months · 1 calf every ≈ 2 years».
  - `worry`: «2nd rare color case here · 1st: black maned wolf, 2017».
- Финальный кадр: пальмы бурити в сумерках / тапир у воды.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| tapir | равнинный тапир в природе | Tapirus terrestris | |
| tapir | детёныш тапира (пятна и полосы) | Tapirus terrestris calf | |
| park | вереды с пальмами бурити | vereda buriti | |
| park | пальма бурити | Mauritia flexuosa | |
| park | Серрадо | Cerrado Minas Gerais | |
| park | пещеры Перуасу (вход Жанелан) | Gruta do Janelão | |
| park | наскальные рисунки Перуасу | Peruaçu rock art | |
| park | долина / каньон Перуасу | Parque Nacional Cavernas do Peruaçu | |
| ancient | ископаемый тапироид (скелет/реконструкция в музее) | Heptodon fossil | |
| ancient | череп/скелет тапира в музее | Tapirus skeleton | |
| gardener | помёт/следы тапира, семена | tapir tracks | |
| three_whites | лейкистический/белый олень или другой зверь | leucistic deer | |
| pied | сорока | Pica pica | |
| pied | пегая лошадь | piebald horse | |
| pied | голштинская корова | Holstein cow | |
| pied | ошейниковый пекари | Dicotyles tajacu | |
| pied | пампасная лисица | Lycalopex gymnocercus | |
| worry | гривистый волк | Chrysocyon brachyurus | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| ancient | A misty subtropical forest 45 million years ago: a small primitive tapir-like mammal with a short snout, slender legs and plain brown coat walks slowly between ferns and broad-leaved trees near a swamp, soft morning light, no people, no text, no logos, documentary nature film style, slow push-in | 7 | доисторическое прошлое: тапироиды эоцена |
| ancient | Ice Age South America: a lowland tapir with a short trunk and dark brown coat wades across a wide shallow river at dawn, grassy savanna and scattered palms on the far bank, mist over the water, no people, no text, no logos, documentary nature film style, slow pan | 7 | прошлое: тапиры приходят в Южную Америку (плейстоцен) |

## Сцены, факты и источники
| Сцена | Факт в тексте | Источник |
|---|---|---|
| hook | фотоловушка, тапир у пальм, белые пятна; большинство записей в сумерках | Pinho et al. 2026 (*Biota Neotropica* 26(3), e20261913, CC BY 4.0) |
| hook | «никогда не регистрировали такого тапира» — первый документированный случай пегости у тапира | Agência Minas 16.12.2026 / Portal Carlos Souto; в статье — до этого только лейкизм и альбинизм |
| hook_question | ягуары и пумы нападают на тапиров ночью | Wikipedia «South American tapir» |
| camera | сентябрь — середина декабря 2024; 39 станций; 3127 ловушко-суток; 307 независимых регистраций тапиров; 21 — она; 2 станции в 1,5 км; пик на рассвете и закате | Pinho et al. 2026 |
| camera | Instituto Biotrópicos — природоохранная НКО (с 2003) | Agência Minas 16.12.2026 |
| park | Parque Estadual Veredas do Peruaçu, север Минас-Жерайс, ≈ 310 км²; пересекается с APA Cavernas do Peruaçu; мозаика Sertão Veredas-Peruaçu | Pinho et al. 2026 |
| park | Серрадо — обширная тропическая саванна в центре Бразилии, второй по размеру тип местообитаний после Амазонии | Wikipedia «Cerrado» |
| park | вереды — влажные места Серрадо с пальмами бурити; все снимки у веред | Agência Minas 16.12.2026 |
| park | пещеры Перуасу — ЮНЕСКО (июль 2025), почти 500 пещер, наскальные рисунки, люди ≥ 12 000 лет; название от народа шакриаба, «большая дыра» (по ICMBio) | MercoPress 14.07.2025 |
| tapir | крупнейшее местное наземное млекопитающее Амазонии; 1,8–2,5 м; 150–320 кг (≈ 705 фунтов); отличный пловец | Wikipedia «South American tapir» |
| tapir | ближайшие родственники — лошади, зебры, носороги; гибкий хоботок во все стороны, достаёт листья; ходят по дну, мелкие рыбы снимают паразитов; «tapir» из старотупи tapi'ira ≈ «толстый» (толстая шкура) | Wikipedia «Tapir» |
| ancient | тапироиды эоцена (Сев. Америка, Азия); род Tapirus в Европе в среднем миоцене; в Южную Америку — в плейстоцене, Великий американский обмен; в Сев. Америке вымерли ≈ 12 000 лет назад | Wikipedia «Tapir» |
| ancient | люди в долине Перуасу ≥ 12 000 лет | MercoPress 14.07.2025 |
| gardener | едят листья, плоды, семена | Wikipedia «South American tapir» |
| gardener | Paolucci et al. (*Biotropica*): участок, выжигавшийся ежегодно — 62 330 семян; < 1 % повреждено; тапиры проходят до 12 миль (≈ 19 км) | NRDC (onEarth), 2019 |
| white | детёныши тапиров — полосы и пятна для маскировки (Wikipedia «Tapir»); взрослая самка; большое пятно на нижней части туловища и боках и на всей левой задней ноге, внутри 2 тёмных пятнышка; меньшее пятно внизу левой передней ноги; глаза нормальные; детёныш в 5 эпизодах без аномалии; самка, по-видимому, лактирует | Pinho et al. 2026 |
| three_whites | определения альбинизма, лейкизма, пегости; прежние случаи: лейкистичные тапиры (горный — Эквадор; равнинные — Эквадор (в неволе), Колумбия), альбинос — Атлантический лес Бразилии; первый случай аномалии окраски у тапира в Серрадо | Pinho et al. 2026 |
| pied | меланобласты мигрируют из нервного гребня к местам в коже; кожа под белыми пятнами не пигментирована; симметрия только при одинаковой миграции; «piebald» = pie (сорока) + bald (белое пятно); голштинские коровы, лошади, пегий лось в Альберте (Канада) | Wikipedia «Piebald» |
| pied | пегость у неотропических оленей, ошейниковых пекари, пампасной лисицы | Pinho et al. 2026 |
| danger | тапиры в основном ночные/сумеречные; беременность ≈ 13 месяцев; один детёныш | Wikipedia «Tapir» |
| danger | обычно один детёныш раз в два года | Wikipedia «South American tapir» |
| danger | Fernando Pinho: пятна в теории могут быть недостатком (заметнее); но самка выросла и размножилась; самку видели через два года после первых снимков | Agência Minas 16.12.2026; ((o))eco 16.09.2026 |
| worry | меньшая связность → может расти инбридинг; скорее всего случайность; нужны генетические исследования; прежние крупные обследования таких не находили; второй случай редкой окраски у млекопитающих мозаики после меланистичного гривистого волка (2017); пересыхающий источник; пожар 2024 г. дошёл до веред за несколько месяцев до снимков | Pinho et al. 2026 |
| worry | «связность ландшафта и поток генов» | ((o))eco 16.09.2026 (заявление Instituto Biotrópicos) |
| finale | пегость; глаза тёмные; не альбинос; детёныш обычный; первый документированный пегий тапир | Pinho et al. 2026; Agência Minas 16.12.2026 |

## Проверено
- Все цифры и утверждения — по источникам из таблицы, открытым 2026-12-17 (WebFetch): статья Pinho et al. (scielo.br), Agência Minas, Portal Carlos Souto, ((o))eco, MercoPress, NRDC, Wikipedia (South American tapir, Tapir, Piebald, Cerrado).
- Механизм у этой конкретной самки статья не доказывает (генетику не изучали) — в тексте «most likely».
- Не утверждаем, что тапир «болен» или «здоров»: только то, что она выросла, вырастила детёныша и жива через 2 года.
- Лицензия кадров статьи: CC BY 4.0 (бейдж на странице статьи: «Open Access … CC BY»); в описании — авторы, журнал, DOI, лицензия.
- Сборка 2 (run 50169023963), листы кадров проверены; загружено unlisted: https://youtu.be/FNfu6Oozt9Q (8:56).
