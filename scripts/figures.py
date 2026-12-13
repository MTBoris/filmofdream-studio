"""Pictures drawn by code for shots where no real footage may be used (typography, schemas, illustrations).

    python scripts/figures.py NAME OUT.png          # one figure, 1920x1080
    python scripts/figures.py --episode EP_DIR      # every figure listed in EP_DIR/figures.json -> EP_DIR/assets/<name>.png

figures.json: {"<asset_id>": "<figure name>"} (or {"<asset_id>": {"figure": name, ...params}}).
Style: palette and fonts from design/tokens.json (same as the overlays). Every figure is a drawing, never a photo imitation;
the shot that shows it carries a label (СХЕМА / ГРАФИКА / ИЛЛЮСТРАЦИЯ) in the storyboard.
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOK = json.load(open(os.path.join(ROOT, "design", "tokens.json"), encoding="utf-8"))
W, H = 1920, 1080


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


C = {k: rgb(v) for k, v in TOK["color"].items()}


def font(key, px):
    return ImageFont.truetype(os.path.join(ROOT, TOK["font"][key]), int(px))


def background(top=(16, 29, 43), bottom=(8, 14, 22), vignette=0.55, seed=1):
    """Deep navy gradient with a soft vignette and a little film grain (no flat digital look)."""
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    base = np.array(top)[None, None, :] * (1 - y[..., None]) + np.array(bottom)[None, None, :] * y[..., None]
    r = np.sqrt(x ** 2 + ((y - 0.5) * 2) ** 2)
    v = 1 - vignette * np.clip(r - 0.35, 0, None) ** 1.5
    rng = np.random.default_rng(seed)
    img = base * v[..., None] + rng.normal(0, 2.2, (H, W, 1))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


LANG = "ru"   # set from the episode's meta.json "language" in --episode mode (scripts/lang.py)
# English text of the figures, keyed by the Russian text (English remakes of 001-017, Boris 2026-12-12)
EN = {
    # 012 blackbirds and rattlesnakes
    "Каскадные горы": "Cascade Range", "западный": "western", "Орегон": "Oregon", "ОРЕГОН": "OREGON",
    "Западнее Каскадных гор": "West of the Cascades", "гремучие змеи почти истреблены в XIX веке": "rattlesnakes almost wiped out in the 1800s",
    "карта: Natural Earth; линия гор приблизительная": "map: Natural Earth; mountain line approximate", "карта: Natural Earth": "map: Natural Earth",
    "США · штат Орегон": "USA · State of Oregon",
    "Опыт: модель хищника у гнезда": "The experiment: a predator model near the nest", "несколько метров": "a few meters",
    "гнездо": "nest", "неподвижная модель": "motionless model", "схема; расстояния и размеры условные": "schema; distances and sizes not to scale",
    "Какие модели ставили у гнёзд": "The models placed near the nests", "гремучая змея": "rattlesnake", "гоферова змея": "gopher snake",
    "сойка": "scrub jay", "суслик": "ground squirrel", "коровья птица": "cowbird", "певчая мелоспиза": "song sparrow",
    "контроль: гнёздам не угрожает": "control: no threat to nests", "значки условные; в опыте были правдоподобные модели": "icons only; the experiment used lifelike models",
    "Сколько раз трупиалы ударили модель": "How many times the blackbirds struck", "80+ ударов": "80+ strikes", "1 удар": "1 strike",
    "Lawson et al., Behavioral Ecology, 2026 · западный Орегон": "Lawson et al., Behavioral Ecology, 2026 · western Oregon",
    "Яйца или птенцы": "Eggs or chicks", "яйца": "eggs", "0 ударов по змеям": "0 strikes at snakes",
    "только отвлекают и прогоняют": "only distract and drive away", "птенцы": "chicks", "настоящие атаки": "real attacks",
    "часто помогают соседи": "neighbors often join in", "схема": "schema",
    "Термоямки гремучей змеи": "A rattlesnake's heat-sensing pits", "термоямка": "heat pit", "между глазом и ноздрёй": "between the eye and the nostril",
    "глаз": "eye", "ноздря": "nostril", "схема; ямки чувствуют тепло — «видят» в инфракрасном свете": 'schema; the pits sense heat, "seeing" in infrared',
    "Так змея может «видеть» суслика": 'How a snake may "see" a ground squirrel', "тёплый хвост": "warm tail", "теплее": "warmer",
    "холоднее": "cooler", "схема в ложных цветах, не съёмка тепловизором": "false-colour schema, not a thermal camera image",
    "Робот-суслик · 2007": "Robot squirrel · 2007", "Калифорнийский университет в Дейвисе": "University of California, Davis",
    "тёплый машущий хвост": "warm, waving tail", "змеи становились осторожнее:": "the snakes became more cautious:",
    "• дольше в кольце": "• stayed coiled longer", "• оборонительная поза": "• defensive posture", "• треск гремучки": "• rattling",
    "схема; Rundus et al., PNAS, 2007": "schema; Rundus et al., PNAS, 2007",
    # 015 gorillas and the living ladder
    "«Живая лестница»": '"Living ladder"', "электрический": "electric", "барьер": "barrier", "Лиша": "Lisha", "опора": "base",
    "Амелия": "Amelia", "тянется к ветке": "reaches for the branch", "≈ 4,5 м": "≈ 4.5 m",
    "схема по описанию Тель-Авивского университета; фигуры и пропорции условные": "schema based on Tel Aviv University's description; figures and proportions not to scale",
    "Опыт с верёвкой": "The rope test", "конец 1": "end 1", "конец 2": "end 2",
    "тянуть оба конца одновременно": "pull both ends at the same time", "потянешь один — верёвка выскользнет": "pull one, and the rope slides out",
    "схема; размеры условные": "schema; sizes not to scale", "Ступенька или напарник?": "A step or a partner?",
    "ИНСТРУМЕНТ": "TOOL", "другого используют": "the other is used", "как вещь, как ступеньку": "as an object, as a step",
    "СОТРУДНИЧЕСТВО": "COOPERATION", "оба работают на одну цель,": "both work toward one goal,", "у каждого своя роль": "each has a role",
    "или": "or", "по словам Михаэля Левицкого, Тель-Авивский университет": "after Michael Levitzky, Tel Aviv University",
    # 016 dragon mollusc and the dracosphera
    **{f"{k} см": f"{k} cm" for k in range(0, 61, 5)},
    "Ил у холодного сипа": "Mud at a cold seep", "уже через 3 мм — кислорода нет": "3 mm down, the oxygen is gone",
    "≈ 40 см — моллюск": "≈ 40 cm: the mollusc", "трубка 60 см": "60 cm tube",
    "схема по описанию Chen et al. 2024 и препринта статьи; пропорции условные": "schema after Chen et al. 2024 and the paper's preprint; proportions not to scale",
    "Что внутри «дракона»": 'Inside the "dragon"', "тёрка — совсем маленькая": "radula: tiny",
    "огромная пищеварительная железа, полная бактерий": "huge digestive gland, full of bacteria", "кишечник почти исчез": "gut almost gone",
    "жабры": "gills", "схема по пресс-релизу HKUST (11.11.2026); пропорции условные": "schema after the HKUST press release (Nov 11, 2026); proportions not to scale",
    "Дракосфера — «драконий шар»": 'Dracosphera: the "dragon sphere"', "клетка железы (схема)": "gland cell (schema)",
    "больше 20 слоёв мембран": "more than 20 membrane layers", "10–15 мкм": "10–15 µm",
    "больше 1600 бактерий на клетку": "over 1,600 bacteria per cell", "нет ядра · нет лизосом": "no nucleus · no lysosomes",
    "внутри — сотни и тысячи бактерий": "hundreds to thousands of bacteria", "диаметр 10–15 мкм": "10–15 µm across",
    "схема по статье Li, Chen et al., Nature Communications, 2026; размеры условные": "schema after Li, Chen et al., Nature Communications, 2026; sizes not to scale",
    "Зачем столько слоёв?": "Why so many layers?", "ГИПОТЕЗА": "HYPOTHESIS", "дракосфера: слои замедляют кислород": "dracosphera: layers slow oxygen down",
    "клетка моллюска": "mollusc's cell", "получает больше кислорода": "gets more oxygen", "к бактериям — меньше": "less reaches the bacteria",
    "предположение авторов статьи; пока не проверено": "the authors' hypothesis; not yet tested",
    "Обычный каудофовеат и «дракон»": 'A typical caudofoveate and the "dragon"',
    "обычный каудофовеат: ≈ 1 см · зарывается на 2–3 см": "typical caudofoveate: ≈ 1 cm · burrows 2–3 cm deep",
    "«дракон»: 15,4 см × 2 см · живёт на глубине ≈ 40 см": '"dragon": 15.4 cm × 2 cm · lives ≈ 40 cm deep',
    "по Chen et al. 2024 и препринту статьи; длины в одном масштабе, форма тел условная": "after Chen et al. 2024 and the paper's preprint; lengths to the same scale, body shapes schematic",
    "Как живёт червь без рта": "How a worm with no mouth lives", "красный «плюмаж»": 'red "plume"',
    "нет рта, нет кишечника": "no mouth, no gut", "внутри — орган, полный бактерий": "inside: an organ full of bacteria",
    "бактерии кормят червя, червь даёт им дом": "the bacteria feed the worm, the worm gives them a home",
    "схема по WHOI (Oceanus) и статье Каванаф и др. (Science, 1981); пропорции условные": "schema after WHOI (Oceanus) and Cavanaugh et al. (Science, 1981); proportions not to scale",
    # 011 centenarian fish (blue sucker)
    "Где рыба хранит свой возраст": "Where a fish keeps its age", "внутреннее ухо": "inner ear",
    "отолит — «ушной камень»": 'otolith: the "ear stone"', "≈ несколько мм": "≈ a few mm", "схема, пропорции условные": "schema; proportions not to scale",
    "Метка 1960-х — на своём слое": "The 1960s mark sits in its layer", "Срез отолита: один слой — один год": "Otolith section: one layer = one year",
    "1960-е": "1960s", "слой, который по счёту приходится на начало 1960-х": "the layer that, by the count, belongs to the early 1960s",
    "ядро": "core", "внешний слой —": "outer layer:", "последний год": "the last year", "светлые и тёмные слои: лето и зима": "light and dark layers: summer and winter",
    "схема; на настоящем срезе слои тоньше волоса": "schema; on a real section the layers are thinner than a hair",
    "Углерод-14 в воздухе": "Carbon-14 in the air", "норма": "normal", "1963 · договор": "1963 · treaty",
    "о запрете испытаний в атмосфере": "banning tests in the atmosphere", "почти вдвое": "almost double",
    "схема по измерениям «бомбового импульса» в северном полушарии; форма кривой упрощена": 'schema after "bomb pulse" measurements in the Northern Hemisphere; curve simplified',
    "Кого находят в реке": "What biologists find in the river", "старые рыбы": "old fish", "молодые рыбы": "young fish", "почти нет": "almost none",
    "схема без чисел: ≈30 лет наблюдений в Монтане": "schema without numbers: ≈30 years of monitoring in Montana",
    "МОНТАНА": "MONTANA", "р. Миссури": "Missouri R.", "Верхнее течение Миссури": "The upper Missouri River",
    "карта: Natural Earth; точное место отлова в источниках не указано": "map: Natural Earth; the exact catch site is not given in the sources",
    "США · штат Монтана": "USA · State of Montana", "Циклептус живёт в 23 штатах": "The blue sucker lives in 23 states", "США": "USA",
    "вода · 33–36 м": "water · 33–36 m", "колодец 1939 года": "the 1939 well", "10-этажный дом ≈ 30 м": "10-story building ≈ 30 m",
    "Корни дерева Тенере дотянулись до воды": "The roots of the Tree of Ténéré reached the water",
    "схема, пропорции условные; дом — для сравнения глубины": "schema, not to scale; the building is there to compare the depth",
    # 009 dinosaur blood
    "Срез кости: каналы сосудов": "Bone cross-section: vascular canals", "каналы, где проходили сосуды": "canals that held blood vessels",
    "овальные структуры внутри канала": "oval structures inside a canal",
    "схема, не микроснимок из статьи; размеры условные": "schema, not a micrograph from the paper; sizes not to scale",
    "Гем — часть гемоглобина": "Heme: part of hemoglobin", "атом железа в центре": "an iron atom at the center",
    "держит кислород": "holds on to oxygen", "гем делает кровь красной": "heme makes blood red",
    "упрощённая схема молекулы": "simplified schema of the molecule", "Довод Мэри Швайцер": "Mary Schweitzer's objection",
    "эритроцит птицы": "a bird's red blood cell", "с ядром, в середине выпуклый": "has a nucleus, bulges in the middle",
    "найденные структуры": "the structures found", "вогнутые, без выпуклости, меньше": "concave, no bulge, size doesn't match",
    "схема: вид сверху и сбоку, размеры условные": "schema: top and side views, sizes not to scale",
    # 008 Kublai fleet
    "Находка 2026 года: 5 костей и 29 табличек": "The 2026 find: 5 dice and 29 tiles", "5 игральных костей": "5 dice",
    "игра коппай —": "koppai:", "предок маджонга": "an ancestor of mahjong", "29 табличек": "29 tiles",
    "схема: формы и знаки условные, это не фото находки": "schema: shapes and marks are approximate; not a photo of the find",
    "Керамическая бомба флота Хубилая": "A ceramic bomb from Kublai Khan's fleet", "керамический корпус": "ceramic shell",
    "порох": "gunpowder", "железные осколки": "iron fragments",
    "их метали катапультами · древнейшие известные морские бомбы": "thrown by catapults · the oldest known naval bombs",
    "схема, не фото находки": "schema, not a photo of the find",
    # 006 spider dreams
    "Глаза паука-скакуна: 8 штук": "A jumping spider's eyes: 8 of them",
    "2 больших глаза — как телеобъективы": "2 big eyes, like telephoto lenses", "6 малых — обзор почти на 360°": "6 small ones: an almost 360° view",
    "линза неподвижна": "the lens stays still", "двигается сетчатка —": "the retina moves:",
    "длинная трубка внутри головы": "a long tube inside the head",
    "Ночь спящего паучка: с 19:00 до 07:00": "A sleeping spiderling's night: 7 PM to 7 AM",
    "каждая полоска — серия быстрых движений сетчатки": "each bar is a burst of rapid retina movements",
    "≈ каждые 17 минут": "≈ every 17 minutes", "≈ 77 секунд": "≈ 77 seconds", "к утру длиннее (+11 %)": "longer by morning (+11%)",
    "схема по данным Rößler et al., PNAS 2022; высота полосок условная": "schema after Rößler et al., PNAS 2022; bar heights not to scale",
    "Длительность одного эпизода «быстрого сна»": "Length of one REM-like episode", "паучок-скакун": "jumping spiderling", "крыса": "rat",
    "по данным Rößler et al., PNAS 2022": "data: Rößler et al., PNAS 2022",
    "Две стадии сна паука-скакуна": "A jumping spider's two sleep stages", "сон с движениями глаз": "sleep with eye movements",
    "и подёргиваниями": "and twitches", "спокойный сон": "quiet sleep", "время →": "time →",
    "схема: чередование условное; PNAS 2026, Боннский университет и коллеги": "schema: the alternation is approximate; PNAS 2026, University of Bonn and colleagues",
    # 005 Hessdalen
    "Долина как батарейка — гипотеза Ядера Монари (2014)": "The valley as a battery: Jader Monari's hypothesis (2014)",
    "железо + цинк": "iron + zinc", "электрод 1": "electrode 1", "медь": "copper", "электрод 2": "electrode 2",
    "река Хесья": "Hesja River", "электролит: серная кислота из старого рудника": "electrolyte: sulfuric acid from an old mine",
    "ток": "current", "схема упрощена: масштаб и состав пород условные": "simplified schema: scale and rock composition not exact",
    # 007 Betelgeuse
    "Сиварха": "Siwarha", "спутник · ≈1,5 массы Солнца": "companion · ≈1.5 solar masses",
    "Бетельгейзе · красный сверхгигант": "Betelgeuse · red supergiant", "оборот ≈ 6 лет": "one orbit ≈ 6 years",
    "схема, масштаб условный": "schema, not to scale", "облако пыли": "dust cloud", "закрыло ≈ ¼ поверхности": "covered ≈ ¼ of the surface",
    "Великое потускнение, 2019–2020": "The Great Dimming, 2019–2020",
    "схема по данным телескопа «Хаббл» (NASA, 2020)": "schema based on Hubble Space Telescope data (NASA, 2020)",
    "Блеск Бетельгейзе, 2019–2020": "Brightness of Betelgeuse, 2019–2020",
    "сен": "Sep", "окт": "Oct", "ноя": "Nov", "дек": "Dec", "янв": "Jan", "фев": "Feb", "мар": "Mar", "апр": "Apr", "май": "May",
    "обычный блеск": "normal brightness", "−⅔ блеска": "−⅔ of its light",
    "схема по данным NASA (Hubble, 2020); форма кривой упрощена": "schema based on NASA data (Hubble, 2020); curve simplified",
    "Два ритма яркости Бетельгейзе": "Betelgeuse's two brightness rhythms", "≈ 420 дней": "≈ 420 days", "≈ 6 лет": "≈ 6 years",
    "лет": "years", "схема: амплитуды условные": "schema: amplitudes not to scale",
    # 004 Greyfriars Bobby (the plate itself is English; the line under it explains it)
    "«Грейфрайерс Бобби от лорда-провоста. 1867. Лицензия»": "the inscription on Bobby's brass collar plate",
    "надпись на латунной пластинке ошейника · ошейник хранится в Музее Эдинбурга": "the collar is kept at the Museum of Edinburgh",
}


def tr(s):
    """Text of a figure in the episode language; an English figure never shows Cyrillic (stops instead)."""
    if LANG == "ru" or not any("\u0400" <= ch <= "\u04ff" for ch in s):
        return s
    if s not in EN:
        raise SystemExit(f"figures.py: no English text for {s!r} - add it to EN")
    return EN[s]


def ctext(d, xy, s, f, fill, anchor="mm", spacing=0):
    s = tr(s)
    if spacing:
        total = sum(d.textlength(ch, font=f) for ch in s) + spacing * (len(s) - 1)
        x = xy[0] - total / 2 if anchor[0] == "m" else xy[0]
        for ch in s:
            d.text((x, xy[1]), ch, font=f, fill=fill, anchor="l" + anchor[1])
            x += d.textlength(ch, font=f) + spacing
    else:
        d.text(xy, s, font=f, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- 004 Greyfriars Bobby
def collar_plate(p):
    """Brass plate of Bobby's collar: the inscription as typography (not a photo of the museum object) + Russian translation."""
    img = background()
    # leather strap across the frame
    strap = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(strap)
    y0, y1 = 275, 690
    sd.rectangle([0, y0, W, y1], fill=(58, 36, 24, 255))
    rng = np.random.default_rng(4)
    for _ in range(2600):   # leather grain
        x, y = rng.integers(0, W), rng.integers(y0, y1)
        c = int(rng.integers(40, 80))
        sd.point((int(x), int(y)), fill=(c + 18, c, c - 12, 255))
    for yy in (y0 + 22, y1 - 22):   # stitching
        for x in range(0, W, 34):
            sd.line([(x, yy), (x + 18, yy)], fill=(196, 170, 128, 200), width=3)
    strap = strap.filter(ImageFilter.GaussianBlur(0.6))
    img.paste(strap, (0, 0), strap)
    # shadow under the plate
    px0, py0, px1, py1 = 520, 305, 1400, 660
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([px0 + 10, py0 + 16, px1 + 10, py1 + 16], 40, fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, sh)
    # brass plate: vertical gradient + brushed lines
    pw, ph = px1 - px0, py1 - py0
    yy = np.linspace(0, 1, ph)[:, None]
    brass = np.array([214, 172, 96])[None, None, :] * (1.08 - 0.35 * yy[..., None]) + np.array([30, 20, 0]) * np.sin(yy * 9)[..., None]
    brass = brass + rng.normal(0, 4, (ph, 1, 1)) + rng.normal(0, 2, (ph, pw, 1))
    plate = Image.fromarray(np.clip(np.broadcast_to(brass, (ph, pw, 3)), 0, 255).astype(np.uint8), "RGB")
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw - 1, ph - 1], 38, fill=255)
    img.paste(plate, (px0, py0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([px0 + 14, py0 + 14, px1 - 14, py1 - 14], 30, outline=(120, 86, 34), width=3)
    for rx in (px0 + 44, px1 - 44):   # rivets
        for ry in (py0 + 44, py1 - 44):
            d.ellipse([rx - 11, ry - 11, rx + 11, ry + 11], fill=(150, 112, 52), outline=(96, 66, 24), width=2)
    eng, hi = (74, 50, 16), (236, 206, 140)
    lines = [("GREYFRIARS BOBBY", 64, 78), ("FROM THE LORD PROVOST", 40, 160), ("1867", 58, 230), ("LICENSED", 40, 296)]
    for s, px, y in lines:
        f = font("serif", px)
        ctext(d, ((px0 + px1) / 2 + 2, py0 + y + 2), s, f, hi, spacing=4)   # engraved: light edge below
        ctext(d, ((px0 + px1) / 2, py0 + y), s, f, eng, spacing=4)
    # translation
    ctext(d, (W / 2, 790), "«Грейфрайерс Бобби от лорда-провоста. 1867. Лицензия»", font("serif", 50), C["text"])
    ctext(d, (W / 2, 858), "надпись на латунной пластинке ошейника · ошейник хранится в Музее Эдинбурга", font("sans", 32), C["muted"])
    return img


# ---------------------------------------------------------------- 005 Hessdalen
def valley_battery(p):
    """Monari's 2014 hypothesis as a schema: two slopes = two electrodes, the river with acid from the mine = electrolyte."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    # slopes (cross-section of the valley)
    left = [(0, 330), (260, 360), (520, 470), (760, 700), (860, 800), (860, 900), (0, 900)]
    right = [(1060, 800), (1160, 690), (1400, 470), (1660, 370), (1920, 340), (1920, 900), (1060, 900)]
    d.polygon(left, fill=(88, 74, 64, 255))
    d.polygon(right, fill=(70, 86, 78, 255))
    # ore speckles: iron/zinc (left, rust + grey), copper (right, green-blue)
    rng = np.random.default_rng(7)
    for _ in range(420):
        x, y = rng.uniform(40, 760), rng.uniform(420, 890)
        if y > 330 + (x / 760) * 420:
            c = (176, 96, 58, 230) if rng.random() < 0.6 else (170, 176, 182, 230)
            d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=c)
    for _ in range(420):
        x, y = rng.uniform(1160, 1880), rng.uniform(420, 890)
        if y > 340 + ((1920 - x) / 760) * 420:
            d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=(84, 186, 160, 230))
    # river
    d.polygon([(860, 800), (1060, 800), (1060, 900), (860, 900)], fill=(46, 92, 140, 255))
    d.rectangle([860, 800, 1060, 812], fill=(120, 170, 220, 255))
    f, fs, ft = font("sans_bold", 40), font("sans", 30), font("serif", 56)
    ctext(d, (W / 2, 120), "Долина как батарейка — гипотеза Ядера Монари (2014)", ft, C["text"])
    ctext(d, (330, 560), "железо + цинк", f, C["text"])
    ctext(d, (330, 610), "электрод 1", fs, C["muted"])
    ctext(d, (1590, 560), "медь", f, C["text"])
    ctext(d, (1590, 610), "электрод 2", fs, C["muted"])
    ctext(d, (960, 950), "река Хесья", f, C["text"])
    ctext(d, (960, 1000), "электролит: серная кислота из старого рудника", fs, C["muted"])
    # current: an arc of arrows from one slope to the other over the valley
    pts = [(560 + 800 * t, 430 - 230 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 60)]
    d.line(pts, fill=(*C["accent"], 255), width=6, joint="curve")
    for t in (0.25, 0.5, 0.75):
        i = int(t * 59)
        (x0, y0), (x1, y1) = pts[i - 1], pts[i + 1]
        a = math.atan2(y1 - y0, x1 - x0)
        x, y = pts[i]
        tip = [(x + 22 * math.cos(a), y + 22 * math.sin(a)), (x + 14 * math.cos(a + 2.5), y + 14 * math.sin(a + 2.5)),
               (x + 14 * math.cos(a - 2.5), y + 14 * math.sin(a - 2.5))]
        d.polygon(tip, fill=(*C["accent"], 255))
    ctext(d, (640, 290), "ток", fs, C["accent"])
    # lamp at the top of the arc
    lx, ly = 960, 200
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([lx - 70, ly - 70, lx + 70, ly + 70], fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(30))
    img.paste(Image.new("RGB", (W, H), (255, 226, 150)), (0, 0), glow)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([lx - 26, ly - 40, lx + 26, ly + 12], fill=(255, 236, 170, 255), outline=(255, 250, 220, 255), width=3)
    d.rectangle([lx - 14, ly + 10, lx + 14, ly + 30], fill=(150, 150, 150, 255))
    ctext(d, (W / 2, 1050), "схема упрощена: масштаб и состав пород условные", font("sans", 24), C["muted"])
    return img


# ---------------------------------------------------------------- 006 spider dreams
def _title(d, text, y=110):
    ctext(d, (W / 2, y), text, font("serif", 56), C["text"])


def _note(d, text):
    ctext(d, (W / 2, 1035), text, font("sans", 24), C["muted"])


def spider_eyes(p):
    """Jumping spider: 2 big front eyes (fixed lens, moving retina tube) + 6 small ones; front view and side cut."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Глаза паука-скакуна: 8 штук")
    # front view of the head (left half)
    cx, cy = 560, 560
    d.ellipse([cx - 330, cy - 250, cx + 330, cy + 250], fill=(58, 50, 44, 255), outline=(120, 104, 90, 255), width=4)
    for dx in (-115, 115):   # anterior median eyes
        d.ellipse([cx + dx - 95, cy - 70, cx + dx + 95, cy + 120], fill=(12, 14, 18, 255), outline=(200, 190, 170, 255), width=5)
        d.ellipse([cx + dx - 40, cy - 30, cx + dx - 5, cy + 5], fill=(240, 240, 240, 200))
    for dx in (-265, 265):   # anterior lateral eyes
        d.ellipse([cx + dx - 42, cy - 20, cx + dx + 42, cy + 64], fill=(12, 14, 18, 255), outline=(200, 190, 170, 255), width=4)
    for dx, dy in ((-240, -170), (240, -170), (-150, -205), (150, -205)):   # small posterior eyes
        d.ellipse([cx + dx - 16, cy + dy - 16, cx + dx + 16, cy + dy + 16], fill=(12, 14, 18, 255), outline=(200, 190, 170, 255), width=3)
    f, fs = font("sans_bold", 36), font("sans", 28)
    ctext(d, (cx, cy + 300), "2 больших глаза — как телеобъективы", f, C["accent"])
    ctext(d, (cx, cy + 345), "6 малых — обзор почти на 360°", fs, C["muted"])
    # side cut of one big eye (right half): fixed lens + long tube (retina) that moves
    lx, ly = 1150, 560
    d.ellipse([lx - 70, ly - 90, lx + 50, ly + 90], fill=(170, 200, 220, 230), outline=(230, 240, 250, 255), width=4)
    tube_pos = [(-40, 0.35), (0, 1.0), (40, 0.35)]
    for ang, a in tube_pos:
        r = math.radians(ang * 0.35)
        x1, y1 = lx + 60, ly
        x2, y2 = lx + 520, ly + 460 * math.tan(r)
        d.line([(x1, y1), (x2, y2)], fill=(*C["accent"], int(255 * a)), width=34 if a == 1.0 else 20)
        d.ellipse([x2 - 30, y2 - 30, x2 + 30, y2 + 30], fill=(*C["accent"], int(255 * a)))
    for sgn in (-1, 1):   # arrows: the tube swings up and down
        ax = lx + 600
        d.line([(ax, ly + sgn * 40), (ax, ly + sgn * 150)], fill=(*C["text"], 255), width=5)
        d.polygon([(ax - 14, ly + sgn * 140), (ax + 14, ly + sgn * 140), (ax, ly + sgn * 170)], fill=(*C["text"], 255))
    ctext(d, (lx - 10, ly - 140), "линза неподвижна", f, C["text"])
    ctext(d, (lx + 330, ly + 250), "двигается сетчатка —", f, C["accent"])
    ctext(d, (lx + 330, ly + 295), "длинная трубка внутри головы", fs, C["muted"])
    d.line([(940, 260), (940, 900)], fill=(*C["muted"], 90), width=2)
    _note(d, "схема, пропорции условные")
    return img


def night_timeline(p):
    """One night of a sleeping spiderling: 19:00-07:00, a series of retina movements every ~17 min, ~77 s each, longer by morning."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Ночь спящего паучка: с 19:00 до 07:00")
    x0, x1, y = 160, 1760, 600
    d.line([(x0, y), (x1, y)], fill=(*C["muted"], 255), width=4)
    fs = font("sans", 30)
    for h in range(0, 13):
        x = x0 + (x1 - x0) * h / 12
        d.line([(x, y + 6), (x, y + 26)], fill=(*C["muted"], 255), width=3)
        if h % 2 == 0:
            ctext(d, (x, y + 60), f"{(19 + h) % 24:02d}:00", fs, C["muted"])
    n = int(12 * 60 / 17)
    for k in range(n):
        t = (k + 0.5) * 17 / 60   # hours since 19:00
        x = x0 + (x1 - x0) * t / 12
        hgt = 150 * (1 + 0.11 * t / 12)   # longer towards morning (+11 %)
        w = 9 * (1 + 0.11 * t / 12)
        d.rectangle([x - w / 2, y - hgt, x + w / 2, y - 6], fill=(*C["accent"], 255))
    f = font("sans_bold", 40)
    ctext(d, (W / 2, 330), "каждая полоска — серия быстрых движений сетчатки", font("sans", 32), C["text"])
    ctext(d, (520, 820), "≈ каждые 17 минут", f, C["accent"])
    ctext(d, (1000, 820), "≈ 77 секунд", f, C["accent"])
    ctext(d, (1440, 820), "к утру длиннее (+11 %)", f, C["accent"])
    _note(d, "схема по данным Rößler et al., PNAS 2022; высота полосок условная")
    return img


def spider_vs_rat(p):
    """Length of one REM-like episode: spiderling ~77 s, rat ~86 s (bars to the same scale)."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Длительность одного эпизода «быстрого сна»")
    x0, scale = 520, 13.0
    f, fv = font("sans_bold", 44), font("serif", 64)
    for k, (name, sec) in enumerate((("паучок-скакун", 77), ("крыса", 86))):
        y = 430 + k * 260
        d.text((x0 - 40, y + 50), tr(name), font=f, fill=C["text"], anchor="rm")
        d.rounded_rectangle([x0, y, x0 + sec * scale, y + 100], 18, fill=(*C["accent"], 255) if k == 0 else (*C["muted"], 255))
        d.text((x0 + sec * scale + 30, y + 50), f"≈ {sec} " + ("s" if LANG == "en" else "с"), font=fv, fill=C["text"], anchor="lm")
    _note(d, "по данным Rößler et al., PNAS 2022")
    return img


