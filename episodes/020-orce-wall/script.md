# 020 — Стена 4500 лет в Орсе и дом снаружи (Гранада, Испания)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** удивительное (стена, которая стоит 4500 лет; слоновая кость азиатских слонов в горах Гранады; «человек из Орсе», оказавшийся лошадью). После 017 (трогательное), 018 (удивительное/смешное), 019 (загадочное). Без трагедий: детские захоронения в урнах из пресс-релиза в тексте **не упоминаются**; погребения — только «graves» одной фразой.
**Длина:** 1398 слов (019: 1392 слова = 8:46). После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Archaeologists Uncovered a 4,500-Year-Old Wall in Spain. Someone Had Built a House Against It
**Запасные:** «A Prehistoric Wall Still Stands 3 Meters High in Spain. Then Archaeologists Found a House Outside It» · «Why Would Anyone Live Outside a Fortress Wall? A 4,500-Year-Old Puzzle From Spain»
**Обложка (кодом):** реальное фото пейзажа Орсе / нагорья Гранады (Commons), крупно «4,500-YEAR-OLD / WALL», плашка «a house outside?». Фото самой стены (УГР) не под свободной лицензией — не использовать.

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников, которых англоязычный зритель не видел.
- Источник — **испанский**, свежий (15.12.2026, день запуска): пресс-релиз Университета Гранады (перепечатка Nova Ciencia), EFE (Infobae), Andalucía Información, El Independiente de Granada, Teleprensa, Aula Magna. На английском — ничего не нашлось (поиск по новостям).
- Проверка YouTube 2026-12-15 — workflow **YouTube - topic search** (run 49633972274):
  - EN «Orce 4500 year old wall Bronze Age», «Orce Spain archaeology fortification discovered», «Bell Beaker fortress Granada discovered 2026» — **ни одного видео об этой находке**.
  - ES «Cerro de la Virgen Orce», «Orce muralla 4.500 años Edad del Bronce» — только короткие испанские ролики: Short «El enigma del Cerro de la Virgen» 1:31 (Misterios y Secretos, 2.11.2026), Fundación Palarq 0:57 (23.12.2024, о прошлой кампании), туристические 3–4 мин. Длинных о находке нет ни на одном языке.
  - Итог: приоритет 2 (неанглийский источник, на испанском только короткие, на английском — ничего).
- Не путать: «Copper Age fortress» в Альмендралехо (Cortijo Lobato, Live Science / Archaeology 2025) — другой памятник.
- Проверено и отброшено 2026-12-15:
  - новый красный ревун из Мату-Гросу (BBC Brasil 15.12.2026, *Communications Biology* окт. 2026) — это BBC (есть и английская служба), статья октябрьская → вероятны EN-ролики; к тому же тема вырубки;
  - леопард у гостевого дома в «Земле леопарда» (РИА 08.12.2026) — одна короткая новость; большая история амурского леопарда давно разобрана в EN-фильмах;
  - новая медведица *Arctia kuberskayae* («Заповедное Приамурье», Ведомости 15.12.2026) — мало фактов, нет свободных фото;
  - «D-rex» — гигантский сумчатый гриб из Юньнани (*Frontiers*, сент. 2026) — статья 2,5 месяца, англоязычная пресса была;
  - бирюзово-коричневая мшанка с Ириомоте (Университет Рюкю 1.12.2026) — мало материала на 8 минут;
  - летающая лягушка *Rhacophorus kurniatiae* (Сулавеси, *Zootaxa*, EurekAlert) — английский пресс-релиз;
  - голуби предупреждают об опасности взглядом (Infobae 15.12.2026) — пересказ англоязычной статьи;
  - фрагменты керамики 11 500 лет в Мардине (Турция) — мало материала.

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото (Commons: PD / CC0 / CC BY / CC BY-SA, NASA) → Pixabay → реконструкции Omni Flash (таблица ниже).
- **Фото раскопок УГР (стена, хижина) не под свободной лицензией** — не использовать. Саму стену не «рисовать» и не генерировать как «эту» стену: реконструкция — только общий вид поселения медного века с подписью RECONSTRUCTION.
- Pixabay, реальная съёмка: сухие холмы и бедленды Андалусии, нагорья, оливы/миндаль, сухая трава, каменные стены и древние руины (без людей, без надписей), кладка камня крупно, раскопки (руки, кисть, без лиц), зерно, пшеница, мука, ручная мельница/жернов, ткацкий станок, нити, костёр/угли (без людей), соломенные/травяные циновки, глиняная посуда, слоны, бегемоты, олени, ночное небо над холмами.
- **Нельзя:** лица крупно; скелеты, кости людей, урны с останками, детские погребения; оружие в руках, бои; логотипы, флаги, вывески; Альгамбра/современная Гранада как «Орсе»; ИИ/CGI-клипы; мультяшные динозавры/звери.
- Подписи: никакой подписи «Cerro de la Virgen wall» к чужим стенам. Стоковая стена/руины — без подписи или с нейтральной («a dry-stone wall», «illustration»).
- Графика кодом (надписи — английские):
  - `place`: карта Испании: Гранада, Орсе (точка), Альмерия, Лос-Мильярес, Эль-Аргар, устье Тахо (Лиссабон); «Orce · ≈ 930 m above sea level» · «≈ 1,100 people».
  - `dig`: «University of Granada · since Oct 2026» · «45+ m of wall · almost 3 m high» · таймлайн «2550–2500 BC: built» · «≈ 2200 BC: rebuilt (Bronze Age)» · «≈ 2000–1950 BC: changed again (Argaric)» · «≈ €1 million · Ministry of Culture».
  - `house`: «Bronze Age hut · ≈ 4,000 years» · «hand mills · grinding stones · pottery · 5 loom weights» · «first Bronze Age home at the site».
  - `fire`: «preserved by fire: wood · seeds · esparto mats».
  - `beakers`: «Bell Beaker: from ≈ 2800 BC» · «named in 1904 (J. Abercromby)» · карта распространения (Тахо → Британия, Сицилия, Северная Африка) · «2018 DNA: Iberia ≠ Central Europe».
  - `ivory`: «31 ivory objects (1963–1970)» · «hippo · African elephant · Asian elephant · whale · wild boar» · «hypothesis: Morocco → Atlantic; Mediterranean route».
  - `argar`: «Argaric culture ≈ 2200–1550 BC» · «area ≈ Belgium» · «bronze · silver · gold».
  - `deep_past`: «1983: "oldest human in Europe"» · «later: an extinct horse» · «Barranco León: milk tooth ≈ 1.4 million years» · «1,000+ stone tools».
  - `future`: «dig until March 2027» · «940 m fence» · «next: Copper Age adobe huts».
