# 030 — Краска из индийских насекомых в исландской рукописи XIV века (Stjórn, AM 227 fol.)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** трогательное / удивительное (после загадочного 027, удивительного 028 и смешного 029). Без трагедий.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Scientists Found Paint Made From Indian Insects in a Medieval Book From Iceland
**Запасные:** «A Pink Line in a Medieval Icelandic Book Came From Insects in India» · «How Did a Color From India Reach an Icelandic Monastery Almost 700 Years Ago?»
**Обложка (кодом):** страница/инициал средневековой исландской рукописи (фото Commons, PD) или фото лакового червеца на ветке; текст «INSECT PAINT / FROM INDIA», плашка «Iceland · c. 1350». Если самой AM 227 fol. на Commons нет — в `note` честно: «Icelandic manuscript of the same period, not Stjórn».

## Почему эта тема
- Задание Бориса 2026-12-12: истории, которых англоязычный зритель не видел. Статья — *npj Heritage Science*, 22.12.2026 (Calà, Gosetti, Agostino et al.; руководитель — Maurizio Aceto, Университет Восточного Пьемонта; итальянские и исландские учёные). Новость нашли в **русском** N+1 (23.12.2026); по-английски — только Arkeonews (22.12.2026).
- **Приоритет 1**: публикация **вчера**; на YouTube **нет ни одного длинного видео ни на одном языке** — только два Shorts: тамильский (1:00, 23.12.2026) и русский (0:31, 22.12.2026); английских нет.
- **Проверка YouTube 2026-12-23:**
  - workflow **YouTube - topic search**, run 51426102413: EN «Icelandic manuscript lac dye India», «Stjórn manuscript Iceland», «insect dye medieval Icelandic manuscript», «AM 227 fol»; RU «исландская рукопись краска из Индии»; IS «handrit litarefni Indland skordýr» — только 2 Shorts выше (ta, ru), остальное не по теме.
  - WebSearch по youtube.com: EN «Icelandic medieval manuscript lac dye India pigment», «insect dye from India found in Icelandic manuscript», «Stjórn AM 227 fol manuscript»; RU «исландская рукопись краска из Индии шеллак» — ничего о находке.
- Отброшенные темы (этот запуск):
  - **Переднеазиатский леопард в Устюртском заповеднике (Казахстан)** (Kazinform, zakon.kz 23.12.2026) — уже были английские новости о леопардах Мангистау (Astana Times 2023, Tengri, Orda), видео Qazaq TV; по сюжету повторяет 028 (джейраны пришли в Туву) и 021 (зубр-разведчик); в истории есть погибший леопард.
  - **Водяной олень на мысе Островок Фальшивый (Приморье)** («Вокруг света» 04.12.2026) — вид известен в России с 2019, о водяных оленях («vampire deer») много английских видео.
  - **Горал в Уссурийском заповеднике** — новость 2025 г., не свежая.
  - **Метательные палки мезолита из Дании** (N+1 23.12.2026, *Antiquity*) — мало материала, Шёнинген широко освещён.
  - **Альбинос большой панды** (N+1 17.12.2026) — китайская новость широко разошлась по-английски.
  - **Крысиный лемур съел лягушку** (N+1 16.12.2026) — смешное было вчера (029).

## Визуальные правила (для Claude Code)
- **Сама рукопись AM 227 fol.:** только если найдётся на Commons под свободной лицензией (PD-art для средневековой рукописи). Иначе — другие исландские рукописи XIV в. на Commons (Codex Regius, Flateyjarbók, Jónsbók, Teiknibók и т. п.) с подписью «Icelandic manuscript · not Stjórn» — под словами о «книгах в Исландии» вообще; под словами о самой Stjórn — реконструкция или иллюминированная страница с честной подписью.
- Commons: Þingeyrar / Þingeyrakirkja (каменная церковь), Þingeyrasandur, Skálholt; лаковый червец *Kerria lacca*, ветки с лаком (sticklac), шеллак (хлопья), лак-краска; минералы: азурит, киноварь, аурипигмент, медянка (verdigris), сурик; золото в рукописи; Берген — Брюгген (Bryggen); норвежские расписные антепендиумы XIII в. (altar frontal); лазурит; Codex Regius и Flateyjarbók; Árni Magnússon (портрет — PD, исторический человек, `faces_ok` можно только для такого портрета); здание Института Árni Magnússon / Edda (без людей крупно); рейкьявикская гавань.
- Pixabay: исландские пейзажи (северное побережье, фьорды, равнины, коровы, овцы, бурное море), старые книги и пергамент (без логотипов и без современных текстов на экране), перья и чернила, свечи, кисти и краски, порошки пигментов, деревья Индии / лес, насекомые на ветке (лучше без подписи вида, если это не *Kerria*), Берген (Брюгген), корабли под парусом (без современных лайнеров крупно), микроскоп/лаборатория (без лиц крупно).
- **Нельзя:** лица людей крупно; логотипы; кадры кинофильмов и сериалов о викингах; костюмированные «викинги»; пожар (1728 — только словами, без огня в кадре); ИИ/CGI-клипы со стока; кошениль/мексиканские кактусы под словами о лаке; карминовые жуки под подписью «lac».
- Под словами «Stjórn» не показывать другую рукопись без подписи «not Stjórn».

