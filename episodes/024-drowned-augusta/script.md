# 024 — Augusta: римский город под водохранилищем Сейхан (Адана, Турция)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** загадочное (затопленный город, который появляется в засуху; один день у Гоу, десять дней у Акока; кладоискатели и охрана). Дополнительный выпуск 2026-12-17 (тема выбрана заранее: «тебе решать» Бориса → решение Claude, передано в запуск). Без трагедий: жители Гюбе и переселение — не упоминаются (нет источника), судьба людей не обсуждается.
**Длина:** 1305 слов. После narrate-timeline проверить ≥ 8:00.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** A Roman City Drowned in 1955 Keeps Rising From a Turkish Lake
**Запасные:** «They Had 10 Days to Save a Roman City. Then the Water Came» · «The Lost Roman City Under a Dam in Turkey Is Coming Back»
**Обложка (кодом):** реконструкция «руины выходят из обмелевшего озера» или Commons-фото водохранилища Сейхан; крупно «DROWNED / IN 1955», плашка «it keeps coming back». Фото агентств (AA, İHA, DHA) — не брать.

## Почему эта тема
- Задание Бориса 2026-12-12: истории из неанглийских источников. Источники — **турецкие** (AA, NTV, Sözcü, Cumhuriyet, Türkiye Gazetesi, Arkeofili), первоисточник 1956 г. (M. Gough, *Anatolian Studies* 6) — первая страница; архив BIAA.
- Свежий повод: 11.01.2026 водохранилище Сейхан объявлено археологической зоной 1-й степени (Resmî Gazete; NTV 28.05.2026); засуха 2025 г. (минимум осадков за 52 года).
- Проверка YouTube 2026-12-17 — workflow **YouTube - topic search** (run 50155736198):
  - EN «Augusta Cilicia sunken Roman city» — нет результатов; «Augusta ancient city Adana», «Seyhan dam Roman city underwater», «Roman city drowned by dam Turkey Augusta» — английских видео об Augusta нет (только турецкий ролик AA 1:00).
  - TR «Augusta antik kenti Seyhan» — только турецкие ролики: новости 2021–2022 (1:00–4:57), рассказ историка Cezmi Yurtsever 7:29 (2026), Shorts. Самый длинный по теме — «Seyhan Barajı 1956» 9:58 (история плотины).
  - По сведениям, переданным в запуск, есть короткий английский новостной ролик «Ancient City Of Augusta Rises As Water Recedes» — мой поиск его не показал; длинного английского видео нет.
  - Итог: приоритет 2 (неанглийские источники; на английском длинных видео нет).

## Визуальные правила (для Claude Code)
- Фото агентств (AA, İHA, DHA) — **не брать**. Commons: водохранилище/плотина Сейхан, Адана, Музей Аданы, саркофаги с Медузой (если именно этот — подписать; если другой — «a Roman sarcophagus with Medusa, another site»), монеты Augusta Ciliciae, Ливия (статуя/монета, PD), Аназарб (Anavarza), Зевгма (мозаики в музее Газиантепа), Аллианой.
- Pixabay: озеро/водохранилище, обмелевший берег, трещины засухи, римские руины/колоннады/театры (без людей; подписи «a Roman theater elsewhere» где узнаваемо), монеты, вода над камнями, подводная съёмка камней, туман над водой, ночь над озером.
- **Нельзя:** лица крупно, туристы; логотипы и вывески; кадры агентств; Колизей/Рим/Помпеи как «Augusta»; трагедии/наводнения с людьми; ИИ/CGI-клипы.
- Реконструкции — с надписью RECONSTRUCTION, без лиц.

