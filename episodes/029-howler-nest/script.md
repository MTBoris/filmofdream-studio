# 029 — Обезьяны-ревуны съели дом птицы: геофагия из гнезда печника в Пиларе (Парагвай)

**Язык выпуска:** английский (`meta.json` → `"language": "en"`).
**Настроение:** смешное / забавное (после загадочного 027 и удивительного 028). Без трагедий.
**Текст для озвучки:** `narration.txt` (источник истины для текста; этот файл — план и проверка фактов).
**Название:** Monkeys Were Caught Eating a Bird's House. Scientists Had Seen This Only Once Before
**Запасные:** «Why Did This Monkey Eat a Bird's Mud House?» · «A Monkey Ate a Bird's House. Scientists Have Seen This Only Twice in Over 30 Years»
**Обложка (кодом):** фото Commons чёрно-золотого ревуна (*Alouatta caraya*, золотистая самка или детёныш, свободная лицензия, без людей) или гнезда печника, текст «MONKEY ATE / A BIRD'S HOUSE», плашка «seen only twice». В `note` thumbnail.json — честно: это фото вида, не обезьяны из Пилара (фото авторов статьи не под свободной лицензией).

## Почему эта тема
- Задание Бориса 2026-12-12: истории, которых англоязычный зритель не видел. Новость — **русскоязычная** (N+1, 21.12.2026); первоисточник — короткая статья в *Primates* (Springer, онлайн 08.12.2026, подписка) от парагвайского фонда Para La Tierra. По-английски новостей о находке **не нашёл** (WebSearch «howler monkeys hornero nest geophagy news» — только сама статья и старые работы).
- **Приоритет 1**: публикация 2 недели назад, **ни одного видео ни на одном языке**.
- **Проверка YouTube 2026-12-22:**
  - workflow **YouTube - topic search**, run 51156569123: EN «howler monkeys hornero nest», «howler monkey eats clay nest», «black and gold howler Paraguay geophagy»; ES «monos carayá nido de hornero», «mono aullador come barro nido hornero»; «Alouatta caraya geofagia» — **ничего о находке** (общие ролики о ревунах, Пантанале, Ибере, печниках).
  - WebSearch по youtube.com: EN «howler monkeys eat hornero nest Paraguay», «howler monkeys eating clay bird nest geophagy», «black and gold howler monkey Pilar Paraguay ovenbird nest»; ES «monos carayá comen nido de hornero Pilar»; RU «ревуны съели гнездо печника» — ничего о находке.
- Отброшенные темы (этот запуск):
  - **Стульчак и мебель в гробнице Тити-Нефер (Луксор, 17-я династия)** (N+1 14.12.2026) — на YouTube уже английское «Egypt Just Opened a Tomb No One Had Touched in 3,500 Years» и арабские ролики.
  - **Пещера Сурка (Алтай), находки старше 100 тыс. лет** (ТАСС 22.12.2026) — датировки предварительные, фактов мало; «большая история» — денисовцы, о них десятки английских видео.
  - **Пчела-кукушка *Dioxys cinctus* впервые в Польше (Краков, Закшувек)** (PAP 13.12.2026) — видео о находке нет, но одна особь в июне, мало материала; запасная тема.
  - Синица в Уссурийском заповеднике, сверчки в Хабаровском крае, снежный барс «Алтай» (Катон-Карагай) — мало материала на 8 минут.
  - Акула-гоблин у Канарских островов и муравьед в Риу-Гранди-ду-Сул — старые (2024–2025).