## Графика кодом (надписи — английские)
- `hook`: «Iceland · c. 1350».
- `hook_question`: карта: Индия → Исландия, «> 8,000 km» (по прямой от Джаркханда до Тингейрар ≈ 8 360 км).
- `iceland`: «under the Norwegian crown · from 1262–1264».
- `thingeyrar`: «Thingeyrar · first monastery in Iceland · abbot from 1133».
- `vellum`: «calfskin → vellum».
- `stjorn`: «Stjórn · Old Testament in Old Norse» · «AM 227 fol. · c. 1350».
- `the_book`: «≈ 35 cm · 128 leaves» · «2 scribes · 3 artists».
- `journey`: «1699 → Árni Magnússon» · «Copenhagen».
- `study`: «npj Heritage Science · 22 December 2026».
- `palette`: «azurite · cinnabar · red lead · orpiment · verdigris · gold».
- `puzzle`: «pink · purple · violet = insect dye?».
- `sample`: «2 specks · < 0.1 mm · ≈ 0.2 µg».
- `result`: «laccaic acids → lac dye» · «no kermes».
- `lac_insect`: «Kerria lacca · lac insect».
- `lakh`: «lākshā = 100,000» · «≥ half of world lac: India».
- `route`: карта: Индия → Европа → Берген → Исландия (Тингейрар) — путь условный, «most likely route».
- `bergen`: «Bryggen · World Heritage Site».
- `price_list`: «15th-century price list · Bergen».
- `norway`: «lac in Norway · 13th-century church paintings».
- `far_colors`: «lapis lazuli · Afghanistan · > its weight in gold».
- `meaning`: «first insect dye in old Icelandic art».
- `homecoming`: «21 April 1971 · ≈ 15,000 people» · «1,666 manuscripts by 1997».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| stjorn | рукопись Stjórn AM 227 fol. | Stjórn manuscript | |
| stjorn | AM 227 fol. | AM 227 fol | |
| the_book | иллюминированная исландская рукопись XIV в. | Icelandic illuminated manuscript | |
| vellum | исландская рукопись на пергаменте | Icelandic manuscript vellum | |
| thingeyrar | церковь Тингейрар | Þingeyrakirkja | |
| thingeyrar | Тингейрар, побережье | Þingeyrar | |
| journey | Árni Magnússon (портрет, PD) | Árni Magnússon | |
| journey | Скаульхольт | Skálholt | |
| lac_insect | лаковый червец | Kerria lacca | |
| lac_insect | лак на ветках | sticklac | |
| lakh | шеллак | shellac flakes | |
| palette | азурит | azurite mineral | |
| palette | киноварь | cinnabar mineral | |
| palette | аурипигмент | orpiment | |
| bergen | Брюгген, Берген | Bryggen Bergen | |
| norway | норвежский расписной антепендиум XIII в. | Norwegian altar frontal | |
| far_colors | лазурит | lapis lazuli | |
| homecoming | Codex Regius | Codex Regius | |
| homecoming | Flateyjarbók | Flateyjarbók | |
| homecoming | Институт Árni Magnússon / Рейкьявик | Reykjavík harbour | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| the_book | Close view from behind the shoulder of a medieval monk in a dark wool habit, his face not visible, painting a large decorated initial letter in pink and purple on a big open vellum book with a fine brush, small clay pots of pigment on a wooden desk, soft light from a small window in a stone and turf room, 14th century Iceland, no text, no logos, documentary style | 7 | прошлое событие (≈ 1350) |
| route | A medieval wooden cargo ship with one square sail crossing a cold grey North Atlantic sea, low clouds, a distant dark coast with snow on the mountains, wide shot from far away, 14th century, no people visible, no text, no logos, documentary style | 7 | прошлое событие (XIV в.) |
| bergen | A medieval harbour with a row of tall wooden warehouses along a fjord, wooden cargo ships with single masts moored at the wooden wharf, barrels and stacks of dried fish on the quay, overcast northern light, wide shot from the water, tiny distant figures only, 14th century, no text, no logos, documentary style | 6 | прошлое (средневековый Берген) |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «книге почти 700 лет (≈ 1350); пергамент (калфскин); розовая линия — краска из насекомых Индии» · «> 8 000 км» (расчёт: Ранчи 23.35N 85.33E → Тингейрар 65.54N 20.62W ≈ 8 360 км) | npj Heritage Science (через Arkeonews, N+1, препринт); handritinheima (калфскин) |
| hook_question | «Исландия не может прокормить этих насекомых; краску надо было ввезти» | препринт (Research Square) |
| iceland | «с 1262–1264 под норвежским королём; обещание надёжного судоходства Норвегия–Исландия» | Wikipedia: Old Covenant (Iceland) |
| thingeyrar | «первый монастырь Исландии; основан 1106, первый аббат 1133; бенедиктинцы» · «многие саги написаны/переписаны там (вероятно)» · «один из крупнейших и богатейших, знаменит библиотекой» | Wikipedia: Þingeyraklaustur |
| vellum | «на севере Европы — телячья кожа; замачивали, натягивали на раму, скоблили, сушили» · «извести в Исландии мало — возможно, отчасти поэтому исландский пергамент темнее» | handritinheima.is (skinnaverkun) |
| stjorn | «Stjórn — древнескандинавский перевод части Ветхого Завета» · «по предисловию — заказ короля Норвегии Хакона Магнуссона для придворных, не читавших по-латыни (не точно)» · «AM 227 fol., ≈ 1350, Тингейрар» | Wikipedia: Stjórn; AM 227 fol.; handritinheima |
| the_book | «≈ 35 × 27 см; 128 листов (возможно, было ≈ 150)» · «2 писца, 3 художника» · «главный художник — ведущий иллюминатор Тингейрар» · «инициал во всю страницу» | Wikipedia: AM 227 fol.; препринт; handritinheima |
| journey | «1699 — епископ Йоун Видалин отдал её Арни Магнуссону» (в XVI в. — в соборе Скаульхольт) · «Арни — исландец, всю жизнь собирал рукописи, профессор в Копенгагене» · «1728 — пожар дошёл до его дома, друзья помогли вынести большую часть рукописей» | Wikipedia: AM 227 fol.; Árni Magnússon |
| study | «итальянские и исландские учёные; *npj Heritage Science*, 22.12.2026» | Arkeonews; N+1 |
| light | «неразрушающие методы: свет (FORS) и рентген (XRF)» | препринт; N+1 |
| palette | «синий — азурит; красные — киноварь, сурик (и охра); жёлтый — аурипигмент; зелёный — медянка» · «золото — редкость в исландских рукописях, здесь добавлено позже» | препринт (Table 2) |
| puzzle | «розовый, пурпурный, фиолетовый — органическая краска из насекомых; в больших инициалах с библейскими сценами» · «полосы поглощения необычны для красок из насекомых» | препринт |
| sample | «две крупинки 60 и 90 мкм, вместе ≈ 0,2 мкг (≈ 1/5 000 000 г), лист 23v» · «UHPLC-MS/MS» | Arkeonews; препринт |
| result | «лакциновые кислоты A+B и C — маркеры лака; карминовой и кермесовой кислот нет» · «*Kerria lacca* — родом с Индийского субконтинента» · «кермес — красная краска из насекомых Средиземноморья» | препринт; Arkeonews; Wikipedia: Kermes (dye) |
| lac_insect | «червец; личинки (crawlers) ходят по веткам и сосут флоэму» · «тысячи на дереве, покрывают ветки смолой» · «краска — из гемолимфы насекомых» · «2025: дрожжеподобный симбионт синтезирует краску» | Wikipedia: Lac (resin); Kerria lacca |
| lakh | «санскр. lākshā = 100 000 — из-за огромного числа насекомых» · «шеллак — лак, в т. ч. для скрипок» · «≥ половины мирового лака — Индия» | Wikipedia: Lac (resin); Kerria lacca |
| route | «Исландия не могла выращивать — ввоз; весьма вероятно — через Берген» | препринт; Arkeonews |
| bergen | «Берген — важнейшая рыночная гавань средневековой Норвегии, центр торговли Северной Атлантики» · «Брюгген — ЮНЕСКО (1979); склады: вяленая рыба с севера Норвегии, зерно из Европы» | препринт; Wikipedia: Bryggen |
| price_list | «исландская рукопись XV в. — список заморских материалов для живописи с ценами в Бергене» | препринт; Arkeonews |
| norway | «лак раньше находили в нескольких норвежских церковных росписях XIII в. (антепендиумы)» · «в Исландии — никогда» | Arkeonews; препринт |
| far_colors | «лазурит — только из нынешнего Афганистана; в Центральной Европе дороже золота по весу» | National Geographic (2019) |
| meaning | «первая краска из насекомых в доновременном исландском искусстве; единственная в средневековых скандинавских рукописях» · «у исландских художников, хотя бы иногда, были те же экзотические краски» | препринт |
| homecoming | «май 1965 — решение датского парламента» · «21.04.1971 — корабль ВМС Дании *Vædderen* привёз Codex Regius и Flateyjarbók; ≈ 15 000 человек в гавани (Morgunblaðið)» · «премьер Йоуханн Хафстейн: датчане пришли с дарами — "две книги!"» · «к 1997 — 1 666 рукописей» · «Stjórn сейчас в Институте Árni Magnússon, Рейкьявик» | stjornarradid.is; Университет Копенгагена; Arkeonews |
| finale | ответ: вероятнее всего — по торговым путям в Европу, через Берген, морем в Исландию; лак в Европу ввозили из Индии | препринт; Wikipedia: Lac (resin) |