- Финальный кадр: сухие холмы на закате / камни стены в низком солнце.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| place | Орсе, вид города | Orce Granada | |
| place | нагорье / впадина Баса-Уэскар, бедленды | Hoya de Baza badlands | |
| place | замок Орсе (Алькасаба семи башен) | Alcazaba Orce | |
| beakers | колоколовидный кубок (музей) | Bell beaker pottery museum | |
| beakers | устье Тахо, Лиссабон с воздуха | Tagus estuary aerial | |
| ivory | V-образные пуговицы из кости/слоновой кости | V-perforated button ivory Chalcolithic | |
| ivory | Лос-Мильярес | Los Millares | |
| ivory | бегемот | Hippopotamus amphibius | |
| argar | находки Эль-Аргара / Ла-Бастида | El Argar | |
| argar | Ла-Бастида-де-Тотана | La Bastida Totana | |
| deep_past | Venta Micena / Barranco León | Barranco León Orce | |
| deep_past | череп гомотерия | Homotherium skull | |
| deep_past | олдувайские орудия | Oldowan tools | |
| fire | эспарто (Stipa tenacissima) | Stipa tenacissima esparto | |
| house | ткацкие грузила | loom weights prehistoric | |
| house | ручная зернотёрка | saddle quern | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| dig | Copper Age hilltop settlement in dry southern Spain, about 2500 BC: a thick dry-stone wall with round bastions on a natural spur above a river valley, small round huts with adobe walls and reed roofs behind it, smoke from a hearth, dry hills and distant mountains, golden morning light, no people, no text, no logos, documentary style, slow aerial drift | 7 | прошлое: поселение 4500 лет назад |
| house | Bronze Age, about 2000 BC, a small hut of stones and mud leaning against the outside of a massive dry-stone wall on a dry hillside in southern Spain; in front of it a flat stone hand mill with grain, clay pots and a simple upright loom with clay weights hanging from the threads, warm evening light, no people, no text, no logos, documentary style, slow push-in | 7 | прошлое: хижина у стены |
| deep_past | Early Pleistocene lake shore in southern Spain, about 1.4 million years ago: shallow lake with reeds, a group of hippopotamuses in the water, giant deer grazing on the far shore, dry hills under a pale sky, no people, no text, no logos, documentary style, slow aerial drift | 7 | доисторическое время: озеро Баса 1,4 млн лет назад |

## Сцены, факты и источники

| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «≈ 4,500 years» · «45+ m» · «almost 3 m high» · «a house against the outside, ≈ 4,000 years» | Nova Ciencia / УГР 15.12.2026; EFE (Infobae) |
| hook_question | «why outside the wall?» | — (вопрос) |
| place | «Orce · Granada highlands · Andalusia» · «≈ 930 m» (928 м) · «≈ 1,100 people» (1116 на 1.1.2025) · «Cerro de la Virgen · spur above the Orce river valley» · «found 1961 (P. Acosta, W. Schüle)» · «Bien de Interés Cultural» · «20+ years without excavation» | Wikipedia: Orce; Nova Ciencia; Andalucía Información |
| dig | «campaign since October 2026» · «Julián Martínez, Juan Antonio Cámara (UGR)» · «≈ €1 million (Ministry of Culture, 2026/27)» · «45+ m, almost 3 m» · «built 2550–2500 BC» · «remodelled ≈ 2200 BC» · «changed again 2000–1950 BC, Argaric» | Nova Ciencia; EFE; Andalucía Información |
| house | «hut on the south side, against the wall and its first reinforcement» · «hand mills, grinding stones, pottery, five loom weights» · «first Bronze Age domestic space at the site» · «1960s–70s: graves cutting older layers, no houses» | Nova Ciencia; EFE |
| fire | «frequent fires preserved wood of the defences, seeds, esparto mats» · «wall protected the deposits» | Nova Ciencia; EFE |
| beakers | «one of the highest concentrations of Bell Beaker pottery in Europe (excavated area)» · «inverted bell» · «Abercromby 1904» · «from ≈ 2800 BC; earliest maritime design at the Tagus estuary» · «Britain, Ireland, Sicily, NW Africa» · «beer and mead residues in some; not all were cups» · «Olalde 2018: limited genetic affinity Iberia–Central Europe; Britain: near-complete transformation of the gene pool within a few centuries» | Nova Ciencia; Wikipedia: Bell Beaker culture; Olalde et al., *Nature* 2018 |
| ivory | «31 ivory objects, excavations 1963–1970» · «pendants and buttons; use-wear links buttons to clothing» · «hippo ivory from the start (pre-Beaker)» · «elephant (African and Asian), cetacean, wild boar» · «Asian ivory also at Los Millares (4 of 5 pieces)» · «hypothesis: African via Atlantic coast of Morocco, Asian via Mediterranean» | Pau et al., *Complutum* 2018 (УГР + Гётеборг); García Sanjuán et al. (Valencina) |
| argar | «El Argar, Almería» · «≈ 2200–1550 BC» · «area similar to modern Belgium» · «bronze, silver, gold» · «some authors: a unified state» · «Argaric settlements usually in different, steeper places; Orce: continuous occupation through Copper→Bronze transition, rare in SE Iberia» | Wikipedia: Argaric culture; Nova Ciencia |
| deep_past | «Venta Micena, 1983: J. Gibert, "oldest human in Europe"» · «later: juvenile equid (*Equus altidens*)» · «Moyà-Solà & Köhler 1997: "The Orce skull: anatomy of a mistake"» · «Gibert refused to accept» · «Barranco León: milk tooth of a child ≈ 10, ≈ 1.4 Ma, "earliest anatomical evidence for humans in Western Europe"» · «1,000+ Oldowan tools» · «Hippopotamus antiquus, Megaloceros, Felidae cf. Homotherium» | Wikipedia: Orce Man; Wikipedia: Barranco León |
| future | «campaign until March 2027, summer: inside the settlement» · «Copper Age adobe huts, monumental Bronze Age tombs first documented 50+ years ago» · «940 m perimeter fence» · «access roads, parking, visitor routes, interpretation centre» | Nova Ciencia; EFE |
| finale | «the hut shows how the space around the fortification was organised» · «continuous occupation» | Nova Ciencia |

## Проверено Claude (2026-12-15)
- Все факты — из открытых источников (WebFetch 2026-12-15). Цифры по стене и дому совпадают у Nova Ciencia (УГР), EFE и Andalucía Información.
- Даты Аргара: Википедия даёт для Орсе самую раннюю калиброванную дату 1785 ± 55 BC; пресс-релиз УГР — «2000–1950 BC» для перестройки при приходе аргарцев. В тексте — дата УГР со ссылкой «According to the team» (абзац о стене) и «Around two thousand B.C.».
- «Orce Man»: Википедия — «generally regarded as an equine» → в тексте «most researchers think it belonged to an extinct kind of horse». Название статьи Moyà-Solà & Köhler 1997 — как в Википедии.
- Зуб из Барранко-Леон: «child of about 10», «earliest anatomical evidence for humans in Western Europe» — Википедия (Barranco León); саблезуб — «cf. Homotherium» → «probably a saber-toothed cat».
- Слоновая кость: Pau et al. 2018 (рефераты *Complutum*) — 31 предмет, бегемот с начала заселения, африканский и азиатский слон, кит, кабан; азиатская кость продолжается в ранней бронзе. Lоs Millares и гипотеза двух путей — García Sanjuán et al. (Валенсина).
- Детские захоронения в урнах (есть в пресс-релизе) — сознательно не упоминаются (правило «без трагедий/детского»).
- Произношение (Andrew, en-US): Orce, Cerro de la Virgen, Julián Martínez, Juan Antonio Cámara, Tagus, Abercromby, Los Millares, Almería, El Argar, Argaric, Josep Gibert, Venta Micena, Barranco León — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-15)
- Загружено unlisted: https://youtu.be/Ay2ClT4LBdg (сборка 49663044262, 8:45). Подробности и мелкие недочёты — `docs/HANDOFF.md`.
- Реконструкции: поселение (dig-06), хижина у стены (house-05), озеро Баса 1,4 млн лет (deep_past-08) — $1.47.
