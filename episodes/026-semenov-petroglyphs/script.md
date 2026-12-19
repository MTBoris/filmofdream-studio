# 026 — Камень из дневника Семёнова: петроглифы, которые 170 лет не могли найти

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** удивительное / трогательное (после смешного 025 и загадочных 023–024). Без трагедий.
**Длина:** 1404 слова. После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** An Explorer Sketched a Carved Rock in 1856. It Took 170 Years to Find It Again
**Запасные:** «A 170-Year-Old Diary Led Archaeologists to Lost Rock Art in Kazakhstan» · «He Drew a Deer on a Rock in 1856. Nobody Could Find It Until Now»
**Обложка (кодом):** фото Commons с петроглифом оленя/козла Жетысу (Тамгалы и т. п.), крупно «LOST FOR / 170 YEARS», плашка «found from an 1856 sketch». Фото самой находки (РГО, ИА РАН) — **не брать**: лицензия не указана. В `note` thumbnail.json — честно, какой это петроглиф.

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников. Источник — **русский/казахстанский**: статья РГО 21.10.2026, итоги ИА РАН (zakon.kz 21.10.2026), Наука Mail 22.10.2026. По-английски — только The Times of Central Asia (20.10.2026); крупной англоязычной прессы нет.
- Свежесть: находка 13.10.2026, публикации 20–22.10 — это **приоритет 2** (история из неанглийского источника). Свежий повод — Euronews 16.12.2026: «тысячи петроглифов Центральной Азии не задокументированы».
- Проверка YouTube 2026-12-19 — workflow **YouTube - topic search** run 50535054713, запросы «Semenov Tian-Shansky petroglyphs», «Semyonov sketches petroglyphs Kazakhstan rediscovered», «Koksu petroglyphs deer», «петроглифы Семенова-Тян-Шанского Коксу», «петроглифы из дневника Семенова Тян-Шанского найдены», «Семенов Тян-Шанский экспедиция РГО 2026 Жетысу» + WebSearch по youtube.com («петроглифы Семенова-Тян-Шанского нашли»):
  - EN — **ни одного видео о находке**.
  - RU — **ни одного видео о находке** (есть старые биографические ролики о Семёнове и ролик об Иссык-Куле — не о находке).
  - Итог: ни на одном языке видео нет.
- Отброшенные темы (этот запуск):
  - Семья ягуаров в Сьерра-Горде (Гуанахуато, Мексика; El País 11.12.2026) — на английском видео нет, но на испанском десятки роликов, в т. ч. 33-минутный (yt-search run 50534308267) → не проходит правило «не больше 1–2 видео на других языках». Оставлена про запас.
  - Белая (альбинос) большая панда в Волуне достигла зрелости (N+1 17.12) — IFLScience и др. уже писали по-английски.
  - Первая крепость в Гнёздове удревнили на 100 лет (N+1 18.12) — рядом погребения с насилием, «путь из варяг в греки» (политика) — не берём.
  - Новые виды из пещеры «Таврида» (19.12) — Крым, политика.
  - Петроглифы Пегтымеля (Чукотка, ИА РАН, сентябрь 2026) — уже есть русские ролики; Шпицберген (поморские кладбища) — могилы, эрозия.
  - Землеройка из Колорадо, скорпион из Антофагасты, кристаллы/мелкие новости — широко в англ. прессе или мало материала.

## Визуальные правила (для Claude Code)
- Фото экспедиции РГО/ИА РАН (валун у Рудничного, олень, 3D-модели) — **не брать** (лицензия не указана). Камень из дневника в кадре — только реконструкция с надписью RECONSTRUCTION или другие петроглифы Жетысу **с подписью места** (например «Tamgaly · not the Koksu rock»).
- Commons: портрет Семёнова (PD, `faces_ok`: исторический портрет, умер 1914), портрет Чокана Валиханова (PD-фото 1850-х, `faces_ok`), Хан-Тенгри, Иссык-Куль, Тянь-Шань, река Коксу, Капал, Джунгарский Алатау, Алтын-Эмель, Тамгалы (петроглифы, «солнцеголовые»), Тамгалы-Тас (будды на скалах), саккские золотые олени (Иссык, Берель, Филипповка, Аржан), карта Семиречья 19 в.
- Pixabay: горы Тянь-Шаня/Казахстана, степь, горные реки, долины, валуны, скалы с лишайником, олени (марал), горные козлы (ибекс/козерог), архары, лошади на пастбище без людей, старые книги/карты/тетради, перо и чернила, свечи, золото крупно, Алматы издалека без людей, закаты в горах.
- **Нельзя:** лица людей крупно (туристы, альпинисты, всадники крупно); логотипы; кадры фильмов; охота, мёртвые животные, кровь; оружие; современные надписи/граффити на скалах крупно (кроме с подписью); ИИ/CGI-клипы; флаги, политика; «древние пришельцы».
- Под словами о камне с Коксу — только реконструкция или пейзаж долины, **не другой петроглиф без подписи**.