## Визуальные правила (для Claude Code)
- **Самих обезьян из Пилара и того гнезда в кадре нет** (фото статьи не под свободной лицензией) — под словами о них только фото Commons вида *Alouatta caraya* с подписью «black-and-gold howler · photo of the species» или реконструкция.
- Commons: чёрно-золотой ревун (*Alouatta caraya*: чёрный самец, золотистая самка, детёныш), рыжий печник (*Furnarius rufus*) и его гнёзда (на столбах, деревьях, крышах; разрез гнезда, если есть), Пилар (Парагвай), река Парагвай / водно-болотные угодья Ньеэмбуку, глиняные солонцы Тамбопаты (ары на глине), шимпанзе / горные гориллы / рыжерукий ревун (*Alouatta belzebul*).
- Pixabay: ревуны (любые; под словами о чёрно-золотых — **без подписи вида**, если это другой вид), обезьяны на деревьях, хвост на ветке, тропический лес, пальмы, манго и авокадо на дереве, крыши маленького городка (без людей крупно), провода, собаки (спокойные, без агрессии), ары и попугаи, глина, речной берег, птичьи гнёзда, гнездо из глины, печники.
- **Нельзя:** мёртвые/раненые животные, электричество-удары, собаки нападают на обезьян; обезьяны в клетках/зоопарках, на поводке, в одежде; лица людей; логотипы; ИИ/CGI-клипы; мультфильмы.
- Под словами «black-and-gold howler» — только *Alouatta caraya* (Commons) или сток без подписи вида. Мантийный ревун Коста-Рики — можно как нейтральный «ревун» под словами о ревунах вообще (howl, lazy).

## Графика кодом (надписи — английские)
- `hook`: «Pilar · Paraguay».
- `hook_question`: «seen only twice in this species».
- `pilar`: карта: Парагвай, Аргентина, Бразилия; Pilar на реке Парагвай (≈ −26.87, −58.30), Asunción · «≈ 30,000 people» · «2 °C → 40 °C».
- `town_monkeys`: «≈ 15 groups · 69–100 monkeys» · «Factory · Trio · New · Police».
- `neighbors`: «86 % — “peaceful”» · «75 % — positive feelings» · «main complaint: roofs».
- `howlers`: «black-and-gold howler · Alouatta caraya» · «males 6–7.7 kg».
- `howl`: «heard up to 2 km».
- `lazy`: «60–70 % of the day resting».
- `hornero`: «rufous hornero · Furnarius rufus» · «18–20 cm · 31–58 g».
- `oven`: «≈ 5 kg» · «mud · plant fibers · hair · dung · small stones».
- `national`: «national bird of Argentina · since 1928».
- `discovery`: «Primates · 8 December 2026» · «Para La Tierra · Pilar».
- `copy`: «≈ 11 months old».
- `again`: «2 days later».
- `first_case`: «9 September 1989 · southern Brazil» · «≈ 10 m up».
- `geophagy`: «136 primate species».
- `clay_licks`: карта Перу: Tambopata · «sodium».
- `ideas`: «minerals? · parasites? · toxins? · eggs?».
- `city`: «dogs · power lines».

## Реальные изображения
| Сцена | Что показать | Запрос | Источник |
|---|---|---|---|
| howlers | чёрно-золотой ревун, чёрный самец | Alouatta caraya male | |
| howlers | чёрно-золотой ревун, золотистая самка | Alouatta caraya female | |
| hook_question | детёныш / молодой ревун | Alouatta caraya juvenile | |
| copy | самка с детёнышем | Alouatta caraya baby | |
| hornero | рыжий печник | Furnarius rufus | |
| oven | гнездо печника | Furnarius rufus nest | |
| oven | гнездо печника на столбе | hornero nest post | |
| national | печник поёт / пара | Rufous hornero | |
| pilar | Пилар, Парагвай | Pilar Paraguay | |
| pilar | река Парагвай | Paraguay River | |
| clay_licks | ары на глиняном солонце | macaw clay lick | |
| clay_licks | Тамбопата | Tambopata | |
| geophagy | горная горилла | mountain gorilla | |
| geophagy | шимпанзе Кибале | Kibale chimpanzee | |
| geophagy | рыжерукий ревун | Alouatta belzebul | |

## Реконструкции
| Сцена | Промпт | Сек | Почему нет съёмок |
|---|---|---|---|
| nest_meal | A young golden-furred howler monkey sitting on a tree branch next to a round brown mud bird nest shaped like a small clay oven, the monkey touching the nest with its hand and licking the mud wall, green leaves around, soft daylight, medium shot from a distance, no people, no text, no logos, documentary style | 7 | наблюдение 2026 г. — свободных съёмок нет |
| first_paper | A young golden-furred howler monkey high in the fork of a tall tree in a subtropical forest, nibbling at an unfinished round mud bird nest, seen from below and from far away, overcast light, no people, no text, no logos, documentary style | 6 | прошлое событие (1989 г.) |

