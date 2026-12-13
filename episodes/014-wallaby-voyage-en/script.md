# 014 (English remake) — The wallabies people carried across the sea

**English remake of episode 014** (Boris, 2026-12-12: all Russian episodes 001–017 are remade in English). Language `en` (meta.json),
voice en-US-AndrewNeural. `narration.txt` here is a natural English documentary narration (not a word-for-word translation) with the
same `@scene` names and order and only the facts of the Russian episode (fact table below, checked 2026-12-08). Quotes re-checked
2026-12-13 against the English originals: Kealy «Well, that's definitely not a goat» (Science News), Kaharudin «We did not expect to
find wallabies at Elivavan. There are no modern or historical records of them on the island», Shipton «You don't carry live animals
across 100 kilometres of open sea by accident», Helgen «Wallabies are poor swimmers», O'Connor «We can't yet say exactly who made these
journeys» (all EurekAlert/ANU); the rescued wallaby was nicknamed «Dawny» after Dawn Fraser, kept warm in a bag, released on North
Stradbroke Island (ABC via inkl). 1399 words.
Title: «42,000 Years Ago, People Took Live Wallabies Across the Sea. Scientists Still Argue Why».
Pictures, stock picks and the two reconstructions are the reviewed ones of the Russian build (no new reconstruction spending);
captions and overlays are translated, cues re-anchored on the English words. The Russian plan below is kept for reference.

# 014 — Валлаби, которых везли через море 42 000 лет назад

**Настроение:** забавное («это точно не коза», валлаби-пловчиха и водная полиция) → трогательное (может быть, их везли как друзей). Без трагедий: никакой охоты, разделки, крови на экране.
**Длина:** ~8,5 минуты (1039 слов; 012 — 1011 слов = 8:45)
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** 42 000 лет назад люди взяли валлаби в плавание. Археологи до сих пор спорят зачем
**Запасные:** «Кости козы оказались костями валлаби — и переписали историю мореплавания» · «Первые пассажиры в истории: валлаби, которых везли через море»
**Обложка (кодом):** кадр стока — два валлаби (Pixabay 188600); крупно «42 000 ЛЕТ»; плашка «через море?». Без людей, без логотипов.

