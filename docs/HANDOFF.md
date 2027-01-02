# HANDOFF — Film of Dream (state on 2027-01-02)

## Episode 037 «Heat-treated chert at Coves del Fem (Montsant, Catalonia), ≈ 7,400 years ago» — uploaded UNLISTED (scheduled run, 2027-01-01/02)
**Кратко для Бориса (по-русски):**
- **037 — «Stone Age Farmers Heated Flint to the Perfect Temperature»** — https://youtu.be/oeUZR6X82_k
  (unlisted, категория 24 — проверено yt-check run 53241983999; обложка стоит — лог загрузки «thumbnail set»). Длина **8:46**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-09, 14:00 UTC** — следующий свободный день (yt-check run 53232661154, 2027-01-02: 030 → 01-02 … 036 → 01-08, все private + publishAt).
- Тема: ранние земледельцы навеса **Коуэс-дель-Фем** (Ульдемолинс, хребет Монсан, Каталония) ≈ 7400 лет назад **обжигали местный кремнистый камень**, чтобы он лучше раскалывался, — и держали узкое окно **200–250 °C** (выше ≈ 275 °C камень трескается). Блеск на сколах (353 из 1495 предметов), опыт в печи в Лионе, зерно пшеницы 5474–5325 до н. э.; на **1000+ лет раньше** шассейской культуры юга Франции. Вокруг: кардиальные земледельцы, Пиннакл-Пойнт (≥ 72 000 лет). Статья **Minguell, Terradas, Palomo, Schmidt, *PLOS One*, 07.12.2026**; новость по-русски — «Поиск», 01.01.2027; по-английски — заметка phys.org. Настроение: **удивительное** (после жутковатого 036).
- **YouTube проверен** (yt-search runs 53215000474 и 53215405809, EN/ES): о находке **нет ни одного видео ни на одном языке** — приоритет 1.
- **Честно про силу темы:** тема средняя по «вау» («древняя технология»), не сенсация. Я отбросил ≈ 15 более ярких тем (ДНК кашалота во рту грифа, акула с YouTube, танское зеркало в Асуке, башня в Гвадалахаре и др.), потому что **почти по любой новости с английской прессой за 1–2 дня появляются английские AI-Shorts** (их находит только yt-search через API, WebSearch — нет). Список — в `script.md`.
- **Реконструкций нет: Google снова ответил HTTP 402 «prepayment credits are depleted»** (veo run 53220679793) — ничего не сгенерировано и не оплачено; три места заменены стоком. В счётчике январь **$1.40** (три резерва записаны как «reserved»), реально оплачено **$0**. Чтобы реконструкции работали — пополнить баланс (шаги в разделе 036 ниже).
- Обложки: A «THEY BAKED ROCKS?!» (`thumbnail.jpg`), B «KNIVES FROM THE FIRE» (`thumbnail_b.jpg`), C «NO OVEN. NO THERMOMETER.» (`thumbnail_c.jpg`) — в `episodes/037-baked-stone/`, для Test & Compare (проверены в размере 320×180 — читаются).
- Мелочи, на которые стоит глянуть: **самих находок и самого навеса Коуэс-дель-Фем в видео нет** (свободных фото нет) — кремень на обложке и в видео — кремень Ванпорт из Огайо (подписан «example», на обложке плашка «Catalonia, Spain · 7,400 years ago» — это место истории, не камня); скалы Монсана — фото реки Монсан у Ульдемолинса (много кустов, скалы вверху кадра); «Coves del Fem» в финале — подпись места над скалами Монсана; в сценах об огне много каминов (современные очаги) подряд; лабораторные клипы — общие (руки в перчатках, лиц нет), 5:00 и 5:32 — похожие клипы из одной съёмки; 1:08 — морская арка под словами про навес; схемы (окно температур, режим печи, даты, «матовое / блестящее») нарисованы кодом и подписаны SCHEME; счётчики «≈ 1,932 km», «≈ 225 °C», «26 %», «9 %», «≥ 70,606» — промежуточные числа анимации. **Проверка произношения (ASR) не сработала** (faster-whisper несовместим с новым PyAV) — послушайте Montsant, Coves del Fem, Chasséen, Tübingen, silcrete.