def sleep_stages(p):
    """Two sleep stages of the jumping spider (PNAS 2026): quiet sleep alternating with eye-movement/twitch sleep."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Две стадии сна паука-скакуна")
    x0, x1 = 620, 1760
    yq, ya = 640, 440   # quiet / active level
    pts, x = [], x0
    rng = np.random.default_rng(3)
    while x < x1:
        q = rng.uniform(150, 230)
        pts += [(x, yq), (min(x + q, x1), yq)]
        x = min(x + q, x1)
        if x >= x1:
            break
        a = rng.uniform(40, 70)
        pts += [(x, ya), (min(x + a, x1), ya)]
        x = min(x + a, x1)
    d.line(pts, fill=(*C["accent"], 255), width=8)
    fs = font("sans", 30)
    d.text((x0 - 20, ya), tr("сон с движениями глаз"), font=fs, fill=C["text"], anchor="rm")
    d.text((x0 - 20, ya + 40), tr("и подёргиваниями"), font=fs, fill=C["text"], anchor="rm")
    d.text((x0 - 20, yq), tr("спокойный сон"), font=fs, fill=C["text"], anchor="rm")
    ctext(d, (W / 2, 820), "время →", fs, C["muted"])
    _note(d, "схема: чередование условное; PNAS 2026, Боннский университет и коллеги")
    return img


# ---------------------------------------------------------------- 007 Betelgeuse
def _star(d, img, cx, cy, r, inner=(255, 120, 60), outer=(150, 30, 20)):
    """A star disc as a SCHEMA (radial gradient, soft glow), not a photo."""
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([cx - r * 1.35, cy - r * 1.35, cx + r * 1.35, cy + r * 1.35], fill=120)
    glow = glow.filter(ImageFilter.GaussianBlur(r * 0.25))
    img.paste(Image.new("RGB", (W, H), outer), (0, 0), glow)
    yy, xx = np.mgrid[int(cy - r):int(cy + r), int(cx - r):int(cx + r)]
    dd = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    a = (dd <= 1).astype(float)
    col = np.array(inner)[None, None, :] * (1 - dd[..., None] ** 2 * 0.55) + np.array(outer)[None, None, :] * (dd[..., None] ** 2 * 0.55)
    reg = np.asarray(img).astype(float)
    sub = reg[int(cy - r):int(cy + r), int(cx - r):int(cx + r)]
    sub[:] = sub * (1 - a[..., None]) + col * a[..., None]
    return Image.fromarray(np.clip(reg, 0, 255).astype(np.uint8), "RGB")


def betelgeuse_companion(p):
    """Betelgeuse and its probable companion (Siwarha): red giant, small blue-white star, orbit of about 6 years. SCHEMA."""
    img = background()
    img = _star(None, img, 860, 560, 300)
    d = ImageDraw.Draw(img, "RGBA")
    # orbit (ellipse seen at an angle): just over 2 radii of the giant
    ox, oy, a, b = 860, 560, 680, 200
    d.ellipse([ox - a, oy - b, ox + a, oy + b], outline=(*C["text"], 150), width=3)
    cx, cy = ox + a * math.cos(math.radians(-25)), oy + b * math.sin(math.radians(-25))
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(210, 230, 255, 255))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=140)
    img.paste(Image.new("RGB", (W, H), (170, 200, 255)), (0, 0), glow.filter(ImageFilter.GaussianBlur(25)))
    d = ImageDraw.Draw(img, "RGBA")
    f, fs = font("sans_bold", 40), font("sans", 30)
    ctext(d, (cx, cy - 130), "Сиварха", f, C["text"])
    ctext(d, (cx, cy - 82), "спутник · ≈1,5 массы Солнца", fs, C["muted"])
    ctext(d, (860, 940), "Бетельгейзе · красный сверхгигант", f, C["text"])
    d.text((ox - a - 10, oy + b + 30), tr("оборот ≈ 6 лет"), font=fs, fill=C["muted"])
    _note(d, "схема, масштаб условный")
    return img


def betelgeuse_dust(p):
    """Great Dimming: a dust cloud covered about a quarter of the visible surface (southern part). SCHEMA."""
    img = background()
    img = _star(None, img, 960, 560, 330)
    d = ImageDraw.Draw(img, "RGBA")
    cloud = Image.new("L", (W, H), 0)
    cd = ImageDraw.Draw(cloud)
    rng = np.random.default_rng(11)
    for _ in range(70):
        x, y = rng.uniform(720, 1200), rng.uniform(720, 900)
        r = rng.uniform(40, 90)
        cd.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=int(rng.uniform(150, 230)))
    disc = Image.new("L", (W, H), 0)
    ImageDraw.Draw(disc).ellipse([960 - 330, 560 - 330, 960 + 330, 560 + 330], fill=255)
    cloud = Image.fromarray((np.asarray(cloud.filter(ImageFilter.GaussianBlur(18))).astype(float) * np.asarray(disc) / 255).astype(np.uint8))
    img.paste(Image.new("RGB", (W, H), (40, 18, 14)), (0, 0), cloud)
    d = ImageDraw.Draw(img, "RGBA")
    f = font("sans_bold", 40)
    d.line([(1220, 820), (1420, 900)], fill=(*C["text"], 200), width=3)
    d.text((1430, 880), tr("облако пыли"), font=f, fill=C["text"])
    d.text((1430, 930), tr("закрыло ≈ ¼ поверхности"), font=font("sans", 30), fill=C["muted"])
    _title(d, "Великое потускнение, 2019–2020", 100)
    _note(d, "схема по данным телескопа «Хаббл» (NASA, 2020)")
    return img


def brightness_dip(p):
    """Brightness of Betelgeuse, autumn 2019 - spring 2020: down by more than two thirds by mid-February, back by April. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Блеск Бетельгейзе, 2019–2020")
    x0, x1, y0, y1 = 260, 1700, 260, 840
    d.line([(x0, y1), (x1, y1)], fill=(*C["muted"], 255), width=3)
    d.line([(x0, y0), (x0, y1)], fill=(*C["muted"], 255), width=3)
    months = ["сен", "окт", "ноя", "дек", "янв", "фев", "мар", "апр", "май"]
    fs = font("sans", 28)
    for i, m in enumerate(months):
        x = x0 + (x1 - x0) * i / (len(months) - 1)
        ctext(d, (x, y1 + 40), m, fs, C["muted"])
    ctext(d, (x0 + (x1 - x0) * 1.5 / 8, y1 + 82), "2019", fs, C["muted"])
    ctext(d, (x0 + (x1 - x0) * 5.5 / 8, y1 + 82), "2020", fs, C["muted"])
    def level(t):   # 1 = normal, 0.32 = minimum (mid-February), back by April
        if t < 1.0:
            return 1.0
        if t < 5.5:
            return 1.0 - 0.68 * math.sin((t - 1.0) / 4.5 * math.pi / 2) ** 1.6
        if t < 7.0:
            return 0.32 + 0.68 * math.sin((t - 5.5) / 1.5 * math.pi / 2) ** 1.2
        return 1.0
    pts = [(x0 + (x1 - x0) * t / 8, y1 - (y1 - y0) * 0.92 * level(t)) for t in np.linspace(0, 8, 200)]
    d.line(pts, fill=(*C["accent"], 255), width=7)
    d.text((x0 - 20, y1 - (y1 - y0) * 0.92), tr("обычный блеск"), font=fs, fill=C["muted"], anchor="rm")
    xm, ym = x0 + (x1 - x0) * 5.5 / 8, y1 - (y1 - y0) * 0.92 * 0.32
    d.text((xm, ym + 40), tr("−⅔ блеска"), font=font("sans_bold", 44), fill=C["text"], anchor="mt")
    _note(d, "схема по данным NASA (Hubble, 2020); форма кривой упрощена")
    return img