## Сцены, факты и источники
| Сцена | Наложения (только эти факты) | Источник |
|---|---|---|
| hook | «молодая самка залезла к брошенному гнезду печника и стала его есть (лизала, грызла)» | Primates 2026 (аннотация); N+1 |
| hook_question | «к ней присоединился детёныш» · «у этого вида геофагию видели лишь однажды до того» (1989) | Primates 2026; Bicca-Marques 1994 |
| pilar | «Пилар — столица деп. Ньеэмбуку, юго-запад Парагвая, ≈ 30 000 жителей; водно-болотный комплекс Ньеэмбуку; до 40 °C летом, до 2 °C зимой» | Alesci 2022 |
| town_monkeys | «≈ 15 групп, ≈ 69–100 обезьян в городе» · группы Factory, Police, New, Crucecita, Trio · «Police — люди кормят напрямую» · «манго и авокадо» | Alesci 2022; Duffy et al. (preprint) |
| neighbors | «86 % — встречи мирные; 75 % (из 251) — положительные чувства; главная жалоба — повреждение крыш» | Alesci 2022 |
| howlers | «самки и детёныши золотистые; самцы с возрастом чернеют» · «самцы 6–7,7 кг, на 47 % тяжелее самок» | Wikipedia: Black-and-gold howler |
| howl | «увеличенная подъязычная кость помогает кричать» · «крик слышен до 2 км» · «функция — дистанция между группами, территория» | Wikipedia: Howler monkey; Black-and-gold howler |
| lazy | «в основном листья» · «60–70 % дня отдых и сон» · «хвост держит вес всего тела» | Wikipedia: Black-and-gold howler; Howler monkey |
| hornero | «18–20 см, 31–58 г» · «hornero от horno — печь» | Wikipedia: Rufous hornero |
| oven | «строят вместе; глина + растительные волокна, шерсть/волос, навоз, камешки» · «≈ 5 кг в среднем» · «перегородка отделяет вход от камеры» · «на деревьях, столбах, зданиях; живут в городах» | es.wikipedia: Furnarius rufus; Wikipedia: Rufous hornero |
| national | «национальная птица Аргентины с 1928» · «пара надолго, иногда на всю жизнь» · «в дуэте бьют крыльями в такт» · «обычно новое гнездо каждый год; старые занимают другие птицы» | es.wikipedia; Wikipedia |
| discovery | «*Primates*, онлайн 08.12.2026; Para La Tierra, Пилар; руководитель — Wendy Yael Kobrinsky» · «группу изучали больше года» | Springer (страница статьи); N+1 |
| nest_meal | «молодая самка, не половозрелая: осматривала, трогала, лизала, кусала, облизывала пальцы, отрывала растительный материал и ела вместе с землёй» | Primates 2026 (аннотация); N+1 |
| copy | «через 3 минуты — вторая самка, детёныш ≈ 11 месяцев; делала то же» | N+1; Primates 2026 |
| again | «через 2 дня первая вернулась, заглянула внутрь, снова кусала и лизала» | N+1 |
| first_case | «09.09.1989, юг Бразилии (Риу-Гранди-ду-Сул), молодая самка *A. caraya* откусила немного глины из брошенного недостроенного гнезда печника ≈ 10 м над землёй в развилке дерева» | Bicca-Marques & Calegaro-Marques 1994 |
| first_paper | «описано в 1994; авторы: преимущество — не нужно спускаться с дерева» | Bicca-Marques 1994 |
| geophagy | «геофагия у 136 видов приматов; у многих птиц, рептилий, бабочек» · «шимпанзе Кибале (Уганда) — почва у растений с антималярийными свойствами» · «горные гориллы (Руанда) — глина в сухой сезон, связывает токсины» · «рыжерукие ревуны в бразильской Амазонии» | Wikipedia: Geophagia |
| clay_licks | «Тамбопата: сотни ар и попугаев; самая высокая концентрация птичьих солонцов в мире» · «раньше — токсины; теперь многие считают — натрий (корм бедный натрием)» | Smithsonian |
| ideas | «минералы, паразиты, нейтрализация токсинов» · «при нехватке растительной пищи ревуны иногда разоряют гнёзда ради яиц — возможно, искали яйца» | N+1 |
| learning | «детёныш начал вскоре после старшей» — гипотеза о подражании (в тексте «maybe») | Primates 2026 (аннотация) |
| city | «опасности по опросу: собаки 32 %, провода 39 %» · «гнездо — глина наверху» (вывод авторов 1989: не нужно спускаться) | Alesci 2022; Bicca-Marques 1994 |
| finale | ответ: точно никто не знает; гипотезы; «редкие наблюдения ставят вопросы даже о хорошо изученном питании» | Primates 2026 |