## Графика кодом (надписи — английские)
- `lake`: карта: Адана, водохранилище Сейхан, Augusta (Gübe), Anazarbus, Средиземное море; «Seyhan Dam · built 1953–1956 · reservoir ≈ 68 km²».
- `livia`: «Livia · wife of Augustus · married 51 years» · «AD 14: named Julia Augusta» · «oldest coins ≈ AD 20».
- `city`: «≈ 1–1.5 km across · walls» · «theater seating ≈ 62 m» · «AD 431: bishop Tarianus at Ephesus».
- `engineer`: «1953 · W. G. Mitchell, American engineer».
- `gough`: «10 Sep 1955 · Michael & Mary Gough · one day» · «1956: "Augusta Ciliciae", Anatolian Studies».
- `akok`: «Sep 1955 · Mahmut Akok · ≈ 10 days».
- `flood`: «under water ≈ 9 months a year» · «2022: columns ≈ 3 m deep».
- `rising`: «2021 · 2023» · «2025: driest water year in 52 years · −27 %».
- `guardians`: «11 Jan 2026: first-degree archaeological site».
- `drowned`: «Zeugma · 2000 · Birecik Dam» · «Allianoi · 2010 · buried in sand».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| lake | водохранилище Сейхан | Seyhan Dam | |
| lake | Адана, река Сейхан | Seyhan River Adana | |
| sarcophagus | Музей Аданы | Adana Archaeology Museum | |
| sarcophagus | саркофаг с Медузой | Adana Museum sarcophagus | |
| livia | Ливия (статуя) | Livia Drusilla statue | |
| livia | монеты Августы Киликийской | Augusta Cilicia coin | |
| engineer | Аназарб | Anazarbus | |
| drowned | мозаики Зевгмы | Zeugma Mosaic Museum | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| city | A small Roman provincial town in a wide river valley of southern Anatolia, about 150 AD: two crossing streets lined with marble columns, a semicircular stone theater on a low hill, a bath building, red tile roofs, green fields and a river, soft morning light, slow aerial drift, no people, no text, no logos, documentary style | 7 | прошлое: город до затопления |
| flood | Autumn 1955: calm brown reservoir water slowly rising over broken Roman marble columns and the stone seats of a ruined theater in an empty river valley, overcast sky, slow push-in, no people, no text, no logos, documentary style | 7 | прошлое: заполнение водохранилища 1955 |
| rising | A dry, shrunken reservoir in autumn: curved stone steps of a ruined Roman theater and scattered column drums emerging from cracked grey mud at the water's edge, low sun, slow aerial drift, no people, no text, no logos, documentary style | 7 | съёмки агентств не свободны; общая картина обмеления |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «theater seats appear in autumn» · «flooded 1955» | AA 07.09.2021; Hürriyet DN 11.09.2021 |
| lake | «Seyhan Dam: 1953–1956, World Bank, 68 km² reservoir, north of Adana» · «Gübe village under water» | Wikipedia: Seyhan Dam; Sözcü 27.10.2016 |
| livia | «Livia: married Augustus 51 years; mother of Tiberius; AD 14 Julia Augusta» · «coins ≈ AD 20, city maybe earlier; founding linked to Tiberius» · «coins: Livia + river goddess» | Wikipedia: Livia; Arkeofili; Wikipedia: Augusta (Cilicia); AA; NTV 28.05.2026 |
| city | «two crossing colonnaded streets, theater, bath, shops, basilica, triumphal arch foundations» · «1–1.5 km, walls; theater 62 m» · «necropolis on north slope» · «Pliny» · «AD 431 Tarianus, Ephesus» · «7th c. probably lost importance» | Wikipedia: Augusta; Sözcü; Daily Sabah; Arkeofili |
| engineer | «scholars searched in 18th–19th c.» · «1953: W. G. Mitchell, reconnaissance for the dam» · «bath, theater, colonnaded street» · «told the Goughs (Anazarbus)» | AA (Erhan); BIAA; NTV 2022 (Erhan); Wikipedia: Michael Gough |
| gough | «10 Sep 1955, one day; drawings, photos; surface coins gathered by villagers» · «credit to Mr Mitchell» · «1956 Anatolian Studies 6 "Augusta Ciliciae"» | BIAA; AA; Gough 1956 (first page) |
| akok | «Sept 1955, Mahmut Akok, ≈ 10 days, colonnaded streets and theater partly uncovered, plans» · «"like saving belongings from a fire"» | AA; Hürriyet DN; Sözcü |
| flood | «under water ≈ 9 months/year» · «2022 underwater camera ≈ 3 m» | AA; NTV 25.09.2022 |
| sarcophagus | «Medusa sarcophagus, 2nd c. AD, found by a farmer plowing; lid broken by treasure hunters; Adana Museum» · «coins; Akok's drawings, notes, photos» | Sözcü; Daily Sabah |
| rising | «Sep 2021: Karaömerli, theater steps, blocks, pottery» · «stones bigger than a car; oxen herded (elders)» · «2023 again» · «2025: 52-year low, −27 %» | AA; Daily Sabah; Türkiye Gazetesi 04.10.2023; Hürriyet DN 23.09.2025 |
| guardians | «2023: treasure hunters caught by headman and villagers, handed to gendarmerie; patrols» · «villager: watch kept» · «11 Jan 2026: first-degree archaeological site» · «historian Cezmi Yurtsever: important but late, 71 years; underwater archaeology» | Türkiye Gazetesi; Cumhuriyet; Bengü Türk (AA) 11.01.2026; NTV 28.05.2026 |
| drowned | «Zeugma: Birecik Dam 2000, about a year of rescue digs, mosaics in Gaziantep museum (2011)» · «Allianoi: reburied in sand Dec 2010» | Archaeology magazine; National Geographic |

## Проверено Claude (2026-12-17)
- Все факты — из открытых источников (WebFetch 2026-12-17), список — в `meta.json`.
- **Дата основания** спорная: NTV/Onedio — «I в. до н. э.»; AA (Ф. Эрхан) — I в. н. э., при Тиберии; Википедия — 20 г. н. э.; Arkeofili — монеты ≈ 20 г. н. э., город, вероятно, старше. «58 до н. э. – 29 н. э.» в турецких СМИ — это годы жизни Ливии, не города. В тексте: «oldest coins ≈ year 20, town may be a little older; most sources link founding to Tiberius».
- **Даты Акока**: Sözcü — 5–15 сентября 1955; AA — прибыли 19 сентября. В тексте — «In September 1955 … about ten days».
- **Расстояние**: Гоу (1956) — Гюбе ≈ 16 км к северу от Аданы; Sözcü/Daily Sabah — 25 км к востоку. В тексте — без цифры («north of Adana» — о плотине, по Википедии).
- **Появление в 2026 году** в источниках не найдено (NTV 28.05.2026 — только решение о статусе) → в тексте только 2021 и 2023.
- Инженер: BIAA — «W.G. Mitchell, American engineer, found it in 1953 during reconnaissance for the Seyhan Dam»; Гоу — «credit … to Mr. Mitchell's accurate observations».
- Решение о статусе: дата публикации 11.01.2026 — NTV 28.05.2026 и Bengü Türk (AA) 11.01.2026.
- Произношение (Andrew, en-US): Seyhan, Adana, Gübe, Karaömerli, Anazarbus, Ciliciae, Tarianus, Mahmut Akok, Gough, Zeugma, Birecik, Allianoi — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-17)
- Загружено unlisted: https://youtu.be/azESgugeCZs (сборка 50173500835, 8:23). Подробности — `docs/HANDOFF.md`.
- Реконструкции: город ≈ 150 г. (city-02, v2), вода над руинами 1955 (flood-01), театр в обмелевшем озере (rising-03) — $1.96 вместе с бракованной v1.