def two_rhythms(p):
    """Two rhythms of brightness: ~420 days (pulsation) and ~6 years (long secondary period). SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Два ритма яркости Бетельгейзе")
    x0, x1 = 200, 1720
    years = 18
    fs, f = font("sans", 28), font("sans_bold", 38)
    for row, (label, per, col) in enumerate((("≈ 420 дней", 420 / 365.25, C["accent"]), ("≈ 6 лет", 6.0, C["text"]))):
        yc = 420 + row * 300
        pts = [(x0 + (x1 - x0) * t / years, yc - 90 * math.sin(2 * math.pi * t / per)) for t in np.linspace(0, years, 900)]
        d.line(pts, fill=(*col, 255), width=6)
        d.text((x0, yc - 150), tr(label), font=f, fill=col)
    d.line([(x0, 900), (x1, 900)], fill=(*C["muted"], 180), width=2)
    for yv in range(0, years + 1, 3):
        x = x0 + (x1 - x0) * yv / years
        d.line([(x, 895), (x, 910)], fill=(*C["muted"], 180), width=2)
        ctext(d, (x, 940), str(yv), fs, C["muted"])
    d.text((x1 + 20, 940), tr("лет"), font=fs, fill=C["muted"], anchor="lm")
    _note(d, "схема: амплитуды условные")
    return img


# ---------------------------------------------------------------- 008 Kublai fleet
def dice_tiles(p):
    """Find of 2026 as a SCHEMA: 5 dice and 29 small koppai tiles (shapes only; no photo of the find)."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Находка 2026 года: 5 костей и 29 табличек")
    ivory, dot = (224, 210, 180, 255), (60, 40, 30, 255)
    pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
            5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}
    for k in range(5):
        cx, cy, a = 330 + k * 170, 360, 56
        d.rounded_rectangle([cx - a, cy - a, cx + a, cy + a], 16, fill=ivory, outline=(150, 130, 100, 255), width=3)
        for px, py in pips[k + 1]:
            d.ellipse([cx + px * 28 - 10, cy + py * 28 - 10, cx + px * 28 + 10, cy + py * 28 + 10], fill=dot)
    ctext(d, (670, 470), "5 игральных костей", font("sans_bold", 38), C["text"])
    for k in range(29):
        col, row = k % 10, k // 10
        x, y = 280 + col * 140, 580 + row * 135
        d.rounded_rectangle([x, y, x + 78, y + 118], 10, fill=(200, 186, 150, 255), outline=(130, 110, 80, 255), width=3)
        for j in range(1 + k % 4):
            d.ellipse([x + 33, y + 16 + j * 24, x + 45, y + 28 + j * 24], fill=(150, 40, 30, 255))
    d.text((1380, 360), tr("игра коппай —"), font=font("sans_bold", 40), fill=C["accent"])
    d.text((1380, 410), tr("предок маджонга"), font=font("sans", 34), fill=C["muted"])
    ctext(d, (920, 1000), "29 табличек", font("sans_bold", 38), C["text"])
    _note(d, "схема: формы и знаки условные, это не фото находки")
    return img


