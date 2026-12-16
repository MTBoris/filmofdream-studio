# 021 — Зубр-«разведчик» Кавказского заповедника (Россия)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** трогательное (одинокий зубр-разведчик идёт по горам туда, где зубров не видели; вид, вернувшийся из 48 зоопарковых животных; бык по имени Кавказ). После 018 (удивительное/смешное), 019 (загадочное), 020 (удивительное). Без трагедий: гибель туристов на маршруте №30 (1975), нападения волков, павший зубр у Гузерипля, браконьерство 1990-х — **не упоминаются**; исчезновение зубра в 1920-х — одной фразой без подробностей.
**Длина:** 1387 слов (020: 1398 слов = 8:45). После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Hikers Met a Wild Bison Where None Had Been Seen. Scientists Call It a Scout
**Запасные:** «A Lone Bison Is Exploring New Mountains in the Caucasus. 100 Years Ago There Were None Left» · «The Bison Scout: Why Is a Wisent Crossing the Caucasus Toward the Black Sea?»
**Обложка (кодом):** реальное фото/кадр зубра в горах или лесу (Commons / Pixabay), крупно «THE BISON / SCOUT», плашка «≈40 km over mountains». Фото заповедника и туристов (сам «разведчик») — не под свободной лицензией, не использовать.

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников, которых англоязычный зритель не видел.
- Источник — **русский**, местный: пресс-служба Кавказского заповедника → Кубань 24 и BFM Кубань (12.12.2026), Sochinews (14.12.2026); летняя находка — РГ, Ведомости, РГО (9.10.2026); сайт заповедника (24.02.2026, история зубра). На английском — ничего (поиск новостей).
- Проверка YouTube 2026-12-16 — workflow **YouTube - topic search** (run 49890231997):
  - EN «wisent scout Caucasus reserve» — нет результатов; «European bison Caucasus Black Sea mountains 2026», «bison camera trap Caucasus reserve December» — ничего о находке (общие фильмы о Кавказе, WWF Азербайджан 3:24 2020 г.).
  - EN «Caucasian wisent comeback» — Mossy Earth 9:25 и 19:50 (2022–2023, о зубрах **Европы** вообще), «Caucasian Wisent» 3:55 (вымерший подвид), Shorts. О горных зубрах Кавказского заповедника и о разведчике — ни одного.
  - RU «зубр разведчик Кавказский заповедник», «зубры Черкесский перевал Маврикошка» — ничего о находке (старые походные ролики 2018–2019).
  - Итог: приоритет 2 (неанглийский источник; о самой новости видео нет ни на одном языке). Общий сюжет «зубр вернулся в Европу» на английском есть (Mossy Earth) — у нас другой угол: кавказская линия, бык Kaukasus, гибриды 1940 г., горная жизнь, разведчик 2026.
- Проверено и отброшено 2026-12-16:
  - «собакомордая» летучая мышь *Molossops olrogi* (Бразилия, *Zoosystematics and Evolution* 3.12.2026) — на YouTube уже 15+ английских Shorts/коротких роликов;
  - ситула гальштатского времени с вотивным кладом (Бохня, Малопольша, Onet 8.12.2026) — содержимое не изучено до весны (рентген), мало материала; к тому же три выпуска подряд были бы археологией;
  - летучие мыши видят «за углом» эхом (Naked Science 16.12.2026) — доклад на конференции Акустического общества Америки, английский пресс-релиз;
  - «незваные гости» у лисьих нор (Кроноцкий заповедник, РГ 7.12.2026) — одна короткая новость;
  - новая многоножка с Окинавы, мшанка с Ириомоте (Университет Рюкю) — мало материала;
  - динозавр с крошечными руками (Infobae 15.12.2026), 57 новых видов в подводном каньоне Аргентины — англоязычные источники.

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото (Commons: PD / CC0 / CC BY / CC BY-SA, NASA) → Pixabay → реконструкции Omni Flash (таблица ниже).
- **Фото и видео самого «разведчика» (туристы, фотоловушки заповедника) не под свободной лицензией** — не использовать. Стоковые зубры — без подписи «the scout» и без подписи места, если снято не на Кавказе; можно подпись «a European bison» / «illustration».
- Pixabay, реальная съёмка: зубры (Bison bonasus) в лесу, на лугу, зимой в снегу, валяются в пыли, переходят реку, бегут; горы Кавказа / альпийские луга, буковые и пихтовые леса, горные озёра, плато, туман в горах, горная тропа (без людей или люди далеко со спины), горная река, фотоловушка на дереве (без логотипа), снег в горах, Чёрное море с гор.
- **Нельзя:** американские бизоны (Bison bison — горб, Йеллоустоун, прерии) там, где речь о зубрах — кроме фразы про гибридов с американским бизоном (`return`, «crossed with American bison») — там можно американского бизона с подписью «American bison»; охота, мёртвые животные, кровь, волки нападают; лица крупно; логотипы, флаги, вывески; домашние коровы/яки «вместо зубров» (кроме `scout` — «farm animals graze»); ИИ/CGI-клипы.
- Графика кодом (надписи — английские):
  - `trail`: карта Западного Кавказа: Кавказский заповедник (контур/область), Гузерипль, Черкесский перевал / гора Маврикошка, озеро Хуко, плато Лагонаки, гора Фишт, река Белая, Чёрное море, Сочи/Дагомыс; линия «≥ 25 km straight · ≈ 40 km over the mountains»; «Caucasus Nature Reserve · ≈ 2,800 km²»; «Route No. 30: Guzeripl → Black Sea».
  - `giant`: «up to ≈ 920 kg (≈ 2,000 lb)» · «up to ≈ 2 m tall» · «jumps 4–5 m» · «fence 2.2 m · run-up 11 m».
  - `vanished`: график «1860s ≈ 2,000 → 1917 ≈ 500–600 → 1921 ≈ 50 → 1927: 0 in the wild» · «1927: 48 wisent left, all in zoos».
  - `kaukasus`: «Kaukasus · born 1907 · Germany 1908–1925» · «12 ancestors of every wisent alive · 1 from the Caucasus».
  - `return`: «1 Aug 1940: 5 animals (hybrids)» · имена «Zhuravl · Zhanka · Lira · Volna · Yerunya» · «7 Oct 1940: Valkiriya» · рост «1952 ≈ 50 · 1960 200+ · 1986 ≈ 1,370».
  - `mountains`: «≈ 600–2,700 m» · «summer: alpine meadows · winter: forests» · «≈ 350 plant species».
  - `old_roads`: «2025: 1,400+ wisent» · «Jan 2026: old bull in the Belaya valley» · «July 2026: ≈ 920 seen · total 1,350–1,400» · карта: левый берег Белой.
  - `scout`: «scouts: alone or small groups · settling can take years» · «Sep–Oct 2026: camera traps near Lagonaki» · «new pictures: end of winter».
