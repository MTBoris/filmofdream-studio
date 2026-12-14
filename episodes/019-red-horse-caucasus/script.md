# 019 — Красная лошадь под граффити (Карачаево-Черкесия, ранняя бронза?)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** загадочное (кто нарисовал лошадь, дикая она или приручённая; ответа до конца нет). После 016 (загадочное), 017 (трогательное), 018 (удивительное/смешное). Без трагедий: курганы и гробницы — только как памятники, без останков.
**Длина:** 1392 слова (018: 1356 слов = 8:44). После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Under Old Graffiti in the Caucasus, Archaeologists Found a Red Horse. It May Be 5,000 Years Old
**Запасные:** «A Red Horse Was Hiding Under Soviet-Era Graffiti for Decades. Scientists Think It's From the Bronze Age» · «Who Painted This Horse 5,000 Years Ago? And Was It Wild or Tame?»
**Обложка (кодом):** реальное фото скал/ущелья Кубани (Commons), крупно «RED HORSE / UNDER GRAFFITI», плашка «5,000 years?». Саму роспись НЕ показывать (фото ИА РАН — не свободная лицензия).

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников, которых англоязычный зритель не видел.
- Источник — **русский**: пресс-релиз Института археологии РАН (archaeolog.ru, перепечатка «Научная Россия» 30.11.2026), ТАСС 30.11.2026, «Наука Mail» 30.11.2026, «Российская газета» 11.12.2026 (оценка возраста 5–6 тыс. лет). На английском — только короткие пересказы (HeritageDaily 30.11.2026, ancientist.com).
- Проверка YouTube 2026-12-14 — workflow **YouTube - topic search** (runs 49379204152 и 49381969306):
  - EN «Bronze Age rock painting horse Karachay-Cherkessia», «rock art horse Caucasus discovered 2026», «Andrikota rock painting», «Maykop culture horse painting» — об этой находке только **Shorts 0:36** (Cryptling, 1.12.2026, 826 просмотров) и португальский ролик **1:03** (Sabia Dessa?). Длинных видео нет ни на одном языке.
  - RU «наскальные росписи Карачаево-Черкесия лошадь» — **ничего**.
  - EN «5000 year old horse painting Russia», «ancient red horse painting found North Caucasus», «Klady kurgan painted tomb»; RU «лошадь охрой Андрикота Кочкаров» — о находке ничего.
  - Итог: приоритет 2 (неанглийский источник, на английском только Shorts).
- Проверено и отброшено 2026-12-14:
  - стульчак в гробнице Титинефер (Дейр-эль-Бахри, Захи Хавасс, N+1 14.12.2026) — на YouTube пока пусто, но это анонс Минтуризма Египта, англоязычная пресса и видео будут в ближайшие дни; к тому же погребение с мумией;
  - новая бирюзовая ящерица *Liolaemus illapa* (Такна, Перу, *Diversity*) — уже есть испанское видео 8:42 и английский ролик 0:59; мало фактов на 8 минут;
  - скальп мезолитического охотника с Рюгена (N+1 14.12.2026) — насилие;
  - альбатрос Уиздом 75 лет, «велоцираптор — четыре динозавра», гоминины и слоны 2,6 млн лет, «бессмертная медуза» — большие англоязычные новости (Nature/Science), по таким за дни выходят EN-видео;
  - новые грибы Уишань (Китай), насекомое «Джин Симмонс» (Бразилия) — мало фактов / чужие бренды;
  - скорпион Атакамы — уже было в 013.

## Визуальные правила (для Claude Code)
- Порядок источников из CLAUDE.md: реальные фото (Commons: PD / CC0 / CC BY / CC BY-SA, NASA) → Pixabay → реконструкции Omni Flash (таблица ниже).
- **Саму роспись не показывать** (нет свободной лицензии). Не рисовать её кодом и не генерировать «похожую» — зритель примет за оригинал. Вместо неё: скальные навесы, гранит, ниши, ущелье, карточка с размерами «21 × 13 cm».
- Pixabay, реальная съёмка: Кавказ, горные реки, ущелья, гранитные скалы и навесы, мох и лишайник на камне, лошади (табун на склоне, лошадь в профиль, грива на ветру), лошади Пржевальского, степь, курганы в степи, глина/охра/пигменты в руках (без лиц), макро камня, фонарь в пещере, звёздное небо над горами.
- **Нельзя:** лица крупно (археологи — только руки/со спины/издалека); скелеты, кости людей, мумии; оружие в руках, бои, охота; верховые соревнования/скачки/родео; логотипы, флаги, вывески; современные граффити-художники с баллончиком (граффити — только надписи на скалах без читаемых имён и без мата); ИИ/CGI-лошади; мультяшные лошади, игрушки.
- Подписи: никакой подписи «the Andrikota horse» к чужим изображениям. Lascaux/Chauvet не показывать как «эту» лошадь.
- Графика кодом (надписи — английские):
  - `place`: карта Кавказа: Чёрное и Каспийское моря, точки «Andrikota ravine · Kumysh», «Mount Elbrus», «Maykop», «Klady · Novosvobodnaya», река Кубань к Азовскому морю.
  - `find`: «Institute of Archaeology, Russian Academy of Sciences» · «mapping all rock art of Karachay-Cherkessia» · «130+ years of study, no detailed timeline».
  - `enhance`: «3D photogrammetry + color enhancement» · «1996: decorrelation stretch (NASA JPL)» · «≈ 2005: Jon Harman, rock art» · «Angkor Wat: ≈ 200 hidden paintings».
  - `horse`: карточка «≈ 21 × 13 cm · solid silhouette in profile · red ochre» · «≈ 30 cm to the left: a trapezoid».
  - `ochre`: «clay + hematite (iron oxide)» · «Blombos Cave: paint kit ≈ 100,000 years» · «≈ 73,000 years: earliest known drawing».
  - `maykop`: таймлайн «3700–3100 BC: Maykop kurgan» · «1897: excavated by N. Veselovsky» · «≈ 10 m high».
  - `klady`: «Klady, mound 28 · painted stone tomb» · «black + ochre red» · «bows, quivers, horses running counterclockwise».
  - `wild`: таймлайн «≈ 3500 BC: Botai horses (Kazakhstan)» · «2018 DNA: → Przewalski's horses» · «≈ 2200 BC: modern domestic horse, steppe + N. Caucasus» · «2021: 273 ancient genomes».