def ceramic_bomb(p):
    """Thunder-crash bomb (tetsuhau) as a SCHEMA: ceramic shell, gunpowder, iron fragments, fuse."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Керамическая бомба флота Хубилая")
    cx, cy, r = 760, 590, 260
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 96, 74, 255), outline=(170, 140, 110, 255), width=6)
    d.ellipse([cx - r + 40, cy - r + 40, cx + r - 40, cy + r - 40], fill=(40, 36, 34, 255))
    rng = np.random.default_rng(5)
    for _ in range(46):
        a, rr = rng.uniform(0, 2 * math.pi), rng.uniform(0, r - 70)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        pts = [(x + 14 * math.cos(a + t), y + 14 * math.sin(a + t)) for t in (0, 2.2, 4.1)]
        d.polygon(pts, fill=(150, 156, 166, 255))
    d.rectangle([cx - 18, cy - r - 70, cx + 18, cy - r + 10], fill=(150, 120, 80, 255))
    d.line([(cx, cy - r - 70), (cx + 40, cy - r - 130)], fill=(220, 190, 120, 255), width=6)
    f, fs = font("sans_bold", 40), font("sans", 30)
    for (tx, ty, ax, ay, t1, t2) in ((1150, 330, cx + r - 10, cy - 120, "керамический корпус", ""),
                                    (1150, 560, cx + 120, cy + 10, "порох", ""),
                                    (1150, 780, cx + 60, cy + 140, "железные осколки", "")):
        d.line([(ax, ay), (tx - 20, ty + 22)], fill=(*C["muted"], 200), width=3)
        d.text((tx, ty), tr(t1), font=f, fill=C["text"])
    ctext(d, (W / 2, 950), "их метали катапультами · древнейшие известные морские бомбы", fs, C["muted"])
    _note(d, "схема, не фото находки")
    return img


# ---------------------------------------------------------------- 009 dinosaur blood
def bone_section(p):
    """Cross-section of a bone with vascular canals; inside a canal - tiny oval structures. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Срез кости: каналы сосудов")
    cx, cy = 600, 590
    d.ellipse([cx - 380, cy - 330, cx + 380, cy + 330], fill=(206, 190, 160, 255), outline=(150, 132, 100, 255), width=6)
    d.ellipse([cx - 160, cy - 130, cx + 160, cy + 130], fill=(70, 54, 44, 255))
    rng = np.random.default_rng(2)
    canals = []
    for _ in range(26):
        a, rr = rng.uniform(0, 2 * math.pi), rng.uniform(200, 330)
        x, y = cx + rr * math.cos(a) * 1.05, cy + rr * math.sin(a) * 0.88
        canals.append((x, y))
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(96, 70, 56, 255), outline=(140, 110, 90, 255), width=2)
    hx, hy = canals[3]
    d.ellipse([hx - 24, hy - 24, hx + 24, hy + 24], outline=(*C["accent"], 255), width=5)
    # zoom circle on the right
    zx, zy, zr = 1420, 590, 300
    d.line([(hx + 24, hy - 10), (zx - zr + 30, zy - 200)], fill=(*C["accent"], 200), width=3)
    d.line([(hx + 24, hy + 10), (zx - zr + 30, zy + 200)], fill=(*C["accent"], 200), width=3)
    d.ellipse([zx - zr, zy - zr, zx + zr, zy + zr], fill=(110, 80, 64, 255), outline=(*C["accent"], 255), width=6)
    for _ in range(70):
        a, rr = rng.uniform(0, 2 * math.pi), rng.uniform(0, zr - 40)
        x, y = zx + rr * math.cos(a), zy + rr * math.sin(a)
        ang = rng.uniform(0, 180)
        el = Image.new("RGBA", (60, 60), (0, 0, 0, 0))
        ImageDraw.Draw(el).ellipse([8, 18, 52, 42], fill=(176, 52, 40, 235), outline=(220, 120, 100, 255), width=2)
        el = el.rotate(ang)
        img.paste(el, (int(x - 30), int(y - 30)), el)
    d = ImageDraw.Draw(img, "RGBA")
    f = font("sans_bold", 38)
    ctext(d, (cx, 980), "каналы, где проходили сосуды", f, C["text"])
    ctext(d, (zx, 980), "овальные структуры внутри канала", f, C["accent"])
    _note(d, "схема, не микроснимок из статьи; размеры условные")
    return img


def heme_molecule(p):
    """Heme: a ring (porphyrin) with an iron atom in the centre. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Гем — часть гемоглобина")
    cx, cy, R = 760, 580, 250
    pts = [(cx + R * math.cos(math.radians(45 + 90 * k)), cy + R * math.sin(math.radians(45 + 90 * k))) for k in range(4)]
    for k in range(4):   # four pyrrole rings
        x, y = pts[k]
        ring = [(x + 85 * math.cos(math.radians(a)), y + 85 * math.sin(math.radians(a))) for a in range(0, 360, 72)]
        d.polygon(ring, outline=(*C["text"], 255), width=6)
        d.line([(x, y), (cx, cy)], fill=(*C["muted"], 200), width=5)
    d.polygon(pts, outline=(*C["muted"], 160), width=4)
    d.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=(176, 60, 40, 255), outline=(240, 160, 120, 255), width=5)
    ctext(d, (cx, cy), "Fe", font("serif", 56), C["text"])
    f, fs = font("sans_bold", 40), font("sans", 32)
    d.text((1180, 420), tr("атом железа в центре"), font=f, fill=C["accent"])
    d.text((1180, 480), tr("держит кислород"), font=fs, fill=C["muted"])
    d.text((1180, 640), tr("гем делает кровь красной"), font=f, fill=C["text"])
    _note(d, "упрощённая схема молекулы")
    return img


def cells_compare(p):
    """Bird red blood cell (oval, nucleus, bulge) vs the found structures (concave, no bulge, smaller). SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Довод Мэри Швайцер")
    f, fs = font("sans_bold", 40), font("sans", 30)
    # left: bird RBC, top view + side view
    lx, y = 560, 470
    d.ellipse([lx - 200, y - 120, lx + 200, y + 120], fill=(186, 56, 44, 255), outline=(230, 130, 110, 255), width=4)
    d.ellipse([lx - 70, y - 45, lx + 70, y + 45], fill=(110, 30, 60, 255))
    d.ellipse([lx - 200, 740, lx + 200, 800], fill=(186, 56, 44, 255))
    d.ellipse([lx - 75, 722, lx + 75, 818], fill=(186, 56, 44, 255))
    ctext(d, (lx, 880), "эритроцит птицы", f, C["text"])
    ctext(d, (lx, 930), "с ядром, в середине выпуклый", fs, C["muted"])
    # right: found structure, smaller, concave
    rx = 1360
    d.ellipse([rx - 130, y - 80, rx + 130, y + 80], fill=(176, 80, 56, 255), outline=(220, 140, 110, 255), width=4)
    d.ellipse([rx - 60, y - 34, rx + 60, y + 34], fill=(140, 60, 44, 255))
    d.polygon([(rx - 130, 760), (rx - 60, 770), (rx, 785), (rx + 60, 770), (rx + 130, 760), (rx + 130, 790), (rx - 130, 790)],
              fill=(176, 80, 56, 255))
    ctext(d, (rx, 880), "найденные структуры", f, C["accent"])
    ctext(d, (rx, 930), "вогнутые, без выпуклости, меньше", fs, C["muted"])
    _note(d, "схема: вид сверху и сбоку, размеры условные")
    return img


# ---------------------------------------------------------------- 010 Tenere tree
def well_section(p):
    """Cross-section: sand, the 1939 well, acacia roots down to water at 33-36 m; a 10-storey building for scale. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    top, bottom = 370, 1010   # ground level, 40 m
    m = (bottom - top) / 40.0
    d.rectangle([0, top, W, bottom + 40], fill=(176, 140, 92, 255))
    for k in range(0, 40, 4):
        y = top + k * m
        d.line([(0, y), (W, y)], fill=(160, 124, 80, 120), width=2)
    wy = top + 33 * m
    d.rectangle([0, wy, W, bottom + 40], fill=(60, 96, 140, 255))
    ctext(d, (1500, wy + 50), "вода · 33–36 м", font("sans_bold", 40), C["text"])
    # tree on the surface + roots
    tx = 760
    d.rectangle([tx - 14, top - 120, tx + 14, top], fill=(90, 64, 40, 255))
    d.ellipse([tx - 170, top - 210, tx + 170, top - 110], fill=(96, 120, 60, 255))
    rng = np.random.default_rng(9)
    for k in range(7):
        x, y = tx, top
        pts = [(x, y)]
        while y < wy + 20:
            y += rng.uniform(25, 45)
            x += rng.uniform(-28, 28) + (k - 3) * 3
            pts.append((x, y))
        d.line(pts, fill=(110, 76, 46, 255), width=7 - k % 3, joint="curve")
    # well
    wx = 1080
    d.rectangle([wx - 40, top, wx + 40, wy + 30], fill=(40, 30, 24, 255), outline=(220, 200, 160, 255), width=4)
    ctext(d, (wx + 230, top + 120), "колодец 1939 года", font("sans_bold", 36), C["deep"])
    # 10-storey building for scale (~30 m)
    bx, bw = 300, 120
    d.rectangle([bx, top, bx + bw, top + 30 * m], fill=(*C["muted"], 90), outline=(*C["deep"], 220), width=3)
    for f in range(1, 10):
        y = top + f * 3 * m
        d.line([(bx, y), (bx + bw, y)], fill=(*C["deep"], 140), width=2)
    ctext(d, (bx + bw / 2, top + 30 * m + 34), "10-этажный дом ≈ 30 м", font("sans_bold", 30), C["deep"])
    _title(d, "Корни дерева Тенере дотянулись до воды", 80)
    _note(d, "схема, пропорции условные; дом — для сравнения глубины")
    return img

# ---------------------------------------------------------------- 011 Centenarian fish (blue sucker)
def dashed(d, pts, fill, width, dash=18, gap=12):
    """Dashed straight segments through pts."""
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya)
        t = 0.0
        while t < L:
            t2 = min(L, t + dash)
            d.line([(xa + (xb - xa) * t / L, ya + (yb - ya) * t / L), (xa + (xb - xa) * t2 / L, ya + (yb - ya) * t2 / L)], fill=fill, width=width)
            t = t2 + gap


def _otolith_shape(cx, cy, rx, ry, k=1.0, n=240, seed=4):
    """Outline of a sucker otolith (lapillus-like oval with a few soft lobes), scaled by k (0..1) for growth rings."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 1 + 0.05 * math.sin(3 * a + 0.4) + 0.03 * math.sin(7 * a + 1.1) * k
        pts.append((cx + rx * k * r * math.cos(a), cy + ry * k * r * math.sin(a) * (1 + 0.12 * math.cos(a))))
    return pts