## Проверено Claude (2026-12-23)
- Все факты — из открытых источников, открытых WebFetch 2026-12-23 (список — в `meta.json`). Страница статьи на nature.com не открылась (ошибка сайта) — использованы препринт той же статьи на Research Square (тот же заголовок и авторы), Arkeonews (дата 22.12.2026, размеры крупинок, лист 23v, Берген) и N+1.
- **«Почти 700 лет»** — рукопись ≈ 1350 (Wikipedia: c. 1350; препринт: середина XIV в.) → 676 лет; в названии ролика возраст не указан.
- **«Более 8 000 км»** — расчёт по большому кругу от Ранчи (Джаркханд — сегодня главный производитель лака) до Тингейрар: ≈ 8 360 км. Откуда именно шёл лак в XIV в., неизвестно — в тексте только «insects that live on trees in India».
- **Тингейрар**: Wikipedia — основан 1106, освящён/первый аббат 1133; N+1 — «основан в 1133». В тексте — «first abbot was installed in 1133».
- **Палитра**: для красного в таблице препринта «cinnabar/vermilion, red lead, or red ochre» — в тексте «cinnabar … and red lead»; охра (коричневый) не названа.
- **Путь через Берген** — предположение авторов («highly probable») — в тексте «very likely», «most likely».
- **Хакон Магнуссон** как заказчик — «according to its preface» (Wikipedia: утверждение не бесспорно).
- **Пожар 1728** — одной фразой, без жертв и без огня в кадре (Wikipedia: дом сгорел, друзья помогли спасти большую часть рукописей).
- **Женщина с лазуритом в зубах** (Далхайм, 2019) в финальный текст не вошла (сокращение до 8–9 минут); оставлен только лазурит дороже золота.
- Когда именно AM 227 fol. вернулась в Исландию, в источниках не нашёл → в тексте только «today, Stjórn is kept in Reykjavik».
- Произношение (Andrew, en-US): Thingeyrar, Stjórn, Hakon Magnusson, Árni Magnússon, Kerria lacca, laccaic, kermes, laksha, Bryggen, Reykjavik — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-23)
- Сама рукопись: фото Commons «Stjórn page» — AM 227 fol., лист 38r (PD); несколько кадрировок (хук, сцена Stjórn, «розовые инициалы», «золото», финал). Другие исландские рукописи подписаны «not Stjórn» (Skarðsbók, Kringla leaf ≈ 1260, AM 45 fol. с цветовой шкалой, Flateyjarbók, AM 156 fol., AM 738 4to, AM 345 fol.).
- Тингейрар — фото церкви Commons (на одном снимке слева машины и крошечные фигуры людей вдали, лиц не видно); Árni Magnússon — PD-портрет и гравюра Клеменса (исторический человек, `faces_ok`); лак — фото Commons (лак на ветке, музей Калькутты, шеллак, старая иллюстрация *Kerria lacca*), кермес — фото *Kermes echinatus* (родственный вид); минералы — азурит, аурипигмент; норвежские антепендиумы (Нес ≈ 1300, Тронхейм 1320-е); Брюгген, сушёная треска; Codex Regius (печать 1889), Flateyjarbók; гавань Рейкьявика сегодня.
- `faces_ok` — только на рукописях/гравюрах/минералах/насекомых/фасадах, где детектор ошибся (проверено по контакт-листам), как в 026/029.
- Реконструкции Omni Flash (все с первого раза): монах (со спины) пишет розовый инициал (the_book-03, 7 с, $0.49); средневековый парусник в Северной Атлантике (route-01, 7 с, $0.49); средневековая гавань со складами (bergen-03, 6 с, $0.42). Декабрь: $23.80 из $30.
- Сток Pixabay (профиль `iceland-manuscript`): побережья и пейзажи Исландии и Норвегии, исландские лошади, телята, старые книги, лаборатория (только руки в перчатках), чернила в воде, скрипка, оса на соке дерева, лазурит, гавани.
- Загружено unlisted: https://youtu.be/mBL5kJp3wCI (сборка 51443748197, 8:42). Подробности — `docs/HANDOFF.md`.