- Финальный кадр: зубр в снегу / горы в сумерках.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| trail | Кавказский заповедник, горы | Caucasus Nature Reserve | |
| trail | Гузерипль | Guzeripl | |
| trail | Черкесский перевал / Маврикошка | Cherkessky Pass Adygea | |
| trail | озеро Хуко | Lake Khuko | |
| scout | плато Лагонаки | Lagonaki plateau | |
| scout | гора Фишт | Mount Fisht | |
| old_roads | река Белая у Гузерипля | Belaya river Guzeripl | |
| giant | зубр (Bison bonasus) | Bison bonasus | |
| mountains | зубр в Кавказском заповеднике | Bison bonasus Caucasus reserve | |
| kaukasus | историческое фото кавказского зубра | Bison bonasus caucasicus | |
| return | Аскания-Нова, зубры | Askania-Nova bison | |
| return | американский бизон | Bison bison | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| vanished | Wide shot of a small herd of European bison (wisent) walking slowly between tall bare beech trees in a snowy forest of the western Caucasus mountains, about the year 1850, light snowfall, misty mountains behind, the animals stay in the middle distance, no people, no text, no logos, documentary style, slow push-in | 7 | прошлое: дикие кавказские зубры XIX века (v2: в первой версии пар изо рта превращался в белые пятна на шкуре — артефакт) |
| return | Summer 1940 in the Caucasus mountains: a simple wooden fenced paddock at the edge of a fir and beech forest, five dark European bison standing inside on green grass, morning mist on the slopes, no people, no text, no logos, documentary style, slow aerial drift | 7 | прошлое: выпуск пяти зубров в 1940 году |

## Сцены, факты и источники

| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «summer 2026: a wisent on a mountain slope» · «camera traps on the Khuko ridge» · «"scouts"» | РГ, Ведомости, РГО 9.10.2026; Кубань 24 12.12.2026 |
| hook_question | «1927: no wild wisent left» | Wikipedia: European bison; Caucasian wisent |
| trail | «Caucasus Nature Reserve · 2,803 km²» · «male photographed by tourists on Mt Mavrikoshka near the Cherkessky Pass, by route No. 30 "Across the mountains to the Black Sea"» · «route: Guzeripl → Dagomys, popular in Soviet times» · «3 camera traps along the Khuko ridge; farthest ≈ 2 km from Lake Khuko» · «≥ 25 km straight from Guzeripl, ≈ 40 km over terrain» (С. Трепет) · «most likely a group» (Трепет) | РГ, Ведомости, РГО 9.10.2026; Wikipedia: Caucasus Nature Reserve; Rambler (маршрут 30) |
| giant | «heaviest surviving wild land animal in Europe» · «males 615–920 kg, 1.8–2.1 m» · «jumps 4–5 m; fence 2.2 m from an 11 m run; steps over logs up to 1 m; swims deep rivers» | Wikipedia: European bison; kavkazzapoved.ru «Интересное о зубрах» |
| vanished | «≈ 2,000 in 1860s · 500–600 by 1917 · ≈ 50 by 1921» · «1927: last wild Caucasian wisent gone (Wikipedia: last three killed; заповедник: экспедиция Филатова 1927 не нашла ни одного)» · «Poland: last wild one 1921» · «1927: 48 left, all in zoos» | Wikipedia: Caucasian wisent; European bison; kavkazzapoved.ru |
| kaukasus | «bull Kaukasus: born in the Caucasus 1907, to Germany 1908, lived until 26 Feb 1925, bred with lowland cows, one of the 12 ancestors; the one caucasicus bull» | Wikipedia: Caucasian wisent; European bison |
| return | «1933: purebred bull Bodo bought in Germany, significant Caucasian blood» · «June 1940: expedition to Askania-Nova; 1 Aug 1940: bull Zhuravl, cows Zhanka, Lira, Volna, Yerunya» · «hybrids with American bison» · «7 Oct 1940: first calf Valkiriya, from Volna, sire Bodo» · «purebred bulls from Poland (1948) and other reserves; bison traits culled» · «1952 ≈ 50; 1960 > 200; 1986 ≈ 1,370» · «2000: "highland bison" B. b. montanus — "without scientific basis"» | kavkazzapoved.ru «Интересное о зубрах»; Wikipedia: Caucasian wisent |
| mountains | «≈ 600–700 m to ≈ 2,700 m» · «summer: high meadows; winter: forests, valleys, wind-swept sunny slopes; spring: follow green grass up» · «≈ 350 plant species; mineral licks» | kavkazzapoved.ru «Интересное о зубрах» |
| old_roads | «≈ 200 years ago herds wintered in foothills near Khamyshki, Dakhovskaya, Psebay» · «1980s: Nemtsev recorded a crossing of the Belaya; expansion stopped (crisis)» · «summer 2025: 1,400+ (highest since the 1980s — Советская Адыгея; сайт заповедника: рекорд)» · «late Jan 2026: old male in the Belaya floodplain near Guzeripl, "unique case"» · «July 24–29, 2026: ≈ 920 seen, total 1,350–1,400» · «first confirmed on the left bank of the Belaya» | kavkazzapoved.ru 24.02.2026; Советская Адыгея 24.02.2026; РГ/Ведомости/РГО 9.10.2026; Кубань 24 |
| scout | «scouts: alone or small groups; settling can take several years» · «camera traps Sep–Oct 2026; October near Lagonaki» · «Lagonaki could hold a large group → better long-term survival» · «livestock grazing on Fisht slopes and Lagonaki: veterinary risks, conflicts; argument to end grazing» (Трепет) · «stay for winter? unknown; new data at the end of winter» | Кубань 24, BFM Кубань 12.12.2026; РГ, Ведомости, РГО 9.10.2026 |
| finale | «today 1,350–1,400» | см. выше |

## Проверено Claude (2026-12-16)
- Все факты — из открытых источников (WebFetch 2026-12-16): РГ, Ведомости, РГО (9.10.2026), Кубань 24 и BFM Кубань (12.12.2026), Sochinews (14.12.2026), сайт заповедника (история зубра; новость 24.02.2026), Советская Адыгея (24.02.2026), Википедия (European bison, Caucasian wisent, Caucasus Nature Reserve), Rambler (маршрут №30).
- Расхождение по декабрю: Sochinews (14.12) пишет, что фотоловушки сняли зубра в декабре; Кубань 24 и BFM (12.12) — что кадры сентября и октября. В тексте — «In September and October» (по двум источникам), декабрь не упоминается.
- «Most likely a group» — слова Трепета (РГО): «Скорее всего, такую далекую кочевку осуществила группа животных». На фото туристов — один самец. В тексте так и сказано.
- Рекорд 2025 года: сайт заповедника — «самая высокая численность за всю историю», Советская Адыгея — «с 1980-х»; в 1986 было ≈ 1 370 → в тексте осторожно «the most in about forty years».
- Вес: Википедия даёт самцам 615–920 кг → «up to about 920 kg (about 2,000 lb)». Рост 1,8–2,1 м → «up to about two meters».
- 1927: Википедия (European bison) — последний дикий зубр убит браконьерами на Западном Кавказе в 1927; сайт заповедника — к 1927 зубров уже не было. В тексте: «By 1927, the last wild wisent of the Caucasus were gone».
- Valkiriya: пол телёнка в источнике прямо не назван → в тексте только «The calf was named Valkiriya».
- «Highland bison» (*B. b. montanus*, 2000) — Википедия: «without scientific basis» → «Others say there is no scientific basis for it».
- Произношение (Andrew, en-US): wisent, Mavrikoshka, Cherkessky, Guzeripl, Khuko, Kaukasus, Askania-Nova, Zhuravl, Zhanka, Lira, Volna, Yerunya, Valkiriya, Khamyshki, Dakhovskaya, Psebay, Nemtsev, Belaya, Lagonaki, Fisht, Trepet — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-16)
- Загружено unlisted: https://youtu.be/0NDNK6v1EE0 (сборка 49920627648, 8:51). Подробности и мелкие недочёты — `docs/HANDOFF.md`.
- Реконструкции: стадо в зимнем лесу ≈ 1850 (vanished-04, v2), загон 1940 (return-08) — $1.47 вместе с бракованной v1.