def otolith_ear(p):
    """Side view of a long river fish (schema) -> inner ear -> otolith «ушной камень», a few mm. SCHEMA, not a photo."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Где рыба хранит свой возраст", 100)
    # long slender body with a downturned mouth (schematic silhouette)
    top = [(160, 560), (230, 500), (330, 468), (480, 450), (700, 446), (900, 458), (1040, 480), (1120, 470), (1190, 430),
           (1230, 440), (1200, 520), (1195, 560)]
    bot = [(1195, 560), (1200, 600), (1230, 680), (1190, 690), (1120, 640), (1040, 630), (900, 650), (700, 664), (480, 662),
           (330, 646), (250, 622), (190, 600)]
    body = [(160 + (x - 160) * 0.85, 560 + (y - 560) * 0.62) for x, y in top + bot]
    d.polygon(body, fill=(70, 96, 120, 255), outline=(*C["muted"], 255))
    d.line(body + [body[0]], fill=(*C["muted"], 255), width=4, joint="curve")
    def T(x, y):
        return 160 + (x - 160) * 0.85, 560 + (y - 560) * 0.62
    d.line([T(400, 470), T(420, 520), T(405, 600), T(380, 648)], fill=(*C["muted"], 200), width=4)   # gill cover
    d.ellipse([T(250, 520), T(276, 546)], fill=(*C["deep"], 255))                                       # eye
    d.line([T(190, 604), T(210, 626), T(250, 622)], fill=(*C["muted"], 255), width=5)                   # mouth underneath
    ex, ey = T(330, 545)   # inner ear behind the eye
    d.ellipse([ex - 26, ey - 26, ex + 26, ey + 26], outline=(*C["accent"], 255), width=6)
    zx, zy, zr = 1440, 560, 300
    d.line([(ex + 20, ey - 20), (zx - zr * 0.7, zy - zr * 0.7)], fill=(*C["accent"], 200), width=3)
    d.line([(ex + 20, ey + 20), (zx - zr * 0.7, zy + zr * 0.7)], fill=(*C["accent"], 200), width=3)
    d.ellipse([zx - zr, zy - zr, zx + zr, zy + zr], fill=(28, 44, 60, 255), outline=(*C["accent"], 255), width=6)
    d.polygon(_otolith_shape(zx, zy, 170, 120), fill=(236, 226, 204, 255), outline=(190, 170, 130, 255))
    for k in (0.25, 0.45, 0.62, 0.76, 0.87, 0.95):
        d.line(_otolith_shape(zx, zy, 170, 120, k) + [_otolith_shape(zx, zy, 170, 120, k)[0]], fill=(190, 170, 130, 200), width=2)
    f = font("sans_bold", 40)
    ctext(d, (ex + 10, ey + 210), "внутреннее ухо", f, C["accent"])
    ctext(d, (zx, zy + zr + 60), "отолит — «ушной камень»", f, C["text"])
    ctext(d, (zx, zy - zr - 40), "≈ несколько мм", font("sans", 34), C["muted"])
    _note(d, "схема, пропорции условные")
    return img


def otolith_rings(p):
    """Thin section of an otolith: a core and many growth layers, one per year. p["highlight"] = "1960" marks the layer of the
    early 1960s (bomb pulse) for a fish born about 1891. SCHEMA: real layers are much thinner and fewer can be drawn."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    hl = p.get("highlight")
    _title(d, "Метка 1960-х — на своём слое" if hl else "Срез отолита: один слой — один год", 100)
    cx, cy, rx, ry = 860, 545, 580, 300
    d.polygon(_otolith_shape(cx, cy, rx, ry), fill=(214, 200, 172, 255))
    years = 130
    for y in range(years):   # growth slows with age: outer layers are thinner (k ~ log growth)
        k = 0.12 + 0.88 * math.log1p(y * 0.06) / math.log1p(years * 0.06)
        dark = y % 2 == 0
        col = (150, 128, 96, 230) if dark else (226, 214, 188, 230)
        pts = _otolith_shape(cx, cy, rx, ry, k)
        d.line(pts + [pts[0]], fill=col, width=3 if y < 30 else 2)
    d.polygon(_otolith_shape(cx, cy, rx, ry, 0.1), fill=(120, 96, 70, 255))
    f, fs = font("sans_bold", 38), font("sans", 32)
    if hl:
        y = 1963 - 1891
        k = 0.12 + 0.88 * math.log1p(y * 0.06) / math.log1p(years * 0.06)
        pts = _otolith_shape(cx, cy, rx, ry, k)
        d.line(pts + [pts[0]], fill=(*C["accent"], 255), width=10)
        ax, ay = cx + rx * k * 1.03, cy - 40
        d.line([(1700, 300), (ax + 12, ay - 6)], fill=(*C["accent"], 255), width=6)
        d.polygon([(ax + 4, ay - 2), (ax + 40, ay - 30), (ax + 46, ay + 4)], fill=(*C["accent"], 255))
        ctext(d, (1700, 255), "1960-е", font("sans_bold", 50), C["accent"])
        ctext(d, (cx, cy), "≈1891", f, C["text"])
        ctext(d, (cx, 975), "слой, который по счёту приходится на начало 1960-х", fs, C["muted"])
    else:
        ctext(d, (cx, cy), "ядро", f, C["text"])
        d.line([(cx + 70, cy + 20), (cx + rx * 1.02, cy + 120)], fill=(*C["text"], 220), width=4)
        ctext(d, (1640, cy + 190), "внешний слой —", fs, C["text"])
        ctext(d, (1640, cy + 232), "последний год", fs, C["text"])
        ctext(d, (cx, 975), "светлые и тёмные слои: лето и зима", fs, C["muted"])
    _note(d, "схема; на настоящем срезе слои тоньше волоса")
    return img


def bomb_curve(p):
    """Carbon-14 in the air (northern hemisphere), 1950-2020: almost double by 1963-64, then a slow decline. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Углерод-14 в воздухе", 100)
    x0, x1, y0, y1 = 250, 1720, 230, 860
    def X(yr):
        return x0 + (x1 - x0) * (yr - 1950) / 70
    def Y(v):   # v = excess over the natural level, 1.0 = double
        return y1 - 60 - (y1 - y0 - 90) * v
    def level(yr):
        if yr < 1955:
            return 0.0
        if yr < 1963.8:
            return 0.92 * ((yr - 1955) / 8.8) ** 2.2
        return 0.92 * math.exp(-(yr - 1963.8) / 16.0)
    d.line([(x0, y1), (x1, y1)], fill=(*C["muted"], 255), width=3)
    for yr in range(1950, 2021, 10):
        d.line([(X(yr), y1), (X(yr), y1 + 12)], fill=(*C["muted"], 255), width=3)
        ctext(d, (X(yr), y1 + 44), str(yr), font("sans", 30), C["muted"])
    dashed(d, [(x0, Y(0)), (x1, Y(0))], (*C["muted"], 170), 2)
    d.text((x0 - 20, Y(0)), tr("норма"), font=font("sans", 30), fill=C["muted"], anchor="rm")
    dashed(d, [(x0, Y(1)), (x1, Y(1))], (*C["muted"], 120), 2)
    d.text((x0 - 20, Y(1)), "×2", font=font("sans_bold", 34), fill=C["muted"], anchor="rm")
    xs = np.linspace(1950, 2020, 400)
    d.line([(X(t), Y(level(t))) for t in xs], fill=(*C["accent"], 255), width=8, joint="curve")
    dashed(d, [(X(1963), 170), (X(1963), y1)], (*C["text"], 230), 3)
    d.text((X(1963) + 18, 180), tr("1963 · договор"), font=font("sans_bold", 40), fill=C["text"], anchor="lm")
    d.text((X(1963) + 18, 225), tr("о запрете испытаний в атмосфере"), font=font("sans", 32), fill=C["muted"], anchor="lm")
    d.text((X(1972), Y(0.78)), tr("почти вдвое"), font=font("sans_bold", 44), fill=C["accent"], anchor="lm")
    _note(d, "схема по измерениям «бомбового импульса» в северном полушарии; форма кривой упрощена")
    return img


def old_young_bars(p):
    """Montana blue suckers caught over ~30 years: old fish many, young almost none. No numbers (schema)."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Кого находят в реке", 100)
    base = 860
    for x, h, col, lab in ((680, 560, C["accent"], "старые рыбы"), (1240, 26, C["text"], "молодые рыбы")):
        d.rectangle([x - 140, base - h, x + 140, base], fill=(*col, 235))
        ctext(d, (x, base + 50), lab, font("sans_bold", 44), C["text"])
    d.line([(420, base), (1500, base)], fill=(*C["muted"], 255), width=3)
    ctext(d, (1240, base - 110), "почти нет", font("sans_bold", 48), C["accent"])
    _note(d, "схема без чисел: ≈30 лет наблюдений в Монтане")
    return img


def _albers(lon, lat, lon0=-96.0, lat0=37.5, p1=29.5, p2=45.5):
    r = math.radians
    n = (math.sin(r(p1)) + math.sin(r(p2))) / 2
    c = math.cos(r(p1)) ** 2 + 2 * n * math.sin(r(p1))
    rho0 = math.sqrt(c - 2 * n * math.sin(r(lat0))) / n
    rho = math.sqrt(c - 2 * n * math.sin(r(lat))) / n
    th = n * r(lon - lon0)
    return rho * math.sin(th), rho0 - rho * math.cos(th)


def usa_map(p):
    """Lower 48 states (Natural Earth, public domain); Montana in the accent colour; the Missouri River with its Montana stretch
    bright. p["zoom"] = "montana" frames Montana and its neighbours. No point for the catch site (not given in the sources)."""
    data = json.load(open(os.path.join(ROOT, "data", "maps", "usa_missouri.json"), encoding="utf-8"))
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    zoom = p.get("zoom")
    if zoom == "montana":
        bx0, by0 = _albers(-117.5, 49.8)
        bx1, by1 = _albers(-102.0, 43.6)
        box = (min(bx0, _albers(-117.5, 43.6)[0]), by1, max(bx1, _albers(-102.0, 49.8)[0]), max(by0, _albers(-102.0, 49.8)[1]))
        area = (140, 190, W - 140, 990)
    else:
        box = (_albers(-124.5, 40)[0], _albers(-98, 24.5)[1], _albers(-67, 45)[0], _albers(-95, 49.5)[1] + 0.005)
        area = (170, 200, W - 170, 990)
    sx = (area[2] - area[0]) / (box[2] - box[0])
    sy = (area[3] - area[1]) / (box[3] - box[1])
    s = min(sx, sy)
    ox = (area[0] + area[2]) / 2 - s * (box[0] + box[2]) / 2
    oy = (area[1] + area[3]) / 2 + s * (box[1] + box[3]) / 2
    def P(lon, lat):
        x, y = _albers(lon, lat)
        return ox + s * x, oy - s * y
    for polys in data["neighbours"].values():
        for poly in polys:
            d.polygon([P(*q) for q in poly], fill=(40, 58, 74, 255), outline=(70, 90, 108, 255))
    for name, polys in data["states"].items():
        mt = name == "Montana" and p.get("highlight", True)
        for poly in polys:
            d.polygon([P(*q) for q in poly], fill=(*(C["accent"] if mt else C["land"]), 255 if mt else 215))
    for name, polys in data["states"].items():
        for poly in polys:
            pts = [P(*q) for q in poly]
            d.line(pts + [pts[0]], fill=(*C["deep"], 200), width=2 if zoom != "montana" else 3)
    for poly in data["lakes"]:
        d.polygon([P(*q) for q in poly], fill=(16, 29, 43, 255))
    river_w = 7 if zoom == "montana" else 4
    for line in data["missouri"]:
        d.line([P(*q) for q in line], fill=(42, 110, 170, 255), width=river_w + 4, joint="curve")
    for line in data["missouri"]:
        d.line([P(*q) for q in line], fill=(120, 196, 255, 255), width=river_w, joint="curve")
    fb = font("sans_bold", 54 if zoom == "montana" else 40)
    mx, my = P(-109.6, 46.6) if zoom == "montana" else P(-109.6, 46.9)
    if p.get("highlight", True):
        ctext(d, (mx, my), "МОНТАНА", fb, C["deep"])
    if zoom == "montana":
        rx, ry = P(-107.6, 48.35)
        ctext(d, (rx, ry), "р. Миссури", font("sans_bold", 44), C["deep"])
        _title(d, "Верхнее течение Миссури", 100)
        d.text((W - 90, 40), tr("карта: Natural Earth; точное место отлова в источниках не указано"), font=font("sans", 24), fill=C["muted"], anchor="rt")
    else:
        rx, ry = P(-97.0, 42.0)
        ctext(d, (rx + 150, ry + 40), "р. Миссури", font("sans_bold", 38), C["deep"])
        _title(d, p.get("title", "США"), 100)
        d.text((W - 90, 40), tr("карта: Natural Earth"), font=font("sans", 24), fill=C["muted"], anchor="rt")
    return img


# ---------------------------------------------------------------- 012 blackbirds and rattlesnakes
def _bird(d, cx, cy, s, fill, epaulet=False, facing=1):
    """Small perching songbird silhouette (schema). epaulet = red shoulder patch with a yellow edge (red-winged blackbird)."""
    f = facing
    d.ellipse([cx - 60 * s, cy - 34 * s, cx + 60 * s, cy + 34 * s], fill=fill)                         # body
    hx = cx + f * 58 * s
    d.ellipse([hx - 28 * s, cy - 62 * s, hx + 28 * s, cy - 8 * s], fill=fill)                            # head
    d.polygon([(hx + f * 22 * s, cy - 42 * s), (hx + f * 56 * s, cy - 32 * s), (hx + f * 22 * s, cy - 24 * s)], fill=fill)  # beak
    d.polygon([(cx - f * 50 * s, cy - 6 * s), (cx - f * 120 * s, cy + 30 * s), (cx - f * 110 * s, cy + 46 * s),
               (cx - f * 40 * s, cy + 22 * s)], fill=fill)                                                # tail
    d.line([(cx - 8 * s, cy + 30 * s), (cx - 14 * s, cy + 62 * s)], fill=fill, width=max(2, int(5 * s)))
    d.line([(cx + 14 * s, cy + 30 * s), (cx + 10 * s, cy + 62 * s)], fill=fill, width=max(2, int(5 * s)))
    if epaulet:
        ex = cx + f * 18 * s
        d.ellipse([ex - 30 * s, cy - 24 * s, ex + 26 * s, cy + 4 * s], fill=(236, 196, 70, 255))
        d.ellipse([ex - 26 * s, cy - 22 * s, ex + 22 * s, cy - 2 * s], fill=(214, 40, 40, 255))


def _coil(d, cx, cy, s, fill, rattle=False, edge=None):
    """Coiled snake (schema): a thick spiral, a head on top; rattle = segmented tail tip raised."""
    pts = []
    for i in range(260):
        t = i / 259
        a = 2 * math.pi * 2.2 * t
        r = (30 + 70 * t) * s
        pts.append((cx + r * math.cos(a), cy + 0.55 * r * math.sin(a)))
    w = int(26 * s)
    if edge:
        d.line(pts, fill=edge, width=w + 8, joint="curve")
    d.line(pts, fill=fill, width=w, joint="curve")
    neck = [(cx + 20 * s, cy - 6 * s), (cx + 26 * s, cy - 50 * s), (cx + 12 * s, cy - 92 * s)]
    if edge:
        d.line(neck, fill=edge, width=w + 6, joint="curve")
    d.line(neck, fill=fill, width=w, joint="curve")
    hx, hy = neck[-1]
    if rattle:   # triangular viper head
        d.polygon([(hx - 30 * s, hy - 14 * s), (hx + 40 * s, hy - 26 * s), (hx + 56 * s, hy - 12 * s), (hx + 34 * s, hy + 6 * s),
                   (hx - 24 * s, hy + 12 * s)], fill=fill, outline=edge)
        tx, ty = pts[-1]
        for k in range(5):
            y = ty - (14 + 16 * k) * s
            d.ellipse([tx - 13 * s + k * s, y - 9 * s, tx + 13 * s - k * s, y + 9 * s], fill=(214, 190, 140, 255), outline=(120, 100, 70, 255))
    else:        # narrow head
        d.ellipse([hx - 22 * s, hy - 18 * s, hx + 46 * s, hy + 10 * s], fill=fill, outline=edge)