## Графика кодом (надписи — английские)
- `hook`: «26 August 1856» · «a sketch in a traveller's notebook».
- `hook_question`: «found again: 13 October 2026».
- `semyonov`: «Pyotr Semyonov · 1827–1914» · «Berlin · Alexander von Humboldt».
- `journey`: карта Семиречья (Kapal, Almaty, Koksu, Lake Issyk-Kul, Ili River, Lake Balkhash), приблизительно · «15 May 1856 · one carriage, one servant».
- `diary`: «Koksu valley · deer and wild goats».
- `tian_shan`: «1857 · Khan Tengri» · «no volcanoes».
- `honor`: «1906 · Semyonov-Tyan-Shansky» · «100+ species named after him».
- `needle`: «≈ 300 registered clusters · real number ×5» · «300,000–500,000 carvings» · «Tamgaly · ≈ 5,000 petroglyphs · UNESCO 2004».
- `search`: «Elena Levanova · Institute of Archaeology RAS» · «Alexey Rogozhinsky · Tanbaly museum-reserve» · маршрут на карте.
- `found`: «13 October 2026 · near Rudnichny».
- `deer`: «Early Iron Age · Middle Ages».
- `saka`: «Saka · ≈ 900–200 BC» · «≈ 2,000 gold beads on one pair of shoes» · «Zhalauly treasure · 5th–3rd century BC».
- `meaning`: «a cult stone at summer pastures?».
- `friend`: «Shoqan Walikhanov · 1835–1865».
- `tamgaly_tas`: «Tamgaly-Tas · Ili River · 17th–18th century».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| semyonov | портрет Семёнова | Semenov-Tyan-Shansky | |
| tian_shan | Хан-Тенгри | Khan Tengri | |
| tian_shan | Иссык-Куль | Issyk-Kul lake | |
| journey | Джунгарский Алатау / Капал | Dzungarian Alatau | |
| diary | река Коксу | Koksu river Kazakhstan | |
| needle | петроглифы Тамгалы | Tamgaly petroglyphs | |
| saka | золотой олень саков | Saka gold deer | |
| friend | Чокан Валиханов | Chokan Valikhanov | |
| tamgaly_tas | Тамгалы-Тас | Tamgaly-Tas | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| diary | An open 19th-century leather travel notebook lying on a lichen-covered boulder in a mountain valley of Central Asia, a pencil sketch of deer and wild goats with large horns on the page, a pencil beside it, wind gently moving the pages, golden late-summer light, snowy ridges far away, slow push-in, no people, no text, no logos, documentary style | 7 | 1856, съёмок быть не может |
| journey | A small horse-drawn carriage on a dusty dirt road crossing a wide Central Asian steppe in 1856, snowy mountains on the horizon, seen from far away so the driver is a tiny figure, late afternoon light, slow pan, no faces, no text, no logos, documentary style | 7 | 1856 |
| saka | Close-up of weathered hands holding a hard stone and pecking the outline of a deer with tall branching antlers into a dark brown boulder, Iron Age summer pasture in the mountains, horses grazing far behind, soft daylight, no faces, no text, no logos, documentary style | 7 | ранний железный век |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «26.08.1856 Семёнов зарисовал оленей и горных козлов» · «место 170 лет не знали» | Times of Central Asia; zakon.kz (ИА РАН); РГО |
| semyonov | «род. 1827; СПбГУ; Берлин 1850-е, учился у Гумбольдта и Риттера; Гумбольдт считал Тянь-Шань вулканическим» | Wikipedia: Semyonov-Tyan-Shansky |
| journey | «15.05.1856 переправа через Волгу, маленький экипаж без рессор, один слуга; <30 лет, неизвестен властям» · «Алтай → Семиречье (Жетысу)» · «почтовый тракт Копал — Верный (Алматы)» | History Today; Wikipedia; zakon.kz |
| diary | «долина Коксу; олени и горные козлы с большими необычными рогами; сравнил с Енисеем, отнёс к бронзе («чудь»), племена шли вокруг Алтая» · «рисунки художника экспедиции» | РГО; Наука Mail |
| tian_shan | «Иссык-Куль (Киргизия); Чу не вытекает из озера, уходит ущельем» · «1857 — первый европеец, увидевший Хан-Тенгри» · «вулканов нет» | Times of Central Asia; Wikipedia |
| honor | «первое систематическое описание Тянь-Шаня; глава РГО 1873–1914; 100+ видов» · «1906 — прибавка «Тян-Шанский»» | Wikipedia; Times CA; zakon.kz |
| needle | «≈ 300 зарегистрированных скоплений, реально ≥ ×5; 300–500 тыс. рисунков» (Дорохов, Гумирова) · «Тамгалы: ≈ 5000 петроглифов, ЮНЕСКО 2004; древнейшие ≈ 3000 лет; техника — выбивка; «солнцеголовые»» · «Euronews 16.12.2026: тысячи не задокументированы» | BES.media 02.12.2025; Wikipedia: Tanbaly; Euronews |
| search | «экспедиция РГО, казахстанско-российская; к 200-летию (2027)» · «Леванова (ИА РАН), Рогожинский (музей-заповедник Тамгалы), волонтёры» · «маршрут: перевал Гасфорта, Капал, Коксу, Или; ≈ 600–700 км» · «дневники, мемуары, рисунки; проверили все долины» | РГО; Наука Mail; zakon.kz |
| found | «13.10.2026, у пос. Рудничный (Алматинская обл.), валун; совпал с рисунком» · «Рогожинский: зарисовки очень точны» | zakon.kz; РГО; Наука Mail |
| deer | «ранний железный век и средневековье» · «крупный олень с ветвистыми рогами, редкий, похож на сакские украшения из богатых погребений» | РГО; Наука Mail |
| saka | «курганы саков в Вост. Казахстане ≈ 900–200 до н. э.; в основном кочевники; Елеке-Сазы: ≈ 2000 золотых бусин на обуви лучника» · «олень — особое значение; поза с подогнутыми ногами» · «Жалаулинский клад V–III вв. до н. э., бляхи с оленями и птицами (Алматинская обл.)» · «Леванова: аналогии Аржан (Тува), Жалаулы» | Cambridge/Fitzwilliam; Wikipedia: Scytho-Siberian art; colorsandstones.eu; РГО |
| meaning | «Леванова: культовый камень саков на летних пастбищах, позже использовали тюрки» | РГО |
| friend | «часть мест Семёнов знал благодаря дружбе с Чоканом Валихановым» · «первая известная запись версии «Манаса»; Академия наук Казахстана носит его имя (с 1960)» | zakon.kz; Wikipedia: Shoqan Walikhanov |
| tamgaly_tas | «конец маршрута — Тамгалы-Тас на Или; будды и бодхисатвы с тибетскими надписями, ойраты XVII–XVIII вв.» | РГО; zakon.kz |
| next | «3D-модели, интерактивная карта маршрута» · «часть петроглифов повреждена карьерами (Архарлы)» | Наука Mail; Euronews |

