# 033 — Ящерица «литий»: знаменитая ящерица солончака Атакама оказалась новым видом

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** удивительное / детектив «ошибка в имени» (после удивительного/смешного 032 и загадочного 031; трогательное было в 030). Без трагедий: никакой охоты крупным планом (ловля мух — можно), никаких мёртвых животных.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Scientists Studied This Famous Desert Lizard for Years. It Was a New Species All Along
**Запасные:** «A Lizard Named Lithium: The New Species Hiding at Chile's Flamingo Lagoon» · «Millions Saw This Lizard. Nobody Knew Its Real Name»
**Обложка (кодом):** ящерица на соляной корке (фото Commons *Liolaemus* с солончака Атакама / Лагуны Чакса), текст «WRONG NAME / FOR DECADES», плашка «new species · 2026».

## Почему эта тема
- Статья: **Abdala C. S., Laspiur A., Semhan R. V., Paz M. M., Scrocchi G. J., Langstroth R. P., Demangel Miranda D. B., Weisse M., Esquerré D., Valladares-Faúndez P.** «Hidden in Plain Sight: Description of a New Species of *Liolaemus* from the Chilean Altiplano and the True Identity of *Liolaemus fabiani* Yáñez and Núñez, 1983», *Animals* 16(22): 3607, опубликована 13.11.2026, DOI 10.3390/ani16223607 (открыта полностью через PMC13798965).
- Новость нашли в **испанском** источнике: El Mostrador (Чили), 23.12.2026 (материал предоставлен внешней организацией — Universidad de Tarapacá; факты сверены со статьёй). По-английски новостей о *Liolaemus lithium* не нашёл (WebSearch «"Liolaemus lithium" new species» → только статья MDPI/PMC и испанские сайты).
- **Приоритет 2** (по открытию): на YouTube о новом виде **только 3 испанских Shorts** (0:45 ContraPlano 23.12; 0:39 Latam Curioso 26.12; 1:04 Expediente Austral 26.12), **английских нет**.
- Важно: саму ящерицу солончака (как «Fabian's lizard») по-английски снимали много: BBC Earth «400 Flies for a Sip of Water: Fabian's Lizard vs the Atacama Desert» (3:08, 2025, 916 тыс. просмотров — клип из BBC Two «Mountain: Life at the Extreme», 2017), «How Does the Fabian Lizard Walk on Water?» (47 мин, 208 просмотров), Shorts. Поэтому наша история — не «какая интересная ящерица», а **детектив: знаменитое животное 40 лет носило чужое имя**; поведение — только как часть доказательства. Это тот же подход, что в 031 (Бельжика — «третий подозреваемый»).
- **Проверка YouTube 2026-12-26:**
  - workflow **YouTube - topic search**, run 52001719723: «Liolaemus lithium», «new lizard species Salar de Atacama», «Fabian's lizard Atacama», «Atacama salt flat lizard» (EN), «lagartija Salar de Atacama nueva especie» (ES) — результаты выше; о новом виде — только 3 испанских Shorts.
  - WebSearch по youtube.com: «Liolaemus lithium new lizard species Atacama salt flat», «Liolaemus fabiani lizard Salar de Atacama Laguna Chaxa» (EN), «nueva especie lagartija Salar de Atacama Liolaemus lithium» (ES) — о новом виде ничего.
- Отброшенные темы (этот запуск):
  - **Крот поднялся на 6 м по водосточным трубам** (Грайфсвальд; N+1 25.12, *Ecology and Evolution*) — уже есть английский ролик 1:37 (23.12) и тема смешная (смешное было в 032).
  - **Ритуальные погребения беременных коров в Нубийской пустыне** (экспедиция МГУ, Naked Science 26.12) — нет публикации, только пресс-релиз; большая история (каменные круги Атбая с погребениями скота) широко освещена по-английски в мае 2026 (Live Science, archaeology.org, видео); Судан — сейчас зона войны.
  - **Новые нитриды в метеорите Сихотэ-Алинь** (СПбГУ, *American Mineralogist*; Naked Science 25.12) — само падение 1947 г. подробно снято по-английски (несколько документальных роликов); новая находка — сухая минералогия.
  - **Куропатки гнездятся на острове Харлов** (Кандалакшский заповедник, НИА «Экология» 24.12) — мало материала на 8 минут.
  - **Желтобрюхая синица в Уссурийском заповеднике впервые за 10 лет** (ТАСС/РИА 16.12) — мало материала.
  - **Новый вид лягушки/«вакита» в Андах, новый мелкий млекопитающий в Колорадо** — повтор темы 018 / широко по-английски.
  - **Тропический краб-крот впервые в Корее (Чеджу)** — нет стока и фото под свободной лицензией.

## Визуальные правила (для Claude Code)
- Под словами о ящерице солончака — **только ящерицы рода *Liolaemus* с солончака Атакама** (фото Commons «Liolaemus fabiani» с Лагуны Чакса/солончака — это теперь *L. lithium*; подпись «salt flat lizard · now Liolaemus lithium»). Если фото не с солончака — подпись «a related Liolaemus lizard». Других ящериц (гекконы, игуаны, вараны, агамы, хамелеоны) — нельзя под словами о нашей ящерице; под общими словами о роде — только *Liolaemus* (Commons, Category:Liolaemus).
- «Настоящая» *L. fabiani* (серая, чёрная полоса, красные пятна, кусты на склонах) — свободного фото, вероятно, нет → схема-сравнение кодом (два силуэта/карточки с признаками), без выдуманной фотографии.
- Фламинго — андский, чилийский, фламинго Джеймса (Commons с Лагуны Чакса; Pixabay «flamingo Atacama/Chile»). Розовые фламинго из зоопарков/Флориды/Африки — нельзя.
- Солончак Атакама, Лагуна Чакса, Ликанкабур, Ласкар — сток/фото именно этих мест; Атакама/пустыня Чили вообще — без подписи.
- Литиевые пруды — снимок USGS (PD) и NASA; сток с промышленными прудами без логотипов. Батареи/телефоны/электромобили — без логотипов и брендов.
- **Нельзя:** люди крупно, лица туристов; логотипы (горнодобывающих компаний — особенно); мёртвые животные; ящерицы в руках человека крупно; террариумы с брендами; ИИ/CGI-сток; мультфильмы; протесты/политика вокруг лития.

## Графика кодом (надписи — английские)
- `hook`: «Laguna Chaxa · Atacama, Chile».
- `hook_question`: «Animals · 13 November 2026» · «a new species».
- `salar`: карта Чили: Salar de Atacama, San Pedro de Atacama, Toconao, Laguna Chaxa, Licancabur · счётчики «≈ 3,000 km²», «≈ 2,300 m», «< 30 mm of rain a year».
- `chaxa`: «Los Flamencos National Reserve» · «Andean · Chilean · James's flamingo».
- `the_lizard`: «catches flies in mid-air» · «body ≈ 32 °C at midday» · «swims, tail as a rudder» · «"the salt flats fighter" · 2017».
- `fabian_1983`: «Liolaemus fabiani · Yáñez & Núñez, 1983» · карта: type locality (Llano de Vilama, ~10 km E of San Pedro, ≈ 2,450 m) и солончак (~42 km SW) — «approximate».
- `the_doubt`: «Cristian Abdala · National University of Tucumán».
- `the_test`: «cytochrome b · 13 % difference» · «species in this group: 6.4–13 %» · сравнение «scales around midbody: 65–77 vs 54–58».
- `two_lizards`: две карточки: «Fabian's lizard: grey, black side band, red spots · bushes on hills · 2,350–2,530 m · hides at midday» vs «Liolaemus lithium: pale, orange-yellow, light-blue dots · salt crust · active at midday · up to 8.1 cm».
- `the_name`: «Liolaemus lithium» · «lithos = stone» · «brine ponds: 12–18 months to dry».
- `live_birth`: «live birth · 2–3 young».
- `liolaemus`: «225+ species» · «5,400 m · Chachani, Peru · highest reptile record» · «2026: L. yawar · L. illapa (Peru)».
- `protect`: «range ≈ 400 km² · lives in ≈ 24 km²» · «proposed: Endangered (preliminary)».
- `finale`: «Liolaemus lithium · new species · 2026».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| hook | Лагуна Чакса с фламинго | Laguna Chaxa flamingos | |
| hook | ящерица солончака Атакама | Liolaemus fabiani | commons:File:Liolaemus_fabiani_a.JPG |
| salar | солончак Атакама сверху | Salar de Atacama | |
| salar | соляная корка солончака | Salar de Atacama salt crust | |
| salar | вулкан Ликанкабур | Licancabur | |
| salar | вулкан Ласкар | Lascar volcano | |
| chaxa | Лагуна Чакса | Laguna Chaxa | |
| chaxa | андский фламинго | Phoenicoparrus andinus | |
| chaxa | фламинго Джеймса | Phoenicoparrus jamesi | |
| chaxa | чилийский фламинго | Phoenicopterus chilensis | |
| the_lizard | ящерица на соляной корке | Liolaemus fabiani Salar de Atacama | |
| fabian_1983 | Сан-Педро-де-Атакама | San Pedro de Atacama | |
| fabian_1983 | Ликанкабур с дороги | Licancabur volcano road | |
| the_doubt | Тукуман, университет | Universidad Nacional de Tucumán | |
| the_doubt | кустарниковая пустыня у Токонао | Toconao | |
| the_test | Национальный музей естественной истории, Сантьяго | Museo Nacional de Historia Natural Chile | |
| the_name | литиевые пруды из космоса | lithium ponds Salar de Atacama | |
| the_name | литий (металл) | lithium metal | |
| liolaemus | ящерицы рода Liolaemus | Liolaemus | |
| liolaemus | вулкан Чачани | Chachani | |
| protect | дорога через солончак | Salar de Atacama road | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| hook | Low close ground-level view on a white rough salt crust at the edge of a shallow turquoise lagoon in the Atacama Desert at midday, a small pale yellowish lizard with orange-yellow patches and small black spots leaps straight up and snaps a small fly in mid-air, then lands on the salt crust, distant volcano and pink flamingos softly blurred in the background, bright harsh sunlight, no people, no text, no logos, documentary nature style | 7 | свободной съёмки *L. lithium* нет (видео BBC и др. — не под свободной лицензией) |
| the_lizard | Close ground-level view of a small pale yellowish lizard with orange-yellow patches swimming across shallow clear salty water at the edge of a lagoon on a white salt flat, its tail moving side to side like a rudder, then climbing out onto the salt crust, bright sunlight, no people, no text, no logos, documentary nature style | 6 | свободной съёмки *L. lithium* нет |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «солёная лагуна в Атакаме, туда приезжают смотреть фламинго» · «на соляной корке — ящерица, ловит мух в прыжке вверх» · «BBC снимала её для сериала (Mountain: Life at the Extreme, 2017; «salt flat lizard… flies as food and water»)» · «клип BBC Earth — 916 475 просмотров (26.12.2026)» · «всё это время — чужое имя» | Abdala et al. 2026; Lonely Planet (Laguna Chaxa); era.org.uk (BBC Two 2017); yt-search run 52001719723 |
| hook_question | «статья вышла 13.11.2026; новый вид» | Abdala et al. 2026 |
| salar | «крупнейший солончак Чили, ≈ 3000 км², ≈ 2300 м» · «окружён горами без стока; на востоке Анды, вулканы Ликанкабур и Ласкар» · «одно из самых сухих мест Земли; < 30 мм осадков в год» · «корка из кристаллов соли» | Wikipedia «Salar de Atacama»; USGS EROS; Lonely Planet |
| chaxa | «Лагуна Чакса — в Национальном заповеднике Лос-Фламенкос; самое доступное место гнездования фламинго в заповеднике» · «три вида: андский, чилийский, фламинго Джеймса» | Lonely Planet |
| the_lizard | «соляная корка у лагун и микробных матов» · «ест в основном двукрылых, ловит в прыжке вверх» · «активна в полдень; температура тела в природе 31,8 °C» · «плавает в мелкой воде, хвост как руль» · «очень территориальна: самцы выгибают тело и открывают пасть» · «2017: "the salt flats fighter"; берег пруда, где мухи; победитель получает еду, безопасное место и самок» | Abdala et al. 2026; Marambio-Alfaro et al. 2017 (PeerJ Preprints 5:e2891v1) |
| fabian_1983 | «*L. fabiani* Yáñez & Núñez, 1983» · «описание краткое, без деталей чешуи и окраски» · «типовое место — 10 км к востоку от Сан-Педро-де-Атакама, Льяно-де-Вилама, дорога к Ликанкабуру (≈ 2450 м)» · «популяции солончака ≈ 42 км к юго-западу» · «солончак — крупный центр экотуризма; большинство исследований — там» | Abdala et al. 2026 |
| the_doubt | «Cristian Abdala (Universidad Nacional de Tucumán) заметил отличия при полевых работах у Лагуны Чакса» · «ящерицы кустарниковой пустыни (к ЮЗ от Токонао) совпали с типовой серией 1983 г.» · «ящерицы солончака отличаются окраской, местообитанием, численностью» | El Mostrador 23.12.2026; Abdala et al. 2026 |
| the_test | «изучили типовую серию в MNHNCL (Museo Nacional de Historia Natural, Сантьяго)» · «сборы 2013 и 2018; 24 особи с возвышенности, 13 с солончака» · «цитохром b; дистанция 13,0 %; внутри группы *L. montanus* 6,4–13 %» · «чешуи вокруг середины тела: 65–77 у *L. fabiani*, 54–58 у новой» | Abdala et al. 2026 |
| two_lizards | «*L. fabiani*: серая, широкая чёрная боковая полоса, красные пятна; кустарник на склонах, 2350–2530 м; сразу убегает и прячется под камни; в полдень укрывается» · «новая: от бледно-желтовато-белой до серой, мелкие чёрные пятна, оранжево-жёлтые пятна вдоль спины; бока с оранжевым крапом и голубыми точками; брюхо оранжево-жёлтое» · «до 81 мм длины тела (у *L. fabiani* макс. 77 мм)» | Abdala et al. 2026 |
| the_name | «*Liolaemus lithium*: литий — металл экономического значения; греч. lithos — камень» · «единственная ящерица литиевых солончаков» · «солончак — крупнейший и самый чистый действующий источник лития» · «рассол качают в пруды и выпаривают 12–18 месяцев» · «пруды видны из космоса (снимок USGS EROS)» | Abdala et al. 2026; Wikipedia «Salar de Atacama»; USGS EROS |
| live_birth | «живородящая, 2–3 детёныша; беременная самка в неволе родила примерно через 50 дней» · «в роду живорождение возникало много раз» | Abdala et al. 2026; Wikipedia «Liolaemus» (ссылка «multiple origins of viviparous reproduction») |
| liolaemus | «> 225 описанных видов, реально может быть вдвое больше» · «5400 м на Чачани — высочайшая находка рептилии» · «авторы: разнообразие андских рептилий недооценено» · «в 2026 команда описала ещё *L. yawar* (перуанское Альтиплано) и *L. illapa* (южное побережье Перу)» | Wikipedia «Liolaemus»; Abdala et al. 2026; El Mostrador |
| protect | «EOO ≈ 399,9 км², AOO 24 км²» · «предварительно EN; формальная оценка — вне рамок статьи» · «признаков сокращения нет» · «угрозы: дороги, трубопроводы, инфраструктура, тяжёлый транспорт, пыль, деятельность по добыче лития» · «известные места обитания — вне основных зон бурения рассола, но запаса мало» · «призыв к плану охраны с горнодобывающей отраслью, Минприроды и SBAP» | Abdala et al. 2026; El Mostrador |
| finale | ответ: это *L. lithium*, только солончаки Атакамы; описание 1983 было кратким, два похожих вида под одним именем, изучали доступную популяцию; фильм BBC о «Fabian's lizard» на солончаке — про неё; настоящая *L. fabiani* — на склонах, прячется под камнями | всё выше |

## Проверено Claude (2026-12-26)
- Все факты — из источников, открытых WebFetch 2026-12-26: статья *Animals* (PMC, полностью, кроме конца списка литературы), El Mostrador, PeerJ preprint (только аннотация), Wikipedia «Salar de Atacama» и «Liolaemus», USGS EROS, Lonely Planet (Laguna Chaxa), era.org.uk (BBC Two 2017). Числа просмотров — из YouTube API (run 52001719723).
- Страница BBC Earth на YouTube не открылась (лимит загрузок) — что клип BBC Earth показывает именно ящерицу солончака, следует из его названия + описания BBC Two 2017 «A salt flat lizard searches for water… These lizards rely on flies as their source of food and water». В тексте: «The BBC filmed it for a nature series».
- «Три вида фламинго» — по Lonely Planet («three of the five known species»); число видов в мире в тексте не называем.
- 13 % — верхняя граница межвидовых дистанций в группе *L. montanus* (6,4–13 %); так и сказано в тексте («at the very top»).
- «The scientists explain the name simply. This is the only lizard…» — пересказ этимологии из статьи.
- Батареи телефонов и электромобилей — общеизвестное применение лития (в статье — «metal of economic importance», «Lithium Triangle»). Политику и компании не называем.
- EN — предварительная оценка авторов, в тексте «It's a first assessment, not an official one yet».
- Название BBC в тексте — как факт о фильме; кадры BBC не используем.
- Произношение (Andrew, en-US): Liolaemus, fabiani, Yáñez, Núñez, Licancabur, Láscar, Laguna Chaxa, Atacama, Tucumán, Abdala, Chachani, lithos — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-26)
- **Pixabay почти не имеет настоящей съёмки Атакамы** (кандидаты — солёные озёра Баскунчак, Большой каньон, горы Колумбии; клипы «flamingos, Andes» — анимация (ИИ), не берём). Поэтому в видео ≈ 79 фото и только 12 общих стоковых клипов (солончаки Уюни/Баскунчак без подписи, камни, сухие русла, склоны) + 3 реконструкции.
- Ящерица солончака — 8 фото Commons из категории «Liolaemus fabiani» (все — с соляной корки / Лагуны Чакса, т. е. это *L. lithium*); каждое использовано до 3 раз с разным движением/кадрированием. Панорамное фото (William Stephens), где при кадрировании отрезалась голова, убрано после сборки 2.
- «Настоящая» *L. fabiani* — свободного фото нет: под её описанием — склоны с кустарником (Licancabur/Juriques, дорога к Сан-Педро) и реконструкция «серая ящерица прячется под камень» (с подписью RECONSTRUCTION).
- Фламинго: андский (фото с Салар-де-Атакама), фламинго Джеймса (Commons), Лагуна Чакса (несколько фото), андские фламинго Лагуна-Колорада (Боливия, подпись «Andean flamingos»). Чилийского фламинго отдельным кадром нет.
- Литиевые пруды — NASA/ASTER PIA23420 и снимок МКС ISS022-E-012224 (PD).
- Другие *Liolaemus* (tenuis, silvai, schroederi, platei, alticolor, zullyae) — с подписью вида; Чачани — 2 фото.
- Реконструкции Omni Flash: прыжок за мухой (7 с, $0.49), ящерица в мелкой воде у солончака (8 с, $0.56), серая ящерица прячется под камень (6 с, $0.42) — все с первого раза. Декабрь: **$27.51** (потолок в коде $40; $30 из задания не превышен).
- `faces_ok` с причиной — только на ложных срабатываниях детектора лиц (фото ящериц, снимок NASA, здание университета в Тукумане без людей) — проверено по контакт-листам.