def _squirrel(d, cx, cy, s, fill, tail=None):
    """Ground squirrel sitting up (schema); tail = separate tail colour (heat)."""
    tcol = tail or fill
    tail_pts = [(cx - 50 * s, cy + 70 * s), (cx - 120 * s, cy + 40 * s), (cx - 160 * s, cy - 30 * s), (cx - 150 * s, cy - 110 * s),
                (cx - 110 * s, cy - 150 * s)]
    d.line(tail_pts, fill=tcol, width=int(54 * s), joint="curve")
    for x, y in (tail_pts[0], tail_pts[-1]):
        d.ellipse([x - 27 * s, y - 27 * s, x + 27 * s, y + 27 * s], fill=tcol)
    d.ellipse([cx - 62 * s, cy - 40 * s, cx + 62 * s, cy + 100 * s], fill=fill)                          # body
    d.ellipse([cx - 36 * s, cy - 110 * s, cx + 52 * s, cy - 20 * s], fill=fill)                           # head
    d.ellipse([cx - 22 * s, cy - 130 * s, cx + 2 * s, cy - 96 * s], fill=fill)                            # ear
    d.ellipse([cx + 12 * s, cy - 80 * s, cx + 24 * s, cy - 68 * s], fill=(16, 29, 43, 255))              # eye
    d.ellipse([cx - 40 * s, cy + 80 * s, cx + 60 * s, cy + 112 * s], fill=fill)                           # feet


def oregon_map(p):
    """p["zoom"] = "usa": lower 48 with Oregon highlighted. "oregon": Oregon and neighbours, the Cascade crest (approximate, through
    the big volcanoes) and the part west of it shaded: «гремучие змеи почти истреблены в XIX веке» (EurekAlert, OSU)."""
    data = json.load(open(os.path.join(ROOT, "data", "maps", "usa_missouri.json"), encoding="utf-8"))
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    zoom = p.get("zoom", "usa")
    if zoom == "oregon":
        proj = lambda lon, lat: _albers(lon, lat, lon0=-120.5, lat0=44.0)   # noqa: E731
        corners = [proj(lon, lat) for lon in (-125.2, -115.8) for lat in (41.5, 46.4)]
        area = (120, 230, W - 120, 1000)
    else:
        proj = _albers
        corners = [_albers(-124.5, 40), _albers(-98, 24.5), _albers(-67, 45), _albers(-95, 49.5)]
        area = (170, 200, W - 170, 990)
    box = (min(c[0] for c in corners), min(c[1] for c in corners), max(c[0] for c in corners), max(c[1] for c in corners))
    s = min((area[2] - area[0]) / (box[2] - box[0]), (area[3] - area[1]) / (box[3] - box[1]))
    ox = (area[0] + area[2]) / 2 - s * (box[0] + box[2]) / 2
    oy = (area[1] + area[3]) / 2 + s * (box[1] + box[3]) / 2

    def P(lon, lat):
        x, y = proj(lon, lat)
        return ox + s * x, oy - s * y
    for polys in data["neighbours"].values():
        for poly in polys:
            d.polygon([P(*q) for q in poly], fill=(40, 58, 74, 255), outline=(70, 90, 108, 255))
    for name, polys in data["states"].items():
        orr = name == "Oregon"
        for poly in polys:
            d.polygon([P(*q) for q in poly], fill=(*(C["accent"] if orr else C["land"]), 255 if orr else (150 if zoom == "oregon" else 215)))
    crest = [(-121.81, 48.78), (-121.11, 48.11), (-121.76, 46.85), (-121.49, 46.20), (-121.70, 45.37), (-121.80, 44.67),
             (-121.77, 44.10), (-122.05, 43.40), (-122.11, 42.94), (-122.32, 42.45), (-122.19, 41.41)]
    if zoom == "oregon":
        west = Image.new("L", (W, H), 0)
        ImageDraw.Draw(west).polygon([P(-128, 49), *[P(*q) for q in crest], P(-128, 41)], fill=255)
        orm = Image.new("L", (W, H), 0)
        for poly in data["states"]["Oregon"]:
            ImageDraw.Draw(orm).polygon([P(*q) for q in poly], fill=255)
        mask = Image.fromarray((np.asarray(west, dtype=np.uint16) * np.asarray(orm, dtype=np.uint16) // 255).astype(np.uint8))
        hatch = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hd = ImageDraw.Draw(hatch)
        for x in range(-H, W, 22):
            hd.line([(x, H), (x + H, 0)], fill=(16, 29, 43, 120), width=6)
        a = np.asarray(hatch).copy()
        a[..., 3] = (a[..., 3].astype(np.uint16) * np.asarray(mask, dtype=np.uint16) // 255).astype(np.uint8)
        img = Image.alpha_composite(img.convert("RGBA"), Image.fromarray(a, "RGBA")).convert("RGB")
        d = ImageDraw.Draw(img, "RGBA")
    for name, polys in data["states"].items():
        for poly in polys:
            pts = [P(*q) for q in poly]
            d.line(pts + [pts[0]], fill=(*C["deep"], 210), width=3 if zoom == "oregon" else 2)
    if zoom == "oregon":
        cpts = [P(*q) for q in crest[3:]]
        d.line(cpts, fill=(*C["text"], 255), width=6, joint="curve")
        for lon, lat in crest[3:10]:
            x, y = P(lon, lat)
            d.polygon([(x - 22, y + 14), (x, y - 26), (x + 22, y + 14)], fill=(*C["text"], 255), outline=(*C["deep"], 255))
        lx, ly = P(-122.05, 43.40)
        d.text((lx + 50, ly), tr("Каскадные горы"), font=font("sans_bold", 46), fill=C["deep"], anchor="lm")
        wx, wy = P(-122.95, 44.3)
        ctext(d, (wx, wy - 34), "западный", font("sans_bold", 42), C["deep"])
        ctext(d, (wx, wy + 16), "Орегон", font("sans_bold", 42), C["deep"])
        ex, ey = P(-118.9, 44.0)
        ctext(d, (ex, ey), "ОРЕГОН", font("sans_bold", 54), C["deep"])
        d.rectangle([0, 0, W, 200], fill=(16, 29, 43, 215))
        _title(d, "Западнее Каскадных гор", 100)
        ctext(d, (W / 2, 160), "гремучие змеи почти истреблены в XIX веке", font("sans", 36), C["muted"])
        d.text((W - 90, 40), tr("карта: Natural Earth; линия гор приблизительная"), font=font("sans", 24), fill=C["muted"], anchor="rt")
    else:
        ox_, oy_ = P(-120.6, 43.9)
        ctext(d, (ox_, oy_), "ОРЕГОН", font("sans_bold", 34), C["deep"])
        _title(d, "США · штат Орегон", 100)
        d.text((W - 90, 40), tr("карта: Natural Earth"), font=font("sans", 24), fill=C["muted"], anchor="rt")
    return img


def experiment_setup(p):
    """The experiment as a SCHEMA: a blackbird nest in cattails, a few metres away a lifelike predator model on a small stand."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Опыт: модель хищника у гнезда", 100)
    ground = 860
    d.rectangle([0, ground, W, H], fill=(24, 40, 52, 255))
    for x in range(150, 760, 46):   # cattails
        hgt = 430 + (x * 37) % 120
        d.line([(x, ground), (x + 10, ground - hgt)], fill=(120, 140, 90, 255), width=7)
        d.rounded_rectangle([x + 2, ground - hgt + 30, x + 22, ground - hgt + 120], radius=10, fill=(120, 80, 50, 255))
    nx, ny = 470, ground - 240
    d.chord([nx - 110, ny - 70, nx + 110, ny + 90], 0, 180, fill=(150, 120, 80, 255), outline=(110, 85, 55, 255))
    for k in range(3):
        d.ellipse([nx - 60 + k * 42, ny - 2, nx - 26 + k * 42, ny + 30], fill=(210, 220, 225, 255))
    _bird(d, nx + 10, ny - 260, 1.1, (*C["deep"], 255), epaulet=True)
    sx = 1400
    d.rectangle([sx - 120, ground - 70, sx + 120, ground - 50], fill=(150, 120, 80, 255))
    for x in (sx - 100, sx + 100):
        d.line([(x, ground - 50), (x, ground)], fill=(150, 120, 80, 255), width=10)
    _coil(d, sx, ground - 140, 1.15, (176, 150, 104, 255), rattle=True, edge=(90, 70, 46, 255))
    ay = ground + 70
    d.line([(nx + 140, ay), (sx - 150, ay)], fill=(*C["accent"], 255), width=6)
    d.polygon([(nx + 120, ay), (nx + 160, ay - 20), (nx + 160, ay + 20)], fill=(*C["accent"], 255))
    d.polygon([(sx - 130, ay), (sx - 170, ay - 20), (sx - 170, ay + 20)], fill=(*C["accent"], 255))
    ctext(d, ((nx + sx) / 2, ay + 60), "несколько метров", font("sans_bold", 46), C["accent"])
    ctext(d, (nx, ny + 150), "гнездо", font("sans_bold", 42), C["text"])
    ctext(d, (sx, ground - 400), "неподвижная модель", font("sans_bold", 42), C["text"])
    _note(d, "схема; расстояния и размеры условные")
    return img


def experiment_models(p):
    """Six predator models of the experiment + the control (song sparrow). SCHEMA icons, not photos."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Какие модели ставили у гнёзд", 100)
    items = [("гремучая змея", "rattle"), ("гоферова змея", "gopher"), ("сойка", "jay"), ("суслик", "squirrel"),
             ("коровья птица", "cowbird"), ("певчая мелоспиза", "sparrow")]
    cw, ch, gap = 500, 330, 60
    x0 = (W - 3 * cw - 2 * gap) / 2
    for i, (name, kind) in enumerate(items):
        x = x0 + (i % 3) * (cw + gap)
        y = 220 + (i // 3) * (ch + 70)
        ctrl = kind == "sparrow"
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=24, fill=(33, 62, 80, 235),
                            outline=(*(C["muted"] if ctrl else C["accent"]), 255), width=4)
        cx, cy = x + cw / 2, y + ch / 2 - 30
        if kind in ("rattle", "gopher"):
            _coil(d, cx, cy + 30, 0.8, (176, 150, 104, 255) if kind == "rattle" else (196, 170, 90, 255), rattle=kind == "rattle",
                  edge=(90, 70, 46, 255))
        elif kind == "squirrel":
            _squirrel(d, cx + 30, cy + 10, 0.75, (160, 130, 100, 255))
        else:
            col = {"jay": (90, 130, 200, 255), "cowbird": (60, 50, 44, 255), "sparrow": (150, 120, 90, 255)}[kind]
            _bird(d, cx + 20, cy + 20, 1.0, col)
        ctext(d, (cx, y + ch - 40), name, font("sans_bold", 40), C["text"])
        if ctrl:
            ctext(d, (cx, y + ch + 30), "контроль: гнёздам не угрожает", font("sans", 30), C["muted"])
    _note(d, "значки условные; в опыте были правдоподобные модели")
    return img


def strike_bars(p):
    """Main shot of 012: strikes at the models - gopher snake more than 80, rattlesnake 1 (Lawson et al. 2026). SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Сколько раз трупиалы ударили модель", 100)
    base = 840
    unit = 6.4   # px per strike: 80 -> 512 px
    for x, n, col, lab, val in ((660, 80, C["accent"], "гоферова змея", "80+ ударов"), (1260, 1, C["text"], "гремучая змея", "1 удар")):
        h = max(14, n * unit)
        d.rectangle([x - 150, base - h, x + 150, base], fill=(*col, 240))
        if n > 10:   # "more than 80": a soft open top
            for k in range(6):
                d.rectangle([x - 150, base - h - 12 * (k + 1), x + 150, base - h - 12 * k], fill=(*col, 160 - 26 * k))
        ctext(d, (x, base - h - 110), val, font("serif", 84 if n > 1 else 76), col)
        ctext(d, (x, base + 55), lab, font("sans_bold", 46), C["text"])
    d.line([(400, base), (1520, base)], fill=(*C["muted"], 255), width=3)
    _note(d, "Lawson et al., Behavioral Ecology, 2026 · западный Орегон")
    return img


def nest_timing(p):
    """Eggs vs chicks: no strikes at snakes while eggs are in the nest; with chicks real attacks and neighbours help. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Яйца или птенцы", 100)
    for cx, kind in ((520, "eggs"), (1400, "chicks")):
        cy = 470
        d.chord([cx - 190, cy - 110, cx + 190, cy + 150], 0, 180, fill=(150, 120, 80, 255), outline=(110, 85, 55, 255), width=4)
        if kind == "eggs":
            for k in range(3):
                d.ellipse([cx - 110 + k * 75, cy - 10, cx - 50 + k * 75, cy + 44], fill=(210, 220, 225, 255))
            ctext(d, (cx, cy + 230), "яйца", font("sans_bold", 52), C["text"])
            ctext(d, (cx, cy + 330), "0 ударов по змеям", font("serif", 64), C["accent"])
            ctext(d, (cx, cy + 410), "только отвлекают и прогоняют", font("sans", 34), C["muted"])
        else:
            for k in range(3):
                x = cx - 90 + k * 90
                d.ellipse([x - 32, cy - 40, x + 32, cy + 20], fill=(222, 170, 150, 255))
                d.polygon([(x - 18, cy - 44), (x + 18, cy - 44), (x, cy - 100)], fill=(240, 200, 80, 255))
            ctext(d, (cx, cy + 230), "птенцы", font("sans_bold", 52), C["text"])
            ctext(d, (cx, cy + 330), "настоящие атаки", font("serif", 64), C["accent"])
            ctext(d, (cx, cy + 410), "часто помогают соседи", font("sans", 34), C["muted"])
    d.line([(W / 2, 330), (W / 2, 900)], fill=(*C["muted"], 120), width=2)
    _note(d, "схема")
    return img


def pit_organ(p):
    """Rattlesnake head in profile (schema): eye, nostril and the heat-sensing pit between them."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Термоямки гремучей змеи", 100)
    head = [(380, 640), (560, 470), (900, 420), (1260, 450), (1500, 540), (1560, 610), (1480, 680), (1150, 730), (760, 760), (420, 760)]
    d.polygon(head, fill=(150, 124, 86, 255), outline=(90, 70, 46, 255))
    d.line(head + [head[0]], fill=(90, 70, 46, 255), width=6, joint="curve")
    d.line([(820, 720), (1300, 690), (1500, 640)], fill=(90, 70, 46, 255), width=5)   # mouth line
    for k in range(9):   # scales
        x = 520 + k * 100
        d.arc([x - 40, 470 - (k % 2) * 10, x + 40, 540], 200, 340, fill=(120, 96, 64, 255), width=4)
    ex, ey = 1110, 545
    d.ellipse([ex - 48, ey - 40, ex + 48, ey + 40], fill=(214, 180, 90, 255), outline=(60, 44, 28, 255), width=4)
    d.ellipse([ex - 9, ey - 34, ex + 9, ey + 34], fill=(20, 16, 12, 255))                      # vertical pupil
    nx, ny = 1470, 575
    d.ellipse([nx - 14, ny - 10, nx + 14, ny + 10], fill=(40, 30, 20, 255))                       # nostril
    px, py = 1300, 600
    d.ellipse([px - 24, py - 20, px + 24, py + 20], fill=(30, 22, 14, 255), outline=(*C["accent"], 255), width=5)  # pit
    d.line([(px + 10, py + 30), (1380, 860)], fill=(*C["accent"], 255), width=6)
    ctext(d, (1380, 905), "термоямка", font("sans_bold", 52), C["accent"])
    ctext(d, (1380, 960), "между глазом и ноздрёй", font("sans", 34), C["muted"])
    ctext(d, (ex, ey - 110), "глаз", font("sans", 34), C["text"])
    ctext(d, (nx + 40, ny - 80), "ноздря", font("sans", 34), C["text"])
    _note(d, "схема; ямки чувствуют тепло — «видят» в инфракрасном свете")
    return img


def thermal_squirrel(p):
    """How a pit viper may «see» a ground squirrel that heats its tail: false colours, warm tail glowing. SCHEMA."""
    img = Image.new("RGB", (W, H), (8, 10, 40))
    y = np.linspace(0, 1, H)[:, None]
    base = np.zeros((H, W, 3))
    base[..., 0], base[..., 1], base[..., 2] = 10 + 20 * y, 12 + 10 * y, 50 + 40 * y
    img = Image.fromarray(base.astype(np.uint8), "RGB")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    _squirrel(ImageDraw.Draw(glow, "RGBA"), 1000, 640, 2.6, (200, 40, 120, 255), tail=(255, 230, 80, 255))
    img.paste(glow.filter(ImageFilter.GaussianBlur(28)), (0, 0), glow.filter(ImageFilter.GaussianBlur(28)))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Так змея может «видеть» суслика", 100)
    d.text((1260, 300), tr("тёплый хвост"), font=font("sans_bold", 50), fill=(255, 230, 80), anchor="lm")
    bar = [(80, 40, 140), (200, 40, 120), (255, 120, 40), (255, 230, 80)]
    for i, col in enumerate(bar):
        d.rectangle([1640, 860 - i * 60, 1700, 920 - i * 60], fill=col)
    d.text((1720, 680), tr("теплее"), font=font("sans", 30), fill=C["text"], anchor="lm")
    d.text((1720, 890), tr("холоднее"), font=font("sans", 30), fill=C["text"], anchor="lm")
    _note(d, "схема в ложных цветах, не съёмка тепловизором")
    return img


def robot_squirrel(p):
    """2007, UC Davis: a robotic squirrel with a warm, waving tail; rattlesnakes became more cautious. SCHEMA card."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Робот-суслик · 2007", 100)
    ctext(d, (W / 2, 165), "Калифорнийский университет в Дейвисе", font("sans", 38), C["muted"])
    _squirrel(d, 620, 640, 1.9, (150, 160, 170, 255), tail=(255, 170, 60, 255))
    for k in range(3):   # waving marks
        d.arc([260 - 40 * k, 220 - 40 * k, 520 + 40 * k, 480 + 40 * k], 200, 250, fill=(*C["accent"], 220), width=5)
    d.rounded_rectangle([450, 780, 790, 830], radius=10, fill=(70, 80, 90, 255))
    d.text((1100, 420), tr("тёплый машущий хвост"), font=font("sans_bold", 46), fill=C["accent"], anchor="lm")
    d.text((1100, 520), tr("змеи становились осторожнее:"), font=font("sans", 38), fill=C["text"], anchor="lm")
    for i, s in enumerate(("дольше в кольце", "оборонительная поза", "треск гремучки")):
        d.text((1130, 590 + i * 60), tr("• " + s), font=font("sans", 38), fill=C["text"], anchor="lm")
    _note(d, "схема; Rundus et al., PNAS, 2007")
    return img


# ---------------------------------------------------------------- 015 gorilla ladder
def _limb(d, a, b, w, fill):
    d.line([a, b], fill=fill, width=int(w))
    for (x, y) in (a, b):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=fill)


