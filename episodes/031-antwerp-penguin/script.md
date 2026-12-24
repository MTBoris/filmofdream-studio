# 031 — Кость императорского пингвина из порта Антверпена (и экспедиция «Бельжика»)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** загадочное (детектив «три подозреваемых»; после смешного 029 и трогательного 030). Без трагедий: гибель двух членов экипажа «Бельжики» (1898) в тексте не упоминается и не показывается; про пингвина, убитого в Норвегии в 1937, — тоже нет.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Scientists Found an Emperor Penguin Bone in a Belgian Port. How Did It Get There?
**Запасные:** «An Antarctic Penguin Bone Turned Up in the Mud of a European Port» · «How Did an Emperor Penguin End Up in Belgium? Scientists Have Three Suspects»
**Обложка (кодом):** фото Commons императорского пингвина (PD, NOAA/NSF и т. п.), текст «ANTARCTIC BONE / IN BELGIUM?», плашка «Antwerp · 2008».

## Почему эта тема
- Статья: Gerald Mayr (Senckenberg, Франкфурт) & Martijn van der Meer (Natuurhistorisch Museum Rotterdam), *International Journal of Osteoarchaeology*, онлайн 10.12.2026, «An Emperor Penguin Vertebra From the Port of Antwerp in Belgium — Intriguing Remains of a Pioneering Expedition?», DOI 10.1002/oa.70197. Новость нашли в **русском** N+1 (14.12.2026); по-английски новостей о находке не нашёл (WebSearch EN/NL/DE).
- **Приоритет 2**: на YouTube — **одно** видео о находке, японское (VTuber «しろさき刹那», 10:59, 18.12.2026); **английских нет**.
- **Проверка YouTube 2026-12-24:**
  - workflow **YouTube - topic search**, run 51661320472: EN «emperor penguin bone Antwerp», «penguin bone Antwerp port Belgica», «Belgica expedition penguin»; NL «keizerspinguïn Antwerpen bot»; DE «Kaiserpinguin Knochen Antwerpen»; RU «пингвин Антверпен кость» — о кости только японское видео выше. По самой экспедиции «Бельжика» английских видео много (в т. ч. ноябрь–декабрь 2026) — поэтому «Бельжика» в нашем видео — только как третий «подозреваемый», основа — кость, порт и пингвины.
  - WebSearch по youtube.com: «emperor penguin bone Antwerp Belgica» — ничего о находке.