## Проверено Claude (2026-12-19)
- Все факты — из открытых источников (WebFetch 2026-12-19), список — в `meta.json`.
- **Длина маршрута**: Наука Mail и zakon.kz — «почти 600 км», РГО — «около 700 км» → в тексте «Hundreds of kilometers».
- **Художник**: Наука Mail — «художник Павел Кошаров», РГО — «рисунки Кошкарова» (разнобой в фамилии) → в тексте без имени: «an artist travelled with him».
- **Возраст**: Семёнов считал рисунки бронзовым веком («чудь»), РГО/ИА РАН — ранний железный век и средневековье → в тексте так.
- **1906**: прибавка «Тян-Шанский» — Times of Central Asia и zakon.kz; Wikipedia даты не даёт («около полувека спустя»).
- **«Учился у Гумбольдта»**: Wikipedia — «studied geography and geology under Alexander Humboldt and Carl Ritter» в 1850-х в Берлине.
- **Валиханов**: «первая известная запись версии эпоса Манас» — Wikipedia («first known recorded variant»). Поездка в Кашгар в текст не вошла.
- **Иссык-Куль, Чу**: Times of Central Asia — «Чу поворачивает через ущелье; европейские географы думали, что он вытекает из озера».
- **Елеке-Сазы**: «≈ 2000 золотых микробусин ≈ 1 мм» — Cambridge (возраст лучника не упоминаем).
- «Some researchers think Kazakhstan may have the largest rock art heritage» — Юрий Дорохов в BES.media («вероятно, крупнейшее в мире»).
- Произношение (Andrew, en-US): Semyonov, Tyan-Shansky, Zhetysu, Kopal/Kapal, Verny, Koksu, Issyk-Kul, Khan Tengri, Tamgaly/Tanbaly, Levanova, Rogozhinsky, Rudnichny, Saka, Eleke Sazy, Zhalauly, Arzhan, Shoqan Walikhanov, Manas, Tamgaly-Tas, Oirat — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-19)
- Загружено unlisted: https://youtu.be/Du9AFM3EJzs (сборка 50543813730, 9:20). Подробности — `docs/HANDOFF.md`.
- Реконструкции: повозка в степи 1856 (journey-02), тетрадь с зарисовкой на валуне (found-02), руки выбивают оленя (saka-09) — $1.47.
- Фото Гумбольдта и Валиханова на Commons слишком маленькие (< 1000 px) — в этих местах сток с подписью-титром.