def _gorilla_on_fours(d, cx, ground, m, fill):
    """Side view of a gorilla on all fours, facing right; m = px per metre. Returns the (x, y) of the middle of its back."""
    back = ground - 0.95 * m
    d.ellipse([cx - 0.72 * m, back + 0.08 * m, cx + 0.40 * m, back + 0.58 * m], fill=fill)            # body (low rump)
    d.ellipse([cx + 0.05 * m, back - 0.14 * m, cx + 0.80 * m, back + 0.45 * m], fill=fill)            # high shoulders
    d.ellipse([cx + 0.66 * m, back - 0.02 * m, cx + 1.00 * m, back + 0.32 * m], fill=fill)            # head
    for x0, x1 in ((-0.55, -0.60), (-0.30, -0.34)):                                                    # short hind legs
        _limb(d, (cx + x0 * m, back + 0.45 * m), (cx + x1 * m, ground - 0.06 * m), 0.20 * m, fill)
    for x0, x1 in ((0.45, 0.55), (0.62, 0.74)):                                                        # arms on knuckles
        _limb(d, (cx + x0 * m, back + 0.25 * m), (cx + x1 * m, ground - 0.07 * m), 0.21 * m, fill)
    return cx - 0.05 * m, back


def _gorilla_standing(d, cx, feet, m, fill, hand=None):
    """A gorilla standing upright on (cx, feet); one arm reaches up to `hand` (x, y) if given. m = px per metre."""
    hip, sh = feet - 0.55 * m, feet - 1.25 * m
    _limb(d, (cx - 0.14 * m, hip), (cx - 0.18 * m, feet - 0.06 * m), 0.22 * m, fill)                    # legs
    _limb(d, (cx + 0.14 * m, hip), (cx + 0.18 * m, feet - 0.06 * m), 0.22 * m, fill)
    d.ellipse([cx - 0.36 * m, sh - 0.08 * m, cx + 0.36 * m, hip + 0.12 * m], fill=fill)                # torso
    d.ellipse([cx - 0.17 * m, sh - 0.40 * m, cx + 0.17 * m, sh - 0.02 * m], fill=fill)                 # head
    _limb(d, (cx - 0.28 * m, sh + 0.08 * m), (cx - 0.40 * m, hip + 0.05 * m), 0.17 * m, fill)          # arm down
    if hand:
        _limb(d, (cx + 0.26 * m, sh + 0.05 * m), hand, 0.17 * m, fill)                                  # arm up


def living_ladder(p):
    """015: the 'living ladder' as a SCHEMA: rock, Lisha on all fours, Amelia standing on her back and breaking a branch at about
    4.5 m; the tree trunk has an electric barrier (TAU press release 16.11.2026). Figures and proportions are conventional."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, p.get("title", "«Живая лестница»"), 80)
    ground, m = 975, 150.0
    d.rectangle([0, ground, W, H], fill=(24, 40, 52, 255))
    tx = 1380
    d.polygon([(tx - 48, ground), (tx + 48, ground), (tx + 30, 170), (tx - 30, 170)], fill=(110, 84, 60, 255))
    by = ground - 4.5 * m                       # branch at 4.5 m
    d.line([(tx - 20, by + 20), (700, by - 40)], fill=(110, 84, 60, 255), width=20)
    for k in range(12):
        lx = 700 + k * 52
        d.ellipse([lx - 46, by - 95 - (k % 3) * 16, lx + 46, by - 25 - (k % 3) * 16], fill=(96, 140, 92, 255))
    bar = ground - 1.0 * m
    for k in range(3):
        d.line([(tx - 95, bar + k * 34), (tx + 95, bar + k * 34)], fill=(*C["accent"], 255), width=6)
    for x in (tx - 95, tx + 95):
        d.line([(x, ground), (x, bar - 25)], fill=(*C["muted"], 255), width=6)
    ctext(d, (tx + 270, bar + 10), "электрический", font("sans_bold", 40), C["accent"])
    ctext(d, (tx + 270, bar + 58), "барьер", font("sans_bold", 40), C["accent"])
    rx = 760
    rock = ground - 1.45 * m
    d.polygon([(rx - 330, ground), (rx - 240, rock + 30), (rx - 80, rock), (rx + 160, rock + 12), (rx + 320, ground)], fill=(112, 114, 112, 255))
    lisha = (150, 140, 132, 255)
    amelia = (196, 184, 170, 255)
    bx, back = _gorilla_on_fours(d, rx - 30, rock, m, lisha)
    _gorilla_standing(d, bx, back + 0.04 * m, m, amelia, hand=(bx + 0.30 * m, by - 12))
    if p.get("labels", True):
        ctext(d, (rx - 430, back + 40), "Лиша", font("sans_bold", 48), C["text"])
        ctext(d, (rx - 430, back + 92), "опора", font("sans", 36), C["muted"])
        ctext(d, (rx - 360, back - 1.1 * m), "Амелия", font("sans_bold", 48), C["text"])
        ctext(d, (rx - 360, back - 1.1 * m + 52), "тянется к ветке", font("sans", 36), C["muted"])
    ax = 110
    d.line([(ax, ground), (ax, by)], fill=(*C["accent"], 255), width=5)
    d.polygon([(ax, by - 6), (ax - 18, by + 30), (ax + 18, by + 30)], fill=(*C["accent"], 255))
    d.line([(ax - 30, by), (690, by)], fill=(*C["accent"], 150), width=2)
    ctext(d, (ax + 30, by - 50), "≈ 4,5 м", font("serif", 60), C["accent"], anchor="lm")
    _note(d, "схема по описанию Тель-Авивского университета; фигуры и пропорции условные")
    return img


def rope_task(p):
    """015: the cooperation test as a SCHEMA (Melis et al. 2006 for chimpanzees, Plotnik et al. 2011 for elephants): a tray/table
    with food, one rope threaded around it; it moves only if both ends are pulled at the same time."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, p.get("title", "Опыт с верёвкой"), 95)
    tx0, tx1, ty0, ty1 = 660, 1260, 300, 460
    d.rounded_rectangle([tx0, ty0, tx1, ty1], radius=14, fill=(150, 120, 80, 255), outline=(110, 85, 55, 255), width=4)
    for x in (tx0 + 110, tx1 - 110):
        d.ellipse([x - 60, ty0 + 40, x + 60, ty0 + 120], fill=(210, 190, 90, 255))
    rope = (*C["muted"], 255)
    d.line([(tx0 - 20, ty1 + 20), (tx1 + 20, ty1 + 20)], fill=rope, width=8)
    d.line([(tx0 - 20, ty1 + 20), (tx0 - 20, 600), (560, 720)], fill=rope, width=8, joint="curve")
    d.line([(tx1 + 20, ty1 + 20), (tx1 + 20, 600), (1360, 720)], fill=rope, width=8, joint="curve")
    for x in (560, 1360):
        d.ellipse([x - 22, 698, x + 22, 742], fill=(*C["accent"], 255))
    ctext(d, (560, 790), "конец 1", font("sans_bold", 40), C["text"])
    ctext(d, (1360, 790), "конец 2", font("sans_bold", 40), C["text"])
    ctext(d, (W / 2, 890), p.get("rule", "тянуть оба конца одновременно"), font("serif", 52), C["accent"])
    ctext(d, (W / 2, 960), p.get("rule2", "потянешь один — верёвка выскользнет"), font("sans", 38), C["muted"])
    _note(d, p.get("note", "схема; размеры условные"))
    return img