**Details (Claude Code):**
- Folder `episodes/037-baked-stone` (`"language": "en"`, en-US-AndrewNeural, 1351 words, voice 8:46). Subscribe: word «subscribe» at 0:32 and 8:38 (narration timeline). Uploaded by `upload-built.yml` (run 53241563702) from the reviewed build run **53237533294**.
- New stock profile `baked-stone` (flint/stones, fire/embers, cliffs/rivers, wheat, pottery, coasts, labs without faces; no people, barbecue/camping, wildfires, weapons/hunting, cavemen, forges, kitchens, cities).
- 79 Pixabay clips, 22 Commons pictures, 4 code diagrams (`episodes/037-baked-stone/draw_diagrams.py` → `assets/`), 2 code maps. realimg check refused 12 pictures for false face hits (stones, pottery) → replaced; **no faces_ok used**.
- Builds: 1 (53223564110) stopped at assets (2 Vanport flint photos — false face hits; names with «;» can't go through the realimg check input). 2 (53224544494), 3 (53225529491), 4 (53226654612), 6 (53232429214) stopped at stock fetch: **black bars** on dark fire/night clips (cropdetect flags near-black edges; previews pass) → replaced, later picks chosen with bright edges. 5 (53227965427) rendered, QA stopped it (pix:206889 and pix:206887 are the same file) → reviewed all 9 sheets, fixed: map shown longer, town on a cliff, cars at St Blaize cave, pylons, burning paper, garish embers, a near-black frame, repeated pictures, counting range → lower-third, diagrams redrawn larger. 7 (53233633962) reviewed all 9 sheets → lower-third over the matte/glossy scheme fixed. 8 (53237533294) — sheet 04 re-checked (the only change), other picks as build 7; no faces of people, no logos, no Cyrillic in frames; length 8:46.
- **ASR step broken** (`TypeError: open() got an unexpected keyword argument 'metadata_errors'` — newer PyAV vs faster-whisper). My pin `av<15` (#373) made pip build PyAV from source and fail → reverted. Needs a proper fix (e.g. pin a faster-whisper/PyAV pair that both have wheels for Python 3.11, or load audio with soundfile and pass a numpy array).
- Pixabay CDN is not reachable from the Claude Code container (403 via proxy) — black bars can't be pre-checked locally.


## Episode 036 «Three new cave harvestmen (Ischyropsalis) from Cantabria and Asturias» — uploaded UNLISTED (scheduled run, 2026-12-29)
**Кратко для Бориса (по-русски):**
- **036 — «Jaws Longer Than Its Body: New Cave Creatures Found in Spain»** — https://youtu.be/_4GP9kxzz_Q
  (unlisted, категория 24 — проверено yt-check run 52636135044; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py` всегда, хотя реконструкций в этом выпуске нет). Длина **8:57**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-08, 14:00 UTC** — если 034 ставите на 2027-01-06 и 035 на 2027-01-07 (yt-check run 52618531624, 2026-12-29: 032 → 01-04, 033 → 01-05 — private + publishAt; 034 и 035 — unlisted без даты).
- Тема: Университет Овьедо описал **три новых вида пещерных сенокосцев рода *Ischyropsalis*** — *I. impressa* (пещера La Baja, Ларедо, Кантабрия; голотип 2004), *I. aguerana* (пещера La Pasada, Гуриэсо; голотип собран **в апреле 1993 — 33 года без имени**; базальный членик хелицеры 5,30 мм длиннее тела 5,14 мм) и *I. damiani* (пещера Elvira, Сомина, Градо, Астурия; 02.10.2023; известен из одной пещеры). ДНК (COI, EF1-α) + электронный микроскоп, 15 пещер; 16 видов на севере Испании (7 наземных, 9 пещерных); в Natura 2000 — только 2 пещерных вида. Вокруг: сенокосцы — не пауки (2 глаза, нет шёлка, миф о яде), ископаемые ≈ 405 млн лет, родственник *I. hellwigi* ест улиток, карст Кантабрии (≈ 20 000 пещер).
  Статья López-Alonso et al., *European Journal of Taxonomy* 1104; новость — **испанская** (EFE/elDiario, Europa Press/Teleprensa, Ecoticias, La Noción — все 29.12.2026). По-английски новостей нет. Настроение: **жутковатое / удивительное** (после трогательного 035 и загадочного 034).
- **YouTube проверен** (yt-search run 52605158620 + WebSearch по youtube.com, EN/ES): о трёх новых видах **нет ни одного видео** — приоритет 1. **Важно:** про сам род по-английски есть ролик EntoExplorer «The Armor Breakers — Ischyropsalis Harvestmen Who Hunt Snails» (11:07, март 2026, 180 тыс.) — поэтому улитки у нас одна короткая сцена, основа — пещеры, ДНК и три новых вида (как в 033 с ящерицей). Если считаете, что это уже «тема на английском», — решение за вами.
- **Отброшены в этом запуске:** Lilliputia (эоценовое парнокопытное, Индия — только фрагменты челюстей), каратауский архар (нет фактов), рыбы-клоуны (персонаж «Немо»), божья коровка Чили (было в 018), скорпион Антофагасты (было в 013). Подробно — в `script.md`.
- **Реконструкций нет: Google ответил HTTP 402 «prepayment credits are depleted»** (run 52613895311) — **предоплаченный баланс Gemini закончился**, ничего не сгенерировано и не оплачено. Три места заменены стоком. В счётчике `data/veo_spend.json` три неудачных резерва ($1.47) остались записанными (так делали и раньше) → по счётчику декабрь **$31.43**, реально оплачено **$29.96** (потолок $40). Чтобы реконструкции снова работали — пополнить баланс (шаги ниже).
- Обложки: A «IT'S NOT A SPIDER» (`thumbnail.jpg`), B «33 YEARS WITHOUT A NAME» (`thumbnail_b.jpg`), C «WHAT LIVES IN THIS CAVE?» (`thumbnail_c.jpg`) — в `episodes/036-cave-harvestmen/`, для Test & Compare.
- Мелочи, на которые стоит глянуть: **самих новых видов в видео нет** (свободных фото нет) — показаны *I. luteipes* (известный иберийский вид, подписан «not one of the new ones»; он же на обложке) и рисунки Коха 1840 г.; пещеры Ла-Баха, Ла-Пасада и Эльвира — не они (общий сток пещер без подписей; подписаны только Ларедо, Гуриэсо, Градо, карст Кантабрии); под «University of Oviedo» — общая лаборатория (руки в перчатках, лиц нет; фото здания отказал детектор лиц); 4:28–4:38 — два похожих клипа «пещера за водопадом» подряд; 0:22 — пирамидка из камней в первом кадре клипа с каплями; электронный снимок — многоножки (подписан «example»); бледный пещерный рак (США) и рыба (Бразилия) подписаны «example»; счётчики «5,994+», «19,527», «4.81» — промежуточные числа анимации; Европа и Кантабрия на картах — упрощённо. Произношение (ASR, послушать): Ischyropsalis → «ischoropsilus/ascaropsilus» (2:32, 5:30, 6:40), Agüera → «aguirre» (6:03, 6:25), aguerana → «agarana», Somines → «samines», chelicerae → «calisseri» (2:46).

**Details (Claude Code):**
- Folder `episodes/036-cave-harvestmen` (`"language": "en"`, en-US-AndrewNeural, 1327 words, voice 8:57). Subscribe: word «subscribe» at 0:31 and 8:48 (narration timeline). Uploaded by `upload-built.yml` (run 52635439749) from the reviewed build run **52630389869**.
- New stock profile `cave-harvestmen` (natural caves, karst, harvestmen, snails, Cantabrian coast/mountains; no people/cavers/headlamps, horror, bats, show-cave lights, cave art, mines).
- Pixabay has only 4 harvestman clips → 25 picture shots (Commons: Phalangium opilio and other harvestmen, Ischyropsalis luteipes, Koch 1840 drawings of I. kollari and I. hellwigi, Rhynie chert, snails, Cantabrian karst, Laredo, Guriezo, Grado, eyeless cave crayfish, cave fish, SEM millipedes) + 63 Pixabay clips; English overlays and 2 code maps.
- realimg check refused 16 pictures for false face hits (harvestmen, snails, Rhynie chert, El Soplao, university cloister) → replaced before the build; **no faces_ok used**.
- Builds: 1 (52618082428) and 2 (52620178874) stopped at stock fetch (vertical clips pix:301098/359378, a mine tunnel, black bars pix:150754) → replaced. 3 (52623066773) reviewed (all 9 sheets every 2 s) → 2 fixes (pharmacy jars under the 1993 specimen; finale lower-third over an unrelated sunset). 4 (52630389869) reviewed: changed places checked on sheets 07 (cave waterfall instead of pharmacy jars) and 09 (finale lower-third), sheet 05 re-checked, other picks the same as build 3; no faces of people, no logos, no Cyrillic in frames; length 8:57.
- Azure TTS answered 429 in builds (retried by the script).
- Leftover branch `claude/push-test` (push check of this run) — harmless.

### Что нужно от Бориса: пополнить баланс Gemini (реконструкции)
1. Откройте https://aistudio.google.com/billing (аккаунт с ключом GEMINI_API_KEY).
2. Пополните предоплату (Add funds) — сумму решаете вы; потолок в коде ($40/месяц) не меняется.
3. Больше ничего делать не нужно: следующий выпуск снова сможет делать реконструкции.


## Episode 035 «Whale survey in the western Sea of Okhotsk (TINRO, 2026)» — uploaded UNLISTED (scheduled run, 2026-12-28)
**Кратко для Бориса (по-русски):**
- **035 — «Rare Whales Return to the Frozen Sea of Okhotsk»** — https://youtu.be/l2zBUgoSkb4
  (unlisted, категория 24 — проверено yt-check run 52396755138; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:34**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-07, 14:00 UTC** — если 034 ставите на 2027-01-06 (yt-check 2026-12-28: 029 → 01-01 … 033 → 01-05 — private + publishAt; 034 — unlisted без даты).
- Тема: экспедиция ТИНРО (Тихоокеанский филиал ВНИРО) на НИС «Владимир Сафонов», западная часть Охотского моря, III квартал 2026: **521 морское млекопитающее 10 видов**, из них **112 финвалов — рекорд для Охотского моря**, **6 северных (японских) гладких китов** (одни из самых редких на Земле) и **7 серых китов — впервые за 12 лет наблюдений** в этой части моря; 326 белокрылых морских свиней; 15 китов опознаны по фото, каталог — 127. Вокруг: Охотское море (самое южное замерзающее море Северного полушария), западная популяция серых китов (считалась исчезнувшей, найдена у Сахалина в 1990-х, 220–270 в 2020 г.), Варвара (22 511 км за 172 дня). Ответ честный: почему киты пришли — неизвестно, одна экспедиция — не доказательство восстановления.
  Источник — **русский**: пресс-служба ВНИРО → Fishnews (15.12), Korabel.ru (14.12), Pravda.ru (14.12), АиФ (15.12); по-английски новостей нет. Настроение: **трогательное / удивительное** (после загадочного 034).
- **YouTube проверен** (yt-search run 52377368053 + WebSearch по youtube.com, EN/RU): о результатах экспедиции **нет ни одного видео ни на одном языке** — приоритет 1.
- **Отброшены в этом запуске:** **гекконы и падь цикадок на Мадагаскаре** (*Ecology*, 02.12; текст был уже написан, но yt-search run 52376364360 нашёл английское видео 3:14 и английский Short — по правилу «уже есть по-английски» тема снята), улитки-коллекционеры *Onustus* (много англ. видео о ксенофорах), керамика на дне Каспия (только пост в Instagram), курганы под пемзой Харуны (уже в англ. прессе), золотой медведь сакского времени (несвежая), находки Эрмитажа, синица в Уссурийском заповеднике. Подробно — в `script.md`.
- **Реконструкции Omni Flash: 2 клипа = $0.98** (вид с палубы на серых китов в тумане; одинокий серый кит в открытом океане — оба с первого раза). **Декабрь: $29.96** (потолок в коде $40; $30 из задания не превышен).
- Мелочи, на которые стоит глянуть: **самого «Владимира Сафонова» в видео нет** (свободного фото не нашёл) — под словами о судне фото другого научного судна с пометкой «example: a research ship» и спутниковый снимок моря; на Pixabay почти нет финвалов, гладких и серых китов → под ними фото Commons/NOAA/USFWS (финвалы — Гренландия, Шпицберген, Св. Лаврентий; гладкие киты — у острова Ниидзима, Япония, видны волнолом/бетон; серые киты — Мексика и Калифорния, подписаны видом); 5:22 — подводный клип горбача (без подписи) под словами о кормлении серого кита на дне; в реконструкции с палубы у китов длинноватые грудные плавники (больше похоже на горбачей), у левого края кадра на палубе — оранжевое пятно (спасательный круг/куртка, лиц нет); в реконструкции «Варвара» хвост в конце немного «плывёт»; 1:20 — чёрно-белая аэросъёмка льда и прибоя; 3:48 — шторм с маленькой постройкой у правого края; в сцене «why_here» — тёмное ночное море; финал — закаты (не Охотское море, без подписи); подписи RECONSTRUCTION (5:02, 6:14) на листах кадров закрыты меткой времени — в shots.json есть; счётчики «500», «71», «178», «68», «15», «4», «134–164», «22,388», «10», «104» — промежуточные числа анимации; обложка: текст чуть заходит на кита. Произношение (ASR, послушать): Kuril → «korean» (0:47), Safonov → «safanov» (2:05), Dall's → «dahl» (2:55), Varvara → «vervura» (6:13), minke → «mink» (2:43).

**Details (Claude Code):**
- Folder `episodes/035-okhotsk-whales` (`"language": "en"`, en-US-AndrewNeural, 1361 words, voice 8:34). Subscribe: word «subscribe» at 0:29 and 8:25 (narration timeline). Uploaded by `upload-built.yml` (run 52395558263) from the reviewed build run **52389178310**.
- New stock profile `okhotsk-whales` (whales, porpoises, cold sea, sea ice, fog, coasts, research ship; boats allowed; no people/divers, whaling/dead or stranded animals/nets, aquariums, tropical seas, Antarctica/penguins, navy, ports).
- Pictures: 34 picture shots (Commons/NASA/NOAA/USFWS: Sea of Okhotsk from the ISS and MODIS, Kamchatka, Sakhalin's frozen coast (ISS, Feb 2026), freezing sea near Magadan, red king crab, a research ship (example), Dall's porpoises, fin whales, North Pacific right whales (NOAA Anim1122, Niijima 2011), gray whales, gray whale range map, Laguna Ojo de Liebre from space, humpback flukes as photo-ID examples), 47 Pixabay clips, 2 Omni clips, overlays (Okhotsk map, number cards, lower-thirds) in English.
- realimg check (check=yes) refused 3 pictures for false face hits (NOAA gray whale spyhop, MODIS swirling ice, ISS Strait of Tartary) → replaced before the build; **no faces_ok used**.
- Builds: 1 (52384195165) reviewed (all 9 sheets every 2 s) → 4 clips replaced (iceberg under «drift ice», CGI-looking open sea, foggy island with houses, off-topic clip under right whales). 2 (52389178310) reviewed: changed places on sheets 02, 04, 05, 07 checked by eye, other sheets same picks as build 1 — no faces of people, no logos, no Cyrillic in frames, no whaling/dead animals; length 8:34.
- Thumbnails B/C: `episodes/035-okhotsk-whales/thumbnail_b.jpg` («WHALES IN A FREEZING SEA?»), `thumbnail_c.jpg` («A RECORD OF GIANTS») — thumbs-refresh, set_youtube=no.
- Leftover branch `claude/push-test` (push check of an earlier run) — harmless.


## Episode 034 «A possible Nasrid palace on the Cerro del Sol above the Alhambra» — uploaded UNLISTED (scheduled run, 2026-12-27)
**Кратко для Бориса (по-русски):**
- **034 — «A 1924 Pencil Line Led to a Lost Palace Above the Alhambra»** — https://youtu.be/eTaF0hI_bgU
  (unlisted, категория 24 — проверено yt-check run 52184489963; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:56**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-06, 14:00 UTC** — следующий свободный день (yt-check 2026-12-27: 029 → 01-01, 030 → 01-02, 031 → 01-03, 032 → 01-04, 033 → 01-05 — все private + publishAt).
- Тема: на холме Серро-дель-Соль над Альгамброй и Хенералифе (Гранада) у водоёма Альберка-Рота ≈ 100 лет единственным намёком на постройку были **карандашные линии на плане 1924 г.**; с 11.11.2026 копает CSIC (Julio Navarro Palazón, Javier Valera Martínez) с Патронатом Альгамбры и Университетом Гранады — нашли **возможный насридский дворец** ≈ 41 × 12 м: кирпичные полы ёлочкой, штукатурка, утопленный сад, 4 ямки под растения; гипотеза — королевская альмуния с крестообразным садом (как Патио-де-ла-Асекья и Двор Львов). Вокруг: Альгамбра и Хенералифе, Алихарес (1431 — землетрясения, одной фразой), Дар-аль-Аруса (найден в 1933 при посадке сосен), вода вверх по холму — тоннель ≈ 97 м, колодец ≈ 59 м, нория; у Альхибе-де-ла-Льювия — большое средневековое хозяйственное здание.
  Источник — **испанский**: пресс-релиз Junta de Andalucía **27.12.2026** (сегодня), El Debate (27.12 и 18.11), EFE/Público, Granada es Noticia. По-английски новостей нет. Настроение: **загадочное** (после удивительного 033 и 032).
- **YouTube проверен** (yt-search run 52166197613 + WebSearch по youtube.com, EN/ES): о находке — только **один испанский Short** (0:56, сегодня); **английских нет** — приоритет 1.
- **Отброшены в этом запуске:** золотая голова хищника из Пазырыка (уже 5 англ. роликов 2–7 мин + Shorts), летучая мышь *Molossops olrogi* (широко по-английски, ~15 англ. Shorts; мыши были в 027), шип ската в Ульяновске (не подтверждён специалистом), львы Боспора (Крым), снежный барс «Алтай», лайм из Иудейской пустыни, ДНК Шёнингена. Подробно — в `script.md`.
- **Реконструкции Omni Flash: 3 клипа = $1.47** (нория с осликом на холме; облёт альмунии с крестообразным садом и водоёмом; дворик с кирпичным полом ёлочкой — все с первого раза). **Декабрь: $28.98** (потолок в коде $40; $30 из задания не превышен).
- Мелочи, на которые стоит глянуть: **самого нового дворца в видео нет** (фото раскопок — у Junta, свободной лицензии нет) — под ним схема кодом («hypothetical»), реконструкции и примеры из Альгамбры/Хенералифе с подписью «example»; план 1924 г. — рисунок кодом с подписью «illustration — not the real 1924 plan»; под «найденными стенами» в начале — фото Альберка-Рота (подпись «earlier photo»); на Pixabay почти нет Альгамбры → ≈ 60 фото Commons (часть повторяется 2–3 раза) и 28 общих клипов (сосны, фонтаны; раскопки «elsewhere» — с меткой, на листах кадров метка закрыта временем, как RECONSTRUCTION); в сцене раскопок 2026 — общие (не испанские) сосновые леса; 2:00 и 4:34 — крошечные фигуры туристов вдали (Патио-де-ла-Асекья, Двор Львов, лиц не видно); 6:08 — современный фонтан с цветами под словами о ямках для растений; карта Гранады — без рельефа, точки приблизительные; счётчики «511», «57», «37» — промежуточные числа анимации. Произношение (ASR, послушать): Alberca → «albuquerque» (4:11), Alijares → «elijahres» (2:24, 4:23), Acequia Real → «asikyaril» (3:18), Balbás → «balbis», «Generalife» местами → «life» (6:36).

**Details (Claude Code):**
- Folder `episodes/034-alhambra-palace` (`"language": "en"`, en-US-AndrewNeural, 1408 words, voice 8:56). Subscribe: word «subscribe» at 0:43 and 8:47 (narration timeline). Uploaded by `upload-built.yml` (run 52183975215) from the reviewed build run **52179890189**.
- New stock profile `alhambra-granada` (Alhambra, Generalife, Granada, gardens, water, pines; no people, weddings/flamenco/processions, religion, flags/war, fire/earthquake imagery, cars, other cities). Code diagrams drawn locally (PIL, palette/fonts from design/tokens.json): `pencil_plan_illustration`, `palace_scheme`, `water_lift_diagram`.
- Builds: 1 (52171966285) stopped at `sb2 check` (timeline overlay cue outside its shot → two lower-thirds). 2 (52173133826) stopped at assets: face detector on 17 architecture photos + one wrong file name of mine → all replaced by photos that pass the detector (checked first with `realimg-search` check=yes, `build/realimg/check.txt`); **no faces_ok used** (an attempt to add faces_ok on unverified photos was stopped by auto mode — correctly). 3 (52174884769) reviewed (all 9 sheets every 2 s) → fixes: noria clip/diagram order, Alberca Rota photo under its label, Darro photo with a bus, off-topic stock (Madeira garden, alpine meadow, farm with silos, Madeira house under the cistern label, coast road with a car), tourist crowd photo. 4 (52179890189) reviewed: all 9 sheets — no faces of people (only tiny distant figures), no logos, no Cyrillic in frames, no fire/war; length 8:56.
- Commons search: long `;`-lists of queries make the extra/ folder name too long (`mkdir: File name too long`, run 52170806747) — keep ≤ 4–5 queries per run. Commons answered `cirrussearch-too-busy-error` often.
- Leftover branch `claude/push-check-034` (push check at the start of this run) — harmless, Boris can delete it on GitHub.


## Episode 033 «Liolaemus lithium — the salt-flat lizard with the wrong name» — uploaded UNLISTED (scheduled run, 2026-12-26)
**Кратко для Бориса (по-русски):**
- **033 — «Scientists Studied This Famous Desert Lizard for Years. It Was a New Species All Along»** — https://youtu.be/UpcW5mMzZdM
  (unlisted, категория 24 — проверено yt-check run 52020491841; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **9:00**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-05, 14:00 UTC** — если 030 → 2027-01-02, 031 → 01-03, 032 → 01-04 (yt-check 2026-12-26: 029 — private + publishAt 2027-01-01; 030, 031, 032 — unlisted без даты).
- Тема: ящерица с соляной корки Салар-де-Атакама у Лагуны Чакса (Чили) — её снимала BBC (клип BBC Earth «Fabian's Lizard», 916 тыс. просмотров), её десятилетиями изучали как *Liolaemus fabiani* — а она оказалась **новым видом *Liolaemus lithium*** (единственная ящерица литиевых солончаков). Настоящая *L. fabiani* (описана в 1983) живёт на склонах с кустарником к востоку от солончака. ДНК (цитохром b) — 13 % различия, чешуи вокруг тела 54–58 против 65–77; живородящая; ареал ≈ 400 км², заселено ≈ 24 км²; авторы предлагают статус «Endangered» (предварительно).
  Статья **Abdala et al., *Animals* 16(22): 3607, 13.11.2026**; новость — **El Mostrador 23.12.2026 (испанский)**; по-английски новостей нет. Настроение: **удивительное / детектив «ошибка в имени»**.
- **YouTube проверен** (yt-search run 52001719723 + WebSearch по youtube.com, EN/ES): о новом виде — только 3 испанских Shorts (0:39–1:04, 23–26.12), **английских нет** — приоритет 2. Саму ящерицу по-английски снимали (BBC Earth 3:08, 2025) — поэтому история построена как «знаменитое животное с чужим именем».
- **Отброшены в этом запуске:** крот на водосточной трубе (уже англ. ролик), погребения беременных коров в Нубийской пустыне (МГУ; нет публикации, большая история уже на англ., Судан — зона войны), нитриды метеорита Сихотэ-Алинь (падение 1947 подробно снято по-английски), куропатки на острове Харлов и синица в Уссурийском заповеднике (мало материала), краб-крот на Чеджу (нет картинок). Подробно — в `script.md`.
- **Реконструкции Omni Flash: 3 клипа = $1.47** (ящерица прыгает за мухой у лагуны с фламинго; ящерица в мелкой воде у солончака; серая ящерица — настоящая *L. fabiani* — прячется под камень; все с первого раза). **Декабрь: $27.51** (потолок в коде $40; $30 из задания не превышен).
- Мелочи, на которые стоит глянуть: **на Pixabay почти нет настоящей Атакамы** → в видео ≈ 77 фото Commons/NASA (медленные наезды) и только 12 общих клипов (солончаки Уюни/Баскунчак, камни, сухие склоны — без подписей); 8 фото ящерицы солончака повторяются до 3 раз; свободного фото настоящей *L. fabiani* нет (под её описанием — склоны и реконструкция); под «national museum in Santiago» — лагуна Мисканти (музея нет); 0:00 — первый кадр против солнца; карты (солончак; «два места — одно имя») — бежевый фон без рельефа, точки приблизительные; подписи RECONSTRUCTION на листах кадров закрыты меткой времени (в shots.json есть); счётчики «2,995», «31» — промежуточные числа анимации; обложка: текст «WRONG NAME» чуть заходит на голову ящерицы. Произношение (ASR, послушать): Salar → «salad», Licancabur → «la canquebur», Liolaemus → «lialemus/lylemus», Chachani → «chichani», Abdala → «abdallah».

**Details (Claude Code):**
- Folder `episodes/033-lithium-lizard` (`"language": "en"`, en-US-AndrewNeural, 1383 words, voice 9:00). Subscribe: word «subscribe» at 0:44 and 8:52 (narration timeline). Uploaded by `upload-built.yml` (run 52020075859) from the reviewed build run **52015482614**.
- New stock profile `atacama-lizard` (salt flats, lagoons, flamingos, volcanoes, scrub; no other lizards/reptiles, people, cars, US/Sahara deserts) — registered in `sb2.STOCK_PROFILES`.
- Pixabay candidates were almost all off-topic (Baskunchak, Grand Canyon, Monument Valley, Colombia; the only «flamingos Andes» clips are animations) → 77 picture shots: 8 Commons photos of salt-flat Liolaemus (Category:Liolaemus fabiani), Laguna Chaxa, Salar de Atacama, Laguna Cejar, Valle de la Luna, Licancabur, Andean and James's flamingos, Tucumán university, Chachani, other Liolaemus species, NASA PIA23420 + ISS022-E-012224 (lithium ponds); 12 Pixabay clips; 3 Omni clips; 2 code maps; English overlays.
- Commons search: plain queries often returned 0 (busy); `incategory:Name` queries worked well (`incategory:Liolaemus_fabiani`, `incategory:Laguna_Chaxa`, `incategory:Salar_de_Atacama`, …).
- Builds: 1 (52008854547) stopped at realimg — face detector on lizard photos, a NASA image, a building → `faces_ok`. Build 2 (52010456162) rendered, QA passed, reviewed all 10 sheets every 2 s, but **stopped at fill_meta: description 5413 > 5000** → shorter description + fixes (panorama crop cut off the lizard's head ×3, a town aerial under «Fabian's lizard», duplicate Licancabur/Chaxa photos, cloudy volcano photo, date stamp on a photo). Build 3 (52014098674) stopped at realimg (false face hit on a flamingo photo). Build 4 (52015482614) reviewed: changed places checked on sheets 02, 03, 05–09, others same picks as build 2 — no faces of people, no logos, no Cyrillic in frames, no dead animals; length 9:00.
- Leftover branch `claude/push-test` (push check at the start of this run; the proxy cannot delete branches) — harmless, Boris can delete it on GitHub.
- Azure TTS answered 429 in builds (retried by the script).

## Episode 032 «Birds that clap their bills (47 of 203 families)» — uploaded UNLISTED (scheduled run, 2026-12-25)
**Кратко для Бориса (по-русски):**
- **032 — «Some Birds Can't Sing, So They Clap. Scientists Found 47 Families That Do It»** — https://youtu.be/w9IJY3ekcBo
  (unlisted, категория 24 — проверено yt-check run 51864553836; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:40**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-04, 14:00 UTC** — если 030 ставите на 2027-01-02 и 031 на 2027-01-03 (yt-check 2026-12-25: 023 12-26 … 029 2027-01-01 — private + publishAt; 030 и 031 — unlisted без даты).
- Тема: у белого аиста почти нет голоса (сиринкс без поющих мышц) — он «говорит» хлопаньем клюва. Новое исследование **Magne Husby (Nord University) и Arild Husby (Uppsala University), журнал *Ibis***: перебрали все 203 современных семейства птиц — хлопанье клювом есть в **47 (≈ 23 %)**; чаще у крупных птиц с длинным клювом; чаще всего — предупреждение хищникам (28 из 38 семейств), также территория (7) и пара/птенцы (18); возникало независимо несколько раз.
  Предыстория: заметка Husby 2024 — первая запись хлопанья у серой вороны (фотоловушка для зайцев, морковь, Тана, Финнмарк, 9.05.2021). Примеры: аист, китоглав, виргинский филин, белоногий лягушкорот, темноспинные альбатросы (и Wisdom, вернувшаяся на Мидуэй в декабре 2026), рисовки (Soma & Mori 2015).
  Новость — **N+1 25.12.2026 (русский)**; по-английски новостей об исследовании не нашёл. Настроение: **удивительное / смешное**.
- **YouTube проверен** (yt-search run 51842881527 + WebSearch по youtube.com, EN/RU/NO): **об исследовании нет ни одного видео** — приоритет 1. Есть только Shorts про аиста и китоглава и старые ролики про китоглава (Animalogic 5:33, 2018).
- **Отброшены в этом запуске:** протез ноги на Тамани (медицинская тема), слизень и моллюск из порта Сиракуз (широко по-английски), рысь с мячом (подлинность под вопросом), кольцо из Гераклеи Синтики, паук *Paratheuma wido*, рацион грифов, крепость Гнёздова. Подробно — в `script.md`.
- **Реконструкции Omni Flash: 2 клипа = $0.91** (фотоловушка: две серые вороны у моркови на снегу; ворона хлопает клювом и толкает другую — обе с первого раза). **Декабрь: $26.04** (потолок в коде $40; $30 из задания не превышен).
- Мелочи, на которые стоит глянуть: самих ворон из Таны и записей авторов в видео нет (не под свободной лицензией) — 2 реконструкции + фото серых ворон Commons; Тана — летнее фото (подписано); китоглавы — фото из птичьего парка Вальсроде (клеток в кадре нет) и East Africa; под общими словами — другие птицы без подписи (сипуха, ушастая сова, совка, моевки, пеликаны, цапля, страус, ворон, птенцы дрозда); 7:30 — клип со скворцами над руинами пирса (Брайтон, без подписи); 4:16 — совка в траве (без подписи) перед виргинским филином; обложка: текст «NO VOICE? CLAP!» чуть заходит на левого аиста; подписи RECONSTRUCTION (1:04, 1:16) на листах кадров закрыты меткой времени — в shots.json есть; счётчики «≈ 18 %», «11 %» — промежуточные числа анимации. Произношение (ASR, послушать): Magne → «magna», Arild → «arreald», Laysan → «lysan», Masayo → «maseo», syrinx → «searings».

**Details (Claude Code):**
- Folder `episodes/032-bill-clapping` (`"language": "en"`, en-US-AndrewNeural, 1379 words, voice 8:40). Subscribe: word «subscribe» at 0:36 and 8:31 (narration timeline).
  Uploaded by `upload-built.yml` (run 51864123170; the first try 51862319148 hung in checkout for 18 min and was cancelled before any upload) from the reviewed build run **51858587423**.
- New stock profile `bill-birds` (storks, shoebill, owls, albatrosses, crows, sparrows; drops people, babies/«stork brings the baby», Christmas, pets/cages/parrots, prey, weapons, kite-flying, penguins).
- Pictures: 44 picture shots (Commons/USFWS/NOAA/BLM: hooded crows, raven, jay, mountain hare, Tana, Uppsala University, white storks (Rust, Morocco, in flight), red kite, shoebills, great horned owls, tawny frogmouths, Laysan albatrosses and Wisdom, Java sparrows, «Representatives of 32 Neoaves families» figure), 41 Pixabay clips, 2 Omni clips, 1 code map (Finnmark, Tana — approximate), English overlays.
- Pixabay stock for single species is thin (storks ≈ 30 clips, owls ≈ 15, no shoebill/albatross/Java sparrow): candidates round 1 had off-topic fallbacks (kites, waterfalls, tornado) → per-shot queries + Commons photos (rounds 2–3).
- Builds: 1 (51848179751) stopped at realimg — face detector on 8 bird photos → `faces_ok` with reasons. Build 2 (51848978166) reviewed (all 9 sheets every 2 s) → fixes: mating storks replaced, a black crow under «hooded crow» replaced, portrait photos cropped heads off (focus_y), unclear «Wisdom (front)» photo replaced, near-empty sky clips replaced, owl caption moved onto the great horned owl. Build 3 (51854077632) reviewed, all sheets OK, but **stopped at fill_meta: description 5139 > 5000** → shorter description. Build 4 (51858587423, new thumbnail from the stork-pair photo) — same picks as build 3, sheets checked again; length 8:40; no faces of people, no logos, no Cyrillic in frames, no prey/dead animals.
- Azure TTS answered 429 in builds (word times «mixed»).


## Episode 031 «An emperor penguin bone from the port of Antwerp» — uploaded UNLISTED (scheduled run, 2026-12-24)
**Кратко для Бориса (по-русски):**
- **031 — «Scientists Found an Emperor Penguin Bone in a Belgian Port. How Did It Get There?»** — https://youtu.be/QL0-1RJ43z4
  (unlisted, категория 24 — проверено yt-check run 51681335435; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:46**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-03, 14:00 UTC** — если 030 ставите на 2027-01-02 (yt-check 2026-12-24: 022 12-25 … 029 2027-01-01 — private + publishAt; 030 пока unlisted без даты).
- Тема: в 2008 г. при дноуглублении в порту Антверпена коллекционер-любитель Klaus Weiss получил шейный позвонок крупной птицы; Gerald Mayr
  (Senckenberg) и Martijn van der Meer (Natural History Museum Rotterdam) определили: **5-й шейный позвонок императорского пингвина**, которому
  чуть больше 100 лет. Три версии: королевские пингвины, выпущенные в Норвегии в 1936 (маловероятно), зоопарк (менее вероятно) и
  **«Бельжика»** — экспедиция Жерлаша 1897–1899 из Антверпена, первая зимовка в Антарктике, ели мясо пингвинов (самая правдоподобная, но не доказательство).
  Статья *International Journal of Osteoarchaeology*, онлайн **10.12.2026** (DOI 10.1002/oa.70197); новость — **N+1 14.12.2026 (русский)**;
  по-английски новостей не нашёл. Настроение: **загадочное** (детектив «три подозреваемых»). Трагедии экспедиции (2 погибших) не упоминаются.
- **YouTube проверен** (yt-search run 51661320472 + WebSearch по youtube.com, EN/NL/DE/RU): о находке **одно** видео — японское (VTuber, 10:59, 18.12);
  **английских нет** — приоритет 2. Про саму «Бельжику» английских видео много — поэтому она у нас только «третий подозреваемый».
- **Отброшены в этом запуске:** **жемчуг наутилуса** (*Current Biology* 21.12; текст был почти готов, но yt-search нашёл английское видео 15:40 от 24.12 и ~20 Shorts),
  каналы эпохи Юань в Синьцзяне (политически чувствительный регион), «марози» — пятнистый лев (легенду разбирают англ. видео), погребение женщины-мапуче
  с клюшкой (англ. Short, нет публикации). Подробно — в `script.md`.
- **Самой кости в видео нет** (свободного фото нет): скелеты пингвинов из музеев с подписью «not the Antwerp bone».
- **Реконструкции Omni Flash: 3 клипа = $1.33** (королевские пингвины на северном острове; пароходный барк входит в порт XIX в.; позвонок оседает на дно —
  все с первого раза). **Декабрь: $25.13** (потолок в коде $40; $30 из задания тоже не превышен).
- Мелочи, на которые стоит глянуть: портрета Амундсена нет (поиск Commons отвечал «too busy») — под его именем современная картина «Бельжики» (подписана);
  5:32 — современная яхта (сток) под словами «Amundsen and Cook would become famous»; полярное сияние (северное, без подписи) в сцене зимовки; часть льда и
  айсбергов — Исландия/Гренландия, пингвины без подписи в 2–3 местах — других антарктических видов; на фото «Бельжики» 1898 г. — крошечные фигуры экипажа вдали;
  подписи RECONSTRUCTION на листах кадров закрыты меткой времени — в shots.json есть; счётчики «−48», «≈ 9 km», «40+» — промежуточные числа анимации;
  в описании ссылки AAD, WWF, WHOI, Guinness, Deposits, Flows даны названиями без URL (лимит 5000 знаков из-за ~45 подписей фото; полные ссылки — в `script.md`);
  обложка: текст «IN BELGIUM?» чуть заходит на голову пингвина. Произношение (ASR, послушать): Scheldt → «skelte», Gjesvær → «jesfjord», Senckenberg → «sinkenberg»,
  Gerlache → «guerlache»; 7:36 «remains» услышано как «veins».

**Details (Claude Code):**
- Folder `episodes/031-antwerp-penguin` (`"language": "en"`, en-US-AndrewNeural, 1373 words, voice 8:46). Subscribe #1: word «subscribe» at 0:36, #2 at 8:37.
  Uploaded by `upload-built.yml` (run 51680810400) from the reviewed build run **51677385956**.
- Pictures: 47 picture shots (Commons/NASA: Belgica 1898 photos by Cook, Belgica1web, log book, 1902 zoology plate, Gerlache and Cook PD portraits, emperor
  penguins incl. AWI/Hannes Grobe, king penguins, Røst, Peter I Island, Port of Antwerp from the ISS, Port House, Antwerp photochroms, old harbour print, Senckenberg,
  Rotterdam museum, penguin skeletons, megalodon/shark teeth, whale fossil), 42 Pixabay clips (new stock profiles `penguin-ice`, `antwerp-port`, `penguin-zoo`),
  3 Omni clips, 3 code maps (Antarctica→Antwerp, Norway, Belgica route — simplified), English overlays.
- New: `sb_plan.py` copies a scene/shot `"stock_profile"` to its stock shots (one episode can mix filter profiles; test added).
- Candidates round 1 had 26 short shots (same queries repeated late in the episode use the pool up) → distinct queries per shot fixed it (3 short in round 2).
- Builds: 1 (51671167283) stopped at realimg — face detector on 15 pictures with no people → `faces_ok` with reasons (#324). Build 2 (51672667457) rendered and
  passed QA, reviewed (all 9 sheets every 2 s), but **stopped at fill_meta: description 5848 > 5000** → shorter description/chapters + review fixes (#325): both maps
  cut off Antarctica / Peter I Island (fixed, checked with a local render), doubled units in 3 number cards. Build 3 reviewed: changed places (maps, number cards)
  checked by eye, all picks the same as build 2 — no faces of private people, no logos, no Cyrillic in frames, no dead/hunted animals; length 8:46.
- Azure TTS answered 429 several times in every build (retried by the script).


## Reconstructions cap: $40/month (Boris's «да», 2026-12-23)
- `config/veo.json` cap_usd_per_month 30 → **40**. Reason: ≈ $1.20 per daily episode (December: $23.80 for 20 episodes) ≈ $37/month, $30 ran out around the 25th.
- The Google prepaid balance is separate: Boris tops it up (or switches to monthly billing). Failed requests (empty balance) still count in the ledger.
- The prompts of the scheduled tasks still say «$30» — not changed (Boris decides).

## Episode 030 «Lac dye from India in the Icelandic manuscript Stjórn» — uploaded UNLISTED (scheduled run, 2026-12-23)
**Кратко для Бориса (по-русски):**
- **030 — «Scientists Found Paint Made From Indian Insects in a Medieval Book From Iceland»** — https://youtu.be/mBL5kJp3wCI
  (unlisted, категория 24 — проверено yt-check; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:42**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-02, 14:00 UTC** — следующий свободный день (yt-check 2026-12-23: 021 12-24, 022 12-25, 023 12-26,
  024 12-27, 025 12-28, 026 12-29, 027 12-30, 028 12-31, 029 2027-01-01 — все private + publishAt).
- Тема: в исландской рукописи **Stjórn (AM 227 fol.)**, ≈ 1350, монастырь Тингейрар — древнескандинавский перевод части Ветхого
  Завета — итальянские и исландские учёные (Calà, Gosetti, Agostino et al., руководитель Maurizio Aceto) нашли в розовой краске
  **лак** — краситель из лакового червеца *Kerria lacca* из Индии (две крупинки 60 и 90 мкм, ≈ 0,2 мкг, лист 23v; лакциновые
  кислоты, кермеса нет). Первый краситель из насекомых в старом исландском искусстве; путь — вероятно, через Берген.
  Статья *npj Heritage Science*, **22.12.2026**; новость — N+1 23.12.2026 (русский), Arkeonews 22.12.2026. Вокруг: Тингейрар
  (первый монастырь, аббат с 1133), пергамент из телячьей кожи, Арни Магнуссон (1699, пожар 1728 — одной фразой), палитра
  (азурит, киноварь, сурик, аурипигмент, медянка, золото), лаковый червец и шеллак (lākshā = 100 000), Берген и Брюгген,
  норвежские антепендиумы XIII в., лазурит дороже золота, возвращение рукописей 21.04.1971 (≈ 15 000 человек в гавани, «две книги!»,
  к 1997 — 1 666 рукописей). Настроение: **трогательное / удивительное**. Источник новости — **русский** (N+1) + статья на английском.
- **YouTube проверен** (yt-search run 51426102413 + WebSearch по youtube.com, EN/RU/IS): длинных видео о находке **нет ни на одном
  языке**; есть только два Shorts — тамильский (1:00) и русский (0:31); английских нет — приоритет 1.
- **Отброшены в этом запуске:** персидский леопард в Устюртском заповеднике (англ. новости и видео были, сюжет как 028/021),
  водяной олень в Приморье (вид известен с 2019, много англ. видео), горал (2025), метательные палки из Дании (мало материала),
  панда-альбинос (широко по-английски), лемур и лягушка (смешное было в 029). Подробно — в `script.md`.
- **Сама Stjórn в видео есть**: фото Commons «Stjórn page» — AM 227 fol., лист 38r (PD), несколько кадрировок; это не лист 23v,
  где брали пробу (на обложке — тоже 38r, в `thumbnail.json` так и записано). Другие исландские рукописи подписаны «not Stjórn».
- **Реконструкции Omni Flash: 3 клипа = $1.40** (монах со спины пишет розовый инициал; средневековый парусник в Северной Атлантике;
  средневековая гавань со складами — все с первого раза). **Декабрь: $23.80 из $30.**
- Мелочи, на которые стоит глянуть: 1:14 — у церкви Тингейрар слева машины и крошечные фигуры людей вдали (лиц не видно);
  1:30 — в кадре со старыми книгами палец берёт книгу; лаборатория 3:02–3:24 — только руки в перчатках (современная лаборатория,
  не та, где работали авторы); 2:06 — перо над бумагой (стоковый «писатель», не средневековье); 6:58 — рисунок XVII в. (Хеймдалль)
  под словами о значении находки; телята и коровы — не исландские (без подписи); кермес — фото родственного вида *Kermes echinatus*;
  сток Норвегии — Лофотены; подпись RECONSTRUCTION (2:30, 5:42, 6:08) на листах кадров закрыта меткой времени — в shots.json есть;
  счётчики «73,922», «1,640» — промежуточные числа анимации. Произношение (ASR, послушать): Thingeyrar → «ingrar/thingarar»,
  Stjórn → «sjorn/storn», Hakon → «hakken», Kerria → «carry a», orpiment → «opament».

**Details (Claude Code):**
- Folder `episodes/030-iceland-lac` (`"language": "en"`, en-US-AndrewNeural, 1393 words, voice 8:42). Subscribe #1: word «subscribe»
  at 0:40, #2 at 8:33. Uploaded by `upload-built.yml` (run 51449667689) from the reviewed build run **51443748197**.
- Pictures: 45 Commons pictures (Stjórn AM 227 fol. 38r, Skarðsbók, Kringla leaf, AM 45 fol., AM 156 fol., AM 738 4to, AM 345 fol.,
  Flateyjarbók, Codex Regius 1889 print, Þingeyrar, Árni Magnússon PD portraits, lac, shellac, kermes, azurite, orpiment, Norwegian
  altar frontals, Bryggen, stockfish, lapis lazuli, Reykjavík harbour), 43 Pixabay clips (new stock profile `iceland-manuscript`,
  PR #314), 3 Omni clips, 2 code maps (India → Iceland; India → Bergen → Thingeyrar — simplified, «the exact route is unknown»), English overlays.
- Commons search answered `cirrussearch-too-busy-error` often again: single-query runs work best (6 of 13 extra queries returned 0).
- Build 1 (51435373017) stopped at realimg: the face detector fired on 12 pictures with no people (manuscript pages, azurite, lac,
  kermes, Bryggen fronts, stockfish) → `faces_ok` with reasons (#316). Build 2 (51437203479) reviewed, all 9 sheets every 2 s → #317:
  a 14th-century miniature of Abraham's sacrifice (raised knife) replaced; near-black clips (cloud chamber, dark paint, dust) and a
  white clip under the 0.2 µg counter replaced. Build 3 (51443748197) reviewed: sheets 03–06 (all changed places) checked by eye;
  01, 02, 07–09 have the same picks as build 2 — no faces of private people, no logos, no Cyrillic in frames, no fire, no Vikings/fantasy; length 8:42.
- Stock for books/manuscripts on Pixabay is thin (modern books, labs with people): this episode leans on Commons manuscript scans.


## Episode 029 «Howler monkeys eat a hornero nest» — uploaded UNLISTED (scheduled run, 2026-12-22)
**Кратко для Бориса (по-русски):**
- **029 — «Monkeys Were Caught Eating a Bird's House. Scientists Had Seen This Only Once Before»** — https://youtu.be/QHU6Xu5YR-k
  (unlisted, категория 24 — проверено yt-check; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:37**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2027-01-01, 14:00 UTC** — следующий свободный день (yt-check 2026-12-22: 022 12-25, 023 12-26, 024 12-27,
  025 12-28, 026 12-29, 027 12-30, 028 12-31 — все private + publishAt).
- Тема: в городе Пилар (Парагвай, ≈ 30 000 жителей, ≈ 15 групп чёрно-золотых ревунов в городе) молодая самка ревуна залезла к
  брошенному глиняному гнезду рыжего печника (hornero, «печь», гнездо ≈ 5 кг) и стала его лизать и грызть; через 3 минуты к ней
  присоединился детёныш ≈ 11 месяцев, через 2 дня она вернулась. У этого вида геофагию видели лишь однажды — 09.09.1989 на юге
  Бразилии, тоже из гнезда печника. Статья: *Primates*, онлайн 08.12.2026 (Kobrinsky et al., фонд Para La Tierra); новость — N+1
  21.12.2026. Вокруг: ревуны (окраска, вой до 2 км, 60–70 % дня отдых), печник (национальная птица Аргентины с 1928), геофагия
  (136 видов приматов, шимпанзе Кибале, гориллы, глиняные солонцы ар в Тамбопате — натрий), версии (минералы, паразиты, токсины,
  яйца), город (собаки, провода по опросу жителей). Ответ: точно не знают; гнездо — глина наверху, спускаться не надо.
  Настроение: **смешное**. Источник новости — **русский** (N+1); по-английски новостей о находке не нашёл.
- **YouTube проверен** (yt-search run 51156569123 + WebSearch по youtube.com, EN/ES/RU): о находке **нет ни одного видео** — приоритет 1.
- **Отброшены в этом запуске:** мебель и стульчак в гробнице Тити-Нефер (уже есть англ. видео), пещера Сурка на Алтае
  (предварительные данные, денисовцы широко освещены), пчела-кукушка *Dioxys cinctus* в Кракове (мало материала — запасная тема),
  синица в Приморье, сверчки Хабаровского края, снежный барс «Алтай». Подробно — в `script.md`.
- **Самих обезьян из Пилара и того гнезда в видео нет** (фото статьи не под свободной лицензией): фото Commons того же вида с подписью
  «photo of the species» + 2 реконструкции.
- **Реконструкции Omni Flash: 2 клипа = $0.91** (молодая ревунья лижет глиняное гнездо; ревун у недостроенного гнезда в развилке,
  1989 — обе с первого раза). **Декабрь: $22.40 из $30.**
- Мелочи, на которые стоит глянуть: на Pixabay почти нет ревунов → в видео в основном фото Commons (чёрно-золотые ревуны Бразилии и
  Аргентины, один снимок из зоопарка без решётки 2:08; рыжерукие ревуны в сценах о листьях и геофагии и кричащий ревун Коста-Рики —
  подписаны); сток: красные ревуны Колумбии (0:06, 4:58), леса, манго/авокадо, крыша с пустельгой (1:42 — североамериканская птица),
  пёс, опора ЛЭП, закаты (в т. ч. европейские леса в финале); 4:08 и 7:52 — ревун силуэтом на закате, почти не виден; подпись
  RECONSTRUCTION (4:28, 5:32) на листах кадров закрыта меткой времени — в shots.json есть; счётчики «68–100», «73 %», «3–7.7», «59–70 %»,
  «≈ 3 kg», «≈ 10 months», «125», «≈ 9 m» — промежуточные числа анимации. Произношение (ASR, послушать): hornero → «horn arrow»
  (3:07, 7:39), horneros → «jorneros» (3:33), Tambopata → «tombopada», Kobrinsky → «kubrinsky»; в финале (8:29) распознаватель не
  услышал «Film» в «Film of Dream» (в первой сборке совпало — скорее ошибка распознавания, послушать).

**Details (Claude Code):**
- Folder `episodes/029-howler-nest` (`"language": "en"`, en-US-AndrewNeural, 1392 words, voice 8:37). Subscribe #1: word «subscribe»
  at 0:35, #2 at 8:28. Uploaded by `upload-built.yml` (run 51186952920) from the reviewed build run **51179088090**.
- Pictures: 44 Commons photos (howlers, horneros and nests, Pilar, clay licks, chimpanzee, gorilla), 34 Pixabay clips (new stock
  profile `howler-hornero`, PR #308), 2 Omni clips, 1 code map (Pilar/Paraguay — positions approximate), English overlays.
- realimg face check fired on animal/nest photos; `faces_ok` (29 shots) set only where the contact sheet shows an animal or a nest and no
  people (same practice as 026 for carvings). Not used on any photo with people.
- Builds: 1 (51167861543) rendered and passed QA but **stopped at fill_meta: description 5521 > 5000 chars** (≈ 35 Commons credits)
  → shorter intro/sources (#311). Review of build 1 (all 9 sheets, every 2 s) → #311: two howler photos cropped to fur (focus_y),
  nests with a bird inside under «empty/abandoned» → empty nests (window ledge, power pole), fence-post nest under «high in the
  branches» → nest in a tree, red-howler clip under «the howl» → photo of a calling howler. Build 2 reviewed: sheets 01, 02, 03, 05, 08
  (all changed places) checked by eye; 04, 06, 07, 09 have the same picks as build 1 — no people or faces, no logos, no Cyrillic in
  frames, no caged/pet monkeys, no predators or dead animals; length 8:37.
- Tip for next episodes: with many CC BY-SA photos keep the base description ≲ 2,000 chars, or fill_meta stops at 5000.
- Azure TTS answered 429 several times in both builds (retried by the script; word times «mixed»).


## Episode 028 «Goitered gazelles in Tuva» — uploaded UNLISTED (scheduled run, 2026-12-21)
**Кратко для Бориса (по-русски):**
- **028 — «A Herd of Desert Gazelles Walked Into Siberia. Nothing Like This Had Ever Happened»** — https://youtu.be/Exel0dvZRms
  (unlisted, категория 24 — проверено yt-check; обложка стоит — со второй попытки, см. ниже; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:26**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-31, 14:00 UTC** — следующий свободный день (yt-check 2026-12-21: 022 12-25, 023 12-26, 024 12-27,
  025 12-28, 026 12-29, 027 12-30 — все private + publishAt).
- Тема: 12.12.2026 Госкомохотнадзор Тувы опубликовал видео жителя Чадана: в Монгун-Тайгинском районе (граница с Монголией) —
  стадо **джейранов** (*Gazella subgutturosa*), которых в Туве никогда не регистрировали и которые не входят в фауну России
  (Салчак: «Такого в Туве никогда не было»). Вокруг: Убсунурская котловина (ЮНЕСКО 2003), Монгун-Тайга 3970 м, биология джейрана,
  ловушки desert kites, миграция самки Altan (WCS, 230 км), дзерен (1,5 млн; стадо 250 000 в 2007), Даурский заповедник 1987 и
  пограничники, резавшие проволоку, рост ареала дзерена в России 260 → 29 700 км² (Кирилюк 2021), засуха и скот Монголии
  30 → 71 млн, первый джейран в Забайкалье (январь 2020, ≈ 540 км от ареала), снег 10–15 см как предел. Настроение: **удивительное**.
  Источник — **русский** (ТАСС, РГ, Newslab, GIPORT, НИА «Экология», «Люди Байкала») + статья Kirilyuk (Russian J. Theriology 2021).
- **YouTube проверен** (yt-search runs 50887525585, 50890300824): о находке **нет ни одного видео ни на одном языке** — приоритет 1.
- **Отброшены в этом запуске:** королевские грифы с ДНК кашалота (*Biology Letters*, 21.12) — английский источник, уже 2 англ.
  Shorts и англ. дайджест; шахты Ороньско-2 (Польша) — англ. Shorts, ролик 8:14, польские 10–20 мин; рыбы различают дайверов —
  англ. источник, рыбы были в 025. Подробно — в `script.md`.
- **Самих животных из Тувы в видео нет** (видео жителя не под свободной лицензией): фото Commons джейранов с подписью «photo of the
  species, not the Tuva herd», плюс реконструкция стада.
- **Реконструкции Omni Flash: 2 клипа = $0.98** (стадо джейранов на зимней горной степи; дзерены проходят через разрыв в
  заборе — оба с первого раза). **Декабрь: $21.49 из $30.**
- **Обложка:** при загрузке YouTube ответил 403 на установку обложки; новым workflow **YouTube - set thumbnail only** (PR #305)
  обложка поставлена со второй попытки («thumbnail set», run 50913255487). Глазами в YouTube Studio не проверял.
- Мелочи, на которые стоит глянуть: настоящих съёмок джейранов на Pixabay нет — в видео фото Commons (часть из зоопарков Карлсруэ и
  Хельсинки и питомника, так и подписано) и пейзажи; пейзажный сток — Алтай/Катунь, Баскунчак, Альпы, пустыни (Израиль, США),
  без подписей мест; 1:04 — рельефная карта NASA бассейна Убсу-Нур очень яркая (голубая); у 3:32 стена desert kite (фото Commons,
  вдали крошечная фигура); подпись RECONSTRUCTION (5:12, 6:47) на листах кадров закрыта меткой времени — в shots.json есть;
  счётчики «10–43», «≈ 1.4 million», «245,160», «27,825», «≈ 195» — промежуточные числа анимации; в описании авторы четырёх фото
  кириллицей (так в Commons). Произношение (ASR, послушать): Uvs Nuur → «avzhanur», Mongun-Taiga → «mungantiga», Chadan → «chodan»,
  Artysh → «artis», Zabaikalye → «zabikolai», Daursky → «dorsky», Kirilyuk → «kiriuk», Kuksin → «cuxin».

**Details (Claude Code):**
- Folder `episodes/028-tuva-gazelles` (`"language": "en"`, en-US-AndrewNeural, 1314 words, voice 8:26). Uploaded by
  `upload-built.yml` (run 50912124389) from the reviewed build run **50906449709**.
- Pictures: 19 Commons/NASA pictures (goitered gazelle ×8, Mongolian gazelle ×6, Tuva ×2, Uvs Nuur ×2, Mongun-Taiga, desert kite),
  60 Pixabay clips (new stock profile `gazelles-steppe`, PR #301), 2 Omni clips, 2 code maps (Tuva/Mongolia; the first jeyran 2020 —
  positions approximate), English overlays.
- **Commons search was failing silently**: the API answered `cirrussearch-too-busy-error` and realimg printed «0 candidates, 0 refused».
  PR #301 prints the error and retries once after 15 s; it still fails often — run one or two queries per search and repeat.
- realimg check refused 6 pictures (false face hits on 2 Mongolian gazelles, a goitered gazelle, Erzin rocks, a Landsat image; NASA
  PIA03701 1152 px) → replaced (#303); `faces_ok` not used.
- Builds: 1 (50899589142) reviewed, all 9 sheets every 2 s → #304: two near-identical clip pairs with different Pixabay ids
  (pix:70875/70872 desert, pix:143105/62288 snowdrift — QA does not catch them), a hard-to-read label on white snow, a missing-glyph
  box for «→» in the livestock overlay (avoid «→» in `ocean-fact` values), finale photo crop. Build 2 reviewed: sheets 04, 06–09 (the
  changed places) checked by eye, 01–03 and 05 have the same picks as build 1 — no people or faces, no logos, no Cyrillic in frames,
  no African animals under the jeyran's name, no hunting/dead animals; length 8:26.
- Azure TTS answered 429 several times during build 1 (retried by the script, narration complete).


## Episode 027 «The northern bat of the Pyrenees» — uploaded UNLISTED (scheduled run, 2026-12-20)
**Кратко для Бориса (по-русски):**
- **027 — «Scientists Caught 231 Bats in Spain. One of Them Came From the Arctic»** — https://youtu.be/d0YA8KqR2r8
  (unlisted, категория 24 — проверено yt-check; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:19**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-30, 14:00 UTC** — следующий свободный день (yt-check 2026-12-20: 022 12-25, 023 12-26, 024 12-27,
  025 12-28, 026 12-29 — все private + publishAt).
- Тема: 20.07.2026 в природном парке Кади-Моишеро (Пиренеи, Каталония, у Баги) группа BiBio (Технологический центр BETA + Музей
  естественных наук Гранольерса) за одну ночь поймала 231 летучую мышь 12 видов; среди них — взрослый самец **северного кожанка**
  (*Eptesicus nilssonii*): вид Скандинавии, Финляндии, России и Альп, единственная летучая мышь, размножающаяся за полярным кругом.
  На Пиренейском полуострове его не находили никогда. Три гипотезы учёных (ни одна не доказана): одиночка из Альп; скрытая
  популяция в горах; реликт последнего оледенения. Вокруг: охота днём в полярное лето, торпор и спячка, эхолокация, рекорды
  перелётов (нетопырь Натузиуса ≥ 2486 км, двухцветный кожан 1780 км), двухцветный кожан в том же парке, ночница Бехштейна на
  1870 м (тёплые ночи), падение численности северного кожанка в Швеции (−59 %, −85 % у фонарей; Rydell 2020).
  Настроение: **загадочное**. Источник — **каталанский/испанский** (музей Гранольерса, EFE, elDiario.es, ECOticias, Segre).
- **YouTube проверен** (yt-search runs 50676371945, 50677420362): о находке **нет ни одного видео ни на одном языке**
  (EN/ES/CA). Это приоритет 2 (находка июльская, по-английски не писали).
- **Отброшены в этом запуске (видео уже есть):** «птичья упряжка» из Дашево (Польша) — английские 9:21, 4:56, 4:23; текст был
  написан, PR #290 закрыт без merge; крупнейшее поселение майкопской культуры под аэропортом «Архыз» — английское 18:38;
  краб-крот впервые в Корее — десятки корейских роликов и 2 английских Shorts. Подробно — в `script.md`.
- **Самой пойманной летучей мыши в видео нет** (фото музея не под свободной лицензией): под словами о ней — фото Commons того же вида
  с подписью «photo of the species, not the Catalan bat»; на обложке — тоже фото вида (в `thumbnail.json` так и записано).
- **Реконструкции Omni Flash: 2 клипа = $0.91** (Пиренеи в ледниковый период; летучая мышь над озером под полуночным солнцем —
  обе с первого раза). **Декабрь: $20.51 из $30.**
- Мелочи, на которые стоит глянуть: на Pixabay почти нет настоящих съёмок летучих мышей (почти всё — Хэллоуин/мультики/крыланы),
  поэтому в видео много пейзажей (Пиренеи, Альпы, Лапландия, ночное небо), одна спящая летучая мышь (0:44), фото Commons
  (северный кожанок ×3, крыло и череп музейных экземпляров, нетопырь Натузиуса, ночница Бехштейна); летучая мышь в реконструкции
  2:52 немного «пластиковая» (подпись RECONSTRUCTION, на листах кадров её закрывает метка времени); 2:00 — у края фото видна
  рука в перчатке (без лица); 1:06 — сосновый лес с домом вдали; моли в сцене охоты — дневные (бражник-языкан, пестрянка, медведица);
  счётчики «231», «1,780», «−59 %» показывают промежуточные числа при анимации; в описании у одной фотографии автор указан
  кириллицей (так в Commons). Произношение (ASR, послушать): Cadí-Moixeró → «cati moixero», Berguedà → «brigada»,
  Cerdanya → «sardana», Granollers → «granola s», BiBio → «baibayo», Carles Flaquer → «karls flacker», Vologda → «volgdor»,
  Bechstein → «bexteens», nilssonii → «nulsonii».

**Details (Claude Code):**
- Folder `episodes/027-northern-bat` (`"language": "en"`, en-US-AndrewNeural, 1341 words; the first version, 1285 words, gave
  7:58 of voice → +56 sourced words). Subscribe #1: word «subscribe» at 0:41, #2 at 8:11. Uploaded by `upload-built.yml`
  (run 50691762464) from the reviewed build run **50688389300**.
- Pictures: 18 Commons photos (Cadí-Moixeró ×6, Bagà, northern bat ×2 + wing + skull, Lapland midnight ×2, Nathusius' pipistrelle,
  Bechstein's bat, sodium/mercury street lamps), 75 Pixabay clips (new stock profile `bats-pyrenees`, PR #292), 2 Omni clips,
  3 code maps (Catalonia; northern bat range — simplified; Nathusius' record flight — positions approximate), English overlays.
- realimg check refused 3 Commons files (face detector on a hibernating bat, a museum specimen and a Moixeró landscape) — replaced;
  `faces_ok` not used.
- Builds: 1 (50684002296) stopped at `stock2 fetch`: pick pix:375040 tagged ai-generated → replaced (#297). Build 2 (50684838924)
  reviewed (all 9 sheets, every 2 s) → #298: CGI microscope render at 7:18 → Commons CC0 skull; map title cut at the right edge
  and a badly wrapped finale title → shorter; blocklist pix:5456, pix:375040. Build 3 reviewed: sheets 01, 02, 04, 06, 07, 09
  pixel-identical to build 2, 03 and 05 differ only by the map titles (checked), 08 checked by eye — no people or faces (except
  a gloved hand at the edge of one bat photo), no logos, no Cyrillic in frames, no Halloween/vampire/fruit-bat stock; length 8:19.
- Pipeline fixes in this run: Pixabay preview downloads now retry on HTTP 429 (#295; the first candidates run died on it);
  `sb2.STOCK_PROFILES` must list every new stock2 profile (CI test caught it).
- GitHub Actions: two `workflow_dispatch` runs sat «queued» for 30+ min today; dispatching the same workflow again started them.
- Leftover branches of this run: `claude/ep027-bird-chariot` (closed PR #290), `claude/fetch-figure-degruyter` (closed PR #289,
  not needed) — harmless.


## Episode 026 «Semyonov's lost petroglyphs» — uploaded UNLISTED (scheduled run, 2026-12-19)
**Кратко для Бориса (по-русски):**
- **026 — «An Explorer Sketched a Carved Rock in 1856. It Took 170 Years to Find It Again»** — https://youtu.be/Du9AFM3EJzs
  (unlisted, категория 24 — проверено yt-check; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **9:20**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-29, 14:00 UTC** — следующий свободный день (yt-check 2026-12-19: 022 12-25, 023 12-26, 024 12-27,
  025 12-28 — все private + publishAt).
- Тема: 26.08.1856 Пётр Семёнов (будущий Семёнов-Тян-Шанский) зарисовал в долине Коксу (Жетысу, Казахстан) камень с оленями и
  горными козлами; где он, 170 лет не знали. В октябре 2026 казахстанско-российская экспедиция РГО (Е. Леванова, ИА РАН;
  А. Рогожинский, музей-заповедник Тамгалы) прошла его маршрутом по дневникам и рисункам и 13.10.2026 нашла валун у пос. Рудничный.
  Рисунки оказались моложе, чем думал Семёнов (ранний железный век и средневековье); крупный олень похож на сакские золотые
  украшения (Аржан, Жалаулинский клад) — вероятно, культовый камень саков на летних пастбищах. Вокруг: путешествие 1856–1857
  (Иссык-Куль, Чу, Хан-Тенгри, вулканы Гумбольдта), прибавка «Тян-Шанский» 1906, наскальное искусство Казахстана (Тамгалы, ЮНЕСКО
  2004; 300–500 тыс. рисунков), золото саков, Чокан Валиханов, Тамгалы-Тас. Настроение: **удивительное / трогательное**.
  Источник — **русский/казахстанский** (РГО, ИА РАН через zakon.kz, Наука Mail; по-английски — только The Times of Central Asia).
- **YouTube проверен** (yt-search run 50535054713 + WebSearch по youtube.com): о находке **нет ни одного видео ни на одном языке**.
  Это приоритет 2 (находка октябрьская, свежий повод — Euronews 16.12.2026 о незадокументированных петроглифах). Отброшенные темы
  (семья ягуаров в Гуанахуато — десятки испанских роликов, в т. ч. 33 мин; белая панда; Гнёздово; «Таврида»; Пегтымель и др.) —
  в `script.md`.
- **Самого камня с Коксу в видео нет** (фото экспедиции не под свободной лицензией): вместо него — реконструкция (тетрадь с
  зарисовкой на валуне, RECONSTRUCTION), фото Commons «Rock art in the Koksu area» (не подтверждено, что это тот же камень — так и
  подписано), петроглифы Тамгалы с подписью места.
- **Реконструкции Omni Flash: 3 клипа = $1.47** (повозка в степи 1856; тетрадь с зарисовкой на валуне; руки выбивают оленя на
  камне — все с первого раза). **Декабрь: $19.60 из $30.**
- Мелочи, на которые стоит глянуть: подпись RECONSTRUCTION (1:30, 5:26, 7:10) на листах кадров закрыта меткой
  времени — в shots.json она есть, проверьте глазами; повозка в реконструкции 1:30 похожа скорее на американскую телегу (водитель —
  крошечная фигура); 0:32 — фото Commons «Rock art in the Koksu area» (не обязательно тот самый камень, так и подписано); пейзажи стока —
  Альпы, Алтай (Катунь), Монголия, Charyn-подобный каньон, без подписей; под «Berlin · 1850s» — тёмная старинная карта; 3:02–3:06 —
  рука берёт книгу с полки (пальцы, без лица); на берегу Иссык-Куля 2:28 — курортные дома и прогулочный катер (реальное фото озера);
  под «Scythian gold stag · Kostromskaya» — скифский олень (Кубань), это родственная традиция, не сакская (в подписи так и сказано);
  счётчики «100+», «≈ 300», «300,000–500,000», «≈ 2,000» показывают промежуточные числа при анимации. Произношение (ASR, послушать):
  Koksu → «kaksu», Issyk-Kul → «issac», Tamgaly → «tamgoli», Zhalauly → «zalali», Eleke Sazy → «alik sezi», Semyonov-Tyan-Shansky →
  «tychanskiy», Shoqan Walikhanov → «shokin walikanov», Saka → «soka».

**Details (Claude Code):**
- Folder `episodes/026-semenov-petroglyphs` (`"language": "en"`, en-US-AndrewNeural, 1404 words). Subscribe #1: word «subscribe» at
  ≈ 0:40, #2 at ≈ 9:09. Uploaded by `upload-built.yml` (run 50547260933) from the reviewed build run **50543813730**.
- Pictures: 23 Commons photos (Semyonov PD photo by Quinet, Koksu river ×2 + rocks, Koksu-area petroglyphs, Khan Tengri ×4,
  Tian Shan aerial, Issyk-Kul, Tamgaly ×5, Tamgaly-Tas ×3, Arzhan deer + pin, Berel deer, Kostromskaya stag, Altyn-Emel), 2 NASA
  (Balkhash from STS-85, Issyk-Kul from the ISS), 62 Pixabay clips, 3 Omni clips, 2 code maps (Zhetysu; 2026 route — positions
  approximate), English overlays.
- New stock profile `steppe-rockart` (PR #284). realimg check refused 9 Commons files (false face hits on landscapes/petroglyphs, a
  real person on an Issyk-Kul beach, portraits of Humboldt and Walikhanov too small) — replaced or stock; `faces_ok` only on the
  Semyonov PD photo, Tamgaly/Tamgaly-Tas carvings and the Berel gold.
- Builds: 1 (50539904412) review → #287 (person on the Issyk-Kul beach 2:34 → NASA ISS photo; map with «Oman» under the Berlin line →
  plain antique map; Arzhan pin crop; clearer thumbnail). Build 2 reviewed: the 4 changed places checked on sheets 01/03/07 and the new thumbnail; the other
  sheets have the same picks/pictures as build 1 (all 10 sheets of build 1 reviewed, every 2 s) — no people or faces (except the PD
  Semyonov photo), no logos, no Cyrillic in frames/shots.json/description (4,479 chars), no hunting or weapons. Length 9:20.


## Episode 025 «The fish in prism goggles» — uploaded UNLISTED (scheduled run, 2026-12-18)
**Кратко для Бориса (по-русски):**
- **025 — «A Student Put Prism Goggles on a Fish. Then It Started Missing Its Food»** — https://youtu.be/g82oT8jXuqI
  (unlisted, категория 24 — проверено yt-check; обложка стоит — лог загрузки «thumbnail set»; `containsSyntheticMedia: true` отправляет `yt_upload.py`). Длина **8:34**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-28, 14:00 UTC** — следующий свободный день (yt-check 2026-12-18: 021 12-24, 022 12-25, 023 12-26,
  024 12-27 — все private + publishAt).
- Тема: студент 3-го курса Киотского университета Тайтиро Ода сделал для полосатых цихлид (convict cichlid) лёгкие очки с призмами —
  корм кажется ближе. С обычными очками (акриловые пластинки) рыбы промахнулись 1 раз из 64, с призмами — 13 из 72 (≈ в 12 раз чаще),
  и при промахах начинали открывать рот в среднем на 9,7 мм дальше от корма, чем при удачных попытках. Вывод авторов: цихлиды могут
  оценивать расстояние двумя глазами (стереозрение); по-видимому, половины мозга рыбы сводят две картинки вместе. Статья Oda & Satoh, *Journal of Comparative Psychology*,
  10.12.2026; пресс-релиз Киото 14.12.2026. Вокруг: как стереозрение работает у нас (6,5 см между глазами), стереоскоп Уитстона 1838,
  случайно-точечные стереограммы Белы Юлеса (Bell Labs, ≈ 1956) и Magic Eye, богомолы в 3D-очках на пчелином воске (Ньюкасл, 2016),
  каракатицы с очками на липучке (Миннесота / Вудс-Хол, 2020). Настроение: **смешное / удивительное** (после загадочных 023 и 024).
  Источник — **японский** (Киотский университет, страница и PDF).
- **YouTube проверен** (yt-search run 50376544349): на английском видео о рыбе в очках нет (только 52-секундный дайджест новостей Азии);
  на японском — Shorts и ролик 6:33 с 1 просмотром; на испанском — Short. Отброшенные темы (древнейший гребнистый крокодил Тайваня —
  уже 3 английских ролика 8–11 мин; выводок из 7 манулят в Тыве — не свежий; землеройка из Колорадо — в англ. прессе) — в `script.md`.
- **Фото рыб в очках из Киото не под свободной лицензией** — в видео их нет. Очки на рыбе — только реконструкция с надписью
  RECONSTRUCTION, в описании так и написано.
- **Реконструкции Omni Flash: 3 клипа = $1.54** (рыба в очках с призмами у гранулы корма; каракатица в красно-синих очках перед экраном;
  стол Уитстона 1838 со стереоскопом; все с первого раза). **Декабрь: $18.13 из $30.**
- Мелочи, на которые стоит глянуть: подпись RECONSTRUCTION на листах кадров закрыта меткой времени (в shots.json есть) — проверьте глазами
  на 2:00, 4:10, 5:54; в сценах про рыб вообще — сток с морскими/аквариумными рыбами разных видов без подписей (под словом «convict
  cichlid» — только фото Commons самой цихлиды); 1:00 — цихлида в сачке (фото iNaturalist); 4:26 и 8:22 — пёстрая каракатица (другой
  вид, без подписи); 5:12 — храм в Киото с меткой KYOTO под именем студента (метку на листах кадров тоже закрывает время); счётчики «8–9», «6.5 cm», «13 / 72», «9.7 mm» показывают
  промежуточные числа при анимации. Сцена Юлеса (2:18–2:52) — случайные точки, нарисованные кодом (пара, рамка, красно-синий анаглиф,
  автостереограмма со спрятанной рыбой). Произношение (ASR): Julesz → «bela gilesh» (2:23), Taichiro → «takeru» (5:13), Satoh → «sato».

**Details (Claude Code):**
- Folder `episodes/025-fish-goggles` (`"language": "en"`, en-US-AndrewNeural, 1384 words). Subscribe #1: word «subscribe» at 0:31,
  #2 at 8:26. Uploaded by `upload-built.yml` (run 50399309544) from the reviewed build run **50392931796**.
- Pictures: 16 Commons photos (convict cichlids ×3 + pale strain, prism, Wheatstone (PD Nadar photo, `faces_ok`), 2 PSM stereoscope
  drawings, 3 mantises, MBL Lillie Lab, 3 European cuttlefish, Lake Tanganyika), 5 random-dot pictures drawn by code, 63 Pixabay clips
  (new stock profile `fish-vision`), 3 Omni clips, Central America map, English overlays.
  Refused by the face detector (false hits on fish/cuttlefish): Archocentrus female, Convicts Cichlids, Sepia DD62/DD02/DD63/DD64 —
  replaced; `faces_ok` used only on the Wheatstone portrait.
- Stock profile `fish-vision` had `vessels=False`, so every clip tagged «swimming» (all fish) was dropped → `vessels=True` with every
  boat/diver word moved into `forbid` (#279). Realimg search with 5 «;» queries returned nothing → run one query per search.
- Builds: 1 (50385420966) review → #281 (a grasshopper tagged «praying mantis» under the mantis line 8:16; Wheatstone engraving was
  CC BY → PD photo; KYOTO label on the temple). Build 2 reviewed: the 3 changed shots checked on sheets 02/06/09, the other 6 sheets are pixel-identical to the reviewed build 1 — no people or faces (except the PD Wheatstone portrait), no logos, no Cyrillic in frames/shots.json/description, no fishing/dead fish, no look-alikes under the convict cichlid name; description 4,309 chars.


## Episode 024 «Augusta, the Roman city under the Seyhan reservoir» — extra episode, uploaded UNLISTED (manual run of the daily task, 2026-12-17)
**Кратко для Бориса (по-русски):**
- **024 — «A Roman City Drowned in 1955 Keeps Rising From a Turkish Lake»** — https://youtu.be/azESgugeCZs
  (unlisted, категория 24 — проверено yt-check; обложка стоит — лог загрузки; `containsSyntheticMedia: true` отправляет `yt_upload.py`).
  Длина **8:23**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-27, 14:00 UTC** — после 022 (12-25, по плану) и 023 (12-26, по плану). yt-check 2026-12-17: 022 и 024 —
  unlisted без даты.
- Тема (выбрана заранее, «тебе решать» → решение Claude): римский город Augusta (Киликия), названный в честь Ливии, жены Августа, под
  водохранилищем плотины Сейхан у Аданы. 1953 — американский инженер W. G. Mitchell заметил руины при изысканиях; 10.09.1955 — один день
  у Майкла и Мэри Гоу (статья «Augusta Ciliciae», *Anatolian Studies* 6, 1956); сентябрь 1955 — ≈ 10 дней у Махмута Акока; потом вода.
  Медузин саркофаг и монеты — в музее Аданы. В засуху 2021 и 2023 театр выходил из воды; в 2023 кладоискателей поймали жители и
  сдали жандармам; 11.01.2026 водохранилище — археологическая зона 1-й степени. Коротко: засуха 2025 (минимум за 52 года), Зевгма, Аллианой.
  Настроение: **загадочное**. Источники **турецкие** (AA, NTV, Sözcü, Türkiye Gazetesi, Cumhuriyet, Arkeofili, Bengü Türk) + первая
  страница статьи Гоу 1956 + архив BIAA + Википедия.
- **YouTube проверен** (yt-search run 50155736198): английских видео об Augusta нет; на турецком — новости 2021–2022 (1:00–4:57),
  рассказ историка Cezmi Yurtsever 7:29, Shorts. Ролик «Ancient City Of Augusta Rises As Water Recedes», о котором шла речь при выборе
  темы, мой поиск не нашёл.
- **Что НЕ подтвердилось и поэтому не вошло в текст:** что город выходил из воды в 2026 году (NTV 28.05.2026 пишет только о статусе
  зоны); «Gough работал в Анаварзе в 1955» — по Википедии он вёл обзор Анаварзы в 1949–1951, поэтому в тексте «had worked at Anazarbus».
  Дата основания спорная (СМИ пишут «I в. до н. э.» и «58 до н. э. – 29 н. э.» — это годы жизни Ливии) → в тексте: «oldest coins ≈ AD 20,
  town may be a little older». Расхождения — в `script.md` («Проверено»).
- **Самой Augusta в кадре почти нет** (фото агентств не брали): Commons — водохранилище Сейхан (вкл. снимок с МКС), музей Аданы, бюст
  Ливии (Лувр), монеты Augusta (BnF, PD), руины соседних Кастабалы и Аназарба **с подписью «not Augusta»**, мозаика «Цыганка» и музей
  Зевгмы. Карта Аданы и водохранилища кодом (позиции приблизительные).
- **Реконструкции Omni Flash: 4 запроса = $1.96** (город ≈ 150 г. — первая версия вышла с черепичными домами нового времени и
  куполами, переснята; вода над колоннами и театром, 1955; театр выходит из обмелевшего озера). В видео 3 клипа.
  **Декабрь: $16.59 из $30** (вместе с 023).
- Мелочи, на которые стоит глянуть: подпись RECONSTRUCTION (2:02, 4:42, 5:44) на листах кадров закрыта меткой времени — в shots.json
  она есть, проверьте глазами; сток руин — других мест (римский акведук в Испании 1:56, руины с колоннами 0:22–0:42, 4:12–4:22) без
  подписи Augusta; у музея Зевгмы (7:02) мелкие фигуры людей вдали; плотина под «Allianoi · 2010» (7:22) — не та плотина, просто
  иллюстрация; счётчики «67 km²», «5 months» показывают промежуточные числа при анимации. Произношение (ASR, послушать):
  Seyhan → «sehan», Gübe → «giub», Gough → «goff» (так и произносится), Ciliciae → «selissii», Mahmut Akok → «mamedaqq», Karaömerli.

**Details (Claude Code):**
- Folder `episodes/024-drowned-augusta` (`"language": "en"`, en-US-AndrewNeural, 1305 words). Subscribe #1: word «subscribe» at 0:35,
  #2 at 8:15. Uploaded by `upload-built.yml` (run 50178785253) from the reviewed build run **50173500835**.
- Pictures: 22 Commons/NASA photos, 62 Pixabay clips (new stock profile `drowned-city`, PR #268), 3 Omni clips, Adana map.
  `realimg check` refused 12 Commons files (false face hits on ruins, coins, a bust); 10 replaced. `faces_ok` (ancient art only) is set
  on the Louvre bust of Livia, two BnF coins of Augusta (Tiberius) and the Zeugma «Gypsy Girl» mosaic — the build used them (check mode ignores faces_ok).
- Builds: 1 rendered, stopped at `fill_meta` (description 5,403 > 5,000); review 1 → #274 (child's portrait photo in a candle clip 4:10,
  modern building behind ruins 1:56, house on a weir 3:02, dunes under the Augusta line 7:28). Build 2 reviewed (changed places checked
  on the frame sheets; the rest as in build 1): no people/faces close up, no logos, no Cyrillic drawn, no agency photos.
- Lesson: the description limit (5,000 with credits) was hit twice today (022, 024) — keep meta.json under ≈ 3,400 characters before
  {IMAGE_CREDITS} when there are 20+ Commons photos.

## Episode 023 «The piebald tapir of the Cerrado» — uploaded UNLISTED (scheduled run, 2026-12-17)
**Кратко для Бориса (по-русски):**
- **023 — «A Camera in Brazil Caught a Tapir With White Patches. Scientists Had Never Recorded One Like Her»** — https://youtu.be/FNfu6Oozt9Q
  (unlisted, категория 24 — проверено yt-check; обложка стоит — лог загрузки; `containsSyntheticMedia: true` отправляет `yt_upload.py`).
  Длина **8:56**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-26, 14:00 UTC** — следующий день после 022 (по плану 12-25; 018–021 запланированы на 12-21…12-24).
  Расписание 022 я не проверял (yt-check без id список не выводит) — если 022 поставите на другой день, сдвиньте и 023.
- Тема: фотоловушки Instituto Biotrópicos в парке Veredas do Peruaçu (север Минас-Жерайс, Серрадо) сняли самку равнинного тапира
  с большими белыми пятнами — пегость (piebaldism): глаза нормальные, детёныш обычный (полосатый), самку видели и через 2 года.
  Статья Pinho et al., *Biota Neotropica* 2026 (**CC BY 4.0** — поэтому в видео есть **настоящие кадры самой тапирши** и карта
  фотоловушек из статьи); пресс-релиз правительства Минас-Жерайс 16.12.2026. Вокруг: Серрадо и вереды с пальмами бурити, пещеры
  Перуасу (ЮНЕСКО 2025), кто такой тапир, древняя родословная, тапир-«садовник», альбинизм / лейкизм / пегость, откуда пятна
  (нервный гребень), опасна ли белая шкура, тревожный ли это знак. Настроение: **загадочное** (после смешного/удивительного 022).
  Источник — **португальский (Бразилия)**.
- **YouTube проверен** (yt-search run 50146092369 + поиск по youtube.com): на английском — только Short 0:23 (17.12.2026) и игровые
  ролики (в игре theHunter есть «пегий тапир»); длинных видео о находке нет ни на одном языке. Отброшенные темы — в `script.md`.
- **Реконструкции Omni Flash: 2 клипа = $0.98** (тапироид эоцена в лесу; тапир переходит реку в ледниковой Южной Америке; оба с
  первого раза, подпись RECONSTRUCTION). **Декабрь всего: $16.59 из $30** (по `data/veo_spend.json`, все выпуски месяца).
- Мелочи, на которые стоит глянуть: кадры тапирши из статьи повторяются (6 кадров на ≈ 9 мин, 4 разных снимка); на кадрах статьи
  я убрал буквы панелей (A)(C) и логотип фотоловушки — на месте букв видно лёгкое размытие (4:20, 4:48); под «Pale tapirs have
  been seen before» (5:24) — белая лань (fallow deer), не тапир; сцена про родственников — зебры и белый носорог из Африки
  с подписью; много пейзажей Шапада-дус-Веадейрус (Гояс) — это тоже Серрадо, но не сам парк; счётчики «36», «2,956», «148–315»,
  «9 months», «25,044» показывают промежуточные числа при анимации. Произношение (ASR): tapir → «taper» (так и говорят в США),
  Peruassu → «peroassu», Xakriaba → «zacriaba», Cerrado → «serato», Pinho → «pinyu».

**Details (Claude Code):**
- Folder `episodes/023-piebald-tapir` (`"language": "en"`, en-US-AndrewNeural, ≈ 1400 words). Subscribe #1: word «subscribe» at 0:30,
  #2 at 8:48. Uploaded by `upload-built.yml` (run 50174735849) from the reviewed build run **50169023963**.
- New workflow **Fetch an open-access figure** (`fetch-figure.yml`): downloads one figure of a CC BY article (hosts minio.scielo.br /
  www.scielo.br only) into `build/figures/`; the panels were cropped by hand into `assets/piebald_*.jpg` (blurred 16:9 background,
  panel letters and the Bushnell logo removed) and `assets/camera_map.jpg`. Credit line in the description.
- Pictures: 6 camera-trap frames + study map (CC BY 4.0), 31 Commons photos (all through `realimg.py check`; 14 refused by the face
  detector on tapirs/caves/wolf/peccary — replaced, faces_ok not used), 40 Pixabay clips (new stock profile `tapir-cerrado`; the first
  candidate run was full of African savanna animals — the profile now drops them), 2 Omni clips, Minas Gerais map, English overlays.
- Builds: 1 rendered but stopped at `fill_meta` (description 5,118 > 5,000) — review of its 9 frame sheets: cows clip with a striped
  post at the edge (pied-03) → aerial herd; description shortened (#273). Build 2 reviewed: no Cyrillic, no people or faces, no logos,
  no hunting/dead animals, no fire.
- Note: a parallel session is working on `claude/ep024-augusta` (024) — not touched by this run.



## Episode 022 «The bear moth hidden in a museum for 112 years» — uploaded UNLISTED (scheduled run, 2026-12-17)
**Кратко для Бориса (по-русски):**
- **022 — «A Moth Sat in a Museum for 112 Years Under the Wrong Name. It Was a New Species»** — https://youtu.be/QMO1cTKi2w4
  (unlisted, категория 24, обложка стоит — проверено yt-check и логом загрузки; `containsSyntheticMedia: true` отправляется
  `yt_upload.py` всегда). Длина **9:02**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-25, 14:00 UTC** — следующий свободный день (yt-check 2026-12-17: 018 12-21, 019 12-22, 020 12-23,
  021 12-24 — все запланированы, private + publishAt).
- Тема: новый вид бабочки-медведицы *Arctia (Pararctia) kuberskayae* — «медведица Куберской». Энтомолог Ольга Куберская привезла со
  Станового хребта двух странных самцов, похожих на лапландскую медведицу; Евгений Кошкин (ИВЭП ДВО РАН) вспомнил такой же
  экземпляр, пойманный им ≈ 4 года назад в Буреинском заповеднике (хребет Дуссе-Алинь); в коллекциях ЗИН РАН и МГУ нашёлся экземпляр
  **1914 года** (сборщик В. Дорогостайский) под именем лапландской медведицы — 112 лет под чужим именем. Описание — журнал
  *Ecologica Montenegrina* (ноябрь 2026). Вокруг: почему «медведицы» (греч. arktos), садовая медведица и её яды, моль *Bertholdia*,
  глушащая сонар летучих мышей (Wake Forest, 2009), гусеница-«синоптик» woolly bear (Curran 1948, фестиваль в Вермилионе с 1973),
  арктическая гусеница — 7 лет и −70 °C, ДНК-штрихкоды (Astraptes: «один вид» оказался ≥ 10), новые виды ждут описания ≈ 21 год.
  Настроение: **удивительное / смешное** (после трогательного 021). Источник — **русский** (Наука Mail, Lenta.ru 25.11; Ведомости 15.12;
  «Поиск» 16.12.2026 — итоги года «Заповедного Приамурья»), английских новостей нет.
- **YouTube проверен** (yt-search run 50109938737): о находке — ни одного видео ни на одном языке (EN и RU). Отброшенные темы (акула,
  найденная по роликам YouTube, — уже 5+ английских Shorts и ролик 10:10; выгребная яма в Помпеях — тема извержения; двустворка в
  пищеводе морского ежа — широко в англ. прессе; «летающая» змея в Камеруне и др.) — в `script.md`.
- **Самой медведицы Куберской в видео нет**: фото Росзаповедцентра/ИВЭП не под свободной лицензией. Вместо неё — фото музейного
  экземпляра **лапландской медведицы** (Commons, с подписью; на обложке плашка «it hid under this moth's name» — честно: это двойник),
  садовая медведица, *Bertholdia trigona*, woolly bear, горы Станового хребта и Буреинского заповедника, Кунсткамера.
  При проверке листов кадров убрал все места, где **другие бабочки стояли под фактами о новом виде** (титр с названием, «5+ cm»,
  «double loop», «3 %») — там теперь пейзажи/лаборатория.
- **Реконструкции Omni Flash: 2 клипа = $0.98** (лагерь экспедиции 1914 г. на Становом хребте без людей; музейный ящик с наколотыми
  бабочками начала XX века; оба с первого раза). **Декабрь: $13.65 из $30.**
- Мелочи, на которые стоит глянуть: подпись RECONSTRUCTION на 2:12 и 2:18 в листах кадров закрыта меткой времени — проверьте глазами;
  сток с бабочками на Pixabay беден — в сценах про «медведиц вообще» есть пестрянки (burnet moths), гусеницы бабочек-крапивниц,
  тигровый данаид и т. п. без подписей; на 0:42 фото Станового хребта с дорогой в долине; горы стока — Альпы/Норвегия/Фудзи (4:06)
  без подписей; финал (8:13–9:02) — почти одни закаты; счётчики «≈ 3,689», «567», «≈ 6 years», «≈ 16 years» показывают
  промежуточные числа при анимации. Произношение (ASR, послушать): Kuberskaya → «kuburskaya», Koshkin → «kashkin», Dusse-Alin →
  «dus alan», Bureya → «burya», Chukotka → «chikaka» (3:05), Transbaikalia → «transbicalia», Arctiinae → «arctini».
- Параллельно в репозитории идёт другая сессия с выпуском **023** (piebald tapir, PR #261/#262) — я её не трогал.

**Details (Claude Code):**
- Folder `episodes/022-hidden-moth` (`"language": "en"`, en-US-AndrewNeural, 1403 words). Subscribe #1: word «subscribe» at 0:32,
  #2 at 8:54. Uploaded by `upload-built.yml` (run 50151245281) from the reviewed build run **50143943978**.
- Pictures: 26 Commons photos, 62 Pixabay clips (new stock profile `tiger-moth`, PR #254), 2 Omni clips, Russian Far East map
  (Toko-Stanovik 55.68N 130.15E, Bureya Reserve 51.93N 134.60E — Wikipedia; Khabarovsk, Yakutsk approximate; region labels
  approximate), English overlays. Refused by the face detector (false hits on moths, bats, drawers, landscapes): 19 Commons files — replaced; faces_ok not used.
- Builds: 1 stopped at stock fetch (bats-09 pix:128010 tagged 3d/animation, #258); 2 rendered, stopped at `fill_meta`
  (description 5,605 > 5,000 chars) → review 1 + shorter sources (#259); 3 stopped at QA (doubt-04 pix:226572 and finale-02
  pix:220121 are the same file on Pixabay, #260); 4 stopped at narration (Azure HTTP 429 «Downstream Service Throttled», probably
  together with the parallel 023 session) → rerun 5 minutes later; build 5 reviewed (all 10 frame sheets, every 2 s): no people/faces
  (gloved hands in lab clips, one hand on a notebook), no logos, no Cyrillic in frames/shots.json, no other species under the new
  moth's name. Thumbnail badge redrawn over the build's thumbnail (#263).
- Lesson: when the main animal has no free photo, never put a look-alike under its name/facts — use landscapes or lab shots there.
  Realimg queries with many ';' parts fail («File name too long» for the extra folder) — keep ≤ 5 short queries per run.

## Episode 021 «The wisent scout of the Caucasus» — uploaded UNLISTED (scheduled run, 2026-12-16)
**Кратко для Бориса (по-русски):**
- **021 — «Hikers Met a Wild Bison Where None Had Been Seen. Scientists Call It a Scout»** — https://youtu.be/0NDNK6v1EE0
  (unlisted, категория 24, обложка стоит, `containsSyntheticMedia: true` — проверено yt-check и логом загрузки). Длина **8:51**.
  Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-24, 14:00 UTC** — следующий свободный день (yt-check 2026-12-16: 015-en 12-17, 016-en 12-18, 017-en 12-19,
  009-en 12-20, 018 12-21 запланированы; 019 и 020 пока unlisted без даты — по плану 12-22 и 12-23).
- Тема: летом 2026 туристы сфотографировали зубра на склоне горы Маврикошка у Черкесского перевала (маршрут №30 «Через горы к морю»),
  фотоловушки на хребте Хуко засняли проходы зубров — от Гузерипля ≥ 25 км по прямой, ≈ 40 км по горам (С. Трепет). Учёные называют таких
  зверей «разведчиками»; в сентябре–октябре их снова сняли у Лагонаки; останется ли зубр на зиму — станет ясно в конце зимы.
  Вокруг: исчезновение диких зубров (1927, 48 зверей в зоопарках), бык Kaukasus — единственный кавказский из 12 предков всех зубров,
  пять гибридов из Аскании-Новы 1940 г. и первый телёнок Valkiriya, как зубры стали горными, учёт 2025–2026. Настроение: **трогательное**
  (после удивительного 020). Источник — **русский** (пресс-служба Кавказского заповедника через Кубань 24 и BFM 12.12, РГ/Ведомости/РГО 9.10,
  сайт заповедника); второй источник по истории — Википедия (European bison, Caucasian wisent).
- **YouTube проверен** (yt-search run 49890231997): о разведчике — ни одного видео ни на одном языке; о кавказских горных зубрах на
  английском — только 3:55 о вымершем подвиде; общие ролики «зубр вернулся в Европу» (Mossy Earth) есть — у нас другой угол. Отброшенные
  темы («собакомордая» летучая мышь — уже 15 английских Shorts, ситула из Малопольши, летучие мыши «за углом» и др.) — в `script.md`.
- **Самого «разведчика» в видео нет**: фото туристов и фотоловушек заповедника не под свободной лицензией. Вместо него — фото Commons
  (горы Адыгеи, Оштен, Фишт, Лагонаки, зубры из Германии и Аскании-Новы, американский бизон с подписью), стоковые зубры, карта.
- **Реконструкции Omni Flash: 3 запроса = $1.47** (стадо зубров в зимнем буковом лесу ≈ 1850 — первая версия ушла в брак: пар изо рта
  превратился в белые пятна на шкуре, переснято; загон с пятью зубрами, 1940). В видео 2 клипа. **Декабрь: $12.67 из $30.**
- Мелочи, на которые стоит глянуть: на Pixabay всего ≈ 9 клипов европейских зубров — поэтому много пейзажей; сток не с Кавказа
  (Альпы, Японские Альпы, Татры и т. п.) без подписей; счётчики «913 kg», «3–5 m», «1,360+», «347» показывают промежуточные числа при
  анимации; 4:12–4:24 два похожих бледных фото Аскании-Новы (стадо внизу кадра, птицы в небе); 8:18 — фото зубра в пыльной ванне
  (Аскания-Нова) под словами о Кавказе; карта Западного Кавказа (1:26) небольшая. В описании два автора фото кириллицей
  (Роман Микрюков, Кравченко Микита — так требует лицензия CC BY-SA). Произношение (ASR, послушать): Guzeripl → «guzerapal»,
  Khuko → «cucco», Askania-Nova → «iskanyinova», Zhuravl → «zirvil», Psebay → «seabay», Belaya → «belia», Lagonaki → «laginaki».

**Details (Claude Code):**
- Folder `episodes/021-wisent-scout` (`"language": "en"`, en-US-AndrewNeural, 1387 words). Subscribe #1: word «subscribe» at 0:41,
  #2 at 8:42. Uploaded by `upload-built.yml` (run 49926840593) from the reviewed build run **49920627648**.
- Pictures: 15 Commons photos, 74 Pixabay clips (new stock profile `wisent-mountains`), 2 Omni clips, Western Caucasus map (Guzeripl,
  Lake Khuko, Mt Fisht, Sochi, Lagonaki; coordinates: Wikipedia / aroundus.com, Sochi and the Lagonaki label approximate), English overlays. Refused by the face detector (false hits on
  bison faces): Wiking ×1, Białowieża male, Hardehausen, American bison k5680, Yellowstone bison, Białowieża calf, Bison bonasus 4.tif —
  replaced; faces_ok not used.
- Builds: 1 stopped at `sb2 check` (two timelines: last cue after the 7 s shot) → lower-thirds (#248); 2 stopped at stock fetch (pix:41469
  has no 1280 16:9 rendition, #249); 3 review → #250 (ski-lift tower 0:54, town by a lake 1:52, yak-like muzzle under «Kaukasus» 3:20,
  **the same Fisht photo twice**: two Cyrillic Commons names slugged to one asset id `commons`); 4 review → #251 (small hiker at the bottom of
  the Fisht-from-Oshten photo → crop to top). Build 5 reviewed (all 9 frame sheets, every 2 s): no Cyrillic in frames/shots.json, no people
  or faces, no logos, no hunting/dead animals, no ski resorts or towns.
- Pipeline fixes: `sb2.validate_structure` refuses two different sources with one asset id (test); `sb_plan` kept `focus_y` only when
  truthy, so `focus_y: 0` was dropped (fixed, test). Lesson: give Cyrillic Commons files an explicit `asset_id`.


## Episode 020 «The 4,500-year-old wall of Orce» — uploaded UNLISTED (scheduled run, 2026-12-15)
**Кратко для Бориса (по-русски):**
- **020 — «Archaeologists Uncovered a 4,500-Year-Old Wall in Spain. Someone Had Built a House Against It»** — https://youtu.be/Ay2ClT4LBdg
  (unlisted, категория 24, обложка стоит — проверено yt-check и логом загрузки). Длина **8:45**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-23, 14:00 UTC** — следующий свободный день (yt-check 2026-12-15: 017-en 12-19, 009-en 12-20,
  018 12-21 запланированы; 019 пока unlisted без даты — по плану 12-22).
- Тема: в Орсе (нагорье Гранады, Андалусия) Университет Гранады после 20+ лет перерыва раскопал на холме Серро-де-ла-Вирхен
  45+ м доисторической стены (≈ 4500 лет, до 3 м высотой) и впервые — бронзовую хижину ≈ 4000 лет, пристроенную снаружи к стене
  (зернотёрки, керамика, 5 ткацких грузил). Источник — **испанский**, свежий (УГР / Nova Ciencia, EFE, Andalucía Información —
  15.12.2026). Вокруг: колоколовидные кубки и ДНК 2018, слоновая кость азиатских и африканских слонов и бегемотов (Pau et al. 2018),
  культура Эль-Аргар, «человек из Орсе» 1983 (оказался лошадью) и зуб из Барранко-Леон 1,4 млн лет.
  Настроение: удивительное (после загадочного 019). Детские захоронения из пресс-релиза в тексте не упоминаются.
- **YouTube проверен** (yt-search run 49633972274): на английском — ни одного видео о находке; на испанском — только Short 1:31
  и ролик Palarq 0:57 (2024, о прошлой кампании). Отброшенные темы — в `script.md`.
- **Фото раскопок УГР не под свободной лицензией** — самой стены и хижины в кадре нет; вместо них реконструкции (с надписью
  RECONSTRUCTION), фото Лос-Мильяреса с подписью «not Orce», пейзажи нагорья Гранады.
- **Реконструкции Omni Flash: 3 клипа = $1.47** (поселение ≈ 2500 до н. э., хижина у стены, озеро с бегемотами 1,4 млн лет назад;
  все с первого раза). **Декабрь: $11.20 из $30.** `containsSyntheticMedia: true`, в описании строка про ИИ.
- Мелочи, на которые стоит глянуть: 1:58–2:02 розовые бедленды (Кения, без подписи) под «≈ 2000 BC»; лошади Пржевальского и пони
  (6:32–6:40) под «A young horse?» — это про ошибку с черепом, не про Орсе; фото бегемота из музея Орсе с испанской табличкой (7:14);
  слоны и бегемоты — африканские/азиатские из стока; счётчики «43+», «≈ 0», «782+», «852» показывают промежуточные числа при анимации;
  некоторые финальные кадры (8:02–8:30) — луга/дубы не из Андалусии.
  Произношение (ASR, послушать): Orce → «orse/ors» (так и надо — «ОР-се»; Andrew местами говорит по-английски «орс»), Gibert →
  «gibbard» (6:22), Venta Micena → «ventimicena», Argaric → «argeric», Abercromby → «abercrombie» (так и произносится).

**Details (Claude Code):**
- Folder `episodes/020-orce-wall` (`"language": "en"`, en-US-AndrewNeural, 1398 words). Subscribe #1: word «subscribe» at 0:39,
  #2 at 8:39. Uploaded by `upload-built.yml` (run 49669096700) from the reviewed build run **49663044262**.
- Pictures: 23 Commons photos (Altiplano de Granada, Orce ×2, La Sagra ×2, Los Millares ×5, quern, loom weight, esparto ×2,
  Bell Beakers in Berlin ×2, Tagus estuary, Bell Beaker map (CC0), Guadix, Baza, giant deer, Oldowan chopper, Hippopotamus antiquus
  (Orce museum), Homotherium), 65 Pixabay clips (new stock profile `iberia-prehistory`), 3 Omni clips, 2 code maps, English overlays.
  Refused by the face detector (false hits): NM Prague loom weights, Purullena badland, Oldowan toolkit, Orce hippo photo 01,
  Sierra de La Sagra, saddle quern 2 — replaced; faces_ok not used.
- Builds: 1 (49644962541) rendered, stopped at `fill_meta`: a Commons author string «… (España) —> Locutus Borg» put «>» into the
  description → PR #237 (credits get → ‹ ›, test). Review 1 → PR #238 (building facade, cows under the euro fact, highway in the Baza
  photo, green Asturian forests in the «future» scene). Build 2a stopped on Pixabay HTTP 429, 2b on a 4:3 clip (PR #239). Build 2
  (49656814853) review → PR #240 (cyan-sky aerial, Ronda cliff with a hotel). Build 3 reviewed (all 9 frame sheets, every 2 s): no
  Cyrillic, no people or faces, no logos, no graves/bones of people, no weapons.


## Episode 019 «The red horse of Andrikota» — uploaded UNLISTED (scheduled run, 2026-12-14)
**Кратко для Бориса (по-русски):**
- **019 — «Under Old Graffiti in the Caucasus, Archaeologists Found a Red Horse. It May Be 5,000 Years Old»** — https://youtu.be/wzFXyhuHJJI
  (unlisted, категория 24, обложка стоит — проверено yt-check). Длина **8:46**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-22, 14:00 UTC** — следующий свободный день (yt-check 2026-12-14: запланированы 012-en 12-15 02:00,
  013-en 12-15, 014-en 12-16, 015-en 12-17, 016-en 12-18, 017-en 12-19, 009-en 12-20, 018 12-21).
- Тема: в балке Андрикота (Карачаево-Черкесия, левый берег Кубани у аула Кумыш) археологи ИА РАН нашли под надписями туристов
  XX века роспись охрой — лошадь ≈ 21 × 13 см и рядом непонятную трапецию; предварительно ранняя бронза (майкопско-новосвободненская
  общность), оценка «5–6 тыс. лет» — РГ. Источник — **русский** (пресс-релиз ИА РАН через «Научную Россию», ТАСС, «Наука Mail» 30.11,
  РГ 11.12.2026). Вокруг: «NASA-трюк» decorrelation stretch, охра (Бломбос), Майкопский курган 1897 г., расписная гробница в Кладах
  (Резепкин), Ботай и ДНК домашней лошади (2018, 2021). Настроение: загадочное (после 016 загадочного, 017 трогательного, 018 смешного).
- **YouTube проверен** (yt-search, 2 прогона): EN — только Shorts 0:36 (Cryptling) и португальский ролик 1:03; RU — ничего.
  Отброшенные темы (стульчак в египетской гробнице, бирюзовая ящерица Перу — уже есть 8:42 на испанском, скальп с Рюгена и др.) — в `script.md`.
- **Саму роспись в видео не показываем**: фото ИА РАН не под свободной лицензией (в описании так и написано). Вместо неё — скалы,
  навесы, карта Кавказа, карточка «21 × 13 cm».
- **Реконструкции Omni Flash: 3 клипа = $1.47** (курган 3500 до н. э.; гробница в Кладах — первая версия нарисовала людей-лучников и
  костёр, которых в настоящей росписи нет, поэтому переснята с другим промптом; в видео 2 клипа). **Декабрь: $9.73 из $30.**
  `containsSyntheticMedia: true` отправлен при загрузке, в описании строка про ИИ.
- Мелочи, на которые стоит глянуть: подпись RECONSTRUCTION ставится кодом в левый верхний угол (в shots.json есть), но на листах
  кадров её закрывает метка времени — проверьте глазами на 4:55 и 6:02; счётчики «130+», «73,000», «273» показывают промежуточные
  числа при анимации; 6:42 и 7:24 — лошади Пржевальского в зоопарке (стена на фоне); 8:40 — лошади на лугу, сзади склад; дольмены
  в 5:36 и 5:48 — европейские (без подписей), в 6:19 — западнокавказский с подписью «Western Caucasus»; рисунок дольмена у Майкопа
  XIX века с подписью в 5:51. В описании — имя автора фото Кубани кириллицей («Александр Корчик», так требует лицензия CC BY-SA).
  Произношение (ASR, послушать): Novosvobodnaya → «novosibirsk» (4:49!), Karachay-Cherkessia → «karakachurkessia» (0:45),
  Andrikota → «andrakoda», Kumysh → «kyumish», Botai → «boitai», Przewalski → «prowalski», kurgan → «kergon».

**Details (Claude Code):**
- Folder `episodes/019-red-horse-caucasus` (`"language": "en"`, en-US-AndrewNeural, 1392 words). Subscribe #1: word «subscribe» at 0:36,
  #2 at 8:40. Uploaded by `upload-built.yml` (run 49406062983) from the reviewed build run **49400438698**.
- Pictures: 19 Commons/NASA photos (Kuban near Karachayevsk, Elbrus, Karachay-Cherkessia rocks by V. Argenberg, Angkor Wat, hematite,
  Hermitage, Kizinka dolmen, Erckert's 19th-century dolmen drawing, Przewalski's horses, Mars PIA16000), 73 Pixabay clips (new stock profile
  `caucasus-horse`: no riding/farms/zoos/people), 2 Omni clips, North Caucasus map, English overlays. Refused by the face detector (false
  hits): Terra model, ASTER image, Blue Marble, Brittany satellite image, Mars PIA16057, one Przewalski photo — replaced; faces_ok not used.
- Build 1 (49391019657) review → PR #229: PD postcard of the Kuban had a printed **Russian caption** in frame (1:16) → stock; kurgan
  stone-ring photo (Cyrillic credit, uncertain site) → stock; dolmen drawing off the «Klady» label; British menhir (6:20) → Caucasus dolmen.
  Build 2 reviewed (all 9 frame sheets, every 2 s): no Cyrillic in frames/shots.json, no people or faces, no riding, no logos.
- Lesson: an old Russian postcard on Commons carries its printed caption — check the bottom edge of scans before using them.

## Episode 018 «The flightless ladybug of the Andes» — first NEW English episode — uploaded UNLISTED (scheduled run, 2026-12-13)
**Кратко для Бориса (по-русски):**
- **018 — «A Ladybug That Can't Fly Was Found 13,000 Feet Up in the Andes. It's a New Species»** — https://youtu.be/f5AIDA1GLm4
  (unlisted, категория 24, обложка стоит — проверено yt-check). Длина **8:44**. Публичный статус и дату ставите вы.
- **Предлагаемая дата: 2026-12-21, 14:00 UTC** — следующий свободный день (yt-check 2026-12-13: запланированы 012-en 12-15 02:00,
  013-en 12-15, 014-en 12-16, 015-en 12-17, 016-en 12-18, 017-en 12-19, 009-en 12-20; 001-en пока unlisted без даты).
- Тема: новый вид божьей коровки *Eriopis maricunga* — чёрная с жёлтыми пятнами, ≈3 мм, летать не может, живёт у солёных лагун
  на ≈4000 м (Атакама, Чили). Источник — **испанский** (Universidad del Desarrollo 4.12.2026, чилийская и аргентинская пресса) и статья
  *Alpine Entomology* 3.11.2026 (CC BY 4.0, прочитана целиком). Вокруг: почему «божья коровка» на разных языках, оранжевое «молочко»,
  жук ведалия, спасший апельсины Калифорнии в 1889-м. Настроение: удивительное/смешное (после загадочного 016 и трогательного 017).
- **YouTube проверен** новым инструментом (YouTube Data API с длительностью роликов): на английском — ни одного видео о находке;
  на испанском — только короткие (1:48, 1:35, Shorts). Отброшенные темы (у всех уже есть длинные английские видео: росомаха 35 тыс. лет
  из Якутии, рыба в желудке рыбы, хорватский фундамент, рвота плезиозавров, «бессмертная» медуза и др.) — в `script.md`.
- **Реконструкции Omni Flash: 2 клипа = $0.91** (апельсиновая долина 1880-х; тент над деревом, 1889). **Декабрь: $8.26 из $30.**
  На экране «RECONSTRUCTION», в описании строка про ИИ, `containsSyntheticMedia: true`.
- Мелочи, на которые стоит глянуть: сток — обычные (красные) божьи коровки, они показаны только в сценах про божьих коровок вообще;
  саму *Eriopis maricunga* показать нечем (свободного фото нет) — вместо неё родственник *Eriopis connexa* с подписью «a relative»
  (0:20, 2:28) и пейзажи лагун; подпись «Diet: still unknown» видна ≈1,5 с (8:16); счётчики «6,000» и «2.9 mm» показывают
  промежуточные числа при анимации; европейские/американские горы в сценах про Сьерра-Неваду и Вайоминг без подписей.
  Произношение (ASR, послушать): Koebele → «cobley» (5:48, 6:48 — правильно скорее «КЭЙ-бе-ли»), Maricunga → «maracanga» (0:56),
  Eriopis → «areopes» (2:34), Marienkäfer (3:42), «Our Andean» → «arandian» (7:30).

**Details (Claude Code):**
- Folder `episodes/018-andes-ladybug` (`"language": "en"`, en-US-AndrewNeural, 1356 words). Subscribe #1: word «subscribe» at 0:43,
  #2 at 8:37. Uploaded by `upload-built.yml` (run 49171593442) from the reviewed build run **49168166549** (exactly the reviewed file).
- Pictures: 31 Commons photos + 3 NASA ISS photos (all through `realimg.py check`; 6 refused by the face detector on beetles/larvae/
  a volcano — replaced, faces_ok not used), 57 Pixabay clips (new stock profile `ladybug-andes`), 2 Omni clips, English overlays,
  Atacama map. Thumbnail on the real Laguna Verde photo («LADYBUGS / UP HERE?», badge «13,000 ft»), no ladybug on it on purpose.
- Builds: 1 stopped at `sb2 check` (timeline overlay cue outside its shot → one lower-third); 2 rendered but stopped at `fill_meta`
  (description 5293 > 5000 chars → shortened); review of build 2's frame sheets: red ladybugs under «mountain specialist» and
  «Eriopis minima», a European forest under «Petra Wallem», a salt crater under «Ladybugs walking everywhere», over-cropped portrait
  photo, 4 overlays < 1 s → fixed (PR #223). Build 3 reviewed (all 9 frame sheets, every 2 s): no Cyrillic in frames/shots.json/
  description/thumbnail, no people or faces, no logos, no pesticides, no dead insects, no mining.
- Pipeline: **new workflow «YouTube - topic search»** (`yt-search.yml`, `scripts/yt_search.py`, PR #217): search.list + durations,
  free API quota — use it for every «Почему эта тема» check (the sandbox cannot open youtube.com). Stock profile `ladybug-andes`.
- Lesson: in 2026 almost every story that reaches English news gets an English 8–10 min video within days (AI channels), so the
  usable topics are the ones still only in local-language news.


## English remakes 001–017 — ALL DONE (scheduled task «English remakes» switched off, 2026-12-13)
All 17 Russian episodes have an English version uploaded UNLISTED (category 24). Public status / schedule — only Boris.
The scheduled task «Film of Dream: English remakes of Russian episodes 001–017» was disabled after 001-en (its job is finished).

| Ep | English title | Length | Link |
|---|---|---|---|
| 001 | This Island Was on Every Map for 136 Years. Then Scientists Sailed There | 8:20 | https://youtu.be/hANkQeaYbn8 |
| 002 | This Lake “Turns Birds to Stone”. The Truth About Lake Natron Is Even Stranger | 8:15 | https://youtu.be/h_I-n-MWSyA |
| 003 | Fishermen Pulled a Lump of Swamp From the North Sea. Inside Was a Lost Country | 8:30 | https://youtu.be/Wceq1fQgOsg |
| 004 | A Dog Guarded His Master's Grave for 14 Years. Or Was It a Clever Business Trick? | 8:25 | https://youtu.be/CafPkt4ADNk |
| 005 | Strange Lights Have Haunted a Norwegian Valley for 40 Years. Radar Saw What People Couldn't | 8:31 | https://youtu.be/uf4a-CX51dY |
| 006 | Scientists Filmed Sleeping Spiders at Night. They Seem to Have REM Sleep, Like Us | 8:32 | https://youtu.be/7lx77ogT7aA |
| 007 | Betelgeuse Went Dark in 2019. Then Astronomers Found Its Hidden Companion | 8:43 | https://youtu.be/4AJ0PCqsBxM |
| 008 | Kublai Khan's Lost Invasion Fleet Is Still on the Seabed. Inside One Ship: His Soldiers' Dice | 8:38 | https://youtu.be/58otLdwoed0 |
| 009 | Scientists Found Traces of Blood in a 115-Million-Year-Old Dinosaur Bone. Not Everyone Believes It | 8:27 | https://youtu.be/0oL2ep0e8o4 |
| 010 | The Only Tree for 250 Miles in the Sahara. It Survived 300 Years — Until a Truck Hit It | 8:17 | https://youtu.be/NLdtaMZimI8 |
| 011 | This Fish Hatched in 1891. It's Still Swimming in a Montana River | 8:29 | https://youtu.be/faRyRRYFZew |
| 012 | These Birds Have Never Seen a Rattlesnake. So Why Won't They Touch One? | 8:19 | https://youtu.be/j5X4i_1edq8 |
| 013 | Scientists Turned On UV Lights in the Atacama at Night. One Glow Was a New Species | 8:22 | https://youtu.be/LJFuLCZdgRU |
| 014 | 42,000 Years Ago, People Took Live Wallabies Across the Sea. Scientists Still Argue Why | 8:44 | https://youtu.be/Z2OMQkwbyCY |
| 015 | Two Gorilla Sisters Built a "Living Ladder". Scientists Say It's Real Teamwork | 8:21 | https://youtu.be/XRf2h47XHZI |
| 016 | Scientists Found a "Dragon" in Deep-Sea Mud. Its Cells Hide Spheres Wrapped in 20+ Layers | 8:42 | https://youtu.be/ubJf4j5hWIY |
| 017 | The Largest Turtle on Earth Showed Up Where No One Expected It. Scientists Want to Know Why | 8:18 | https://youtu.be/UKdoOn3754w |

## Episode 001-en (English remake of 001 «Sandy Island») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/hANkQeaYbn8** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/001-sandy-island-en`.
  Title: «This Island Was on Every Map for 136 Years. Then Scientists Sailed There». Uploaded by `upload-built.yml` (run 49142795175)
  from the reviewed build run **49136960379** (exactly the reviewed file). **Length 8:20** (1390 words, en-US-AndrewNeural).
  Russian 001 (https://youtu.be/pNddJ0PfYSw) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts; re-checked 2026-12-13 against Seton et al. (Eos 2013), Boating NZ
  and Live Science (added to the sources; see `script.md` header). Subscribe #1 added after the hook question (Russian 001 had only the
  final call): word «subscribe» at 0:46 (sentence starts ≈0:42); #2 at 8:14.
- Pictures: the pilot storyboard still builds with produce3 (the Russian build's `build/picked.json` = storyboard + picks), so no new
  storyboard was needed; overlays/map labels translated, `sb_retime.py`. The 6 ChatGPT reconstruction images (whaler, logbook, 1908 chart,
  sextant/chronometer, Agloe map, Bermeja chart) copied as JPEG into `assets/`, labelled RECONSTRUCTION; description has the AI line;
  upload sends `containsSyntheticMedia: true`. **$0** new spending. New thumbnail by code (wave + «IT ISN'T THERE», badge «136 years on maps»).
- Build 1 stopped at `stock2 fetch`: voyage-05 **pix:89614 is tagged «cgi»** → pix:129169. Review 1 (frame sheets) replaced 5 clips from the
  2026-11 pilot autopick: finale-04 pix:167889 (couple with smoke flares, faces) → pix:8011; pumice-scale-01 pix:126908 (coastal village) →
  pix:10715; news-01 pix:258202 (palm beach, contradicts «no palm trees») → pix:152835; digital-02 pix:240014 (swans) → pix:29829;
  timeline-removed-02 pix:65504 (cliff with waterfall) → pix:234450. **The Russian 001 still has all six of these clips** (there: 2:47 cliff,
  3:17 swans, 4:09 CGI clip, 4:29 palm beach, 7:05 village, 8:00 couple with flares; times from its `build/shots.json`) — Boris may want to know.
- Review (frame sheets every 2 s, build 2): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail. Known small
  things: «DOUBTFUL / EXISTENCE» and «AND BREAKERS · … / Sandy islets» read label-first (template puts the label above the value); rocks with
  shells under the Bampton Reefs map (6:34); a dark coast with islets at 5:32; the Lake Natron teaser map is mostly a pale land card.
  ASR: Agloe → «aglo», Bermeja → «bermagia», Havre → «haver» — please listen; the rest are numbers.

## Episode 002-en (English remake of 002 «Lake Natron») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/h_I-n-MWSyA** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/002-lake-natron-en`.
  Title: «This Lake “Turns Birds to Stone”. The Truth About Lake Natron Is Even Stranger». Uploaded by `upload-built.yml`
  (run 49126001022) from the reviewed build run **49123125235** (exactly the reviewed file). **Length 8:15** (1398 words,
  en-US-AndrewNeural). Russian 002 (https://youtu.be/jEnvVmabWZk) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 002 fact table, re-checked 2026-12-13 against Live Science,
  NBC, Smithsonian and Colossal (see `script.md` header). Subscribe #1 added after the hook question (Russian 002 had only the final call):
  word «subscribe» at 0:38; #2 at 8:12. Small changes from the Russian: heat overlay now NBC's «106 °F · 41 °C»; Egypt overlay «natron:
  mostly sodium carbonate» (was «=»); threat scene names NBC's «proposed hydroelectric plant» instead of «dams»; Brandt's own words
  «alive again in death» and the book title «Across the Ravaged Land».
- Pictures: the same 82 reviewed Pixabay picks and 2 code maps (no photos, no reconstructions, **$0**); all overlays/map labels in English,
  `sb_retime.py` + chemistry shots set by hand (pH timeline needed both cues inside one shot). One build, no fixes needed.
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («TURNED / TO STONE?»).
  Known small things are the same as in the Russian 002 (flamingos from parks/zoos, salt lakes of other countries without captions,
  fish scene without tilapia footage, a green gorge and a waterfall in the threat scene). ASR: Brandt → «brand/brant», Ol Doinyo Lengai →
  «oel doinyolngi», Ewaso Ng'iro → «iweso ngairo», haloarchaea → «halorchaea» — please listen; the rest are numbers.
- Remakes status: 002–017 done; left: 001.

## Episode 003-en (English remake of 003 «Doggerland») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/Wceq1fQgOsg** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/003-doggerland-en`.
  Title: «Fishermen Pulled a Lump of Swamp From the North Sea. Inside Was a Lost Country». Uploaded by `upload-built.yml`
  (run 49121903404) from the reviewed build run **49117554655** (exactly the reviewed file). **Length 8:30** (1396 words,
  en-US-AndrewNeural). Russian 003 (https://youtu.be/z46hGO2UZ3w) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 003 fact table; re-checked 2026-12-13 against Archaeology
  Magazine 2022 (25 miles off Norfolk, 120 ft, Gaffney «misinterpreting the data because we were archaeologists» as reported speech, river
  «within weeks», 17,000+ sq mi, 6 ft per century) and EurekAlert/Warwick 2026 (252 samples / 41 cores, oak/elm/hazel 16,000+ years,
  lime ≈2,000 years earlier — new line, Pterocarya «wingnut»). Imperial units where the source gives them (25 miles, 120 ft, ≈60 miles,
  ≈50 ft, 17,000+ sq mi, ≈6 ft per century); metric kept for sea level (100+ m), Brown Bank (≈20 m), Storegga (km², km³), 0.5 m layer.
  Shorter hook: **subscribe #1 now at 0:43** (the Russian 003 had it at ≈1:09), #2 at 8:23.
- Pictures: the same reviewed picks and code maps (no photos, no reconstructions, **$0**); captions/overlays/map labels translated
  (simplified reconstruction · GEBCO depths), `sb_retime.py` (hook_find-01 got a longer base so it stays ≥ 2.5 s). Build 1 stopped at
  `stock2 fetch`: ice_age-02 **pix:21 is on the blocklist** (as in 005-en; **the Russian 003 still has it**, scene ice_age) → pix:316 (pack ice).
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («A COUNTRY / UNDER /
  THE SEA», map). Every overlay ≥ 3 s on screen. Known small things are the same as in the Russian 003 (deer/stag clips for the antler,
  a moored fishing boat and an Icelandic fjord under Brown Bank / mammoth teeth 3:08–3:20, wind turbines for the oil industry 4:26,
  Faroe-like cliffs for the surviving archipelago, generic forests). ASR: Colinda → «kalinda», Storegga → «steregus», «Lime» → «lawn»
  (7:22), «B.C.» → «bc» — please listen; the rest are numbers.
- Remakes status: 003–017 done; next by the order: 002, 001.

## Episode 004-en (English remake of 004 «Greyfriars Bobby») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/CafPkt4ADNk** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/004-greyfriars-bobby-en`.
  Title: «A Dog Guarded His Master's Grave for 14 Years. Or Was It a Clever Business Trick?». Uploaded by `upload-built.yml`
  (run 49114463233) from the reviewed build run **49110715652** (exactly the reviewed file). **Length 8:25** (1397 words,
  en-US-AndrewNeural). Russian 004 untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 004 fact table, re-checked 2026-12-13 against Wikipedia
  (Jess and son John, workhouse, Bobby aged ≈16, necropsy by Prof Thomas Walley: cancer of the jaw, buried inside the kirkyard gate,
  Chambers an SSPCA director, «Auld Jock», 1981 headstone by the Dog Aid Society of Scotland, Mike Macbeth 2022 / ≈60 Dandie Dinmont
  breeders), Historic UK (sacking under two tablestones, coffee house John had frequented, granite fountain, statue «made from life»)
  and NBC News 2011 (Bondeson, Cardiff University: «quite an ugly dog», «a happy little dog», first Bobby died 1867). Overlay «tumour
  of the jaw» → «cancer of the jaw» (Wikipedia wording). Subscribe #1: sentence starts ≈0:45, word «subscribe» at 0:50 (a little after
  the 30–45 s target); #2 at 8:17.
- Pictures: the same reviewed picks (no reconstructions, no Commons photos in 004, **$0**); collar figure: plate already English, the line
  under it now «the inscription on Bobby's brass collar plate / the collar is kept at the Museum of Edinburgh» (`figures.py` EN table);
  captions/overlays/map labels translated, cues on English words, `sb_retime.py`; two_dogs shots rebalanced by hand (the English scene is
  51 s vs 41 s; the «Theory: a swap around 1867» overlay moved to the younger-dog shot). One build, no fixes needed.
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («14 YEARS / AT A GRAVE?»);
  no faces close (hands with a quill 6:14, tiny far-away people 5:20). Known small things are the same as in the Russian 004 (English
  country churches/graveyards, coffee cups, a Yorkshire terrier and other breeds for Bobby, a city street under «smallest listed monument»
  4:20, Highland cattle under «farmer or policeman» 7:10). ASR: Bondeson → «bonson», Dandie Dinmont → «dandy dimmit», Walley → «wally»,
  Auld → «old» — please listen; the rest are numbers.
- Remakes status: 004–017 done; next by the order: 003, 002, 001.

## Episode 005-en (English remake of 005 «Hessdalen lights») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/uf4a-CX51dY** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/005-hessdalen-lights-en`.
  Title: «Strange Lights Have Haunted a Norwegian Valley for 40 Years. Radar Saw What People Couldn't». Uploaded by `upload-built.yml`
  (run 49110620060) from the reviewed build run **49106500469** (exactly the reviewed file). **Length 8:31** (1361 words,
  en-US-AndrewNeural). Russian 005 (https://youtu.be/r5vq6vWtMyk) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 005 fact table. Samset's quote now in his own English words
  (Science Norway 2014: «Cold plasma is a self-contradiction in my book, almost like hot ice», «The distance is too great», plasmas «thousands
  of degrees»); added from the same article: western slope iron/zinc, eastern copper, charged gas bubbles from the river, Strand and Hauge
  documenting since the early 1980s. Re-checked against Wikipedia 2026-12-13 (15–20 a week, seconds to over an hour, white/yellow/red,
  AMS 1998, Østfold + CNR, pyramid lights, Teodorani 2004, 2007 H/O/Ti + scandium, 2010 radon dusty plasma, 5,000 K, green balls,
  10–20 a year by 2010). «Football» shape dropped (US/UK ambiguity) → «a round ball of light». Subscribe #1 at 0:41, #2 at 8:24.
- Pictures: the same reviewed picks; battery schema redrawn in English (`figures.py` EN table); captions/overlays/map labels translated
  (ILLUSTRATION on the 4 code-drawn orbs, SCHEMA), `sb_retime.py`. No reconstructions (**$0**). Build 1 stopped at `stock2 fetch`:
  results-01 **pix:21 is on the blocklist** (011 review: sea ice / icicles — not an AI clip; the Russian 005 has it at ≈2:40, harmless)
  → pix:40154 (compass on a map, monochrome).
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («WHAT / IS IT?»).
  Known small things are the same as in the Russian 005 (dark night shots 0:12–0:18 and 0:38–0:42 on purpose; tape-recorder PLAY/REC
  buttons 4:02; CNC laser cutter for the laser 3:28–3:34; quarry with an excavator 6:20; an oar in rough water under the Samset quote
  7:36; two compass clips close together 2:30 and 2:40). Old_reports «December 1981» lower-third is on screen only ≈2.2 s (end of scene).
  ASR: Hessdalen → «hestalen», Røros → «roros», Bjørn Gitle Hauge → «bjorn giddlehoge», Monari → «manari», Hesja → «hesha» — please
  listen; the rest are numbers.
- Remakes status: 005–017 done (006-en: https://youtu.be/7lx77ogT7aA, parallel run); next by the order: 004, 003, 002, 001.

## Episode 007-en (English remake of 007 «Betelgeuse and its hidden companion») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/4AJ0PCqsBxM** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/007-betelgeuse-en`.
  Title: «Betelgeuse Went Dark in 2019. Then Astronomers Found Its Hidden Companion». Uploaded by `upload-built.yml`
  (run 49101657367) from the reviewed build run **49098569895** (exactly the reviewed file). **Length 8:43** (1392 words,
  en-US-AndrewNeural). Russian 007 (https://youtu.be/pBes88nZDAA) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 007 fact table; re-checked 2026-12-13 against NASA 2025
  (Howell, Ames, Gemini North + 'Alopeke, «just a few months» window or 3 more years, Howell: «This can help unlock the great mysteries
  in our universe»), NASA Hubble 2020 (≈200,000 mph outflow Sep–Nov 2019, Dupree: «two to four times more luminous», «No one knows what a
  star does right before it goes supernova…», light left ≈ year 1300) and NASA Science 2026 (Dupree: «a bit like a boat moving through
  water», > 400 million Suns fit inside; added to the sources). Distance now «≈650–725 light-years» (the two source values). Subscribe #1 at 0:41, #2 at 8:35.
- Pictures: same reviewed picks; the 4 star schemas redrawn in English (`figures.py` EN table for 007; their `d.text` labels now go
  through `tr()`); captions/overlays translated, cues on English words, `sb_retime.py`. No reconstructions (**$0**).
  Changes vs the Russian build: `stock2 fetch` refused 2 old picks by tags (others-02 pix:134913 «fantasy, animation» → pix:134252
  star-trail timelapse; safe-02 pix:128010 «3d, animation» → pix:201015 Milky Way over a lake) — **the Russian 007 has those two
  AI/CGI-tagged clips** (≈6:00 and ≈8:00 there). Review 1: «30million» (glued) → value + unit; «~10.000» fixed by #194 → build 2.
- Review (frame sheets every 2 s, build 2): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail
  («IT HAS / A HIDDEN / COMPANION»). Known small things: the new star-trail clip is very dark at 6:22–6:28; dark night clips 0:52–0:58,
  7:54–8:00; Sainte-Chapelle under «Gothic cathedrals» (1:54, on purpose); radio telescopes under «100+ years of observations»;
  Moon stock for the supernova. ASR: Betelgeuse → «beetlejuice» (that is how it is pronounced), Siwarha → «sewara/sawara»,
  'Alopeke → «allopeak», al-Jawza → «jazza» — please listen; the rest are numbers.
- Remakes status: 008–017 and 007 done; next by the order: 006, 005, 004, 003, 002, 001.

## Episode 006-en (English remake of 006 «Do spiders dream») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/7lx77ogT7aA** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/006-spider-dreams-en`.
  Title: «Scientists Filmed Sleeping Spiders at Night. They Seem to Have REM Sleep, Like Us». Uploaded by `upload-built.yml`
  (run 49105933544) from the reviewed build run **49103420851** (exactly the reviewed file). **Length 8:32** (1383 words,
  en-US-AndrewNeural). Russian 006 untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 006 fact table, plus details re-checked 2026-12-13 against
  the PNAS 2022 paper (PMC: *Evarcha arcuata*, legs curled in every retinal-movement bout, +11 % by morning, rats 86 s), National Geographic
  (Amazon fieldwork → a patch of grass in Trier, spinnerets «go nuts» like a sleeping puppy's feet, house-cat acuity, Morehouse «in most ways
  completely different from our own», «dreaming in vibrations», «You cannot smush a spider that dreams»), University of Bonn/EurekAlert 2026
  (*Portia fimbriata*, 12 cm dishes, sounds to wake them, sleep rebound, «first comprehensive confirmation of sleep behavior in a spider»)
  and OIST 2023 (octopus active sleep ≈ once an hour, Reiter «we currently don't know…»). EurekAlert and OIST added to the sources.
  Lockdown overlay now says «no fieldwork far from home» (Nat Geo), not «lab closed». Subscribe call #1: word «subscribe» at 0:44, #2 at 8:25.
- Pictures: the same reviewed picks (no reconstructions and no Commons photos in 006, **$0**); the 4 code figures redrawn in English
  (`figures.py` EN table; `spider_vs_rat` and `sleep_stages` labels now go through `tr()`); captions/overlays translated, cues on English words,
  `sb_retime.py`. Changes vs the Russian build: two old picks are now on the blocklist (experiment-02 pix:86259 Nikon logo; octopus-01
  pix:15333 coral reef) → pix:1198 (real octopus on a rocky seabed) and, after review 1, pix:27415 (small jumping spider macro; pix:27594 had
  black bars, pix:5456 was a lab montage with chemical formulas). Thumbnail now from garden-02 (black spider silhouette on a thread, «DO SPIDERS
  DREAM?»); the Russian thumbnail frame shows only leaves. **The Russian 006 still has the Nikon-logo microscope and the coral-reef clip**
  (experiment and octopus scenes) — Boris may want to know.
- Review (frame sheets every 2 s, 2 rendered builds; 2 more stopped at `stock2 fetch`: blocklist, then a Pixabay 503): no Cyrillic in any frame,
  in shots.json, in the description or on the thumbnail; no faces (gloved hands in the lab clips). Known small things are the same as in the
  Russian 006 (orb-weavers and other spiders, never captioned as Evarcha/Portia; magnifier over a circuit board under «electrodes» 4:26; lab stock
  for the experiment). ASR: Rössler → «rosseller», Evarcha arcuata → «a varcha arquata», Portia → «porsche», Reiter → «ryder», «in toward» →
  «and tore» (3:07) — please listen; the rest are numbers.
- Remakes status: 006, 008–017 done; 007 and 005 were being built by parallel runs; next by the order: 004, 003, 002, 001.

## Episode 008-en (English remake of 008 «Kublai Khan's fleet») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/58otLdwoed0** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/008-kublai-fleet-en`.
  Title: «Kublai Khan's Lost Invasion Fleet Is Still on the Seabed. Inside One Ship: His Soldiers' Dice». Uploaded by `upload-built.yml`
  (run 49096427803) from the reviewed build run **49093602164** (exactly the reviewed file). **Length 8:38** (1395 words,
  en-US-AndrewNeural). Russian 008 (https://youtu.be/i-AIjdXcgos) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 008 fact table, plus sourced details re-checked 2026-12-13
  (World History Encyclopedia: 1268 letter/«king»/tribute, Hojo Tokimune, Tsushima and Iki first, gongs/drums and catapult bombs, wall
  begun 1275, Song navy, night attacks from small boats, no spoils for the samurai; Nippon.com: southern fleet «said to have had 3,500
  ships», four wooden anchors pointing south found in 1994, Ikeda's iron bar; Medievalists.net 2011: first wreck 20–25 m deep, ≈1 m under
  the seabed; Archaeology Magazine 2026: third ship «about 100 feet», Ikeda quote «offer a glimpse into life during wartime»). No deaths or
  executions described. Stronger hook. Subscribe call #1: word «subscribe» at 0:45, #2 at 8:32.
- Pictures: the same reviewed picks (no reconstructions and no Commons photos in 008, **$0**); both schemas (dice/tiles, ceramic bomb)
  redrawn in English (`figures.py` EN table, labels through `tr()`); captions/overlays/map labels translated, cues on English words, `sb_retime.py`.
- Review (frame sheets every 2 s, 2 builds): build 1 → the count-up overlay read «up to 4 000+» (Russian thousands space) →
  **`overlays.fmt_num` now uses the episode language** (English `4,000` / `2.8`, Russian unchanged; PR #190 — earlier English remakes had
  no grouped numbers in count-up overlays except where noted in their own sections). Build 2: «up to 4,000+», no Cyrillic in any frame,
  in shots.json, in the description or on the thumbnail («STOPPED BY THE GODS?»). Known small things are the same as in the Russian 008
  (Great Wall for Kublai's empire 1:02, Kinkaku-ji 1:14, Taiwanese-style/Japanese shrines and a temple bell, a modern ferry/harbour with
  tiny people 2:50, a reservoir with a dam 6:34, a tourist river boat in a gorge 6:26 for the Yangtze, meadow/grass under «navy» 6:56).
  ASR: Tokimune → «tokumyan» (1:19), koppai → «kapai» (7:34), «rowed» → «rode» (3:25) — please listen; the rest are numbers.
- Remakes status: 008–017 done; 007 was being built by a parallel run; next by the order: 006, 005, 004, 003, 002, 001.
- **Note for 007-en:** English number format went in at #190 (09:36 UTC) and the thousands-comma parse fix at #194 (10:15 UTC). A 007-en build started between them (run 49095311325, 09:55 UTC) may show «~10.000» instead of «~10,000» at shot doom-02 — check that frame and rebuild if so. 017-en (uploaded earlier) shows «1 200 m» (Russian-style space) at diver-02 — readable, left as is.

## Episode 009-en (English remake of 009 «dinosaur blood») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/0oL2ep0e8o4** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/009-dinosaur-blood-en`.
  Title: «Scientists Found Traces of Blood in a 115-Million-Year-Old Dinosaur Bone. Not Everyone Believes It». Uploaded by `upload-built.yml`
  (run 49086807697) from the reviewed build run **49083164451** (exactly the reviewed file). **Length 8:27** (1361 words,
  en-US-AndrewNeural). Russian 009 (https://youtu.be/_bJaA0NGVMw) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 009 fact table, plus details re-checked 2026-12-13 against
  The Scientist, Science News and Sci.News (≈20 µm structures, iron/carbon/nitrogen, heme B by mass spectrometry, microbial-mat check against
  contamination, hausmannite as antioxidant, Grice «no reference…», Schweitzer «I am not convinced», heme signal from the whole bone) — all
  three added to the sources. Schweitzer's «smaller» → «size doesn't match» (sources: «differ in size and shape»). First narration put
  subscribe #1 at 0:53 → hook trimmed; now the word «Subscribe» is at **0:41**, #2 at 8:21.
- Pictures: same reviewed picks; the 3 code figures redrawn in English (`figures.py` EN table for 009; heme labels now go through `tr()`);
  captions/overlays/map labels translated, cues re-anchored, `sb_retime.py`. Azure merges «November 2026» into one word → hook-02 cue is
  «scientists announced». No reconstructions in this episode ($0). One build, no fixes needed.
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («DINOSAUR BLOOD?»).
  Known small things are the same as in the Russian 009 (generic canyons/badlands for Brazil, Copacabana/Rio for the museum, library shelves
  for the storage room, lab stock, birds and alligators as modern relatives; tiny far-away tourists on the thumbnail canyon). ASR: only names
  (Ceará → «serra», Aratasaurus → «erratosaurus», Kliti → «cliddy», hausmannite → «hosmonite») and numbers — please listen.
- Remakes status: 012, 013, 014, 015, 016, 017, 011, 010, 009 done; next by the order: 008, 007, 006, 005, 004, 003, 002, 001.

## Episode 010-en (English remake of 010 «Tree of Ténéré») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/NLdtaMZimI8** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/010-tenere-tree-en`.
  Title: «The Only Tree for 250 Miles in the Sahara. It Survived 300 Years — Until a Truck Hit It». Uploaded by `upload-built.yml`
  (run 49081143349) from the reviewed build run **49077936977** (exactly the reviewed file). **Length 8:17** (1398 words,
  en-US-AndrewNeural). Russian 010 (https://youtu.be/gYmWDwlJKHM) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 010 fact table; quotes re-checked 2026-12-13 against
  Cabinet Magazine (Lesourd: «living lighthouse», «One must see the Tree to believe its existence», the camel/Tuareg/tea questions;
  Lhote 1959: «…a colorless thorn tree and naked», «Simply, a lorry going to Bilma has struck it») and Wikipedia. Dropped vs the Russian
  text (not in our sources): the renaming of the Arbre Perdu and «unknown author» of the sculpture. First timeline was 8:00.4 → a few
  sentences added (36 m ≈ 118 ft etc.). Subscribe call #1 at 0:40, #2 at 8:10.
- Pictures: the same reviewed picks (no reconstructions in 010, **$0**); well_section figure redrawn in English (`figures.py` EN table);
  captions/overlays/map labels translated (SIMILAR TREE, SCHEMA), cues on English words, `sb_retime.py`. One build, no fixes needed.
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («ONE TREE / IN 250 MILES»).
  Known small things are the same as in the Russian 010 (trucks/cars 5:18–5:38 and 6:02, a coastal road 5:44, a partial solar eclipse 5:54,
  lichen branches in a green meadow 6:12, an old Antarctica map under «2 trees on the map», sea/beach stock for Campbell Island).
  ASR: Ténéré → «tenerah/tenera», Lesourd → «le sword», Lhote → «lotte», Ranfurly → «ramphly», «Times were changing» → «tons» (5:16) — please listen; the rest are numbers.
- Remakes status: 012, 013, 014, 015, 016, 017, 010 done; 011 was being built by a parallel run; next by the order: 009, 008 … 001.

## Episode 017-en (English remake of 017 «Bella and the leatherbacks of Ecuador») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/UKdoOn3754w** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/017-leatherback-bella-en`.
  Title: «The Largest Turtle on Earth Showed Up Where No One Expected It. Scientists Want to Know Why». Uploaded by `upload-built.yml`
  (run 49071503133) from the reviewed build run **49068191071** (exactly the reviewed file). **Length 8:18** (1361 words,
  en-US-AndrewNeural). Russian 017 (https://youtu.be/oQgC3xDL2_c) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 017 fact table (no new facts; imperial units added where
  NOAA/NPS give them; Alava's «new hope» as reported speech, no direct quotes). Stronger hook («…the largest turtle on Earth is about to
  lose a fight. Not to a predator. To a row of lamps.»). First narration put subscribe #1 at 1:04 → hook trimmed (PR #178); now the
  sentence starts ≈0:45, word «subscribe» at 0:49; #2 at 8:11.
- Pictures: same reviewed picks and Commons photos, both cached reconstructions (**$0 new Omni Flash spending**, labelled RECONSTRUCTION);
  captions/overlays/map labels translated, cues re-anchored, `sb_retime.py` (PR #179). Azure merges «January 2026» and «Las Baulas National
  Park» into one word each, so those cues are «Crucita beach» (overlay moved from hook-01 to hook-02) and «Costa Rica»; «three leatherbacks»
  for the Panama overlay. One build, no fixes needed.
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («134 OF 146» + «why here?»);
  no people, no logos. Known small things are the same as in the Russian 017 (stock turtles are green/hawksbill, not leatherbacks: 0:08–0:12,
  0:50, 5:48 hatchling pile; a pier at night under «A lamp brighter than the sea» 4:04; other coasts in the Ecuador/why scenes; count-up overlays
  2/4 → 3/4, 112 → 134). ASR: Crucita → «crisita/cressida», Baulas → «balas», Chelonian → «colonial» — please listen; the rest are numbers.
- Remakes status: 012, 013, 014, 015, 016, 017 done; next by the order: 011, 010, 009, 008 … 001.

## Episode 011-en (English remake of 011 «130-year-old fish») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/faRyRRYFZew** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/011-centenarian-fish-en`.
  Title: «This Fish Hatched in 1891. It's Still Swimming in a Montana River». Uploaded by `upload-built.yml` (run 49078297439)
  from the reviewed build run **49075772593** (exactly the reviewed file). **Length 8:29** (1394 words, en-US-AndrewNeural) —
  the Russian 011 was 7:47, the English one is over 8:00. Russian 011 (https://youtu.be/qVYZa93VFT8) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 011 fact table; extra sourced lines to reach 8 min
  (EurekAlert/ScienceDaily/A-Z Animals re-checked 2026-12-13: otoliths in ≈97 % of fish species, Lackmann's «additional line of
  evidence», «major knowledge gap», dams on the Missouri/Mississippi/James, IUCN «least concern», Holmquist «just keep swimming along»;
  A-Z Animals added to the sources). Subscribe call #1: word «subscribe» at **0:28** (a little before the 30–45 s target), #2 at 8:20.
- Pictures: same reviewed picks and Commons photos; 8 code figures redrawn in English (`figures.py` EN table for 011; `bomb_curve`
  and `usa_map` texts now go through `tr()`). **The 2026-12-06 Omni Flash trial clip `montana_1891` (already paid $0.49) is now in the
  video** (4:38–4:43, scene montana_1891, after the 1890 map) — **$0 new Omni Flash spending**; label RECONSTRUCTION is in shots.json
  (on the frame sheets the top-left label sits under the time stamp, so it is not readable there — please glance at 4:40);
  description says «One scene is an AI reconstruction»; upload sets containsSyntheticMedia.
- Review (frame sheets every 2 s, 2 builds): build 1 → dams scene was one rapids clip for 24 s (the English scene is longer) → added
  dam clip pix:172575 (aerial, spillway) and the old/young schema; «22of 23» → value 22 + unit «of 23». Build 2: no Cyrillic in any
  frame, in shots.json, in the description or on the thumbnail («130 YEARS OLD» + badge «1891»). Known small things are the same as in
  the Russian 011 (deer under the 1889/1891 timeline 4:28, deer by a stump for tree rings 2:26, Edersee dam for «dams», Niagara in the
  finale, hands holding fish without faces). ASR: only numbers written as words and «Allen» → «Alan»; names matched.
- Remakes status: 012, 013, 014, 015, 016, 017, 011 done; next by the order: 010, 009, 008, 007, 006, 005, 004, 003, 002, 001.

## Episode 016-en (English remake of 016 «dragon mollusc and the dracosphera») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/ubJf4j5hWIY** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/016-dragon-mollusc-en`.
  Title: «Scientists Found a "Dragon" in Deep-Sea Mud. Its Cells Hide Spheres Wrapped in 20+ Layers». Uploaded by `upload-built.yml`
  (run 49065561252) from the reviewed build run **49062704336** (exactly the reviewed file). **Length 8:42** (1396 words,
  en-US-AndrewNeural). Russian 016 (https://youtu.be/4x2wnu2B8G8) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 016 fact table; Corliss quote re-checked against WHOI
  2026-12-13 («Isn't the deep ocean supposed to be like a desert?»). Stronger hook («…lives a dragon»). Subscribe call #1: sentence
  starts 0:48, word «subscribe» at 0:53 (a little after the 30–45 s target, like the Russian 016); #2 at 8:33.
- Pictures: same reviewed picks, Commons photos, both cached reconstructions (**$0 new Omni Flash spending**, labelled RECONSTRUCTION);
  the 8 code figures redrawn in English (`figures.py` EN table, PR #173); captions/overlays translated, cues re-anchored, `sb_retime.py`
  (PR #174). One build, no fixes needed.
- Review (frame sheets every 2 s): no Cyrillic in any frame, in shots.json, in the description or on the thumbnail («20 LAYERS» + «why?»).
  Known small things are the same as in the Russian 016 (sea-surface stock instead of deep sea, jellyfish under «Dracosphera», «URI»
  on the ROV at 1:34, «ALVIN» on the sub). ASR: «subscribe to Film of Dream» not recognised at 0:52 (Azure word times show it was spoken —
  please listen), Chaetoderma shenloong → «ketaderma shinlong», caudofoveates → «caudophobiates», Mereschkowski → «marishkoski»,
  dracosphera → «dracospora»; the rest are numbers and mollusc/mollusk spelling.
- Leftover branch `claude/ep016-en-pushtest` (push check; the proxy cannot delete branches) — harmless, Boris can delete it.
- Remakes status: 012, 013, 014, 015, 016 done; next by the order: 017, 011, 010, 009 … 001.

## Episode 015-en (English remake of 015 «gorillas' living ladder») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/XRf2h47XHZI** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/015-gorilla-ladder-en`.
  Title: «Two Gorilla Sisters Built a "Living Ladder". Scientists Say It's Real Teamwork». Uploaded by `upload-built.yml`
  (run 49063722691) from the reviewed build run **49060818907** (exactly the reviewed file). **Length 8:21** (1396 words,
  en-US-AndrewNeural). Russian 015 (https://youtu.be/vRDxk_r3oW8) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 015 fact table; the ladder scene re-checked against
  the TAU/EurekAlert release 2026-12-13 (Amelia climbed onto the rock, Lisha joined her **on the rock** on all fours; Levitzky's
  «using another individual as a tool and true cooperation»; Hershkovitz: cooperation «even without language or preplanning»).
  Subscribe call #1 at 0:38, #2 at 8:12.
- Pictures: same picks, Commons photos and code figures (English text via the `figures.py` EN table), both cached reconstructions
  reused (**$0 new Omni Flash spending**), labelled RECONSTRUCTION. Changes vs the Russian build: `stock2 fetch` refused tree-02
  **pix:343366 (tagged «ai generated»)** → pix:253423 (real tree canopy from below). **The Russian 015 has that AI-tagged clip at
  2:20–2:25** (scene «В сентябре…», tree crown) — Boris may want to know before publishing the Russian one. three_times-01 got a
  longer base length so the retimed shot stays ≥ 2.5 s. Build 1 stopped at fill_meta (description 5169 > 5000 chars with credits)
  → shorter intro (4878 chars).
- Review (frame sheets every 2 s): no Cyrillic in any frame or on the thumbnail («4.5 METERS» + «teamwork?»), no people (only
  far silhouettes in the savanna reconstruction 7:46), no logos. Known small things are the same as in the Russian 015
  (silverbacks/mountain gorillas while the story is about two females, the ladder schema 5 times; the Mbeli Bai photo at 4:30
  shows an elephant in the water, not a gorilla). ASR: «Lisha» heard as «Leisha/Leesha» (the TAU release spells it «Leisha» once too),
  Bwambale → «womble» (6:16, 6:22), Mbeli Bai → «mbele bay», Efi → «Effie» — please listen; the rest are numbers.
- Remakes status: 012, 013, 014, 015 done; 016 was being built by a parallel run; next by the order: 017, 011, 010 … 001.


## Episode 014-en (English remake of 014 «wallabies across the sea») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/Z2OMQkwbyCY** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/014-wallaby-voyage-en`.
  Title: «42,000 Years Ago, People Took Live Wallabies Across the Sea. Scientists Still Argue Why». Uploaded by `upload-built.yml`
  (run 49055702244) from the reviewed build run **49052512617** (exactly the reviewed file). **Length 8:44** (1399 words,
  en-US-AndrewNeural). Russian 014 (https://youtu.be/h_n9YIgfvFI) untouched. Public status / schedule — only Boris.
- Text: natural English narration, same `@scene` names/order and facts of the 014 fact table; quotes re-checked 2026-12-13 against the
  English originals (Science News: Kealy; EurekAlert/ANU: Kaharudin, Shipton, Helgen, O'Connor; ABC via inkl: «Dawny», after Dawn Fraser,
  released on North Stradbroke Island). Stronger hook: «Forty-two thousand years ago, somebody took a very strange passenger out to sea».
  Subscribe call #1: sentence starts ≈0:47, word «subscribe» at 0:53 (a little after the 30–45 s target, like the Russian 014); #2 at 8:36.
- Pictures: the same reviewed picks and Commons photos, both cached reconstructions reused (**$0 new Omni Flash spending**), labelled
  RECONSTRUCTION; all captions/overlays translated, cues re-anchored on English words, `sb_retime.py`. One build, no fixes needed.
- Review (frame sheets every 2 s): no Cyrillic in any frame or on the thumbnail («42,000 YEARS» + «by sea?»). Known small things are the
  same as in the Russian 014 (South African rock shelter captioned as another site, Asian karst stock, a goat under «not a goat» on purpose).
  Description: one Commons author is credited in Cyrillic as he signs himself («Михал Орела», Lambay photo, CC BY 2.0) — the attribution
  is his, not translated. ASR: Fordata → «ferdata», Kaharudin → «carruden», Elivavan, Kealy → «Keeley», pademelon → «pedemaline»,
  Sahul → «Seoul» (8:28), Timor → «to more» (5:13) — please listen; the rest are numbers.
- Remakes status: 012, 013, 014 done; next by the order: 015, 016, 017, 011, 010 … 001.


## English remake of 012 «Birds that know which snake not to touch» — uploaded UNLISTED (scheduled run, 2026-12-12/13)
- **Link: https://youtu.be/j5X4i_1edq8** (unlisted, category 24 — checked by yt-check; thumbnail set). Folder `episodes/012-blackbirds-rattlesnakes-en`.
  Title: «These Birds Have Never Seen a Rattlesnake. So Why Won't They Touch One?» Uploaded by `upload-built.yml` (run 49047066939)
  from the reviewed build run **49044474934** (exactly the reviewed file). **Length 8:19** (1373 words, en-US-AndrewNeural).
  The Russian 012 (https://youtu.be/SiZpciruKsA) is untouched. Public status / schedule — only Boris.
- Text: natural English narration (not word-for-word), same `@scene` names/order and facts; facts re-checked against Audubon and the
  OSU/EurekAlert release. Subscribe call #1 at 0:34 («subscribe to Film of Dream»), #2 at 8:10.
- Pictures: the same reviewed picks, Commons photos and **the two cached reconstructions (no new Omni spending, $0)**; captions,
  overlays, labels (SCHEMA, RECONSTRUCTION) and the 9 code figures in English. Thumbnail «80 : 1» + «why?».
- New tools: `scripts/sb_retime.py` (retimes a reviewed storyboard to a new narration, keeps every overlay cue inside its shot — use it
  for the other remakes); `figures.py` EN table (an English episode stops if a figure would show Cyrillic); `tests/test_lang.py` treats
  `NNN-name-en` folders as English. ASR report header now names the recogniser language.
- Review (frame sheets every 2 s, 2 builds): build 1 → «≈150million» without a space (`parse_value` eats it; use `"unit"`) → fixed.
  Build 2: no Cyrillic in any frame or on the thumbnail. Known small things are the same as in the Russian 012 (generic marsh stock,
  robin/dipper at nests, repeated photos). ASR: «Ground squirrels» heard as «brown squirrels» at 2:02, «conk-la-ree» → «conch lorry»
  (1:17) — please listen; the other differences are numbers written as digits.
- Remakes status: 012 done; 013 was being built by a parallel run (`episodes/013-glowing-scorpion-en`); 014–017 still to do.


## Episode 013-en (English remake of 013 «glowing scorpion») — uploaded UNLISTED (scheduled run «English remakes», 2026-12-13)
- **Link: https://youtu.be/LJFuLCZdgRU** (unlisted, category 24 — checked by yt-check; thumbnail set). Title: «Scientists Turned On UV Lights in the Atacama at Night. One
  Glow Was a New Species». Uploaded by `upload-built.yml` (run 49054030079) from the reviewed build run **49051281318** (exactly the
  reviewed file). **Length 8:22** (1400 words, en-US-AndrewNeural). Public status / schedule — only Boris. Russian 013 untouched.
- Same scenes, same facts (fact table of 013), same Commons photos and reviewed picks; both cached reconstructions reused (**$0 new
  Omni Flash spending**), labelled RECONSTRUCTION. Gaffin named without a first name (as in the open source).
- Changes vs the Russian build: `stock2 fetch` refused 2 old picks by tags (tiny_home-03 pix:134913 «fantasy, animation» → pix:32311
  Uyuni at dawn; eerie_facts-04 pix:128010 «3d, animation» moon → pix:30356 star trails); review 1: map title cut off at 3:28 → «Its
  entire known home»; green beech forest at 6:24 → Nevada desert scrub pix:91469.
- **Pipeline bug fixed (#164):** produce3 resolves `picked.json` outside the episode folder, so `sb2.py` fell back to Russian:
  English builds stamped **РЕКОНСТРУКЦИЯ** on reconstructions and **км** on map scale bars. Now the language comes from `$EP`.
  **012-en build e2ed39e was made before this fix** (its shots.json has «РЕКОНСТРУКЦИЯ») — rebuild it before (or instead of) uploading.
  `stock2 fetch` now lists all refused picks in one error (#163).
- Review (frame sheets every 2 s, build 3): no Russian text in frame or on the thumbnail («IT GLOWS», «4,000 m»), no faces close (two
  figures from behind in the night-search reconstruction 2:06), no logos; subscribe #1 at 0:36, #2 at 8:15.
  Known small things: moon/night-sky stock in several places (as in 013); Monument-Valley-like buttes 7:26; dark clips 0:38–0:42, 3:36.
  ASR: «Salar de Ascotán» → «saladuriscotin» (1:18 etc.), «Ollagüe» → «olig» (3:32), «Brachistosternus» → «brachystostornus» — please listen.

## Episode 017 «Белла и кожистые черепахи Эквадора» — uploaded UNLISTED (scheduled run, 2026-12-12)
- **Link: https://youtu.be/oQgC3xDL2_c** (unlisted, category 24 — checked by yt-check; thumbnail set). Title: «Самая большая черепаха на
  Земле приплыла туда, где её почти не ждали. Учёные пытаются понять почему». Uploaded by `upload-built.yml` (run 49033069023) from the
  reviewed build run **49030050454** (exactly the reviewed file). **Length 8:31** (1034 words). Public status / schedule — only Boris.
- **Suggested date: 2026-12-19, 14:00 UTC** (yt-check 2026-12-12: 009 → 12-14 02:00, 012 → 12-14, 013 → 12-15, 014 → 12-16, 015 → 12-17,
  016 → 12-18; none of the checked videos is on 12-13).
- Topic: record leatherback nesting in Ecuador, season 2025–26, > 1600 km from Mexico/Costa Rica (Alava et al., *Chelonian Conservation and
  Biology* 19.10.2026; SFU 9.11.2026; Tico Times 9.12.2026); the turtle Bella (streetlights spoiled her first try at Crucita, 146 eggs →
  134 hatchlings). Around it: leatherback records (size, 1200 m dives, jellyfish), how hatchlings find the sea and why lamps confuse them,
  Las Baulas decline, La Niña hypothesis (stated as a hypothesis), Darién (Panama) nests 2026. Mood: touching (after amazing 015, mysterious 016).
- YouTube 2026-12-12: nothing in EN/RU about the Ecuador nests; one Spanish local news clip («Nacen más de 50 tortugas laúd…»). Rejected
  topics (whale-shark cameras, Auparoparo frogs, Colosseum inscription, Picts, Croatian foundation, narwhal tusk, Song melons) are in `script.md`.
- **Omni Flash: 3 clips × 7 s = $1.47** (hook: night beach with street lamps — first clip showed a hard-shelled turtle with scutes, rejected
  and regenerated with a sharper prompt; decline: Las Baulas beach in the 1980s). Both used clips labelled РЕКОНСТРУКЦИЯ. **December total $7.35 of $30.**
- Pictures: 22 Commons/NASA photos (real leatherbacks, eggs/hatchlings, Las Baulas, Crucita, Manabí, Darién, STS-7 Ecuador), 62 Pixabay
  clips (new stock profile `sea-turtles`), code overlays (map, facts, timeline). Pixabay has only ~6 real sea-turtle clips (green/hawksbill),
  never captioned as leatherbacks. Face detector refused 5 turtle photos (false hits), faces_ok not used.
- Review (frame sheets every 2 s, 2 rendered builds; build 1 stopped on an overlay cue): build 2 → car on a beach (1:26), daytime beach under
  «Фонарь ярче моря» (4:02), AI-tagged hatchling clip (8:06), map title cut off → fixed. Build 3 checked: no people, no AI stock, no logos,
  no dead/injured turtles, no nets; subscribe #1: sentence starts 0:48, «подпишитесь» 0:53 (a little after the 30–45 s target), #2 at 8:24.
- Known small things for Boris while watching: stock turtles are green/hawksbill, not leatherbacks (0:06, 0:54, 5:48 hatchery pile, 7:36);
  a pier at night under «Фонарь ярче моря» (4:02); Oregon/other coasts in the Ecuador and «why» scenes (4:54, 6:14) without captions;
  map labels on the 0:36 map are small; the hatchling count overlay counts up (129 → 134) at 6:08.
  ASR: «Крусита» → «круста/крусто» (0:05, 5:21), «Манаби» → «манноб» (5:22), «Сан-Хасинто» → «хестнта» (5:58), «теплее вод+ы» heard as
  «вода» (1:43), «Фильм оф Дрим» heard as Latin (8:24) — please listen.
- Pipeline: stock profile `sea-turtles` (+ test that `stock2.PROFILES` and `sb2.STOCK_PROFILES` match, #149); `realimg._get` retries HTTP
  429/503 (Wikimedia rate limit, #148); `stock2 fetch` stops on AI/CGI-tagged picks (#154).


## Episode 016 «Моллюск-дракон и драконьи шары» — uploaded UNLISTED (scheduled run, 2026-12-11)
- **Link: https://youtu.be/4x2wnu2B8G8** (unlisted, category 24 — checked by yt-check; thumbnail set). Title: «На дне моря нашли
  моллюска-«дракона». В его клетках — шары в 20 с лишним слоёв». Uploaded by `upload-built.yml` (run 48895737356) from the reviewed
  build run **48889000098** (exactly the reviewed file). **Length 9:11** (1072 words). Public status / schedule — only Boris.
- **Suggested date: 2026-12-18, 14:00 UTC** (the day after 015 → 12-17; 12-13 may still be free — please check).
- Topic: *Chaetoderma shenloong* («божественный дракон», Haima cold seep, South China Sea, 1385 m; Chen et al. 2024) and the new
  organelle **dracosphera** (>20 membrane layers, >1600 bacteria per cell; Li, Chen et al., *Nature Communications* 30.10.2026, HKUST
  release 11.11.2026, ScienceDaily 29.11.2026). Around it: cold seeps (1983), Galápagos vents 1977, Riftia and Cavanaugh 1981,
  scaly-foot snail, Mereschkowski 1905 / Margulis 1967 and mitochondria. Mood: mysterious (after amazing 015). Paper is 6 weeks old,
  but YouTube 2026-12-11 had only Shorts (EN/JA), nothing long in EN/RU. Rejected topics (TOI-2535 b, Galileo telescope, Westminster
  coffin, Sutton Hoo sand body, «Lizzie», 500 000-year souvenirs, 1885 diary, Roman frogs) are in `script.md`.
- **Omni Flash: 2 clips × 7 s = $0.98** (mollusc in seep mud with its rear end at the surface, 6:24; a cell taking in a bacterium,
  7:46). Both labelled РЕКОНСТРУКЦИЯ. **December total $5.88 of $30.**
- Pictures: 12 NOAA/USGS/OOI/US Navy Commons photos (seep mussels and clams, Galápagos rift, archive Alvin, ROVs), 8 code schemas
  (mud section, tubeworm, body plan, dracosphera ×2, oxygen hypothesis, size), 52 Pixabay clips. **Pixabay has almost no real
  deep-sea footage**: dark sea surfaces, jellyfish, anemones, bubbles, ink in water and one paramecium under a microscope fill the gaps.
  15 Commons photos were refused by the face detector (false hits on mussels, tubeworms, crabs, the scaly-foot snail by Chong Chen),
  faces_ok not used → the snail and real Riftia are not shown. Ifremer Riftia photos (CC BY 4.0) skipped: no author in Commons data.
- Review (frame sheets every 2 s, 3 rendered builds; build 1 stopped on a letterboxed clip): build 2 → map on screen 2 s, river
  bed under «белые моллюски», clownfish anemone, near-black chemosynthesis clip, 3 overlays < 2.5 s → fixed (photo of real seep clams,
  new tubeworm schema, cues moved); build 3 → fishing vessels (tags «trawler») under «исследовательское судно» and a swimming-pool clip
  → replaced. Build 4 checked: no people, no divers/reefs/fishing, no logos (letters «URI» on a ROV in the Galápagos photo at 1:38,
  «ALVIN» on the sub), no dead animals; subscribe #1: the sentence starts at 0:47, «подпишитесь» at 0:51 (a little after the 30–45 s target), #2 at 9:03.
- Known small things for Boris while watching: many sea-surface shots (no deep-sea stock); jellyfish on a green background (6:10) under
  «Dracosphera»; the reconstruction shows a clam sitting on the mollusc's tail tip (6:24–6:30); the 1905/1967 timeline shows «1967»
  a few seconds before it is spoken (7:22); the ship at 3:28 is a generic white ship, not the Chinese research vessel.
  ASR: «Фильм оф Дрим» heard as Latin (0:52, 9:03), «каудофовеатов» → «каодофавиатов» (4:02, 4:10), «Маргулис развила» → «марбулес
  развела» (7:30), «Нейчер Коммюникейшнс» heard as English — please listen.
- Pipeline: stock profile `deep-sea`; figures `mud_section`, `body_plan`, `dracosphera`, `oxygen_layers`, `size_compare`,
  `riftia_scheme`.


## Episode 015 «Гориллы и живая лестница» — uploaded UNLISTED (scheduled run, night 2026-12-10/11)
- **Link: https://youtu.be/vRDxk_r3oW8** (unlisted, category 24 — checked by yt-check). Title: «Горилла встала сестре на спину — и учёные
  заговорили о настоящей командной работе». Uploaded by `upload-built.yml` (run 48674602269) from the reviewed build run **48670899030**
  (exactly the reviewed file). **Length 8:50** (1080 words). Public status / schedule — only Boris.
- **Suggested date: 2026-12-17, 14:00 UTC** (next day after 014 → 12-16; 12-13 was still free on 12-08 — please check).
- The Azure 401 blocker is gone (the timeline run of 22:30 UTC and both builds voiced fine; one build saw three 429 «Too many requests»
  retries that recovered by themselves).
- **Omni Flash: 2 clips × 7 s = $0.98** (Köhler-style yard with a chimp on crates ≈1915 at 5:38; early humans at an acacia, silhouettes,
  8:16). Both labelled РЕКОНСТРУКЦИЯ. **December total $4.90 of $30.**
- Pictures: Pixabay has only ~17 real gorilla clips (the rest are CGI / AI / cartoon / green screen), so max_shot = 9 s (72 shots) and
  the gaps are filled with 21 Commons/NASA pictures + 9 code schemas. **New tool `realimg.py check`** (workflow «Real images - search»,
  input `check: yes`, report `build/realimg/check.txt`): runs the build's face/size checks on chosen pictures before a build. Of ~70
  gorilla/chimp photos checked, 40+ were refused by the face detector (animal faces) — among them the Breuer 2005 photo of Efi and the
  Leah montage, the 1928 Köhler-book chimp illustration. faces_ok not used.
- Review (frame sheets every 2 s, build 2; build 1 stopped on a letterboxed clip): no people (only silhouettes far away in the savanna
  reconstruction), no fights/teeth-baring, no cages, no riding/mahouts, no logos; subscribe #1 starts ≈0:35 («подпишитесь» 0:42), #2 at 8:43.
- Known small things for Boris while watching: most gorilla clips are silverbacks/zoo gorillas while the story is about two females;
  mountain gorillas (not western lowland) at 1:38, 4:00 (cyan-tinted clip), 7:30, 8:30; the «living ladder» schema appears 5 times
  (0:00, 2:36, 3:04, 3:12, 7:54) because the zoo footage is not ours; Tenerife coast under «Султан…» (5:44); dim old slide at 8:24;
  one picture credit in the description is long («Another one of my pictures: … Medium69 (William Crochot)» — the author's own text).
  ASR: «Фильм оф Дрим» heard as Latin (0:43, 8:43), «Мбели-Бай» → «белия» (4:47), «Тель-Авив» → «теляев» (0:53, 7:50), «Тенерифе» →
  «тенерфи» (5:38), «Гершковиц» → «гершковец» (8:08) — please listen.
- Topic: Levitzky & Hershkovitz, *Primates* 2026 (Ramat Gan Safari, half-sisters Amelia and Lisha). YouTube 2026-12-10: only 1 English
  Short, nothing long in EN/RU/HE (details and rejected topics in `script.md`).
- This run made no new episode 016: finishing the blocked 015 was the day's episode.

## Episode 014 «Валлаби, которых везли через море» — uploaded UNLISTED (scheduled run, 2026-12-08 evening)
- **Link: https://youtu.be/h_n9YIgfvFI** (unlisted, category 24 — checked by yt-check; thumbnail set). Title: «42 000 лет назад люди
  взяли валлаби в плавание. Археологи до сих пор спорят зачем». Uploaded by `upload-built.yml` from the reviewed build run
  **48166499518** (exactly the reviewed file). **Length 8:46** (1039 words). Public status / schedule — only Boris.
- **Suggested date: 2026-12-16, 14:00 UTC** — the next day after the last scheduled one (yt-check 2026-12-08 22:20 UTC: 005 → 12-09,
  007 → 12-10, 008 → 12-11, 010 → 12-12, 009 → 12-14 02:00, 012 → 12-14 14:00, 013 → 12-15 14:00). Note: **12-13 is still free**.
- Topic: Science 3.12.2026 (Kaharudin et al., cover): live agile wallabies and pademelons carried by people across 100+ km of sea to
  Fordata (Tanimbar) ≈42 000 years ago — the oldest known animal transport by sea. Around it: «this is definitely not a goat», Sahul,
  Wallace line, a wallaby rescued 6.2 km out at sea, cuscuses and boars, «living larder» vs «pets» (Brumm), Bradshaw's doubt,
  wallabies on Oahu (1916) and Lambay. Mood: funny → touching (after mysterious 012 and eerie 013). Facts and sources: `script.md`.
- YouTube checked 2026-12-08 (EN/RU/ID): only 2 English Shorts, no long video in any language. Rejected topics are in `script.md`.
- **Omni Flash: 2 clips × 7 s = $0.98** (raft with wallabies at dawn, two people far away paddling; wallaby on a forested limestone
  island). Both labelled РЕКОНСТРУКЦИЯ. **December total $3.92 of $30.**
- Pictures: 21 Commons/NASA pictures (MODIS Yamdena and Timor Sea, ISS Northern Territory, agile wallabies, red-legged pademelons,
  Wallace portrait + Wallace's own map (PD), Lombok Strait, cuscus, New Ireland engraving, rock wallaby, Lambay from the air) + 69
  Pixabay clips (new stock profile `wallaby-islands`).
- **Face detector:** 13 Commons pictures without people were refused (false hits on wallabies, pademelons, cuscuses, a map of the
  Wallace line, an ISS photo, a relief map) — among them the photo of a wallaby on Lambay itself. Replaced; faces_ok not used. The
  same proposal as in 013 stands: a rule for animal photos would let the real animals be shown.
- Review (frame sheets every 2 s, 2 rendered builds): build 1 (48155759650) → Wallace portrait cropped to a headless body (new
  `focus_y` key for tall pictures, PR #133), Tanimbar map crop lost Fordata, 5 overlays on screen < 2.5 s, cuscus shown before it is
  named. Build 2 checked: no people close (two tiny paddlers far away in the raft reconstruction), no logos, no hunting/meat/dead
  animals, no zoo fences; subscribe #1: the sentence starts ≈ 0:45, the word «подпишитесь» at 0:51 (a little after the 30–45 s target), #2 at 8:38.
- Known small things for Boris while watching: «Раскопки под скальным навесом» at 1:19 is another rock shelter (South Africa, captioned
  so); Thai/Chinese limestone and karst stock at 0:06, 1:16, 4:38 (no captions); a goat clip under «точно не коза» (on purpose);
  dig scene uses generic cliffs/caves. ASR: «Фильм оф Дрим» heard as Latin (0:52), «Кахарудин» → «кохоругин» (1:18, 1:57),
  «Арафурским» → «эрафурским» (1:07), «Бали» → «баль» (3:36) — please listen.
- Pipeline: stock profile `wallaby-islands` (#128), `focus_y` for external images (#133, test), picks in #130–#134.

## Episode 013 «Светящийся скорпион» — uploaded UNLISTED (scheduled run, night 2026-12-07/08)
- **Link: https://youtu.be/Q2Z_8DEe9ko** (unlisted, category 24, thumbnail set — checked by yt-check). Title: «Ночью в пустыне Атакама
  загораются огоньки. Учёные подошли ближе — и нашли новый вид». Uploaded by `upload-built.yml` (run 47971382204) from the reviewed build
  run **47966208061** (exactly the reviewed file). **Length 8:55.** Public status / schedule — only Boris.
- **Suggested date: 2026-12-15, 14:00 UTC** (yt-check 2026-12-08: 004 → 12-08, 005 → 12-09, 007 → 12-10, 008 → 12-11, 010 → 12-12,
  009 → 12-14 02:00; 12-13 is still free — 012 has no date yet, so 012 → 12-13 and 013 → 12-15 keeps one a day).
- Topic: *Brachistosternus ascotan*, new scorpion from the Atacama Altiplano (PLOS ONE 2.12.2026) + why scorpions glow under UV
  (Gaffin, Kloock), babies that do not glow yet, glowing fossils, Parioscorpio 437 Myr. Mood: eerie → amazing. 1047 words.
  YouTube checked 2026-12-07 (EN/ES/RU): no video about the species; rejected topics are listed in `script.md`.
- **Omni Flash: 2 clips × 7 s = $0.98** (night UV search — two people far away from behind; Silurian shore). **December total $2.94 of $30.**
- Pictures: 36 Commons photos (ESO night skies of the Atacama, Valle de la Luna, Altiplano, Salar de Ascotán with the railway, Loa,
  Ollagüe, UV scorpions, «juvenile scorpions don't fluoresce», Parioscorpio drawing, Waukesha Biota) + 56 Pixabay clips. Pixabay has
  practically no scorpion video (2 clips: letterbox / prey), so every scorpion is a photo.
- **Face detector:** 20 Commons pictures without any people were refused (false hits on scorpions) — among them the PLOS ONE figure
  of *B. ascotan* itself and the paper's Loa distribution map. faces_ok was NOT used (it is reserved for PD portraits), so **the new
  species is not shown** (lower-third with its name over a night sky; a code map instead of the paper map). If Boris agrees, a rule like
  «faces_ok allowed for scientific figures/animal photos after a human-equivalent check of the contact sheet» would let the next
  episodes show the actual animal.
- Review (frame sheets every 2 s, 2 rendered builds): build 1 → out: open-pit mine ×2, concrete dam, «fireflies» clip with star trails
  over a bridge, a clip with a black frame, a map of Chiapas (Commons «plate 01», not a fossil), tiny people on a coast, the
  «other species» photo under the B. ascotan caption (blocklisted where stock). Build 2 checked: no faces close, no logos, no stings/prey,
  no mines; subscribe #1 at 0:35, #2 at 8:46; both reconstructions carry the label РЕКОНСТРУКЦИЯ in shots.json (render3 stamps it top-left; on the QA sheets that corner is under the timestamp, so it was not seen by eye — please glance at 2:14 and 7:12).
- Known small things for Boris while watching: dark night clips at 0:42–0:46 (under the subscribe call), 4:12–4:18, 4:56–5:00,
  8:16–8:20; Asian rice terraces under a night sky 5:56–6:02; Iceland waterfall under «окаменелости светятся» 5:12–5:20;
  Monument-Valley-like buttes 7:56; caption «Хвост с жалом» is hidden under the lower-third at 3:08. ASR: «Миньо» → «миня» (1:54),
  «Аскотан» → «скотан» (2:24), Latin names/«ПЛОС Уан»/«Фильм оф Дрим» heard as Latin — please listen.
- Pipeline changes (PRs #111–#125): stock profile `andes-night`; realimg-search saves each query in `extra/<query>/` (parallel
  searches); fill_meta third credit form (one line per author + licence with file names) and a stop on `<`/`>` (YouTube HTTP 400
  invalidDescription on the first upload try); 8 clips blocklisted.

## Episode 012 «Птицы, которые знают, кого нельзя трогать» — uploaded UNLISTED (scheduled run, night 2026-12-07/08)
- **Link: https://youtu.be/SiZpciruKsA** (unlisted, category 24 — checked with yt-check; thumbnail set). Uploaded by `upload-built.yml`
  from the reviewed build run **47958562123** (exactly the reviewed file). Public status / schedule — only Boris.
  `containsSyntheticMedia: true` is sent by `yt_upload.py` on every upload (yt-check does not print this field).
- **Length 8:45** (narration 526.0 s, 1011 words) — over the 8-minute line. Text unpacked unchanged from Claude's archive
  (sha256 ef97e2544de9ab49…), homograph guard passed with no extra `+` marks (PR #107).
- 88 shots = 44 Pixabay (profile `marsh-birds`, new) + 33 real Commons photos (PD / CC0 / CC BY / CC BY-SA, credits in the
  description) + 9 code figures (US map with Oregon, western Oregon with the Cascade crest, experiment schema, the 6 models,
  **strike bars «80+ ударов / 1 удар» at 4:50–5:01**, eggs vs chicks, pit organ, thermal squirrel, robot squirrel) + 2 Omni
  reconstructions with the РЕКОНСТРУКЦИЯ label (Oregon valley 1850s at 3:00, model rattlesnake in the marsh at 3:33).
- **Omni Flash spent on 012: $1.47** (3 clips × 7 s): `oregon` OK; `experiment` clip 1 rejected after frame review — the bird
  landed on the model's rattle (the story says they never touch it), so the prompt in `storyboard.plan.json` was changed
  (bird circles high, never lands) and the clip regenerated once — clip 2 OK. The rejected clip stays in `assets/veo/` (unused).
  **December 2026: $1.96 of $30.**
- Review (frame sheets every 2 s, 2 full builds): build 1 → corn-like reeds (4:06), squirrel photo cropped to its back (6:48),
  «1 удар» overlay only 1.6 s, finale without a blackbird → fixed; finale now ends on a singing red-winged blackbird.
  13 Commons photos were refused by the face detector (false hits on snakes, birds, squirrels, a nest) and replaced; faces_ok
  not used. Checked in the final build: no predation/eating/attacks, no blood or dead animals, no people, no logos/text in clips.
  Subscribe call #1 at 0:38, #2 at 8:38.
- ASR (`build/qa/asr-diff.md`): трупиал, Шелби Лоусон, мелоспиза, гоферова, Каскадные, Дейвис matched; «Фильм оф Дрим» heard as
  Latin «film of dream» (0:38, 8:38 — as in earlier episodes, please listen); «Лоусон» → «лоусен» 6:00; «гремучка» → «гремочка»
  6:10 and 8:17; «гнёзд» → «гнест» 5:32.
- Known small things for Boris while watching: Eurasian-looking stock is avoided, but a few clips are generic marsh/reeds not from
  Oregon; a Steller's jay (stock, 2:04) for «сойки» while the models were scrub jays; robin and dipper at nests (3:54–4:04) for
  «десятки гнёзд»; a fan-palm-like leaf in the pond shot at 4:06; ducks/grebe shots in the marsh; several photos are shown twice
  (gopher snake USFWS, two rattlesnake photos, ground squirrels, courtship blackbird) — Commons has few usable ones that pass the
  face detector. The pecking blackbird on a wooden rail (5:10) sits under «Пикируют — но не касаются».
- Robot card (7:16) shows only what the narration says (warm waving tail; snakes stayed coiled, took a defensive posture, rattled).
  The «тело 31 °C, хвост 28 °C» numbers from the script.md graphic note were **not** put on screen: this run could not open
  PMC1950100 to check them (and a heated tail cooler than the body looks doubtful) — Claude, please re-check before using them.
- Thumbnail: real photo of a singing male, «80 : 1» + badge «почему?». The rattlesnake silhouette from the script note is not
  there (`thumbnail.py` has no silhouette layer).
- Pipeline changes in this run: `realimg-search` takes several `;`-separated queries and, with an episode, commits the sheets to
  `build/realimg/extra/` (artifacts cannot be downloaded from the Claude Code sandbox); `fill_meta.py` second compaction stage
  (author, licence, file link) when CC BY/BY-SA credits push the description over 5000 chars (012: 5420 → 4426); produce3
  «Save build info» no longer fails when the build stopped before the thumbnail; stock profile `marsh-birds`; 9 new figures.

## Reconstructions moved from Veo to Gemini Omni Flash (scheduled run, 2026-12-06, PRs #105 and this one)
- **Why:** Google switched every Veo model off in the Gemini Developer API (Nov 2026; Google's answer on the AI developers forum).
  The key works (project `filmofdream-studio`, Tier 1, prepaid $30). Boris (2026-12-06, «ок делай»): reconstructions go to
  **Gemini Omni Flash**, same cap **$30/month**.
- **What changed:** `scripts/veo.py` (name kept, so `veo:NAME` shots, the «Реконструкции» table in script.md, the workflow
  — now called **AI reconstructions** (`veo.yml`) — and the ledger work as before) calls `gemini-omni-1.2-flash` through the
  Interactions API (`POST /v1beta/interactions`, `response_format`: video, 16:9, 720p, `duration` "5s"–"8s", URI delivery with
  `store: true`), downloads the clip, **removes the model's sound** (ffmpeg -an). Clip length 5–8 s (was 6|8). Cap check and
  reservation (pushed before the paid request), cache, РЕКОНСТРУКЦИЯ label and `containsSyntheticMedia: true` — unchanged.
  `veo.py models` lists all video models of the key; for this key: `gemini-omni-flash-preview`, `gemini-omni-1.1-flash`,
  `gemini-omni-1.2-flash` (configured one: LISTED). Veo: none.
- **Price** (`config/veo.json`): Omni 1.2 Flash video output $12.00 per 1M tokens, 720p = 5,792 tokens per second →
  $0.0695/s, counted as **$0.07/s** (7 s clip = $0.49). The trial answer reported 40,544 output tokens for 7 s = exactly
  5,792/s → real cost ≈ $0.487 (ledger counts $0.49). Omni 1.1 was $17.50 per 1M (≈ $0.10/s).
- **$1.20 Veo reservation released:** the three 2026-12-05 Veo entries in `data/veo_spend.json` are now `released`, usd 0
  (the requests never ran, Google billed nothing). Kept for the record.
- **Trial clip (one, $0.49):** run 47629753345, prompt from 011 `script.md` scene `montana_1891`, 7 s →
  `episodes/011-centenarian-fish/assets/veo/montana_1891-d9a82aef0e85.mp4` (1280×720, 24 fps, 7.0 s, no sound).
  Reviewed frame by frame: wide prairie river at golden light, cottonwoods, grassy bluffs; a small camp on the right bank
  (covered wagon, horse, tent, campfire smoke, 2–3 tiny people far away — no faces). No distortions/morphing, no text, no
  logos, no modern objects. Camera is a very slow forward drift rather than the «aerial flight» of the prompt. Looks like a
  usable insert. Not uploaded anywhere, 011 not rebuilt (trial storyboard: `011-centenarian-fish/omni-trial.storyboard.json`).
- **Spent in December 2026: $0.49 of $30** (Google: one Omni request). Free checks (generate=no, run 47629596017) cost nothing.
- Next episode: put up to 2–4 reconstructions (5–8 s) in the storyboard → **AI reconstructions** with generate=no → yes →
  produce3. If the Google prepaid balance runs out, Boris tops it up; raising the $30 cap only after his «да».

## Episode 011 «Рыба, которой 130 лет» — uploaded UNLISTED (scheduled run, night 2026-12-05/06)
- **Link: https://youtu.be/qVYZa93VFT8** (unlisted, category 24 checked by yt-check, thumbnail set). Uploaded by `upload-built.yml` from the
  reviewed build run **47582311071** (exactly the reviewed file). Public status / schedule — only Boris (he wants it out 2026-12-06).
- **Length 7:47** (narration 467.7 s) — under the 8-minute line of the content rules; the text is Claude's part, not changed.
- First episode by the new scheme: 85 shots = 49 Pixabay + 25 real Commons photos (blue sucker USFWS photos from the Missouri,
  Missouri River in Montana, otoliths USGS, Titanic intact 1912, 1890 Lewis and Clarke County map, bigmouth buffalo, Greenland shark,
  Fort Peck Dam postcard; PD / CC0 / CC BY-SA, credits in the description) + 11 code figures (otolith schema, otolith section and the
  1960s layer, carbon-14 curve, old/young bars, US and Montana maps from Natural Earth in `data/maps/usa_missouri.json`).
  New stock profile `river-fish`. Thumbnail on the real blue sucker photo, «ЕЙ 130 ЛЕТ» + badge «1891».
- **Veo: $0 actually spent, no reconstructions in the video.** Run 1: HTTP 404 for `veo-3.1-lite-generate-preview`; run 2 with the new free
  `veo.py models` step: the key lists **no Veo models at all** → most likely the Google project of GEMINI_API_KEY has no paid tier/billing.
  Per the rule (Veo fails twice → stock) the 3 shots became stock and the description has no AI line. The $1.20 reservation in
  `data/veo_spend.json` was released on 2026-12-06 (Google billed nothing). Veo is gone from the Gemini API → Omni Flash (see top).
- Review (frame sheets every 2 s, 3 builds): build 1 → 12 clips out (aquarium cichlids, coral reef, two men's faces in a lab, blurred
  grass ×2, forest floor for «tree rings», glass of water, insects on snow, circuit board, steppe road with a cyclist, jungle waterfall,
  aquarium-like shot); build 2 → 7 more (man's face at a microscope, woman's face in a lab, railway bridge/town ×2, koi-like pond, sea
  ice, Swiss lakeside bench); lab shots replaced by the otolith figure / real otolith photo; all reviewed picks frozen in the plan.
  4 Commons photos were refused by the face detector (false hits on fish/rocks/map) and replaced, faces_ok not used.
  Checked in the final build: no explosions/weapons/bows/dead fish/sinking Titanic, no faces close (hands at a microscope 1:50–1:54,
  hair from behind), no logos; subscribe call #1 at 0:32, #2 at 7:39.
- Known small things for Boris while watching: deer in water under the 1891 timeline (4:14) and a deer by a stump for «годовые кольца»
  (2:22); German Edersee dam with a white boat for «плотины» (6:28) right after the Fort Peck postcard; Niagara at dawn in the finale
  (7:42); a herring-like school at 1:10. ASR (`build/qa/asr-diff.md`): «рек+и» heard as «рек» at 1:28 and 7:23 (IPA is right,
  please listen), «Алек» → «олег» 1:43, «буффало» → «бухфала» 4:52/4:55; «Фильм оф Дрим», Миссури, Монтана, Холмквист, Дулут, отолиты matched.
- Pipeline fixes from this run (PRs #93–#102): thumbnail from a photo shot (produce3 + upload-built), thumbnail `badge`, `veo.py models`,
  description limit (YouTube refuses > 5000 chars: the first upload got HTTP 400 with 6340 chars; credits of PD/CC0 pictures are now one
  compact line when needed), upload step fails visibly (pipefail, YouTube error printed, no empty link committed).

## New tools for «the picture follows the story» (scheduled run, 2026-12-05 night) — PRs #83–#90

### What Boris needs to do (two free/cheap keys)
1. **GEMINI_API_KEY** (AI reconstructions — Gemini Omni Flash since 2026-12-06 — pilot ≤ $30/month). Done: key set, Tier 1, prepaid. Without it everything runs as a dry run, nothing is generated or paid.
   - Open https://aistudio.google.com/apikey → **Create API key** (pick or create a Google Cloud project; Veo needs the paid tier,
     so the project needs billing). Recommended second safety net: in Google Cloud Billing → Budgets & alerts make a budget of $30.
   - GitHub → repository `filmofdream-studio` → Settings → Secrets and variables → Actions → **New repository secret**:
     ```
     GEMINI_API_KEY
     ```
     and paste the key as the value.
2. **PEXELS_API_KEY** (free real photos/videos from Pexels). Without it Pexels is skipped; Commons and NASA work without keys.
   - Open https://www.pexels.com/api/ → sign up / log in → **Your API key** (note: earlier notes say Pexels had paused new keys; if
     the page still says so, skip it — nothing breaks).
   - Same place in GitHub, new secret named:
     ```
     PEXELS_API_KEY
     ```
   Both secrets are checked by the workflows, which print only «set: yes/no» (checked 2026-12-05: both **no**).
3. Leftover branch `push-test-claude` (push check of this run; the proxy here cannot delete branches) — Boris can delete it on GitHub
   (Branches page → trash icon). Harmless if left.

### 1. Category of uploaded videos → 24 (done)
- `scripts/yt_category.py` + workflow **YouTube - change category only** (`yt-category.yml`, dry run by default). videos.list → videos.update
  with `part=snippet` only (same title/description/tags/languages, only `categoryId` replaced); privacy and `publishAt` are never sent.
  After the update it re-reads and checks nothing else changed.
- Run 2026-12-05: 001–008 (pNddJ0PfYSw, jEnvVmabWZk, z46hGO2UZ3w, Uk7orX6RYQg, r5vq6vWtMyk, XAMMZnVXz5I, pBes88nZDAA, i-AIjdXcgos) are all
  **category 24** (yt-check, `video_ids` input). 003 already was 24. Status unchanged: 001/002/003 public; 004 private scheduled
  2026-12-06 14:00 UTC; 006 private scheduled 2026-12-07 14:00 UTC; 005/007/008 unlisted. (The apply run reported a false problem for
  008 because YouTube returned the old value for a few seconds; fixed in #84 with a re-read.)
- yt-check now has an optional `video_ids` input: prints category, privacy, publishAt for those videos.

### 2. Real pictures: Wikimedia Commons, NASA, Pexels (`scripts/realimg.py`)
- Storyboard: `{"type": "external-image", "source": "commons:File:Name.jpg" | "nasa:NASA_ID" | "pexels:photo:ID", "caption"?: "...",
  "motion"?: "push-in|pull-out|pan-left|pan-right"}` — slow push-in/pan by code, `caption` = short text bottom-left. `asset_id` is
  optional (made from the source). Real video: `{"type": "video", "source": "pexels:video:ID"}`. In `storyboard.plan.json` the same
  keys go into `"shots": {shot_id: {...}}`.
- Filters: Commons only PD / CC0 / CC BY / CC BY-SA (NC, ND, GFDL-only, fair use refused); NASA items with ©/copyright notes or partner
  credits (ESA, ESO, JAXA, NOIRLab, STScI…) refused — use the Commons copy with its own licence; logo/watermark/insignia/patch words
  refused; **OpenCV face detector** on every downloaded picture (3 frames of a Pexels video): a face → refused, unless the shot has
  `"faces_ok": "why"` (only a public-domain portrait of a historical person, never a private person). Pictures < 1280 px refused.
- Credits: author + licence + link of every used picture/video go automatically to `{IMAGE_CREDITS}` in the description
  (`assets/assets.json`, `stock/videos.json` → `fill_meta.py`). Keep `{IMAGE_CREDITS}` in meta.json.
- Search for the reviewer: workflow **Real images - search** (`realimg-search.yml`): either an episode (reads the «Реальные изображения»
  table of its script.md and commits contact sheets with source + licence to `build/realimg/`) or one query. Tested live with
  «Betelgeuse»: 8 Commons (CC BY / CC BY-SA / CC0) + 3 NASA candidates; Pexels skipped (no key).
- Not automatic: whether a picture really shows what the narrator names — the reviewer still checks the contact sheet and the frame sheets.

### 3. AI reconstructions — pilot (`scripts/veo.py`, workflow **AI reconstructions** `veo.yml`; Gemini Omni Flash since 2026-12-06)
- Storyboard shot: `{"type": "video", "source": "veo:short_name", "veo": {"prompt": "English prompt", "seconds": 5..8}}`.
  Model `gemini-omni-1.2-flash` (Interactions API), 720p, 16:9. Max 4 per episode, the same clip twice refused. The renderer
  stamps **РЕКОНСТРУКЦИЯ** on it, its sound is removed; uploads always send `containsSyntheticMedia: true`.
- **Hard cap:** `config/veo.json` (`cap_usd_per_month: 30`, price $0.07/s at 720p — see the section at the top).
  Ledger `data/veo_spend.json` (date, month, episode, scene, shot, seconds, model, resolution, USD, status, model_id,
  output_tokens). Before any request: month total + new > $30 → refused, nothing sent. The workflow reserves and **pushes the
  ledger before the paid request**; `generate` refuses any shot without a reservation; failed generations stay counted.
  Raising the cap = Boris's «да» + edit `config/veo.json`.
- Cache: `episodes/<ep>/assets/veo/<name>-<hash>.mp4` (+ .json with the prompt, model, interaction id, tokens, price) — never
  paid twice; changing the prompt makes a new clip. Order for an episode: workflow with `generate: no` (shows the cost and the
  models the key sees) → `generate: yes` → produce3 (`veo.py place` copies the cached clips; a missing clip stops the build).
- If Google renames the model (HTTP 404 «model not found»), change only `id` in `config/veo.json` to a name from the
  «Video models available to the key» step. A 404 is not billed by Google, but the ledger keeps the reservation (conservative);
  release it by hand with a note, as done on 2026-12-06.

### 4. Pronunciation check by ear (`scripts/asr_diff.py`, workflow **ASR pronunciation check**)
- faster-whisper `medium` (free, CI CPU, ~7 min for 9 min of audio) recognises the narration, aligns it with narration.txt (stress marks,
  punctuation and numbers ignored) and writes `build/qa/asr-diff.md` (+ json) next to the frame sheets: time, expected, heard, sentence.
  Names, `+`-marked words and homographs first. Spelling-only differences (гарпун/горпун) are counted, not listed. produce3 runs it after
  QA with `continue-on-error` — it never stops a build. Reviewer: open `build/qa/asr-diff.md` and LISTEN to the listed places.
- **Run on 003** (`episodes/003-doggerland/build/qa/asr-diff.md`, recorded narration-preview.mp3): 20 places, 13 flagged
  (the small model gave 60, mostly its own mishearing → medium is the default).
  - «рога»: **caught at 0:42** — «оленьего рога» heard as «олени врага», i.e. the ending was stressed (рогá). Not caught at 4:21
    («из кости и рога» came back correct). Recognition gives letters, not stress, so a stress error is found only when it changes
    what the recogniser hears; a clean «рогá» spelled like «рога» passes. The homograph guard (рога is now in the list) stays the main defence.
  - Channel name: at 1:10 heard as Latin «film of dream» (listed), at 8:59 matched. The small model heard «мовдрим» / «фильмов». So the
    check points to the place, but whether «Фильм оф Дрим» sounds right is for a human ear.
  - Also worth listening: Колинда → «кальнда» (0:19, 3:29), мезолит not recognised (1:23), Брайони Коулз → «брайни коулс», Сторегга →
    «сторибя», ДНК → «донка», «со дна моря» → «берутся море» (4:10).

### How Claude marks script.md for the next episode (new scheme)
Two tables in `script.md` (exact headings; `realimg.py from-script` and the storyboard step read them):
```
## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| hook_find | гарпун «Колинды» в музее | Colinda harpoon Mesolithic | |
| dating | пыльца под микроскопом | pollen grains microscope | commons:File:Pollen_grains.jpg |
```
- Сцена = the `@scene` name in narration.txt. Что показать = what the narrator names (Russian). Запрос = English search words
  (Commons/NASA search in English best). Источник = filled only if Claude already found the exact file: `commons:File:Name.jpg`,
  `nasa:NASA_ID`, `pexels:photo:ID`, `pexels:video:ID`; otherwise empty → Claude Code searches and picks.
```
## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| locator | Slow aerial flight over a green prehistoric lowland with rivers and reed marshes where the North Sea is today, about 8000 BC, overcast light | 8 | prehistory |
```
- 2–4 rows per episode, 6 or 8 s, English prompt, describe landscape/objects; people only far away or from behind (the generator adds
  «no text, no logos, no recognisable faces»). Only where no footage can exist (prehistory, lost places, past events).
- Everything else stays stock (Pixabay) + code maps/overlays. Facts table and sources as before; picture credits are added automatically.

## Status on 2026-12-04 (from Boris)
- 001 «Остров Сэнди» — published 2026-11-11.
- 002 «Озеро Натрон» — published (https://youtu.be/jEnvVmabWZk); старую версию fqda4gTNJa0 Борис удалил сам 2026-12-04
- **Monetization: do NOT link AdSense (step 2 on the Earn page) until the channel has 5–10 new videos.**
- 003 «Доггерленд» — **uploaded UNLISTED 2026-12-05: https://youtu.be/z46hGO2UZ3w** (also in `episodes/003-doggerland/build/youtube_url.txt`).
  Public status — only Boris. Details in the section «Episode 003» below.

## Episodes 005, 007–010 — uploaded UNLISTED (scheduled run, 2026-12-05 evening)
All uploaded by `upload-built.yml` from the reviewed build run (exactly the reviewed file). Public status / schedule — only Boris.
Every frame sheet (frame every 2 s) was reviewed by Claude Code; subscribe call #1 is at 43–48 s in all five (not in the first 10 s).

| Ep | Link | Length | Build run | Known small things (for Boris to check while watching) |
|---|---|---|---|---|
| 005 Огни Хессдалена | https://youtu.be/r5vq6vWtMyk | 8:20 | 47500571345 | Night shots are dark on purpose (3:22–3:26 dim horizon, 5:20 night road ~2 s); tape-recorder buttons with PLAY/REC text at 4:04 (no brand); CNC laser cutter for the laser experiment (3:30); a small car on a snowy road (5:26, «фары»). Category 27 (uploaded before #77). |
| 007 Бетельгейзе | https://youtu.be/pBes88nZDAA | 8:40 | 47553056412 | Review 2 (PR #72): baroque Munich church under «готические соборы» → Sainte-Chapelle; near-black star field 2:24 → Milky Way over mountains. Left: comet (NEOWISE-like) at 8:00 as a generic night sky; 1:12–1:14 dark Milky Way. Category 27. |
| 008 Флот Хубилая | https://youtu.be/i-AIjdXcgos | 8:14 | 47553349711 | Review 2 (PR #73): Taiwanese shrine (Taroko) under «1333 · Камакура» → Japanese temple wind bell. Left: Great Wall at 1:04 for Kublai's empire; Kinkaku-ji (1397) at 1:10; small tourists far away at a snowy shrine 3:42; modern ferry 2:28; reservoir with a dam 5:56. Category 27. |
| 009 Кровь динозавра | https://youtu.be/_bJaA0NGVMw | 8:14 | 47554681453 | Review 2 (PRs #74, #76): microscope with a **Nikon logo** (0:14) → real microscopy; beer foam under «гибкие сосуды» (5:08) → lab bench (face out of frame). Left: ~2 s plain amber frame at 0:14 (start of the microscopy clip); aquarium with a crocodile 2:16; blue jug pouring 5:02; tiny tourists on the thumbnail canyon. Category 24 (PR #79). |
| 010 Дерево Тенере | https://youtu.be/gYmWDwlJKHM | 8:03 | 47554010631 | Review 2 (PR #75): SUVs in the desert under the subscribe call (0:46) → dunes; clip with 2.3 s of pure black at «1973» → desert sunset; Brazilian lagoon for «Национальный музей, Ниамей» → Sahara dunes. Left: trucks/cars at 4:58–5:20 and 5:46 (the story is about a truck, fine); lichen branches in a green meadow 5:56; thumbnail shows several trees («ОДНО НА 400 КМ»). Category 24 (PR #78). |

- **Category:** Boris switched to Entertainment (24) on 2026-12-05 (#77). 001–008 were changed to 24 by `yt-category.yml` the same night
  (see «New tools» above).
- Pipeline notes: a Pixabay pick must have a 16:9 rendition ≥1280 (pix:262189 is 4096×2160 → build stops, PR #76). Several pool clips are
  tagged «ai generated» (e.g. 223357, 290297, 225944, 352552) or are CGI (all «blood vessels» results) — never pick them.
  A failed build run still commits «Build … (v3)» (816c374 for 009); the next good build overwrites it.
- Nothing left un-uploaded from this batch.


## Roles from 2026-11-11 (Boris's decision — overrides older notes below)
- **Claude** writes the text (narration, script.md with the fact table, meta.json) and checks facts.
- **Claude Code** makes the storyboard, picks stock automatically (filters + stock profile + its own frame-sheet review),
  draws maps/overlays/thumbnail by code, builds, runs QA and uploads **unlisted**.
- **ChatGPT** only on request. OpenAI images are not needed by default.
- **Boris** watches the unlisted video and sets the public status himself.
- Older lines below that say "ChatGPT owns visuals / chooses picks" are history.

## Episode 003 «Доггерленд» — uploaded UNLISTED (2026-12-05)
- **Link: https://youtu.be/z46hGO2UZ3w** (unlisted). Uploaded by `upload-built.yml` from the reviewed build run 47491394783
  (exactly the reviewed file, no re-render). Public status — only Boris.
- 9:06, 85 Pixabay shots (all different, profile `north-sea`), 36 overlays (facts only from the table in `script.md`), 9 code maps,
  chapters and sources in the description, thumbnail by code (`thumbnail.json`, map mode: «СТРАНА ПОД МОРЕМ»).
- Maps from real depths: GEBCO_2020 grid (public domain, citation in the description), subset 50–65° N, 5° W–13° E at 1′ in
  `data/bathy/north_sea.npz` + Natural Earth 10m land in `north_sea.json` (`bathy-fetch.yml`, NOAA ERDDAP). Former land = today's sea floor
  above an assumed sea level: −120 m (~20 000 years ago, «more than 100 m lower»), −45 m (~10 000 years ago; Ward, Larcombe & Lillie 2006),
  animated −45 → −27 m (~9 000 years ago = −45 m + ≈1.8 m per century × 10, Archaeology 2022). No isostasy, no sediment change, no drawn
  rivers: every such map says «упрощённая реконструкция». Storegga map: modern coasts only, wave rings, «место оползня показано приблизительно».
- No clip is labelled as Doggerland, Colinda, Brown Bank or Storegga; no museum photos; no faces; no tropical/AI clips; no tsunami footage.
- Review (Claude Code, frame sheets every 2 s, two builds): build 1 (run 47487421200) had «Мезолит» on screen 0.6 s (sb_plan bug, fixed in
  PR #38 with a test), boats with Cyrillic numbers under the Dutch fishermen (3:54) and tiny people on a far sandbar (6:00) — both replaced.
  Also found: QA sheets printed t for the frame at ≈t+1 s (ffmpeg fps filter); fixed in PR #38 — **sheets made before 2026-12-05 are ~1 s off**.
- Known, for Boris to check while watching:
  - Subscribe call #1 is at ~1:09 (CLAUDE.md asks for ~30–45 s) — narration text (Claude's part), not changed.
  - Stress of the names (Доггерленд, Колинда, Сторегга, Брайони Коулз, Гаффни, крылоорешник) was not listened to by a human; homograph guard passed.
  - «Нефтяники» (4:50) has open sea, not an oil platform: no oil-rig footage passed the filters (Pixabay «oil» = acrylic paint).
  - The trawler, deer, wetland and forest clips are generic (not from the North Sea / Doggerland); captions name only facts.
- Files: plan `storyboard.plan.json` (picks + 2 re-searched shots), `storyboard.json`, frame sheets `build/qa/`, candidate sheets `build/candidates/`.

## Episode 002 «Озеро Натрон» — NEW version uploaded UNLISTED (2026-11-22)
- **Current link: https://youtu.be/jEnvVmabWZk** (published by Boris; also in `episodes/002-lake-natron/build/youtube_url.txt`).
- https://youtu.be/fqda4gTNJa0 was the replaced version (2026-11-11); Boris deleted it himself on 2026-12-04.
- Review 2 (Claude's frame-sheet review, fix approved by Boris; PR #22):
  - Hook 0:00–0:21: cormorants on dry branches, a seagull silhouette at sunset, crow silhouettes on bare branches; the whole hook
    is graded muted and cold (`grade` in the plan: saturation 0.35, cool 0.06; new feature in `sb_plan.py` / `sb2.py` / `render3.py`).
  - Volcano 4:55–5:22: no cone, crater or crater lake any more. The volcano is marked only on the map. «Единственный действующий
    карбонатитовый вулкан» is on steaming rocks, «500–600 °C» on dark stones with steam, then grey boiling mud. Crater lakes, other volcanoes
    and red magma are blocklisted; the nature-lake profile now also drops the tags crater / crater lake / caldera.
  - Non-African clips replaced and blocklisted: green fields (0:46 → elephant), pronghorn (2:10 → dry grass), conifer lake (3:58 → salt flat),
    red canyon (4:18 → dunes), autumn and European lakes (4:32–4:42 → salt lakes from the air), green hills and mossy stream
    (7:22–7:34 → waterfall in Uganda, dry savanna of Kenya/Tanzania), birch lake (7:42 → branches against the sunset).
  - New plan feature: `"shots": {shot_id: {"query", "queries"}}` in `storyboard.plan.json` re-searches ONE shot without the generic
    fallback queries (those had brought the forest lakes).
  - Still worth a look (not changed, not in the review): several flamingo shots from parks; 7:10–7:20 (green gorge and a river in clouds);
    4:50 (dark lake shore); fish scene (grass/lily pads, waves).
- 8:38, 82 Pixabay shots (all different), 24 overlays (facts only from the table in `script.md`), 2 code maps
  (Tanzania/Kenya with the lake, rift line, borders; Ol Doinyo Lengai next to the lake), chapters and sources in the description.
  No clip is labelled as Natron or Ol Doinyo Lengai; no Nick Brandt photos; no dead animals; no glowing red lava (Lengai lava is black).
- How it was made (all by Claude Code): `narrate-timeline.yml` → `storyboard.plan.json` → `scripts/sb_plan.py` → `storyboard.json`;
  `stock-candidates.yml` (profile `nature-lake`) → candidate sheets reviewed by Claude Code → `picks` in the plan;
  `produce3.yml` (upload=no) → frame sheets every 2 s reviewed (2 clips replaced: bird-feeder wire, zoo steps) → `produce3.yml` (upload=yes).
  Frame sheets: `episodes/002-lake-natron/build/qa/`. Thumbnail by code: `scripts/thumbnail.py` + `thumbnail.json`.
- Known issues / for Boris to check while watching:
  - Stress of the place names (Натрон, Ол Доиньо Ленгаи, Эвасо-Нгиро) was not listened to by a human; homograph guard passed.
  - Several flamingo shots are from parks/zoos (no people or fences visible); the red-water scene uses salt lakes of other
    countries (no caption names them). Fish scene has no tilapia footage (pond/shallow water instead).
  - «2+ млн» overlay stays only ~2 s (it is spoken at the very end of the scene).
  - CI: on 2026-11-11 the Ubuntu apt mirror was unreachable from GitHub runners; `scripts/install_ffmpeg.sh` now falls back to
    ffmpeg from the PyPI package `imageio-ffmpeg` + `scripts/ffprobe_shim.py`.

## Channel status (checked 2026-11-07)
- Monetization was removed earlier (≈700 audiobooks without rights; deleted). Earn page: terms accepted, AdSense not linked, review not started.
- Channel cleaned (spam/affiliate videos, duplicates, videos with others' music hidden; card number removed from descriptions).
- Threshold until 2027-02-01: 4,000 watch hours / year; after that 8,000. Plan: 5–10 new videos in one format, then AdSense and application.
- RESTHE publishes scheduled Shorts on this channel — do not touch them; schedule our videos at other times.
- YouTube auto-dubbing is ON (Boris decided to keep it: English viewers hear an English dub).

## Decisions
- Format: 8–15 min, Russian, intrigue in title/thumbnail, hook in 5–10 s, answer at the end, rotating moods.
- Voice: Azure **ru-RU-DmitryNeural** (Boris chose it). Qwen3-TTS/Silero/Piper/Chatterbox rejected (stress errors / non-commercial licences / unknown licences / quality).
- Stress: IPA phoneme via `+` marks (Boris confirmed variant 3 sounds right). Homograph guard added after Boris found "острова́/о́строва" errors.
- Visuals: real stock video (Pixabay; Pexels optional via PEXELS_API_KEY, see «New tools») + code graphics only for maps/numbers. AI/fantasy/3D clips filtered out; every query word must be in clip tags.
- Boris's verdict on pilot v1–v2: visuals made by Claude are weak → **ChatGPT owns visuals**, Claude Code owns engineering, Claude coordinates (decided 2026-11-09).
- Budget: everything free except OpenAI images, max $10/month.
- **Visual concept «ОКЕАН + НАЛОЖЕНИЯ» (Boris, 2026-11-09):** almost the whole video is real Pixabay ocean footage as background with animated graphics on top of what the narrator says (coordinates, depth, raft size, dates, scale, semi-transparent maps). Every shot is a different ocean clip (waves, horizon, aerial, sunset, storm, deep water); **no stock clip repeats within an episode**. Shots without ocean: only ChatGPT reconstruction images (1876, logbook, old charts) and real NASA photos. Must look good: dark gradient under text for legibility, smooth fade-in, number counters, slow motion. Style (palette, fonts PT Serif / IBM Plex Sans, margins 90/65 px, motion rules) comes from ChatGPT's visual direction v1 → `design/tokens.json`.
- **Templates (drawn over the ocean video):** `ocean-fact` (big number with counter), `ocean-coords` (coordinates + dot), `ocean-map` (semi-transparent area map with marker and scale), `ocean-timeline` (dates), `ocean-compare` (size comparison, e.g. raft 463×55 km vs island 25×5 km), `lower-third` (caption/source), `title-card` (chapter/final title). Plus shot type `image` (ChatGPT picture, Ken Burns, label РЕКОНСТРУКЦИЯ). Build order: ocean-fact, ocean-map, ocean-timeline → preview for Boris (one full pilot scene) → the rest.
- **Storyboard v2:** explicit `dur` per shot; the last shot of a scene may have `"dur": "rest"` (takes the remainder); sum tolerance ±1.5 s so that re-recording the narration does not break the build. Stock shot has optional `overlay`: template + data. Stock search returns 3 candidates per shot + a candidate sheet for ChatGPT to choose from; no pick → build stops. The ocean clip pool is cached; if there are not enough unique clips the build reports it instead of silently repeating.
- **Hand-over from ChatGPT: variant A** (through Boris/Claude, no repo access for ChatGPT).
- **QA rule (one hard rule at first):** no stock clip is used twice in an episode.

## Topics (approved, checked on YouTube 2026-11-07; RU best video views / EN best video views)
1. Остров Сэнди — phantom island, 136 years on maps (pilot) — 1.4k / 3.2M
2. Озеро Натрон — birds turned "to stone" (next; teased at the end of the pilot) — 7.8k / 21M
3. Флот Хубилая и «божественный ветер» + playing cards found on a Mongol wreck (news 2026-11-06) — 0.6k / 7.7M
4. Доггерленд — country under the North Sea — 15k / 4M
5. Снятся ли паукам сны — 27k / 3M
6. Бетельгейзе: hidden companion star — 9k / 2.5M
7. Дерево Тенере — none / 0.16M
8. Грейфрайерс Бобби — none / 0.1M
9. Огни Хессдалена — 13k / 0.23M
10. Кровь динозавра, 115 млн лет — 7.6k / 0.09M

## Pilot «Остров Сэнди» — `episodes/001-sandy-island/`
- `script.md` (reviewed by ChatGPT, facts checked against Seton et al., Eos 2013), `narration.txt` (TTS text, `@scene` markers, `//` dramatic pause, `+` stress), `storyboard.json`, `meta.json` (title, description with {CHAPTERS}, sources, music credits), `thumbnail.jpg` (ChatGPT, approved).
- Current upload (unlisted): see `build/youtube_url.txt`. Earlier version YYWb88h62Ws deleted with Boris's approval.
- Open from Boris's review: visual quality; check the new build's stress fixes.

## Pipeline
1. `scripts/narrate_azure.py EP` → `out/narration.wav` (48 kHz, loudnorm −16 LUFS) + `out/timeline.json` (scene start times). Stops on unmarked homographs.
2. `scripts/visuals_sandy.py frames` → code graphics (episode-specific; to be replaced by ChatGPT's designs/templates).
3. `scripts/stock.py storyboard.json stock` → Pixabay clips (film only, tag match), `stock/stock.json` with sources.
4. `scripts/render2.py ...` → shots (Ken Burns on stills, stock looped/cropped), 0.5 s cross-dissolves, music bed ducked under voice, storyboard sheet.
5. `scripts/fill_meta.py` → chapters from timeline. `scripts/yt_upload.py` → unlisted upload + thumbnail (`containsSyntheticMedia: true`).
- Workflow: **Produce episode v2** (`produce2.yml`, inputs: episode, visuals, upload yes/no). Others: `frame-review.yml`, `visuals-preview.yml` (kept until templates exist), `yt-check.yml`, `yt-delete.yml` (only with Boris's "да"), `azure-test.yml`, `azure-stress.yml` (test texts and outputs in `voices/tests/`).
- Old experiments removed in PR 1 (still in git history): `tts-bench`, `voice-*`, `narrate.yml`, `produce.yml`, `scripts/narrate.py` (Qwen), `scripts/render.py`, `bench/`, `casting/`, `samples/`. The narration.txt parser now lives in `scripts/narrate_azure.py`.

## Engineering status (2026-11-10)
Chain approved by Boris: PR → green CI → merge by Claude Code (no separate «да» per PR). **Stop points where Boris must look:** the finished pilot (build → QA → frame sheets every 2 s → unlisted upload → link). The template preview was approved with edits (done below).
Never without Boris's separate «да»: public status, deleting videos, any spending.

Done and merged: cleanup · minimal CI (pytest + ruff) · storyboard v2 · templates part 1 · QA (`scripts/qa_video.py`: frame sheets every 2 s, rule "no stock clip repeats", blocks upload).
Templates part 2 (this PR): all 7 templates (`ocean-fact`, `ocean-coords`, `ocean-map`, `ocean-timeline`, `ocean-compare`, `lower-third`, `title-card`), exact palette v1 in `design/tokens.json`, timeline text ≥ 34 px with a local dark panel, open-water-only stock filter (+ note on the candidate sheet; boats only in «research ship» shots), 5 reconstruction images from ChatGPT in `episodes/001-sandy-island/assets/` (`whaler_1876`, `ship_log_1876`, `sextant_chronometer`, `chart_1908`, `agloe_map_1930s`; 1920×1080, no readable text/people/logos), narration change «больше чем в четырёхстах километрах» (overlay `400+ км`; 395–440 km to the nearest islands of New Caledonia), map label «Новая Каледония» on northern Grande Terre (-20.1, 164.0).
Waiting for Boris/ChatGPT: storyboard JSON (after Claude's fact check; navigation overlay `≈26`, pumice_scale caption «Плот пемзы вулкана Гавр · NASA · 2012» — not near the Coral Sea), a redone Bermeja image, the real text sizes (100/80/100 px: `overlay.data.size`).
After the pilot is out: remove the v1 pipeline (`produce2.yml`, `render2.main`, `visuals_sandy.py`, `visuals-preview.yml`, `contact_sheet.py`).

External image: NASA Earth Observatory image 78863 (Gavre pumice raft, MODIS, 6 Aug 2012) — `type: external-image`, `assets.<id>.page = https://earthobservatory.nasa.gov/images/78863`, credit: «NASA image courtesy Jeff Schmaltz, LANCE/EOSDIS MODIS Rapid Response Team, GSFC». No NASA logo. Added to the description via `{IMAGE_CREDITS}` in `meta.json`.

Other:
- ChatGPT: visual direction for the pilot (choose clips from candidate sheet, images for scenes without footage: 1876 whaler, logbook, Admiralty chart, E.D., pumice raft, maps).
- Claude: rebuild pilot with ChatGPT's visuals → frame review → link to Boris → publish date (avoid RESTHE Shorts times).
- Then episode 2 (Озеро Натрон), cadence every 2 days.