- Финальный кадр: скальный навес/ниша в горах в сумерках.

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| place | река Кубань в Карачаево-Черкесии | Kuban River Karachay-Cherkessia | |
| place | ущелье Кубани у Карачаевска | Kuban gorge Karachayevsk | |
| place | Эльбрус | Elbrus | |
| enhance | Марс, снимок NASA | Mars surface NASA rover | |
| enhance | спутник Terra | Terra satellite NASA | |
| enhance | Ангкор-Ват | Angkor Wat | |
| ochre | охра / гематит | red ochre hematite | |
| ochre | пещера Бломбос | Blombos Cave | |
| maykop | золотой бык из Майкопского кургана (Эрмитаж) | Maikop kurgan gold bull Hermitage | |
| maykop | Майкопский курган / находки | Maikop kurgan | |
| klady | дольмены Новосвободной / Клады | Novosvobodnaya dolmen | |
| wild | лошади Пржевальского | Przewalski's horse | |
| wild | Ботай (раскопки, Казахстан) | Botai culture | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| maykop | Early Bronze Age, about 3500 BC, a huge freshly built earthen burial mound on a green plain at the foot of the snowy Caucasus mountains, wild horses grazing far away, morning mist, no people, no text, no logos, documentary style, slow aerial drift forward | 7 | прошлое: курган в момент постройки |
| klady | Inside a small prehistoric stone tomb built of large flat stone slabs, about 3500 BC, a round porthole opening in the front slab, faint simple paintings in black and red ochre on the slabs: bows, quivers and tiny running horses, warm flickering light, dust in the air, no people, no text, no logos, documentary style, slow camera push-in | 7 | прошлое: роспись гробницы в Кладах (фото не в свободном доступе) |

## Сцены, факты и источники

| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «granite niche · Caucasus» · «20th-century inscriptions and drawings over it» · «red ochre horse» · «first estimate: 5,000–6,000 years» | ИА РАН / Научная Россия 30.11.2026; ТАСС; РГ 11.12.2026 (гранитная стена, 5–6 тыс. лет — предварительно) |
| hook_question | «wild or tamed? — not known» | Научная Россия; Наука Mail («неясно, дикая или домашняя») |
| place | «Karachay-Cherkessia · North Caucasus» · «Kuban: from Elbrus, ≈ 870 km to the Sea of Azov» · «Andrikota ravine · left bank of the Kuban · near Kumysh» · «Zelenchuk hydro plant near the ravine mouth» | Wikipedia: Kuban (river) (исток на склонах Эльбруса, слияние Уллукам и Учкулан, 870 км, Азовское море); РГ (левый берег Кубани, аул Кумыш, Зеленчукская ГЭС-ГАЭС у устья балки) |
| find | «IA RAS, RSF grant: digital mapping of rock art of Karachay-Cherkessia» · «looking for medieval engravings described by V. I. Markovin» · «a colored spot like an animal» · «Umar Kochkarov: 130+ years of study, no detailed chronology» | Научная Россия; ТАСС |
| enhance | «3D photogrammetric model, high-res texture» · «experimental color enhancement» · «1996: Ronald Alley, JPL, decorrelation stretch, Terra (ASTER)» · «≈ 2005: Jon Harman sees Mars images → ImageJ plug-in» · «Angkor Wat 2010–2012: ≈ 200 paintings, incl. riders on horseback» | Научная Россия; Наука Mail; NASA Spinoff (8.9.2026) |
| horse | «≈ 21 × 13.2 cm» · «solid silhouette, profile» · «long body, withers, short legs, massive head» · «unlike the simpler schematic animals of the N. Caucasus» · «trapezoid ≈ 30 cm to the left, unclear» · «overhang: no rain, little sun» | Научная Россия; ТАСС; HeritageDaily |
| ochre | «clay pigmented by hematite (iron oxide)» · «does not wash away or decay» · «water, saliva, egg white» · «Blombos: abalone shell with ochre, charcoal, fat ≈ 100,000 yrs» · «red mark on a flake ≈ 73,000 yrs — earliest drawing» | Live Science: Ochre |
| maykop | «Maykop–Novosvobodnaya community: 4th – early 3rd millennium BC (Early Bronze Age)» · «1897: N. Veselovsky, Maikop kurgan ≈ 10 m high» · «gold and silver bull figurines → Hermitage» · «3700–3100 BC (D. Anthony), time of first cities of Mesopotamia» | Научная Россия; Wikipedia: Maikop kurgan («supposed priest-king») |
| klady | «Klady near Novosvobodnaya, Adygea» · «A. Rezepkin, ≈ 30 years of excavation» · «mound 28: megalithic tomb with paintings» · «only black and ochre red» · «bow and quiver, bird-like figure, faceless figure with horses running counterclockwise» · «oldest painting ≈ mid-4th millennium BC (Rezepkin)» · «closest parallel; one parallel is not enough» | Научная Россия; ТАСС; Wikipedia: Alexei Rezepkin; Vasil'kov (academia.edu) |
| wild | «Botai, N. Kazakhstan, ≈ 5,500 yrs» · «> 95 % horse bones» · «mare's milk residue, corrals (manure)» · «2018: Botai horses → Przewalski's horses, not modern horses» · «2021: 162 scientists, 273 ancient genomes» · «≈ 2200 BC: Pontic-Caspian steppe + northern Caucasus» · «spread from the Atlantic to Mongolia within a few centuries» · «more docile, stronger backbone» | KU News 2018 (Gaunitz et al., *Science*); CNRS 2021 (Librado et al., *Nature*) |
| finale | «best guess: Maykop–Novosvobodnaya» · «wild or domestic: unknown» · «next: grotto, neighbouring areas, re-document Klady» | Научная Россия; РГ |