## Проверено Claude (2026-12-22)
- Все факты — из открытых источников (WebFetch 2026-12-22), список — в `meta.json`. Полный текст статьи в *Primates* платный: использованы страница статьи (авторы, даты, аннотация, список литературы) и пересказ N+1.
- **Дата самого наблюдения в Пиларе** в доступных источниках не названа (статья получена журналом 01.08.2026) → в тексте нет даты и нет «37 лет спустя»; в хуке — «more than thirty years apart» (1989 и не позже 2026; группу изучали больше года).
- **Возраст детёныша «≈ 11 месяцев»** — по N+1 (в аннотации только «infant»).
- **«Seen only once before in this species»** — аннотация *Primates*; случай 1989 г. (Bicca-Marques 1994) — тоже гнездо *Furnarius rufus*.
- **Сравнение «гнездо ≈ в 100 раз тяжелее птицы»** — расчёт: 5 кг / 31–58 г ≈ 86–160 раз → «about a hundred times».
- **«Males about half as heavy again as females»** — Wikipedia: на 47 % тяжелее.
- **Опасности в городе** — что назвали жители в опросе (Alesci 2022), не измеренные причины гибели. Гибель обезьян от проводов (3 случая) в текст не вошла (без трагедий).
- Шутки («found the walls tasty», «a lesson how to eat a house») — помечены «maybe», как предположения.
- Произношение (Andrew, en-US): hornero, Pilar, Paraguay, Para La Tierra, Wendy Yael Kobrinsky, Tambopata, geophagy — проверить по `asr-diff.md`.

## Картинки в сборке (Claude Code, 2026-12-22)
- На Pixabay почти нет съёмок ревунов (3 клипа красных ревунов из Колумбии) → основа видео — фото Commons: чёрно-золотые ревуны (Бразилия: Илья-Солтейра, Пантанал, Рибейран-Прету; Аргентина; один снимок из зоопарка без решётки), рыжерукие ревуны (сцены о листьях и геофагии, подписаны), кричащий мантийный ревун (Коста-Рика, подписан), печники и гнёзда (Уругвай, Бразилия, Аргентина; гнездо на фонаре, на окне, на столбе ЛЭП, гнездо изнутри, воробей в старом гнезде), Пилар (ручей Ньеэмбуку, набережная, пастбище у города), глиняные солонцы Перу, шимпанзе Кибале, горная горилла.
- `faces_ok` — только на фото, где детектор лиц сработал на обезьяну/птицу/гнездо (проверено глазами по контакт-листам, людей нет), как в 026 для петроглифов.
- Реконструкции Omni Flash: молодая ревунья лижет глиняное гнездо (nest_meal-03, 7 с, $0.49); ревун у недостроенного гнезда в развилке дерева, 1989 (first_paper-02, 6 с, $0.42) — обе с первого раза. Декабрь: $22.40 из $30.
- Загружено unlisted: https://youtu.be/QHU6Xu5YR-k (сборка 51179088090, 8:37). Подробности — `docs/HANDOFF.md`.
