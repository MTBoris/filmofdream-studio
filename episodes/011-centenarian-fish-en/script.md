# 011 — Рыба, которой 130 лет

> **English remake (011-en, 2026-12-13):** narration rewritten in English from the same fact table (+ EurekAlert/ScienceDaily/A-Z Animals re-checked 2026-12-13: 97 % of fish species, "additional line of evidence", "major knowledge gap", dams on the Missouri/Mississippi/James, IUCN least concern, Holmquist "just keep swimming along"). The cached Omni Flash clip `montana_1891` (paid 2026-12-06, $0 now) is used in scene montana_1891, labelled RECONSTRUCTION.

**Настроение:** удивительное → трогательное в финале
**Длина:** ~8,2 минуты (960 слов; пилот 969 слов = 8:16)
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Эта рыба родилась в 1891 году. И до сих пор плавает в реке
**Запасные:** «Рыба старше Титаника: в реке Миссури нашли 130-летних рыб» · «Учёные узнали возраст рыбы по следу ядерных испытаний»
**Обложка (кодом):** реальное фото циклептуса (blue sucker) или длинной речной рыбы у дна; крупно «ЕЙ 130 ЛЕТ»; маленькая плашка «1891». Без людей.

## Почему эта тема
- Правило Бориса от 2026-12-05: приоритет — темы, которых нет на YouTube. Статья Communications Biology от 18.11.2026 (пресс-релиз 20.11). Поиск YouTube 2026-12-05 (EN, RU): видео про это открытие нет — только старые ролики о буффало (2019–2023) и общие ролики про blue sucker.
- **Срочно:** Борис хочет опубликовать завтра, 6 декабря.

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото/сканы (Commons, NASA, музеи) → сток Pixabay → реконструкции Veo (таблица ниже).
- Pixabay, реальная съёмка: большая равнинная река с сильным течением, подводные кадры рыб у каменистого дна, прерии и холмы Монтаны, тополя у реки, микроскоп/лаборатория без лиц, распил тонкой пластинки, годовые кольца дерева, ночная река (для «охотятся ночью» — без людей и без оружия), бетонная плотина (сцена `dams`), молодые мальки (сцена `worry` — только как контраст), рассвет над рекой.
- **Нельзя:** кадры ядерных взрывов, грибовидных облаков, оружия, стрельбы из лука по рыбе, мёртвой рыбы крупно, кадры гибели Титаника (только фото корабля целым, общественное достояние, 1912). Фото людей-учёных из статей — нет.
- Графика кодом:
  - `ears`: схема головы рыбы → внутреннее ухо → отолит (подпись «отолит»), масштаб «≈ несколько мм».
  - `rings`/`too_old`: срез отолита с кольцами, счётчик 50 → 80 → 100 → 130.
  - `bomb`: кривая углерода-14 в атмосфере 1950–2020 («почти ×2» к 1963, затем спад; вертикальная метка «1963 · договор»). Без картинок взрывов.
  - `bomb_check`: срез отолита, один слой подсвечен «1960-е», стрелка совпадения.
  - `titanic` / `montana_1891`: таймлайн 1889 (Монтана — штат) → ~1891 (рыба) → 1912 (Титаник) → 1969 (Луна) → 2026 (статья).
  - `others`: «4 вида чукучановых старше 100 лет»; «гренландская акула ≈ 400 лет (оценка, ± 120)».
  - `worry`: столбики «старые / молодые» — без чисел, только подпись «молодых почти нет».
  - `status`: карта США кодом, «23 штата · угроза в 22».
- Карта кодом: США → Монтана → река Миссури (верхнее течение). Точку не ставить — точного места отлова в источниках нет; подсветить реку в пределах Монтаны.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| meet | циклептус (blue sucker) — фото рыбы | Cycleptus elongatus blue sucker | |
| meet | рот снизу, профиль рыбы | blue sucker fish | |
| river | река Миссури в Монтане | Missouri River Montana | |
| river | верхняя Миссури, обрывы/прерии | Upper Missouri River Breaks | |
| ears | отолит рыбы | fish otolith | |
| rings | срез отолита с годовыми кольцами под микроскопом | otolith section annual rings microscope | |
| montana_1891 | Монтана 1880–1890-х (город, равнина; общественное достояние) | Montana 1890 photograph | |
| titanic | Титаник целым в 1912 (общественное достояние) | RMS Titanic 1912 photograph | |
| buffalo_2019 | большеротый буффало | Ictiobus cyprinellus bigmouth buffalo | |
| others | гренландская акула | Greenland shark Somniosus microcephalus | |
| dams | плотина на Миссури (например, Форт-Пек; без подписи-утверждения, что виновата именно она) | Missouri River dam Montana | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| montana_1891 | Slow aerial flight over a wide prairie river in Montana in the 1890s at golden morning light, cottonwood trees on the banks, grassy bluffs, no roads, no modern buildings, people only far away | 8 | past event (1890s landscape) |
| hook | Underwater view in a fast clear river, a long slender dark blue-grey fish with a small downturned mouth holding position against the current over large rounded stones, sunlight beams, slow motion | 8 | no footage of the 130-year-old fish |
| dams | Underwater view of a school of long slender grey river fish swimming upstream in strong current over rocks in spring, then the water ahead becomes still and dark, calm and sad mood | 6 | historic spawning run, no footage |