- Отброшенные темы (этот запуск):
  - **Первый ДНК-подтверждённый жемчуг наутилуса** (*Current Biology*, 21.12.2026; UZH + SSEF; N+1 и Naked Science 23–24.12) — текст был почти готов, но yt-search (run 51660714588) нашёл **английское видео 15:40** «A 300-Year Pearl Rumor Settled by 1.7 Milligrams» (Odd Case Files, 24.12.2026) и ~20 Shorts на разных языках → тема отпала.
  - **Каналы эпохи Юань у Черчена (Синьцзян)** (*Antiquity*; Naked Science 24.12) — регион политически чувствительный, мало визуального материала.
  - **Марози — «пятнистый лев» оказался обычным львом** (N+1 24.12) — легенду широко разбирают английские видео (напр. «The Mysterious Lion Spotted in Kenya's Rainforest», 14:21); сюжет об охотничьих шкурах.
  - **Погребение женщины-мапуче с клюшкой для палина (Вальдивия)** (N+1 22.12, Arkeonews) — уже есть английский Short; не опубликовано в журнале, мало проверяемых фактов.
  - **Метательные палки мезолита из Дании** — отброшена ещё 23.12 (мало материала).

## Визуальные правила (для Claude Code)
- **Самой кости в видео нет**, если на Commons нет её фото под свободной лицензией (фото статьи — не под свободной лицензией, проверить). Под словами о кости: позвонки/скелет императорского пингвина из музеев (Commons) с подписью «emperor penguin skeleton · museum · not the Antwerp bone»; или общие кадры песка/костей без подписи вида.
- Порт Антверпена — фото Commons (доки, землечерпалки, намывные дюны у Стабрука) и сток Pixabay (порт, краны, река Шельда) без людей крупно и без логотипов компаний.
- Окаменелости: зубы акул, зуб мегалодона, позвонок кита (Commons); подписи «fossil · not from Antwerp», если не из Антверпена.
- Императорский пингвин — только императорские под словами «emperor» (Commons NOAA/NSF/USAP — PD); королевские пингвины — только в сцене о Норвегии и с подписью «king penguin». На Pixabay много королевских и других пингвинов — под словами про императорского их НЕ ставить (или с честной подписью вида).
- «Бельжика» — исторические фото Commons (Фредерик Кук, 1897–1899, PD): корабль во льдах, экипаж вдали, пингвины у корабля; портреты Жерлаша, Амундсена, Кука — PD, `faces_ok` только для таких исторических портретов.
- Норвегия: Рёст (Лофотены), Гьесвер (Финнмарк) — фото Commons/Pixabay пейзажей.
- **Нельзя:** лица людей крупно (кроме PD-портретов исторических лиц); логотипы; кадры фильмов/мультфильмов про пингвинов; мёртвые/раненые животные, охота, разделка мяса; пингвины в зоопарке под словами о дикой природе (под «zoo» — можно, но без людей); огонь/взрывы крупно (под «explosives» — только лёд/пилы); ИИ/CGI-сток.

## Графика кодом (надписи — английские)
- `hook`: «Port of Antwerp · 2008».
- `hook_question`: карта: Антарктида (море Беллинсгаузена) → Антверпен, подпись «emperor penguin: wild only in Antarctica».
- `the_port`: «Miocene · Pliocene sands» · «megalodon tooth · 10 cm».
- `the_bone`: «spring 2008 · neck vertebra of a large bird».
- `the_experts`: «Gerald Mayr · Senckenberg, Frankfurt» · «Martijn van der Meer · Natural History Museum Rotterdam» · «5th neck vertebra · emperor penguin» · «≈ 100+ years old».
- `emperor`: «≈ 120 cm · ≈ 40 kg» · «deepest bird dive: 564 m».
- `emperor_winter`: «egg on the feet · 65–75 days» · «−50 °C · winds 200 km/h» · «fasting up to 4 months».
- `suspects`: три карточки: «1 · Norway, 1936» · «2 · a zoo» · «3 · the Belgica».
- `suspect_norway`: карта Норвегии: Røst (Lofoten), Gjesvær (Finnmark) · «9 king penguins · 1936» · «last seen 1949».
- `suspect_belgica`: «16 August 1897 · Antwerp».
- `belgica_ship`: «Patria → Belgica · bought 1896».
- `trapped`: карта маршрута (условно): Антверпен → Мадейра → Рио → Монтевидео → Магелланов пролив → море Беллинсгаузена; «4 March 1898 · trapped in the ice».
- `escape`: «ice ≈ 2 m» · «≈ 11 km in almost a month» · «free: 14 March 1899».
- `homecoming`: таймлайн: 1897 → 1898 → 1899 → 2008 → 2026.
- `verdict`: «most plausible: the Belgica · not proof».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| the_port | порт Антверпена, доки | Port of Antwerp docks | |
| the_port | землечерпалка / намыв песка | dredger Antwerp | |
| the_port | зуб мегалодона | megalodon tooth | |
| the_port | ископаемые зубы акул | fossil shark teeth | |
| the_port | позвонок ископаемого кита | fossil whale vertebra | |
| the_bone | шейный позвонок птицы / скелет пингвина | penguin skeleton | |
| the_experts | скелет императорского пингвина | Aptenodytes forsteri skeleton | |
| the_experts | Senckenberg Frankfurt (здание) | Senckenberg Naturmuseum | |
| the_experts | Natuurhistorisch Museum Rotterdam | Natuurhistorisch Museum Rotterdam | |
| emperor | императорский пингвин | Aptenodytes forsteri | |
| emperor | колония императорских пингвинов | emperor penguin colony | |
| emperor_winter | самец с яйцом/птенцом на лапах | emperor penguin chick feet | |
| emperor_winter | «черепаха» (huddle) | emperor penguin huddle | |
| suspect_norway | королевский пингвин | Aptenodytes patagonicus | |
| suspect_norway | Рёст, Лофотены | Røst Lofoten | |
| suspect_norway | Гьесвер, Финнмарк | Gjesvær | |
| suspect_belgica | «Бельжика» (историческое фото) | Belgica ship 1897 | |
| belgica_ship | Адриен де Жерлаш (портрет PD) | Adrien de Gerlache | |
| belgica_ship | Руаль Амундсен (портрет PD, молодой) | Roald Amundsen 1897 | |
| belgica_ship | Фредерик Кук (портрет PD) | Frederick Cook explorer | |
| trapped | «Бельжика» во льдах (фото Кука) | Belgica in the ice 1898 | |
| trapped | остров Петра I | Peter I Island | |
| penguin_meat | экипаж и пингвины у корабля (PD) | Belgian Antarctic Expedition penguins | |
| escape | канал во льду (фото экспедиции) | Belgica ice channel 1899 | |
| homecoming | Антверпен, Шельда, XIX в. | Antwerp Scheldt 19th century | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| suspect_norway | A few king penguins standing on a rocky shore of a small grassy northern island, cold grey sea, steep dark mountains in the distance, overcast Arctic light, 1930s, wide shot, no people, no text, no logos, documentary style | 6 | прошлое событие (1936–1949) |
| homecoming | A three-masted wooden steam barque with a tall thin funnel slowly sailing up a wide grey river toward a 19th-century port with brick warehouses and cranes, overcast November light, wide shot from the water, tiny distant figures on the quay, 1899, no text, no logos, documentary style | 7 | прошлое событие (5.11.1899) |
| verdict | Underwater in murky brown harbour water, a single pale bird vertebra slowly sinking and settling onto soft grey mud on the bottom, floating particles, dim green light, close view, no text, no logos, documentary style | 6 | прошлое событие (кость в гавани) |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «2008, порт Антверпена, при дноуглублении найдена шейная кость (позвонок) крупной птицы» · «императорский пингвин; в дикой природе — только Антарктида» | N+1 14.12.2026; аннотация статьи (globalresearchspace); WWF UK |
| the_port | «при строительстве новых доков песок из бассейнов качали по трубам в искусственные дюны (у Стабрука)» · «осадки миоцена и плиоцена; ракушки, кости китов, зубы акул; зуб мегалодона 10 см» · «коллекционеры из Бельгии и Нидерландов просеивали песок» | Deposits Magazine (2023) |
| the_bone | «весна 2008 — коллекционер-любитель Klaus Weiss (Фишбах, Гессен) получил кость, поднятую при дноуглублении» · «сначала сочли очень древней» | N+1 |
| the_experts | «Gerald Mayr (Senckenberg) и Martijn van der Meer (Natural History Museum Rotterdam)» · «размер и строение исключили европейских птиц» · «5-й шейный позвонок императорского пингвина» · «чуть больше 100 лет, возможно моложе» | N+1; аннотация (5th cervical) |
| emperor | «крупнейший из 18 видов пингвинов; ≈ 120 см, ≈ 40 кг» · «рекорд ныряния птиц — 564 м (императорский пингвин)» · «дикие — только в Антарктиде; редкие залёты — к Новой Зеландии» | WWF UK; AAD; Guinness |
| emperor_winter | «размножается зимой на льду» · «одно яйцо; самка уходит в море; самец держит яйцо на лапах 65–75 дней» · «до −50 °C, ветер до 200 км/ч; сбиваются в кучи» · «самец до 4 месяцев без еды, теряет почти половину веса» | WWF UK; AAD; WHOI |
| suspects | «три версии: Норвегия, зоопарк, «Бельжика»» | N+1; аннотация |
| suspect_norway | «1936 — 9 королевских пингвинов прибыли в Норвегию (судно SS Neptune); выпущены на Рёст (Лофотены) и в Гьесвер (Финнмарк)» · «острова выбраны: лёгкий доступ к морю, нет хищников» · «пингвинов видели у побережья; последний раз — 1949» · «королевский пингвин меньше императорского; сообщений о них в Бельгии нет» → маловероятно | Norwegian Polar Institute; N+1 |
| suspect_zoo | «теоретически — пингвин из неволи (зоопарк), выброшенная туша» · «менее вероятно» | N+1; аннотация |
| suspect_belgica | «16.08.1897 «Бельжика» вышла из Антверпена» · «Антарктида — terra incognita» · «никто ещё не зимовал» | KBR; Wikipedia |
| belgica_ship | «норвежский китобой Patria; Жерлаш купил в 1896, переоборудовал и переименовал» · «первый помощник — Руаль Амундсен (25 лет); врач — Фредерик Кук; международный экипаж» · «Амундсен и Кук потом стали всемирно известны» | Wikipedia; KBR |
| trapped | «Мадейра, Рио-де-Жанейро, Монтевидео; Магелланов пролив» · «4.03.1898 лёд сомкнулся» · «море Беллинсгаузена у острова Петра I» · «первая зимовка в Антарктике» | Wikipedia; KBR |
| penguin_meat | «Жерлаш и Лекуант заболели, у других — признаки цинги» · «Кук (опыт в Арктике с Пири) настоял: сырое мясо пингвинов и тюленей каждый день» · «в сыром мясе немного витамина C; поправились» | Wikipedia |
| escape | «январь 1899 — лёд ≈ 2 м» · «прорубали канал (пилы, инструменты, взрывчатка «тонит»)» · «15.02 начали движение; почти месяц на ≈ 11 км; 14.03.1899 — свободны» · «во льдах больше года» | Wikipedia; KBR (пилить канал, лёд ≈ 2 м); Flows (больше года) |
| homecoming | «5.11.1899 — возвращение в Антверпен (рейд); город гудел» · «больше двух лет после отплытия» | Flows (MAS 2024); Wikipedia |
| verdict | «экспедиция изучала пингвинов и ела их мясо» · «кость, вероятно, привезли на «Бельжике» и выбросили в порту» · «самое правдоподобное, не доказательство» · «осторожно с необычными костями из бассейна Северного моря» | N+1; аннотация |
| finale | ответ: скорее всего — с «Бельжикой», из Антарктики в Антверпен; поднята при дноуглублении в 2008 | N+1; аннотация |

## Проверено Claude (2026-12-24)
- Все факты — из источников, открытых WebFetch 2026-12-24 (список — в `meta.json`). **Полный текст статьи не открылся** (doi.org / Wiley — без доступа из этой сессии); использованы аннотация (globalresearchspace.com: 5-й шейный позвонок, три версии, «first to overwinter south of the Antarctic Circle», предостережение про кости из Северного моря, дата 10.12.2026) и подробный пересказ N+1 (Klaus Weiss, весна 2008, возраст «чуть больше 100 лет, возможно моложе», аргументы против норвежской версии).
- **Как именно определили возраст кости**, в доступных источниках не сказано → в тексте только «according to their analysis».
- **Норвегия**: N+1 — «королевский пингвин, выпущенный в 1936»; Норвежский полярный институт — 9 королевских пингвинов, SS Neptune, Рёст и Гьесвер, последний раз видели в 1949. В аннотации (пересказ) — «пингвины, выпущенные в Норвегии в 1930-х». В тексте — king penguins.
- **Крупица о Ларсе Кристенсене (китобойный промысел)** в текст не вошла — «on a ship from the far south».
- **Возраст «больше века»** в финале — при версии «Бельжики»: 1899 → 2008 = 109 лет; сказано с «Most likely».
- **Экипаж**: национальности Кука, Арктовского, Раковицы в открытых источниках не названы → в тексте «scientists from several countries»; Амундсену 25 лет (KBR).
- **Гибель двух моряков «Бельжики»** (Wiencke 22.01.1898, Danco 05.06.1898) и пингвин, убитый в Гамвике в 1937, — не упоминаются (правило «без трагедий»); в тексте нигде не сказано, что вернулись все.
- Произношение (Andrew, en-US): Antwerp, Scheldt, Klaus Weiss, Senckenberg, Martijn van der Meer, Røst, Gjesvær, Finnmark, Gerlache, Patria, Amundsen, Bellingshausen, Peter the First Island — проверить по `asr-diff.md`.