## Проверено Claude (2026-12-14)
- Все факты из открытых источников (WebFetch 2026-12-14). Возраст: в пресс-релизе ИА РАН точной даты нет («предположительно» майкопско-новосвободненская общность, IV — нач. III тыс. до н. э.); «5–6 тыс. лет» — предварительная оценка в РГ → в тексте «A first estimate says it could be…».
- Размер: 21 × 13,2 см (ИА РАН, HeritageDaily); РГ — 21 × 13 → в тексте «about 21 … about 13».
- Какой программой усиливали цвет, ИА РАН не пишет → в тексте прямо: «The press release does not say which software they used»; история decorrelation stretch — как общий метод.
- «Граффити второй половины XX века» — так у ИА РАН/ТАСС; в тексте «For decades, visitors scratched their names… drew on the rock».
- Майкопский курган: «supposed priest-king» → «perhaps a priest and king at once».
- «Centuries before modern domestic horses»: майкопская эпоха 3700–3000 до н. э. (Anthony; Rezepkin 3600–3000), домашняя лошадь DOM2 ≈ 2200 до н. э. (CNRS) — разница 8–15 веков, только «если догадка верна».
- Пржевальский: KU 2018 — «feral descendants of Botai horses… no truly wild horses today».
- Произношение (Andrew, en-US): Karachay-Cherkessia, Kuban, Kumysh, Andrikota, Markovin, Kochkarov, Maykop, Novosvobodnaya, Veselovsky, Klady, Rezepkin, Botai, Przewalski — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-14)
- Загружено unlisted: https://youtu.be/wzFXyhuHJJI (сборка 49400438698, 8:46). Подробности и мелкие недочёты — `docs/HANDOFF.md`.
- Реальные фото Commons/NASA (все прошли `realimg.py check`): Кубань у Карачаевска (Александр Корчик, CC BY-SA 3.0), Эльбрус (SKas, CC BY-SA 4.0),
  скалы Карачаево-Черкесии (Vyacheslav Argenberg, CC BY 4.0 ×3), Ангкор-Ват (Satdeep Gill; Marcin Konsek, CC BY-SA 4.0), гематит (James St. John, CC BY 2.0 ×2),
  Эрмитаж (Wolfgang Moroder, CC BY-SA 3.0), дольмен у Кизинки (Dmitry89, CC BY-SA 4.0), рисунок дольмена у Майкопа (Roderich von Erckert, PD),
  лошади Пржевальского (PtrQs; Adam Harangozó ×2, CC BY-SA 4.0), Марс PIA16000 (NASA, PD).
- Отказ детектора лиц (ложные срабатывания): модель спутника Terra, снимок ASTER, Blue Marble, Бретань из космоса, Марс PIA16057, одна лошадь Пржевальского — заменены.
- Ревью сборки 1: открытка «Кубань у Каменного моста» (PD) несла русскую подпись в кадре → сток; кромлех кургана (кириллица в кредите, неясно место) → сток;
  британский менгир → дольмен Западного Кавказа; рисунок дольмена убран из-под надписи «Klady · Novosvobodnaya».
- Реконструкции: курган (maykop-03) и гробница в Кладах (klady-06; первая версия с нарисованными лучниками и костром отброшена, $0.49 потрачено).