## Сцены, факты и источники

| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «≈1891» · «Монтана, река Миссури» | EurekAlert (UMD, 20.11.2026); Nautilus (27.11.2026) |
| hook | «старше Титаника на ≈20 лет» | Nautilus («roughly 20 years before the Titanic sank in 1912») |
| meet | «Cycleptus elongatus · blue sucker» · «рот снизу» · «2–3 кг · до 84 см» · «весной — сине-чёрный» | Wikipedia: Blue sucker (84 см рекорд, 2–3 кг, inferior mouth, steel-gray to nearly jet black in spring, diet); Illinois DNR (blue-black breeding males) |
| river | «большие реки · сильное течение · чистая вода» | Wikipedia: Blue sucker (thalweg, heavy current, well-oxygenated) |
| old_view | «считалось: ≈40 лет» | EurekAlert; ScienceDaily (4.12.2026) |
| team | «Алек Лакманн (UMD) · Люк Холмквист (Montana FWP) · Аллен Эндрюс (Гавайский университет)» · «≈50 рыб · 2023–2026» | EurekAlert |
| ears / rings | «отолит = "ушной камень"» · «≈97 % видов рыб» · «слой в год» | EurekAlert (97 %, layers like tree rings, compound microscope); NatGeo 2019 (balance) |
| too_old | «≈130 слоёв» · «в 3 раза больше» | EurekAlert; ScienceDaily |
| bomb | «1950-е – начало 1960-х» · «C-14 почти ×2» · «1963 — договор о запрете испытаний в атмосфере» | Wikipedia: Bomb pulse; EurekAlert |
| bomb_mark / bomb_check | «бомбовый импульс» · «метка 1960-х на своём слое» | EurekAlert; Nautilus |
| result | «Communications Biology · ноябрь 2026» · «до 130 лет» · «> 60 % старше 90» | EurekAlert |
| montana_1891 | «1889 — Монтана стала штатом» · цитата-пересказ Холмквиста | EurekAlert / A-Z Animals (Holmquist quote) |
| titanic | «1912 · ей ≈20» · «1969 · Луна» | расчёт от ≈1891; общеизвестные даты |
| buffalo_2019 | «2019 · большеротый буффало» · «считалось 26 лет → 112» · «самка · Пеликан-Рапидс, Миннесота» | National Geographic (2019); Star Tribune (2019); Lackmann et al. 2019, Communications Biology |
| trash_fish | «"сорная рыба" (trash fish)» · «лук и стрелы · ночью с прожекторами» | National Geographic (2019) |
| better_with_age | «2023 · иммунитет и реакция на стресс лучше у 80–90-летних» | Nautilus (о работе Лакманна 2023 года) |
| others | «4-й вид чукучановых старше 100 лет» · «гренландская акула ≈ 400 лет (± 120)» | EurekAlert/ScienceDaily (fourth centenarian sucker); Wikipedia: Bomb pulse (392 ± 120) |
| worry | «≈30 лет наблюдений — молодых почти нет» · «средний размер вырос» | EurekAlert |
| dams | «крупные плотины середины XX века» · «весенний нерест вверх по течению, быстрая вода над камнями» | EurekAlert (dams mid-1900s, recruitment); Wikipedia: Blue sucker (spawning runs March–June, fast water over rocks) |
| status | «23 штата · под угрозой в 22» | EurekAlert; ScienceDaily |
| future | «охрана · соединить реки · наблюдения» | A-Z Animals (conservation outlook) |

## Проверено Claude (2026-12-05)
- «Около 1891 года» — вывод из слов Холмквиста («примерно через два года после того, как Монтана стала штатом», 1889); в тексте «примерно».
- 112 лет буффало — «тогда» самая старая проверенная пресноводная рыба (2019); не утверждаем, что это рекорд сейчас, и не называем циклептуса рекордсменом.
- Причину нехватки молодых рыб подаём как предположение учёных («предполагают»), конкретную плотину не называем.
- Ядерные испытания — только как источник метки; никаких кадров взрывов, без оценок.
- Ударения: Миссури, Монтана, Лакманн, Холмквист, Дулут, буффало, отолиты, блю сакер; омографы (реки, страны, слова, сорока, уже) размечены, проверка омографов проходит.
