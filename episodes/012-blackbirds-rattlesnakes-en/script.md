# 012 (English remake) — Birds that know which snake not to touch

**English remake of episode 012** (Boris, 2026-12-12: «да давай переделаем это все под английский»). Language `en` (meta.json),
voice en-US-AndrewNeural. `narration.txt` here is a natural English documentary narration (not a word-for-word translation) with the
same `@scene` names and order and the same facts as the Russian episode; facts re-checked 2026-12-12 against the Audubon article and the
OSU/EurekAlert release (150 million; up to a quarter of the day; the occasional horse; up to 15 females; females up to a month later;
conk-la-ree; yellow warbler «seet» call; marsh wrens / clumped nests; food avoidance; brightest epaulets; models a few meters away; dozens
of nests, half eggs / half nestlings; >80 strikes vs 1; no snake struck during incubation; neighbours joined; Lawson: «We don't know whether
that's because they recognized the danger»; extirpated west of the Cascades in the 1800s). Gopher snake length given as «about six feet»
(WDFW). 1373 words. Title: «These Birds Have Never Seen a Rattlesnake. So Why Won't They Touch One?»
Pictures, stock picks and the two reconstructions are the reviewed ones of the Russian build (no new reconstruction spending);
figures are redrawn with English text (`figures.py`, EN table). The Russian plan below is kept for reference.

---

# 012 — Птицы, которые знают, кого нельзя трогать

**Настроение:** загадочное → удивительное
**Длина:** ~8,3 минуты (1011 слов; 011 — 960 слов = 7:47)
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Эти птицы никогда не видели гремучих змей. Но почему-то знают, что их нельзя трогать
**Запасные:** «Птица атакует змею 80 раз — а гремучую только один» · «Загадка трупиалов: откуда птицы знают об опасности»
**Обложка (кодом):** красноплечий трупиал с раскрытыми красными погонами (реальное фото) + силуэт гремучей змеи; крупно «80 : 1»; маленькая подпись «почему?». Без людей.

## Почему эта тема
- Правило Бориса от 2026-12-05 (приоритет 1 — нет видео на YouTube). Поиск YouTube 2026-12-07 (EN, RU, все языки) по исследованию Lawson et al. 2026 (Behavioral Ecology) — видео нет; находятся только ролики про птицу-секретаря и общие «птицы против змей».
- Статья вышла 29.07.2026, но в новостях (ScienceDaily) — 28.11.2026, а на YouTube тема пустая.
- Проверено и отброшено 2026-12-07: замок с корабля «Энн Фрэнсис» (есть видео EN/валлийский), «шар дракона» у моллюска (5+ шортсов EN/JP), «суперлёд» (Habbakuk — много EN), гориллы-«лестница» (шортсы).

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото (Commons, NPS/USFWS — общественное достояние) → Pixabay → реконструкции Omni Flash (таблица ниже).
- Pixabay, реальная съёмка: красноплечий трупиал (red-winged blackbird) — поющий самец, погоны, болото с рогозом/камышом, гнездо, птенцы; гремучая змея (rattlesnake) — кольцо, хвост-гремучка; гоферова/бычья змея (gopher snake / bullsnake); сойка (scrub jay), коровья птица (cowbird), суслик (ground squirrel), жёлтая древесница (yellow warbler), болотный крапивник (marsh wren); горы Каскады, Орегон, луга и болота северо-запада США.
- **Нельзя:** змея ест птенцов/яйца, нападение змеи на птицу или зверя, кровь, мёртвые животные, укусы; люди крупно; логотипы. Атаки птиц на змею — только пикирование/полёт, без контакта крупно.
- Графика кодом:
  - `oregon`: карта США → Орегон, линия Каскадных гор, область «западнее Каскадов» с подписью «гремучие змеи почти истреблены в XIX веке».
  - `experiment`: схема «гнездо ← несколько метров → модель на подставке»; 6 значков моделей (гремучая змея, гоферова змея, сойка, суслик, коровья птица, певчая мелоспиза — «контроль»).
  - `results`: два столбика «гоферова змея — 80+ ударов» и «гремучая змея — 1 удар». Это главный кадр выпуска, держать 4–5 с.
  - `timing`: «яйца — 0 ударов по змеям» → «птенцы — атаки + соседи».
  - `infrared`: голова гремучей змеи со стрелкой на ямку между глазом и ноздрёй, подпись «термоямки»; затем «вид змеи» — силуэт суслика в ложных цветах с горячим хвостом.
  - `robot`: «2007 · Калифорнийский университет, Дейвис · робот-суслик: тело 31 °C, хвост 28 °C».
- Финальный кадр: болото на рассвете, поющий трупиал.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| meet | самец красноплечего трупиала с раскрытыми погонами | Agelaius phoeniceus male epaulets | |
| marsh | гнездо трупиала в рогозе | red-winged blackbird nest cattail | |
| oregon | Каскадные горы, Орегон | Cascade Range Oregon | |
| gopher | гоферова змея в оборонительной позе | Pituophis catenifer defensive | |
| gopher | северная тихоокеанская гремучая змея | Crotalus oreganus | |
| infrared | голова гремучей змеи, видна термоямка | rattlesnake head pit organ | |
| squirrels | калифорнийский суслик | Otospermophilus beecheyi | |
| enemies | бурая коровья птица | Molothrus ater | |
| defenders | жёлтая древесница | Setophaga petechia | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| oregon | A wide valley in western Oregon in the 1850s: green meadows, oak trees, wetlands with cattails, mountains of the Cascade Range on the horizon under soft clouds, no buildings, no roads, calm golden light | 7 | past landscape (XIX век) |
| experiment | Close view in a cattail marsh: a realistic model of a coiled rattlesnake placed on a small wooden platform among reeds, a black bird with red shoulder patches circling above it without touching it, natural daylight, documentary style | 7 | опыт учёных — съёмок нет |

## Сцены, факты и источники

| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook / results | «гоферова змея — 80+ ударов» · «гремучая — 1» | EurekAlert (OSU); ScienceDaily (28.11.2026); Discover Wildlife |
| hook_question | «гремучих змей здесь почти нет с XIX века» | EurekAlert (extirpated west of the Cascades in the 1800s) |
| meet | «красноплечий трупиал · Agelaius phoeniceus» · «≈150 млн птиц» | Audubon: 10 Fun Facts |
| meet | «самцы прилетают на месяц раньше самок» · песня «конк-ла-ри» | Audubon |
| marsh | «болота · рогоз · камыш» · «до 15 самок у одного самца» · «самки выбирают яркие погоны» | Audubon |
| defenders | «до ¼ дня — охрана участка» · «пикируют даже на лошадей» | Audubon |
| enemies | «сойки · суслики · коровьи птицы · змеи» · «жёлтая древесница предупреждает о коровьей птице» · «болотные крапивники прокалывают яйца; самки строят гнёзда кучнее» | EurekAlert (модели); Audubon (древесница, крапивник) |
| oregon | «западный Орегон» · «Каскадные горы» | EurekAlert |
| team | «Шелби Лоусон · Университет штата Орегон» · «Behavioral Ecology · 2026» | EurekAlert; ScienceDaily (Lawson, Zbaracki, Campbell, Fraser, Kikuchi; Behav. Ecol. 37(5), doi 10.1093/beheco/arag089) |
| experiment | «модели в нескольких метрах от гнезда» · «десятки гнёзд: ½ с яйцами, ½ с птенцами» · «контроль — певчая мелоспиза» | EurekAlert; ScienceDaily |
| gopher | «неядовитая» · «до ≈1,8 м на северо-западе США» · «шипит, сплющивает голову, дрожит хвостом» · «грызуны, ящерицы, птицы» | NPS (Parashant); WDFW |
| swoop | «пикируют — но не касаются» | EurekAlert («responded much the same… minus the strikes») |
| timing | «яйца — 0 ударов по змеям» · «птенцы — атаки, соседи помогают» | ScienceDaily; Discover Wildlife |
| why_risk | «теория родительского вклада» | ScienceDaily (parental investment theory) |
| mystery | цитата-пересказ Лоусон: «не знаем, узнали ли они опасность или их остановили черты гадюковых или гремучка» | EurekAlert; Discover Wildlife |
| mystery | «избегают еды, от которой заболели сородичи» | Audubon |
| squirrels / infrared | «калифорнийский суслик» · «термоямки гремучих змей» · «суслик нагревает хвост» | Rundus et al. 2007, PNAS 104(36):14372; National Geographic (Ed Yong) |
| robot | «2007 · UC Davis · робот-суслик · тело 31 °C · хвост 28 °C» · «змеи: кольцо, оборонительная поза, треск» | Rundus et al. 2007 (PMC1950100) |
| squirrels_choice | «перед гоферовой змеёй — хвост не греют» | Rundus et al. 2007 |
| squirrels_choice | «умеют обезвреживать яд гремучей змеи» | Rundus et al. 2007 (ссылка на работу 1987 г.) |

## Проверено Claude (2026-12-07)
- «Никогда не видели» — по словам авторов, современные трупиалы западного Орегона «вряд ли встречали» гремучих змей; в тексте «почти наверняка», «скорее всего».
- Причину поведения не утверждаем: только варианты, названные Лоусон (узнавание опасности / черты гадюковых / гремучка).
- Длина гоферовой змеи — «до ≈1,8 м на северо-западе» (WDFW: about 6 feet). «Во много раз длиннее» птицы — без конкретного числа.
- Русские названия: красноплечий трупиал (Agelaius phoeniceus), гоферова змея (Pituophis catenifer), певчая мелоспиза (Melospiza melodia), жёлтая древесница (Setophaga petechia), калифорнийский суслик (Otospermophilus beecheyi).
- Ударения: Шелби Лоусон, мелоспиза, «конк-ла-ри»; омографы (уже) размечены, проверка омографов проходит.