## Почему эта тема
- Правило Бориса от 2026-12-05, приоритет 1: открытие последней недели. Статья Science 3.12.2026 (Kaharudin et al., обложка номера), новости Live Science, Science News (3.12), Archaeology (7.12), EurekAlert (ANU).
- Поиск YouTube 2026-12-08:
  - EN «wallabies Tanimbar 42,000 years ago boats», «ancient humans carried wallabies across the sea Indonesia Science study» — только 2 шортса («Who Took Wallabies Across the Ocean 42,000 Years Ago? #shorts», «Researchers say people carried living wallabies across the sea 42,000 years ago #Shorts»); длинных видео нет. Видео «Does This Prove Ancient Seafaring Happened 40,000 Years Ago?!» (апрель 2025) — про другую статью (Fuentes & Pollock), о валлаби и Танимбаре не говорит.
  - RU «валлаби Танимбар древние люди перевезли на лодках» — ничего по теме (те же 2 английских шортса).
  - ID «walabi Kepulauan Tanimbar 42.000 tahun» — только туристические ролики о Танимбаре.
- Проверено и отброшено 2026-12-08:
  - замок с корабля «Энн Фрэнсис» и птички из бивня мамонта (Хоэ-Фельс) — отброшены ещё сессиями 012/013 (есть видео);
  - массовое захоронение времён Второй Пунической войны — тема о гибели людей (запрет);
  - орлы, охотившиеся на бабуинов, — насилие/хищничество;
  - «зачем животные обнюхивают мёртвых сородичей» (лошади) — тема смерти;
  - голуби предупреждают друг друга взглядом, новая змея из коллекции 60-летней давности — источники (phys.org) не открылись, проверить факты не смог.
- Настроение: 012 — загадочное → удивительное, 013 — жуткое → удивительное, значит 014 — забавное → трогательное.

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото (Commons) → Pixabay → реконструкции Omni Flash (таблица ниже).
- Pixabay, реальная съёмка: валлаби/кенгуру (wallaby, kangaroo, joey в сумке), падемелон (pademelon), тропические острова с воздуха, море Банда/Индонезия (без подписи названия, если не оттуда), известняковые скалы и навесы, каменный берег, открытое море, плот/лодка без людей крупно, раковины, песок, тропический лес, Гавайи (Оаху, лес), Ирландия (остров у побережья), ночная саванна Австралии.
- **Нельзя:** охота, разделка, мёртвые животные, кровь; валлаби, сбитые машиной; люди крупно и лица (археологи только руки/со спины, издалека); логотипы, флаги; полицейские крупно (для истории «Дони» — только море/валлаби); AI-сток и 3D-кенгуру; мультяшные кенгуру; лодки с мотором под рассказ о древности. Не подписывать сток как «Фордата/Танимбар», если это не он.
- Графика кодом:
  - `islands`: карта Индонезии и севера Австралии; точка «Фордата, острова Танимбар»; «≈550 км до Дарвина»; подписи «море Банда», «Арафурское море».
  - `dig`: квадрат «1 × 1 м» над фото навеса; счётчик «1973 кости позвоночных → 923 валлаби».
  - `goat`: зачёркнутое «КОЗА?» → «ВАЛЛАБИ» (забавно, крупно).
  - `species`: две карточки: «проворный валлаби · Notamacropus agilis · самцы до 27 кг»; «падемелон · Thylogale · краснолапый 2,5–7 кг».
  - `sahul`: карта: современные берега + область суши при уровне моря −120 м (Сахул: Австралия + Новая Гвинея + Ару) — «упрощённая реконструкция»; разрыв «> 100 км» между краем Сахула и Танимбаром; стрелка «люди ≥ 65 000 лет назад» из Азии.
  - `wallace`: линия Уоллеса (1859) между Бали и Ломбоком, «35 км»; подписи «азиатские животные» / «смесь».
  - `swim`: полоса «10 км — рекорды валлаби» против «100+ км — до Танимбара».
  - `dating`: таймлайн «≈42 000 лет — первые люди и валлаби» → «≈34 000 — люди уходят» → «XVII–XIX вв. — валлаби исчезают».
  - `record`: «≈42 000 — валлаби (Танимбар)» против «≈20–24 000 — кускусы (Новая Ирландия), кабаны (Тайвань → Япония)».
  - `boat`: «≥ 1 пара каждого вида» · «≥ 6 животных в яме».
  - `why_food` / `why_pets`: две версии: «живая кладовая» / «домашние любимцы?» (с вопросительным знаком).
  - `doubt`: «Брэдшоу: заплыв мог быть короче» — подпись «спор продолжается».
  - `modern`: карта мира, точки: «Оаху, 1916», «Ламбей, 1980-е», Новая Зеландия, Англия, Шотландия, Франция, остров Мэн.
- Финальный кадр: валлаби на закате / море на закате.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| hook | проворный валлаби | Notamacropus agilis | |
| islands | острова Танимбар | Tanimbar Islands | |
| islands | море Банда / острова Малуку | Banda Sea islands | |
| dig | раскопки, известняковый навес (без лиц) | rock shelter excavation Indonesia | |
| species | проворный валлаби | agile wallaby | |
| species | краснолапый падемелон | Thylogale stigmatica | |
| sahul | карта Сунды и Сахула | Map of Sunda and Sahul | commons:File:Map_of_Sunda_and_Sahul.svg |
| wallace | Альфред Рассел Уоллес (портрет, PD) | Alfred Russel Wallace portrait | |
| wallace | Ломбокский пролив / Бали и Ломбок | Lombok Strait | |
| record | кускус | Phalanger orientalis cuscus | |
| why_pets | валлаби с детёнышем в сумке | wallaby joey pouch | |
| modern | скальный валлаби | Petrogale penicillata | |
| modern | долина Калихи, Оаху | Kalihi Valley Oahu | |
| modern | остров Ламбей | Lambay Island | |

Итог отбора (Claude Code, 2026-12-08): фото Commons/NASA в ролике — спутниковые снимки Ямдены (MODIS) и севера Австралии (МКС, MODIS), рельефная карта островов моря Банда, раскопки под скальным навесом (Дипклуф, ЮАР — подписано «другой навес»), проворные валлаби (Какаду, Квинсленд, Фогг-Дам), краснолапые падемелоны, портрет Уоллеса (PD, faces_ok), карта Уоллеса (PD), Ломбокский пролив и вид на Бали, кускус, гравюра берегов Новой Ирландии, валлаби с детёнышем, кистехвостый скальный валлаби, остров Ламбей с воздуха. Детектор лиц OpenCV отклонил 12 фото без людей (ложные срабатывания на валлаби, падемелонах, кускусах, карте линии Уоллеса и снимке с МКС), в том числе **фото валлаби на самом острове Ламбей** — заменены. faces_ok для животных не использован (правило — только PD-портреты).

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| boat | A simple bamboo raft with a small woven shelter drifting on a calm open tropical sea at dawn, two small wallabies sitting in a woven basket on the raft, a few people far away seen from behind paddling, distant island on the horizon, documentary style, slow camera drift | 7 | переправа 42 000 лет назад — съёмок нет |
| long_life | A forested limestone island in eastern Indonesia about 40,000 years ago, a small wallaby grazing at the edge of a tropical forest near a rocky overhang, no people, morning light, slow camera drift, documentary style | 7 | Танимбар в ледниковый период — съёмок нет |

## Сцены, факты и источники

| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «яма 1 × 1 м» · «сотни обломков костей» · «сначала — коза?» | Science News (3.12.2026) |
| hook_question | «валлаби — семейство кенгуру» · «≈42 000 лет назад» · «через море» | Wikipedia: Wallaby; EurekAlert/ANU (3.12.2026) |
| islands | «Фордата · острова Танимбар · ≈65 островов» · «между морем Банда и Арафурским морем» · «≈550 км к северу от Дарвина» | Wikipedia: Tanimbar Islands; Asia Daily (5.12.2026) |
| dig | «2022 · Хендри Кахарудин, ANU» · «навес Эливаван» · «пробная яма 1 м²» · «первые раскопки на Фордате» · «"слепое пятно" археологии» | Science News; Live Science (3.12.2026) |
| dig | «1973 кости позвоночных · 923 — валлаби (кенгуровые)» | Asia Daily (данные статьи) |
| goat | «"Ну, это точно не коза" — Шимона Кили» · цитата Кахарудина | Science News; Live Science / EurekAlert |
| species | «Notamacropus agilis · самцы 16–27 кг · север Австралии, юг Новой Гвинеи · открытые леса, луга · ночью» | Wikipedia: Agile wallaby |
| species | «Thylogale · краснолапый падемелон 2,5–7 кг · дождевые леса · стучат задними лапами» | Wikipedia: Red-legged pademelon; Archaeology Magazine (подпись: T. stigmatica) |
| sahul | «уровень моря до −120 м» · «Сахул = Австралия + Новая Гвинея + Ару» · «люди ≥ 65 000 лет назад» · «> 100 км открытой воды» | Wikipedia: Sahul; Wikipedia: Wallace Line; EurekAlert |
| wallace | «Уоллес · 1859» · «Ломбокский пролив ≈35 км» · «запад — азиатские, восток — смесь» · «глубокая вода > 50 млн лет» | Wikipedia: Wallace Line |
| swim | «валлаби плохо плавают» · «заплывы ≈10 км» | EurekAlert (Helgen); Live Science |
| swim | «6,2 км от берега Квинсленда · водная полиция · завернули в мешок · выпустили на о. Норт-Страдброк · "Дони" — в честь пловчихи Дон Фрейзер» | ABC News (Kym Agius) через inkl |
| dating | «радиоуглерод · ≈42 000 лет» · «самые ранние следы людей» · «до ≈34 000 лет» · «каменные орудия, раковины» | Live Science; Ancient Origins (по Science News/ABC); Asia Daily (42 230–40 695 кал. лет) |
| record | «прежний рекорд — на ≈20 000 лет позже» · «кускус → Новая Ирландия» · «кабаны Тайвань → Япония 24–20 тыс. лет» | EurekAlert; Live Science (Brumm); Science News |
| record | «кускусы: Соломоновы острова ≈8500 лет, Тимор ≈3000 лет — вместе с людьми» | Atlas Obscura |
| boat | «лодки не сохранились · возможно, плот» · «≥ 1 пара каждого вида, скорее больше» · «≥ 6 животных» · «суда для людей и груза — если авторы правы» | Live Science; Ancient Origins; Asia Daily; Science News (Bradshaw) |
| why_food | «почти нет крупных животных · ящерицы и крысы» · «"живая кладовая"» | Live Science; Science News |
| why_pets | «Адам Брамм (Гриффит): возможно, любимцы» · «кускусы — полуприручённые (Кили)» | Live Science; Atlas Obscura |
| doubt | «Кори Брэдшоу (Флиндерс): заплыв мог быть короче» · «раскопана одна яма» | Science News; Live Science |
| long_life | «тысячи лет» · «исчезли в XVII–XIX вв.» | EurekAlert; Live Science |
| modern | «Оаху: пара сбежала из частного зверинца в 1916 · < 100 в 1981–82 · охраняются законом» | Hawaii DLNR (2020) |
| modern | «Ламбей: 1980-е, валлаби из Дублинского зоопарка» | IrishCentral |
| modern | «одичавшие валлаби: Новая Зеландия, Англия, Шотландия, Франция, о. Мэн» | Wikipedia: Wallaby |
| finale | цитата Шиптона «живых животных через 100 км моря случайно не возят» · «кто — пока неизвестно (О'Коннор)» · «путь на запад из Сахула» | EurekAlert; Scimex |

## Проверено Claude (2026-12-08)
- Все факты из открытых источников (WebFetch 2026-12-08). Сама статья Science и phys.org не открылись — факты статьи взяты из пресс-релиза ANU (EurekAlert, Scimex), Bishop Museum, Live Science, Science News, Archaeology Magazine, Asia Daily.
- «Около 42 000 лет назад» — как в источниках (about). «Сотня километров» — «более 100 км».
- Прежний рекорд: в релизе ANU — кускус (Новая Ирландия), у Брамма (Live Science) — кабаны Тайвань → Япония; в тексте названы оба, без точной даты, «моложе примерно на 20 тысяч лет».
- Версии «живая кладовая» и «любимцы» поданы как предположения; возражение Брэдшоу приведено.
- «Дони»: дата спасения в источнике не указана — в тексте «однажды».
- Ударения: валлаби, Фордата, Танимбар, Банда, Арафурское, Дарвин, Кахарудин, Эливаван, Шимона Кили, падемелон, Сахул, Ару, Альфред Рассел Уоллес, Бали, Ломбок, Брэдшоу, Оаху, Ламбей, Шиптон; омографы (моря, города, острова, берега, уже, все, сорок, воды, земли, леса) размечены, проверка омографов проходит; 1039 слов.