def tool_vs_team(p):
    """015: two columns - another individual used as a tool (a step) vs cooperation (each has a role). Typography SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Ступенька или напарник?", 110)
    cols = ((W / 2 - 430, "ИНСТРУМЕНТ", ["другого используют", "как вещь, как ступеньку"], C["muted"]),
            (W / 2 + 430, "СОТРУДНИЧЕСТВО", ["оба работают на одну цель,", "у каждого своя роль"], C["accent"]))
    for x, head, lines, col in cols:
        d.rounded_rectangle([x - 380, 260, x + 380, 820], radius=26, fill=(33, 62, 80, 235), outline=(*col, 255), width=5)
        ctext(d, (x, 360), head, font("serif", 56), col)
        for k, ln in enumerate(lines):
            ctext(d, (x, 520 + k * 64), ln, font("sans", 44), C["text"])
    ctext(d, (W / 2, 540), "или", font("sans_bold", 44), C["muted"])
    _note(d, "по словам Михаэля Левицкого, Тель-Авивский университет")
    return img


# ---------------------------------------------------------------- 016 dragon mollusc (Chaetoderma shenloong)
MUD = (30, 26, 24, 255)
WORM = (214, 200, 168, 255)


def _worm(d, pts, width, fill=WORM):
    """A long slender mollusc body drawn as a thick rounded polyline (schematic, not a portrait of the animal)."""
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - width / 2, y - width / 2, x + width / 2, y + width / 2], fill=fill)


def mud_section(p):
    """016: cross-section of the seep mud: oxygen gone 3 mm below the surface (bioRxiv preprint), the animal about 40 cm deep,
    the 60 cm push-core tube (Chen et al. 2024), clams on the surface. SCHEMA, proportions conventional."""
    img = background(top=(10, 24, 40), bottom=(6, 12, 20))
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, p.get("title", "Ил у холодного сипа"), 80)
    top, m = 250, 12.0                            # surface y, px per cm (60 cm -> 720 px)
    d.rectangle([0, top, W, H], fill=MUD)
    for k in range(40):
        y = top + 18 + k * 20
        d.line([(0, y), (W, y + (k % 3 - 1) * 6)], fill=(38, 33, 30, 255), width=2)
    d.rectangle([0, top, W, top + 10], fill=(70, 58, 44, 255))
    for x in (980, 1060, 1150, 1240, 1330):
        d.ellipse([x - 34, top - 26, x + 34, top + 8], fill=(226, 222, 210, 255), outline=(150, 140, 120, 255), width=2)
    ax = 170
    d.line([(ax, top), (ax, top + 60 * m)], fill=(*C["muted"], 255), width=3)
    for cm in (0, 10, 20, 30, 40, 50, 60):
        y = top + cm * m
        d.line([(ax - 14, y), (ax + 14, y)], fill=(*C["muted"], 255), width=3)
        ctext(d, (ax - 30, y), f"{cm} см", font("sans", 30), C["muted"], anchor="rm")
    d.line([(ax + 20, top + 6), (900, top + 6)], fill=(*C["accent"], 255), width=4)
    ctext(d, (330, top + 40), p.get("o2", "уже через 3 мм — кислорода нет"), font("sans_bold", 36), C["accent"], anchor="lm")
    if p.get("animal", True):
        y = top + 40 * m
        _worm(d, [(640, y + 20), (760, y - 10), (900, y + 10), (1020, y - 20), (1120, y - 120), (1160, y - 260)], 26)
        ctext(d, (640, y + 80), p.get("animal_label", "≈ 40 см — моллюск"), font("sans_bold", 40), C["text"], anchor="lm")
    if p.get("core", True):
        cx = 1560
        d.rectangle([cx - 60, top - 110, cx + 60, top + 60 * m - 110], outline=(*C["text"], 220), width=5)
        ctext(d, (cx, top + 60 * m - 60), "трубка 60 см", font("sans_bold", 36), C["text"])
    _note(d, p.get("note", "схема по описанию Chen et al. 2024 и препринта статьи; пропорции условные"))
    return img


def body_plan(p):
    """016: what happened to the gut (HKUST release 11.11.2026): radula strongly reduced, mid- and hindgut nearly gone, a huge
    digestive gland full of symbiotic bacteria; gill at the rear end (preprint). SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, p.get("title", "Что внутри «дракона»"), 100)
    y0 = 560
    d.rounded_rectangle([240, y0 - 120, 1680, y0 + 120], radius=120, fill=(196, 182, 150, 255), outline=(240, 230, 200, 255), width=4)
    d.rounded_rectangle([520, y0 - 85, 1400, y0 + 85], radius=85, fill=(150, 110, 80, 255))
    rng = np.random.default_rng(3)
    for _ in range(260):
        x, y = rng.uniform(540, 1380), rng.uniform(y0 - 70, y0 + 70)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(*C["accent"], 230))
    d.ellipse([268, y0 - 18, 300, y0 + 14], fill=(120, 90, 70, 255))
    for k in range(5):
        d.line([(1680, y0 - 60 + k * 30), (1760, y0 - 90 + k * 45)], fill=(200, 120, 110, 255), width=6)
    ctext(d, (300, y0 - 190), "тёрка — совсем маленькая", font("sans_bold", 38), C["text"], anchor="lm")
    d.line([(300, y0 - 160), (284, y0 - 20)], fill=(*C["text"], 200), width=3)
    ctext(d, (960, y0 + 190), "огромная пищеварительная железа, полная бактерий", font("sans_bold", 40), C["accent"])
    ctext(d, (1450, y0 - 190), "кишечник почти исчез", font("sans_bold", 38), C["text"])
    ctext(d, (1730, y0 + 170), "жабры", font("sans", 34), C["muted"])
    _note(d, "схема по пресс-релизу HKUST (11.11.2026); пропорции условные")
    return img


def _dracosphere(d, cx, cy, r, layers=8, dots=40, seed=0):
    rng = np.random.default_rng(seed)
    for k in range(layers):
        rr = r - k * (r * 0.42 / layers)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(230, 214, 170, 170 + k * 8), width=2)
    inner = r * 0.55
    for _ in range(dots):
        a, s = rng.uniform(0, 2 * math.pi), inner * math.sqrt(rng.uniform(0, 1))
        x, y = cx + s * math.cos(a), cy + s * math.sin(a)
        d.rounded_rectangle([x - 7, y - 3, x + 7, y + 3], radius=3, fill=(*C["accent"], 235))


def dracosphera(p):
    """016: the dracosphera (Nature Communications 30.10.2026; HKUST release): spheres 10-15 um wrapped in >20 membrane layers,
    hundreds to thousands of sulfur-oxidizing bacteria inside, no nucleus, no lysosomes; >1600 symbionts per host cell. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, p.get("title", "Дракосфера — «драконий шар»"), 90)
    if p.get("cell", False):
        d.ellipse([260, 220, 1100, 960], fill=(60, 86, 104, 255), outline=(150, 180, 200, 255), width=5)
        for k, (x, y, r) in enumerate(((460, 430, 120), (760, 380, 105), (560, 700, 130), (880, 680, 115), (700, 560, 70))):
            _dracosphere(d, x, y, r, layers=7, dots=26, seed=k)
        ctext(d, (680, 990), "клетка железы (схема)", font("sans", 28), C["muted"])
        lines = p.get("lines", ["больше 20 слоёв мембран", "10–15 мкм", "больше 1600 бактерий на клетку", "нет ядра · нет лизосом"])
        x0 = 1180
    else:
        _dracosphere(d, 680, 580, 360, layers=22, dots=150, seed=7)
        lines = p.get("lines", ["больше 20 слоёв мембран", "внутри — сотни и тысячи бактерий", "диаметр 10–15 мкм"])
        x0 = 1150
    for k, ln in enumerate(lines):
        ctext(d, (x0, 400 + k * 110), ln, font("sans_bold" if k == 0 else "sans", 48 if k == 0 else 42),
              C["accent"] if k == 0 else C["text"], anchor="lm")
    _note(d, p.get("note", "схема по статье Li, Chen et al., Nature Communications, 2026; размеры условные"))
    return img


def oxygen_layers(p):
    """016: the authors' HYPOTHESIS (HKUST release; preprint Fig. 4b): the many membranes slow oxygen down so that scarce oxygen goes
    preferentially to the host cell's own mitochondria rather than to the symbionts. SCHEMA."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, "Зачем столько слоёв?", 90)
    d.rounded_rectangle([W / 2 - 150, 160, W / 2 + 150, 220], radius=18, fill=(*C["accent"], 255))
    ctext(d, (W / 2, 190), "ГИПОТЕЗА", font("sans_bold", 36), (10, 20, 30))
    _dracosphere(d, 1350, 760, 190, layers=20, dots=60, seed=11)
    ctext(d, (1350, 980), "дракосфера: слои замедляют кислород", font("sans", 34), C["muted"])
    d.rounded_rectangle([1080, 270, 1620, 470], radius=24, fill=(33, 62, 80, 235), outline=(*C["text"], 200), width=4)
    ctext(d, (1350, 340), "клетка моллюска", font("sans_bold", 42), C["text"])
    ctext(d, (1350, 405), "получает больше кислорода", font("sans", 36), C["accent"])
    blue = (130, 200, 255, 255)
    for k in range(3):
        y = 320 + k * 60
        d.line([(330, y), (1040, y)], fill=blue, width=8)
        d.polygon([(1040, y - 18), (1078, y), (1040, y + 18)], fill=blue)
        ctext(d, (300, y), "O₂", font("sans_bold", 44), blue[:3], anchor="rm")
    d.line([(330, 760), (1080, 760)], fill=(130, 200, 255, 110), width=8)
    d.line([(1080, 735), (1120, 785)], fill=(*C["accent"], 255), width=8)
    d.line([(1080, 785), (1120, 735)], fill=(*C["accent"], 255), width=8)
    ctext(d, (300, 760), "O₂", font("sans_bold", 44), (130, 200, 255), anchor="rm")
    ctext(d, (700, 830), "к бактериям — меньше", font("sans", 36), C["muted"])
    _note(d, "предположение авторов статьи; пока не проверено")
    return img


def size_compare(p):
    """016: length of a typical caudofoveate (about 10 mm, burrows 2-3 cm; preprint) vs the C. shenloong holotype (154 x 20 mm,
    about 40 cm deep; Chen et al. 2024). Lengths drawn to the same scale."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, p.get("title", "Обычный каудофовеат и «дракон»"), 100)
    m, x0 = 80.0, 260                               # px per cm
    for k in range(0, 17):
        x = x0 + k * m
        d.line([(x, 860), (x, 880 if k % 5 else 895)], fill=(*C["muted"], 255), width=3)
        if k % 5 == 0:
            ctext(d, (x, 925), f"{k} см", font("sans", 30), C["muted"])
    d.line([(x0, 860), (x0 + 16 * m, 860)], fill=(*C["muted"], 255), width=3)
    _worm(d, [(x0, 380), (x0 + 1.0 * m, 380)], int(0.25 * m))
    ctext(d, (x0 + 1.5 * m, 380), "обычный каудофовеат: ≈ 1 см · зарывается на 2–3 см", font("sans_bold", 40), C["text"], anchor="lm")
    _worm(d, [(x0, 650), (x0 + 5 * m, 630), (x0 + 10 * m, 660), (x0 + 15.4 * m, 640)], int(2.0 * m * 0.6))
    ctext(d, (x0, 540), "«дракон»: 15,4 см × 2 см · живёт на глубине ≈ 40 см", font("sans_bold", 42), C["accent"], anchor="lm")
    _note(d, "по Chen et al. 2024 и препринту статьи; длины в одном масштабе, форма тел условная")
    return img


def riftia_scheme(p):
    """016: giant tubeworm (Riftia) as a SCHEMA: white tube, red plume, no mouth and no gut; inside, the trophosome full of
    bacteria (WHOI Oceanus); Cavanaugh 1981 (Science) proposed the bacteria."""
    img = background()
    d = ImageDraw.Draw(img, "RGBA")
    _title(d, p.get("title", "Как живёт червь без рта"), 100)
    cx, top, bot = 700, 300, 980
    d.rounded_rectangle([cx - 70, top, cx + 70, bot], radius=30, fill=(226, 222, 206, 255))
    d.rounded_rectangle([cx - 46, top + 40, cx + 46, bot - 30], radius=24, fill=(150, 110, 90, 255))
    rng = np.random.default_rng(5)
    for _ in range(160):
        x, y = rng.uniform(cx - 36, cx + 36), rng.uniform(top + 120, bot - 50)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(*C["accent"], 235))
    for k in range(9):
        a = math.radians(-160 + k * 17.5)
        d.line([(cx, top + 10), (cx + 150 * math.cos(a), top - 40 + 120 * math.sin(a))], fill=(200, 50, 50, 255), width=16)
    lx = 900
    rows = [("красный «плюмаж»", top - 10), ("нет рта, нет кишечника", top + 170), ("внутри — орган, полный бактерий", top + 400)]
    for text, y in rows:
        d.line([(cx + 80, y), (lx - 20, y)], fill=(*C["muted"], 200), width=3)
        ctext(d, (lx, y), text, font("sans_bold", 44), C["accent"] if "бактерий" in text else C["text"], anchor="lm")
    ctext(d, (lx, top + 470), "бактерии кормят червя, червь даёт им дом", font("sans", 36), C["muted"], anchor="lm")
    _note(d, p.get("note", "схема по WHOI (Oceanus) и статье Каванаф и др. (Science, 1981); пропорции условные"))
    return img


FIGURES = {"collar_plate": collar_plate, "valley_battery": valley_battery, "spider_eyes": spider_eyes, "night_timeline": night_timeline,
           "spider_vs_rat": spider_vs_rat, "sleep_stages": sleep_stages, "betelgeuse_companion": betelgeuse_companion,
           "betelgeuse_dust": betelgeuse_dust, "brightness_dip": brightness_dip, "two_rhythms": two_rhythms,
           "dice_tiles": dice_tiles, "ceramic_bomb": ceramic_bomb,
           "bone_section": bone_section, "heme_molecule": heme_molecule, "cells_compare": cells_compare,
           "well_section": well_section, "otolith_ear": otolith_ear, "otolith_rings": otolith_rings, "bomb_curve": bomb_curve,
           "old_young_bars": old_young_bars, "usa_map": usa_map,
           "oregon_map": oregon_map, "experiment_setup": experiment_setup, "experiment_models": experiment_models,
           "strike_bars": strike_bars, "nest_timing": nest_timing, "pit_organ": pit_organ, "thermal_squirrel": thermal_squirrel,
           "robot_squirrel": robot_squirrel,
           "living_ladder": living_ladder, "rope_task": rope_task, "tool_vs_team": tool_vs_team,
           "mud_section": mud_section, "body_plan": body_plan, "dracosphera": dracosphera, "oxygen_layers": oxygen_layers,
           "size_compare": size_compare, "riftia_scheme": riftia_scheme}


def make(name, out, **params):
    if name not in FIGURES:
        raise SystemExit(f"unknown figure {name!r} (have: {', '.join(FIGURES)})")
    img = FIGURES[name](params)
    assert img.size == (W, H)
    img.convert("RGB").save(out)
    return out


def main(argv):
    if len(argv) == 2 and argv[0] == "--episode":
        ep = argv[1]
        global LANG
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import lang
        LANG = lang.code_of(ep)
        spec = json.load(open(os.path.join(ep, "figures.json"), encoding="utf-8"))
        os.makedirs(os.path.join(ep, "assets"), exist_ok=True)
        for aid, f in spec.items():
            f = {"figure": f} if isinstance(f, str) else dict(f)
            print(make(f.pop("figure"), os.path.join(ep, "assets", aid + ".png"), **f))
        return 0
    if len(argv) == 2:
        print(make(argv[0], argv[1]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
