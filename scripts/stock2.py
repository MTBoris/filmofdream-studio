"""Pixabay stock for storyboard v2: 3 candidates per shot -> candidate sheet -> pick -> download.

    python scripts/stock2.py candidates STORYBOARD.json OUTDIR   # candidates.json, pool.json, sheet-NN.jpg
    python scripts/stock2.py fetch STORYBOARD.json STOCKDIR      # downloads the picked clips + stock.json (sources)

Also dropped: clips on config/stock_blocklist.json, clips that are not 16:9, and clips whose picture has black bars
(checked on the pixels of the preview video, and again on the full clip when it is downloaded).
STOCK PROFILE (storyboard "stock_profile", default "open-water"; a shot may override it with "stock_profile"):
  open-water   candidates tagged with land, rocks, coast, beach, islands, boats/ships (and similar) are dropped,
               except boats in "research ship" shots (query contains "research ship", or "vessels": true).
  north-sea    cold sea, coast, dunes, bogs, reeds, forest, ice, tundra, deer; no tropics/Africa, towns, roads, farms, water
               sports, "prehistoric" stock or disasters; boats only in "vessels" shots (episode 003 Doggerland).
  edinburgh, winter-night, macro, night-sky, stormy-sea, fossil-lab, desert: topic profiles of episodes 004-010
               (TOPIC_PROFILES below: allowed exceptions to the common rule, extra forbidden tags, topical tags).
  nature-lake  salt/soda lakes, flamingos, birds, savanna, dry branches, salt crust, volcanoes, red/pink water are allowed;
               boats, buildings/towns, vehicles, zoos are dropped.
In every profile clips tagged with people/faces (COMMON_FORBID: people, person, man, woman, couple, girl, boy, ...), smoke
(smoke bombs), houses, villages, towns, cities are dropped. The sheet says which rule applies.
A clip is never used twice in an episode: candidates are unique across all shots, picks must be unique
(sb2.validate_structure), and if there are not enough unique clips the shortage is REPORTED, never repeated silently.
The search results are cached in OUTDIR/pool.json (metadata only), so re-runs do not hit the Pixabay API again.
Pixabay content: free for commercial use, no attribution required.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sb2  # noqa: E402

N_CANDIDATES = 3
UA = {"User-Agent": "Mozilla/5.0 (filmofdream-studio)"}
BAD = ("ai generated", "ai-generated", "fantasy", "3d", "render", "animation", "cgi", "futuristic", "sci-fi", "generated")
STOP = ("old", "the", "and", "with")
# Open water only: a candidate whose tags mention land, coast, islands or vessels is dropped.
LAND_WORDS = {"land", "rock", "rocks", "rocky", "cliff", "cliffs", "coast", "coastal", "coastline", "shore", "shoreline", "beach",
              "beaches", "island", "islands", "isle", "bay", "harbor", "harbour", "port", "pier", "dock", "jetty", "lighthouse",
              "mountain", "mountains", "hill", "hills", "forest", "tree", "trees", "palm", "sand", "dune", "village", "town",
              "city", "building", "buildings", "house", "bridge", "resort", "cape", "peninsula", "lagoon", "seaside",
              "winter", "snow", "ice", "river", "lake", "fog", "alps", "castle", "aquarium", "fish", "jellyfish", "jelly fish", "underwater", "coral", "reef",
              "jungle", "palms", "palm tree", "rainforest", "rain-forest", "rain forest", "coconut", "tropical forest", "woods"}
VESSEL_WORDS = {"boat", "boats", "ship", "ships", "yacht", "yachts", "sailboat", "sailboats", "sailing", "motorboat", "speedboat",
                "ferry", "trawler", "cruise", "kayak", "canoe", "fishing", "vessel", "cargo", "tanker", "liner", "catamaran", "surfing",
                "surfer", "swimmer", "swimming", "diver", "diving"}
# Never allowed, whatever the profile: people/faces, smoke bombs, houses/settlements.
COMMON_FORBID = {"people", "person", "persons", "man", "men", "woman", "women", "couple", "girl", "girls", "boy", "boys", "child",
                 "children", "kid", "kids", "human", "face", "portrait", "family", "crowd", "tourist", "tourists", "model",
                 "smoke", "smoke bomb", "house", "houses", "village", "town", "city", "logo", "photographer", "camera", "hiker",
                 "hiking", "rider", "selfie", "skyline", "skyscraper", "cityscape", "camel", "camels"}
# nature-lake: the lake/savanna/volcano world is allowed, but not boats, buildings, roads, vehicles or captivity.
NATURE_FORBID = {"building", "buildings", "street", "road", "car", "cars", "vehicle", "jeep", "truck", "bridge", "pier", "dock",
                 "jetty", "harbor", "harbour", "port", "resort", "hotel", "zoo", "cage", "aquarium", "fence", "farm", "castle",
                 "church", "lighthouse", "swimmer", "swimming", "fishing", "fisherman", "surfing", "surfer", "diver", "diving",
                 "underwater", "snow", "ice", "winter", "christmas", "dam", "pylon", "power line", "electricity", "tap",
                 "fountain", "aquaculture", "koi", "lava lamp", "pyramid", "pyramids", "gazebo", "torii",
                 # other volcanoes' craters / crater lakes would pass for Ol Doinyo Lengai (episode 002 review 2026-11-21)
                 "crater", "crater lake", "caldera", "laguna", "quilotoa"}
NATURE_ANY = {"lake", "flamingo", "flamingos", "bird", "birds", "savanna", "savannah", "africa", "volcano", "salt", "branch",
              "tree", "water", "nature", "wildlife", "landscape", "desert"}
# north-sea (episode 003 Doggerland): cold northern sea, coast, dunes, bogs, reeds, forest, ice and tundra are allowed;
# anything tropical/African, settlements, roads, farms, captivity, water sports and "prehistoric" stock (AI/3D/films) is dropped.
NORTH_FORBID = {"palm", "palms", "palm tree", "coconut", "tropical", "tropics", "tropic", "coral", "reef", "jungle", "rainforest",
                "rain forest", "rain-forest", "maldives", "caribbean", "hawaii", "thailand", "bali", "seychelles", "mauritius", "turquoise",
                "lagoon", "desert", "cactus", "flamingo", "flamingos", "savanna", "savannah", "africa", "safari", "elephant", "giraffe",
                "zebra", "lion", "kangaroo", "parrot", "camel", "building", "buildings", "street", "road", "car", "cars", "vehicle",
                "truck", "bridge", "pier", "jetty", "resort", "hotel", "zoo", "cage", "aquarium", "fence", "farm", "farmland", "tractor",
                "agriculture", "crop", "crops", "wheat", "castle", "church", "lighthouse", "swimmer", "swimming", "surfing", "surfer",
                "kitesurfing", "kite", "diver", "diving", "christmas", "santa", "dinosaur", "mammoth", "neanderthal", "caveman",
                "prehistoric", "jurassic", "tsunami", "disaster", "flood", "flooding", "fireworks", "concert", "festival",
                "pyramid", "temple", "mosque", "volcano", "lava"}
NORTH_ANY = {"sea", "ocean", "water", "waves", "coast", "beach", "dune", "dunes", "marsh", "bog", "moor", "reeds", "reed", "forest",
             "tree", "trees", "river", "lake", "fog", "mist", "ice", "glacier", "tundra", "deer", "boar", "nature", "landscape"}
# Topic profiles for the daily episodes 004-010 (Boris, 2026-12-05). Each: "allow" = words removed from COMMON_FORBID for this
# profile (e.g. a city episode needs city/town/houses), "forbid" = extra tags that drop a clip, "any" = topical tags for relaxed
# autopick, "vessels" = boats allowed in every shot of the profile (otherwise only in "vessels" shots).
CITY = {"city", "town", "house", "houses", "village", "skyline", "cityscape"}
FAR_AWAY_CITIES = {"london", "paris", "prague", "venice", "rome", "new york", "amsterdam", "berlin", "vienna", "budapest", "dubai",
                   "tokyo", "hong kong", "singapore", "bangkok", "istanbul", "barcelona", "lisbon", "moscow", "st petersburg"}
MODERN = {"car", "cars", "traffic", "vehicle", "bus", "taxi", "truck", "tram", "neon", "advertising", "billboard", "skyscraper",
          "skyscrapers", "highway", "motorway", "fireworks", "concert", "festival", "wedding", "christmas", "santa", "halloween"}
TROPICS = {"palm", "palms", "palm tree", "coconut", "tropical", "tropics", "maldives", "caribbean", "hawaii", "thailand", "bali",
           "turquoise", "lagoon"}
SPOOKY = {"halloween", "zombie", "horror", "scary", "creepy", "spooky", "skull", "skulls", "skeleton", "ghost", "haunted", "blood",
          "pumpkin", "witch", "demon", "devil"}
TOPIC_PROFILES = {
    "edinburgh": dict(   # 004 Greyfriars Bobby: old Scottish town, cemeteries, terriers, cannon, fog
        allow=CITY, vessels=False,
        forbid=MODERN | TROPICS | SPOOKY | FAR_AWAY_CITIES | {"desert", "beach", "statue of liberty", "eiffel", "zoo", "cage",
                                                              "leash", "dog show", "costume", "toy", "cartoon", "cemetery flowers"},
        any={"edinburgh", "scotland", "scottish", "cemetery", "graveyard", "grave", "graves", "tombstone", "gravestone", "church",
             "castle", "old town", "street", "fog", "rain", "lantern", "dog", "terrier", "cannon", "clock", "watch", "harbor",
             "ship", "statue", "bronze", "moss", "gate", "stone"},
        note="Edinburgh / old town: Scottish old town, cemeteries, gravestones, terriers, castle, cannon, fog, rain allowed; "
             "no people/faces, cars, modern ads, other famous cities, tropics, Halloween/horror; 16:9, no black bars"),
    "winter-night": dict(   # 005 Hessdalen: winter Norway valley, night sky, instruments
        allow={"car", "cars"}, vessels=False,
        forbid=TROPICS | {"ufo", "alien", "aliens", "spaceship", "flying saucer", "christmas", "santa", "ski", "skiing", "skier",
                          "snowboard", "snowboarding", "sled", "sledding", "snowman", "city", "traffic", "fireworks", "desert",
                          "beach", "halloween", "horror", "explosion", "lava", "volcano", "concert", "disco", "party"},
        any={"winter", "snow", "night", "sky", "stars", "aurora", "northern lights", "valley", "forest", "spruce", "river",
             "mountain", "norway", "radar", "antenna", "laboratory", "laser", "crystal", "quartz", "rock", "mine", "light"},
        note="Winter night: snowy valleys, spruce forest, night sky, stars, aurora (background only), rivers, instruments allowed; "
             "no people/faces, UFO/sci-fi, ski resorts, Christmas, cities; 16:9, no black bars"),
    "macro": dict(   # 006 spider dreams: macro spiders, webs, sleeping animals
        allow=set(), vessels=False,
        forbid=SPOOKY | {"tarantula", "toy", "cartoon", "costume", "spiderman", "spider-man", "superhero", "insecticide",
                         "pest control", "zoo", "cage", "pet shop", "eating", "prey", "kill", "dead"},
        any={"spider", "jumping spider", "web", "cobweb", "dew", "macro", "insect", "grass", "dog", "cat", "sleep", "sleeping",
             "eye", "eyes", "mouse", "rat", "octopus", "microscope", "laboratory", "night", "leaf", "nature"},
        note="Macro nature: jumping spiders, webs with dew, grass at night, sleeping pets, eyes, lab without faces allowed; "
             "no people/faces, tarantulas, Halloween/horror, prey killing; 16:9, no black bars"),
    "night-sky": dict(   # 007 Betelgeuse: real night sky, observatories
        allow=set(), vessels=False,
        forbid={"ufo", "alien", "aliens", "spaceship", "rocket", "astronaut", "nebula", "planet", "planets", "explosion",
                "supernova", "black hole", "wormhole", "earth from space", "satellite view", "city", "traffic", "fireworks",
                "concert", "christmas", "halloween", "moon landing", "space station", "iss"},
        any={"night", "sky", "stars", "star", "milky way", "timelapse", "time lapse", "observatory", "telescope", "astronomy",
             "orion", "clouds", "sunset", "sunrise", "mountain", "dome", "sun", "boat", "wake"},
        note="Night sky: real star fields, Milky Way, time-lapses, observatories, mountains above clouds, sunsets allowed; "
             "no people/faces, CGI space, rockets, planets, cities; 16:9, no black bars"),
    "stormy-sea": dict(   # 008 Kublai fleet: storm, underwater, wooden ships, Japanese coast and temples
        allow=set(), vessels=True,
        forbid=TROPICS | {"cruise", "cargo", "container", "tanker", "yacht", "yachts", "jet ski", "jetski", "speedboat",
                          "motorboat", "surfing", "surfer", "kitesurfing", "resort", "hotel", "city", "skyscraper", "anime",
                          "cartoon", "samurai", "ninja", "costume", "cosplay", "warship", "navy", "military", "submarine",
                          "aircraft carrier", "coral", "reef", "tropical fish", "aquarium", "shark", "fish farm", "fireworks",
                          "christmas", "halloween", "pirate", "pirates", "oil", "pollution", "plastic", "car", "cars", "traffic"},
        any={"sea", "ocean", "storm", "typhoon", "waves", "rain", "underwater", "seabed", "sand", "sonar", "ship", "wooden ship",
             "anchor", "japan", "coast", "temple", "torii", "shrine", "dice", "pottery", "ceramics", "river", "boat", "fog", "wall"},
        note="Stormy sea / history: storms, waves, underwater sand and mud, wooden ships, anchors, Japanese coast, temples allowed; "
             "no people/faces, modern ships, warships, anime/samurai shows, tropical reefs; 16:9, no black bars"),
    "fossil-lab": dict(   # 009 dinosaur blood: fossils, rock layers, labs, badlands
        allow=set(), vessels=False,
        forbid={"toy", "toys", "cartoon", "jurassic", "jurassic park", "animatronic", "theme park", "amusement", "fire", "burning",
                "flames", "hospital", "surgery", "patient", "covid", "coronavirus", "virus", "injection", "syringe", "vaccine",
                "halloween", "zombie", "horror", "human skull", "crime", "murder", "dead body", "war", "christmas", "city",
                "traffic", "slaughter", "meat", "butcher"},
        any={"fossil", "fossils", "bone", "bones", "skeleton", "dinosaur", "rock", "rocks", "layers", "quarry", "stone", "gypsum",
             "plateau", "swamp", "marsh", "microscope", "laboratory", "lab", "blood", "cells", "badlands", "helicopter", "bird",
             "crocodile", "canyon", "excavation", "museum"},
        note="Fossils / lab: fossils, bones in rock, rock layers, quarries, badlands, microscopes, labs, birds, crocodiles allowed; "
             "no people/faces, toys/theme parks/films, fire, hospitals/injections; 16:9, no black bars"),
    "desert": dict(   # 010 Tenere tree: Sahara, lone acacia, caravans as silhouettes, savanna animals
        allow={"camel", "camels", "village"}, vessels=False,
        forbid=TROPICS | {"crash", "accident", "wreck", "burning", "fire", "war", "military", "tank", "soldier", "gun",
                          "cactus", "cacti", "joshua tree", "arizona", "utah", "nevada", "california", "mexico", "monument valley",
                          "death valley", "australia", "kangaroo", "pyramid", "pyramids", "egypt", "dubai", "abu dhabi", "qatar",
                          "safari jeep", "quad", "atv", "buggy", "dune bashing", "sandboard", "sandboarding", "skyscraper",
                          "christmas", "halloween", "zoo", "cage", "hotel", "resort", "golf", "camel race", "camel riding"},
        any={"desert", "sahara", "dune", "dunes", "sand", "acacia", "tree", "camel", "caravan", "well", "roots", "sandstorm",
             "sunset", "stars", "night", "lake", "savanna", "hippo", "elephant", "giraffe", "truck", "niger", "africa", "spruce",
             "coast", "mosque"},
        note="Desert: Sahara, dunes, rocky desert, lone acacias, camel caravans (silhouettes), sandstorms, savanna animals allowed; "
             "no people/faces, crashes, war, American/Australian deserts, cacti, Egypt/Gulf tourism; 16:9, no black bars"),
    "river-fish": dict(   # 011 centenarian fish: big prairie rivers, river fish underwater, labs, tree rings, sky, dams
        allow=set(), vessels=False,
        forbid=TROPICS | {"explosion", "explosions", "nuclear", "atomic", "bomb", "bombs", "mushroom cloud", "radiation",
                          "radioactive", "war", "military", "soldier", "gun", "guns", "rifle", "weapon", "weapons", "bow", "arrow",
                          "arrows", "archery", "hunting", "hunter", "hunt", "spear", "spearfishing", "dead", "dead fish", "death",
                          "kill", "blood", "fishing", "fisherman", "angler", "angling", "fishing rod", "hook", "bait", "catch",
                          "fish market", "market", "sushi", "food", "cooking", "cook", "grill", "fried", "meat", "restaurant",
                          "titanic", "shipwreck", "wreck", "sinking", "iceberg", "aquarium", "goldfish", "koi", "carp pond",
                          "tank", "coral", "reef", "shark", "clownfish", "pet", "zoo", "cage", "cartoon", "toy", "christmas",
                          "halloween", "horror", "city", "traffic", "car", "cars", "fireworks", "concert", "pollution",
                          "plastic", "garbage", "trash", "flood", "flooding", "disaster", "hospital", "syringe"},
        any={"river", "fish", "underwater", "current", "rapids", "stream", "creek", "prairie", "montana", "cottonwood", "poplar",
             "microscope", "laboratory", "lab", "tree rings", "wood", "stump", "clouds", "sky", "dam", "sunrise", "sunset",
             "night", "stars", "water", "stones", "pebbles", "riverbed", "fry", "spawning", "trout", "grassland", "bluffs"},
        note="River / fish: big prairie rivers, river fish underwater, stones, cottonwoods, labs and microscopes (no faces), tree "
             "rings, sky, dams allowed; no people/faces, explosions/weapons/hunting/fishing, dead fish, aquariums, reefs; 16:9"),
    "andes-night": dict(   # 013 glowing scorpion: Atacama / Altiplano, salt flats, volcanoes, night sky, scorpions (no stings/prey)
        allow=set(), vessels=False,
        forbid={"palm", "palms", "palm tree", "coconut", "tropical", "maldives", "caribbean", "hawaii", "thailand", "bali",
                "turquoise", "sting", "stinging", "stung", "bite", "biting", "prey", "eat", "eats", "eating", "kill", "killed",
                "killing", "dead", "death", "blood", "fight", "fighting", "attack", "tarantula", "spider", "spiders", "cobweb",
                "hand", "hands", "finger", "pet", "pet shop", "terrarium", "zoo", "cage", "aquarium", "toy", "cartoon", "3d",
                "animation", "halloween", "horror", "scary", "creepy", "monster", "zodiac", "horoscope", "tattoo", "jewelry",
                "food", "street food", "fried", "skewer", "market", "christmas", "city", "traffic", "car", "cars", "road",
                "highway", "truck", "jeep", "4x4", "motorbike", "bicycle", "tourist", "tourists", "hotel", "resort", "arizona",
                "utah", "nevada", "california", "texas", "mexico", "saguaro", "joshua tree", "monument valley", "death valley",
                "sahara", "egypt", "dubai", "morocco", "camel", "camels", "australia", "uluru", "india", "fireworks", "concert",
                "ufo", "alien", "spaceship", "planet", "nebula", "explosion", "eruption", "lava", "mining", "mine", "excavator"},
        any={"scorpion", "scorpions", "desert", "atacama", "chile", "bolivia", "uyuni", "salar", "salt", "salt flat", "altiplano",
             "andes", "volcano", "volcanoes", "flamingo", "flamingos", "vicuna", "llama", "night", "stars", "milky way", "sky",
             "moon", "ultraviolet", "uv", "fluorescence", "glow", "firefly", "fireflies", "sand", "rock", "rocks", "stones",
             "mountain", "mountains", "railway", "train", "river", "canyon", "grass", "sunset", "sunrise", "fossil", "nature"},
        note="Andes night / desert: Atacama and Altiplano, salt flats, volcanoes, flamingos, vicunas, rocks, night sky, scorpions "
             "(calm, glowing under UV, mother with young) allowed; no people/faces, hands, stings/prey/fights, spiders/tarantulas, "
             "pets/terrariums, horror, US/Sahara deserts, cars/roads, eruptions, mining; 16:9, no black bars"),
    "marsh-birds": dict(   # 012 blackbirds and rattlesnakes: marsh birds, cattails, snakes (no predation), ground squirrels, Oregon
        allow=set(), vessels=False,
        forbid=TROPICS | {"dead", "death", "kill", "killed", "killing", "blood", "bloody", "prey", "eat", "eats", "eating", "swallow",
                          "swallowing", "devour", "attack", "attacking", "bite", "biting", "fight", "fighting", "hunt", "hunting",
                          "hunter", "gun", "weapon", "roadkill", "injured", "wounded", "carcass", "skull", "skeleton", "cobra",
                          "python", "mamba", "anaconda", "boa", "king cobra", "snake charmer", "handler", "terrarium", "zoo", "cage",
                          "pet", "pet shop", "aquarium", "mouse", "rat", "frog", "toad", "egg thief", "cartoon", "toy", "3d",
                          "animation", "halloween", "horror", "scary", "christmas", "city", "traffic", "car", "cars", "road",
                          "street", "food", "cooking", "restaurant", "fireworks", "concert", "farm", "chicken", "hen", "duck farm",
                          "parrot", "peacock", "flamingo", "penguin", "africa", "india", "australia", "fishing", "fisherman"},
        any={"bird", "birds", "blackbird", "red-winged", "marsh", "wetland", "swamp", "reed", "reeds", "cattail", "cattails",
             "bulrush", "pond", "lake", "meadow", "grass", "nest", "chick", "chicks", "eggs", "snake", "rattlesnake", "serpent",
             "squirrel", "ground squirrel", "jay", "cowbird", "warbler", "wren", "sparrow", "oregon", "mountain", "mountains",
             "forest", "sunrise", "sunset", "dawn", "flight", "flying", "flock", "singing", "song", "horse", "horses", "nature"},
        note="Marsh / birds / snakes: blackbirds, marsh birds, cattails, reeds, nests and chicks, snakes (calm, coiled, rattling), "
             "ground squirrels, Oregon mountains and meadows, horses in a meadow allowed; no people/faces, predation, eating, "
             "attacks, blood, dead animals, captive animals, exotic snakes, cartoons; 16:9, no black bars"),
    "wallaby-islands": dict(   # 014 wallaby voyage: wallabies/kangaroos, tropical islands and sea, limestone, rafts (no people)
        allow=set(), vessels=True,
        forbid={"dead", "death", "kill", "killed", "killing", "blood", "bloody", "roadkill", "road kill", "injured", "wounded",
                "carcass", "skull", "skeleton", "hunt", "hunting", "hunter", "gun", "rifle", "weapon", "meat", "butcher", "food",
                "cooking", "restaurant", "grill", "bbq", "barbecue", "fight", "fighting", "boxing", "attack", "zoo", "cage",
                "fence", "enclosure", "petting", "feeding", "hand", "hands", "toy", "cartoon", "3d", "animation", "plush",
                "costume", "mascot", "sign", "road sign", "traffic sign", "road", "street", "highway", "car", "cars", "traffic",
                "truck", "jeep", "motorbike", "motorboat", "speedboat", "jet ski", "jetski", "yacht", "yachts", "cruise",
                "cargo", "tanker", "ferry", "warship", "navy", "military", "surfing", "surfer", "kitesurfing", "diver",
                "diving", "snorkeling", "swimmer", "swimming pool", "resort", "hotel", "pool", "bungalow", "golf", "christmas",
                "halloween", "horror", "fireworks", "concert", "festival", "wedding", "flag", "police", "rescue", "pollution",
                "plastic", "garbage", "trash", "tsunami", "flood", "disaster", "storm damage", "volcano", "eruption", "lava",
                "africa", "safari", "elephant", "lion", "giraffe", "zebra", "camel", "dubai", "maldives", "caribbean",
                "mexico", "florida", "cactus", "desert", "snow", "winter", "ice", "skiing"},
        any={"wallaby", "wallabies", "kangaroo", "kangaroos", "joey", "pademelon", "marsupial", "quokka", "cuscus", "possum",
             "australia", "queensland", "outback", "bush", "eucalyptus", "grass", "grassland", "savanna", "woodland",
             "rainforest", "jungle", "forest", "tropical", "island", "islands", "indonesia", "maluku", "moluccas", "papua",
             "sea", "ocean", "waves", "coast", "beach", "shore", "reef", "lagoon", "limestone", "rock", "rocks", "cliff",
             "cave", "overhang", "raft", "bamboo", "canoe", "outrigger", "sail", "boat", "horizon", "sunset", "sunrise",
             "dawn", "clouds", "sky", "stars", "night", "shell", "shells", "seashell", "sand", "mangrove", "palm", "palms",
             "hawaii", "oahu", "ireland", "irish", "valley", "map", "globe", "nature", "wildlife", "landscape"},
        note="Wallabies / islands: wallabies, kangaroos, joeys, pademelons, Australian bush, tropical islands and sea, limestone "
             "rocks, beaches, shells, rafts/canoes without people allowed; no people/faces, hands, zoo/fences/feeding, hunting, "
             "meat, dead animals/roadkill, boxing kangaroos, toys/cartoons, cars/roads/road signs, motorboats/cruise, resorts, "
             "Africa/deserts; 16:9, no black bars"),
    "great-apes": dict(   # 015 gorilla ladder: gorillas, chimpanzees, elephants, forest, swamp, crates/ropes, savanna (no people)
        allow=set(), vessels=False,
        forbid={"dead", "death", "kill", "killed", "blood", "bloody", "injured", "wounded", "carcass", "skull", "skeleton",
                "hunt", "hunting", "hunter", "poacher", "poaching", "gun", "rifle", "weapon", "meat", "bushmeat", "fight",
                "fighting", "attack", "attacking", "aggressive", "angry", "roar", "roaring", "scream", "screaming", "chest",
                "teeth", "cage", "caged", "prison", "bars", "chain", "chained", "circus", "show", "performance", "trick",
                "costume", "mask", "suit", "toy", "toys", "plush", "doll", "cartoon", "3d", "animation", "king kong", "kong",
                "ladder", "glue", "tape", "brand", "mahout", "riding", "ride", "rider", "tourist", "trekking", "saddle",
                "painting", "elephant painting", "ivory", "tusk", "poop", "feces", "mating", "sex", "halloween", "horror",
                "scary", "christmas", "car", "cars", "road", "street", "traffic", "truck", "jeep", "safari jeep", "city",
                "building", "hotel", "resort", "pool", "food", "cooking", "restaurant", "beer", "flag", "military"},
        any={"gorilla", "gorillas", "silverback", "ape", "apes", "primate", "primates", "chimpanzee", "chimpanzees", "chimp",
             "bonobo", "monkey", "elephant", "elephants", "asian elephant", "forest", "rainforest", "rain forest", "jungle",
             "leaves", "leaf", "branch", "branches", "tree", "trees", "bark", "canopy", "savanna", "savannah", "acacia",
             "swamp", "marsh", "pond", "lake", "river", "water", "rope", "box", "boxes", "crate", "crates", "wooden",
             "banana", "bananas", "fruit", "grass", "africa", "african", "congo", "uganda", "gabon", "cameroon", "thailand",
             "nature", "wildlife", "sunset", "sunrise", "sky", "clouds", "island", "rock", "stone", "landscape", "mountain"},
        note="Great apes: gorillas (calm: sitting, eating leaves, climbing, mothers with young), chimpanzees, Asian elephants, "
             "rainforest, swamp clearings, branches, crates, ropes, bananas, savanna allowed; no people/faces, fights/roaring/"
             "chest beating, cages/bars, circus/costumes/toys/King Kong, elephant riding/mahouts/chains, ladders (brand), "
             "dead animals; 16:9, no black bars"),
    "sea-turtles": dict(   # 017 leatherback turtles in Ecuador: sea turtles, hatchlings, night beaches, waves, jellyfish (no people)
        allow=set(), vessels=False,
        forbid={"dead", "death", "kill", "killed", "blood", "bloody", "injured", "wounded", "carcass", "skull", "skeleton",
                "shell only", "soup", "meat", "food", "cooking", "restaurant", "market", "seafood", "hunt", "hunting", "prey",
                "predator", "bird", "birds", "seagull", "gull", "frigatebird", "crab", "crabs", "net", "nets", "fishing",
                "fisherman", "fishing net", "ghost net", "hook", "plastic", "garbage", "trash", "pollution", "litter", "bottle",
                "aquarium", "zoo", "cage", "tank", "pool", "swimming pool", "pet", "pets", "tortoise", "tortoises",
                "land turtle", "terrapin", "red-eared", "slider", "pond", "hand", "hands", "holding", "toy", "toys", "cartoon",
                "3d", "animation", "plush", "costume", "statue", "sculpture", "souvenir", "diver", "divers", "scuba diver",
                "snorkeler", "snorkeling", "snorkelling", "swimmer", "surfing", "surfer", "kitesurfing", "jet ski", "jetski",
                "speedboat", "yacht", "cruise", "resort", "hotel", "bungalow", "sunbed", "umbrella", "beach umbrella",
                "lounger", "flag", "sign", "christmas", "halloween", "horror", "fireworks", "concert", "festival", "party",
                "wedding", "tsunami", "flood", "disaster", "storm damage", "volcano", "lava", "snow", "winter", "ice"},
        any={"turtle", "turtles", "sea turtle", "sea turtles", "hatchling", "hatchlings", "baby turtle", "leatherback", "ocean",
             "sea", "beach", "sand", "waves", "wave", "surf", "shore", "coast", "night", "moon", "moonlight", "dusk", "dawn",
             "sunrise", "sunset", "horizon", "jellyfish", "medusa", "salp", "underwater", "deep", "blue", "lamp", "street lamp",
             "streetlight", "lights", "pacific"},
        note="Sea turtles: sea turtles underwater and on sand, hatchlings crawling to the sea, night and dawn beaches, waves, "
             "jellyfish, open ocean, beach lamps at night allowed; no people/faces, divers/snorkelers, hands holding turtles, "
             "dead turtles, nets/fishing/plastic, birds or crabs (predation), aquariums/zoos/pools, tortoises and pond "
             "turtles, resorts, CGI/toys; 16:9, no black bars"),
    "ladybug-andes": dict(   # 018 Andean ladybug: ladybugs/aphids macro, Andes salt flats and lagoons, citrus groves, foothills
        allow=set(), vessels=False,
        forbid={"palm", "palms", "palm tree", "coconut", "tropical", "maldives", "caribbean", "hawaii", "thailand", "bali",
                "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "costume", "sticker", "jewelry", "jewellery",
                "brooch", "earring", "necklace", "pendant", "tattoo", "plush", "candy", "cake", "cookie", "decoration",
                "craft", "handmade", "painted", "painting", "drawing", "logo", "emoji", "pattern", "background", "texture",
                "dead", "death", "kill", "killed", "pesticide", "insecticide", "spray", "spraying", "sprayer", "chemical",
                "hand", "hands", "finger", "fingers", "child", "children", "kid", "kids", "girl", "boy", "woman", "man",
                "people", "person", "face", "portrait", "tourist", "tourists", "hotel", "resort", "city", "traffic", "car",
                "cars", "road", "highway", "truck", "jeep", "4x4", "motorbike", "bicycle", "mining", "mine", "excavator",
                "lithium", "factory", "halloween", "horror", "monster", "christmas", "fireworks", "concert", "juice", "juicer",
                "cocktail", "drink", "drinks", "glass", "kitchen", "cooking", "market", "supermarket", "shop", "store",
                "spider", "spiders", "wasp", "bee sting", "ant attack", "bear", "grizzly", "eruption", "lava", "explosion"},
        any={"ladybug", "ladybird", "ladybugs", "ladybirds", "lady beetle", "beetle", "beetles", "insect", "insects", "aphid",
             "aphids", "larva", "larvae", "macro", "leaf", "leaves", "grass", "stem", "flower", "flowers", "rose", "roses",
             "dew", "orange", "oranges", "orange tree", "citrus", "orchard", "grove", "garden", "andes", "atacama", "chile",
             "salar", "salt", "salt flat", "altiplano", "lagoon", "lake", "flamingo", "flamingos", "vicuna", "volcano",
             "volcanoes", "mountain", "mountains", "desert", "wetland", "marsh", "hot spring", "sierra nevada", "foothills",
             "valley", "sky", "clouds", "sunrise", "sunset"},
        note="Ladybugs and the Andes: real ladybugs/lady beetles and larvae, aphids, leaves, grass, roses, citrus trees and "
             "oranges, orchards, Andes salt flats and high lagoons, flamingos, vicunas, volcanoes, mountain foothills allowed; "
             "no people/faces/hands, toys/cartoons/CGI/jewelry/stickers, pesticides/spraying, dead insects, mining, cars/roads, "
             "tropics, bears; 16:9, no black bars"),
    "caucasus-horse": dict(   # 019 red horse of Andrikota: Caucasus mountains, gorges, rocks, rock shelters, horses (no riding), steppe
        allow=set(), vessels=False,
        forbid={"rider", "riding", "ride", "horseback", "saddle", "saddled", "bridle", "jockey", "race", "racing", "derby",
                "rodeo", "cowboy", "polo", "show jumping", "jumping", "dressage", "equestrian", "competition", "carriage",
                "cart", "wagon", "sleigh", "horseshoe", "stable", "barn", "farm", "ranch", "fence", "paddock", "zoo",
                "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "unicorn", "pegasus", "carousel", "statue",
                "sculpture", "painting", "painted", "drawing", "graffiti artist", "spray can", "street art", "mural",
                "hand", "hands", "child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person",
                "face", "portrait", "tourist", "tourists", "hiker", "climber", "climbing", "hotel", "resort", "city", "traffic",
                "car", "cars", "road", "highway", "truck", "jeep", "motorbike", "bicycle", "ski", "skiing", "snowboard",
                "lift", "cable car", "flag", "church", "mosque", "temple", "monastery", "cross", "dead", "death", "skull",
                "skeleton", "bones", "blood", "hunt", "hunting", "weapon", "sword", "war", "soldier", "battle", "fire",
                "halloween", "horror", "christmas", "fireworks", "concert", "tropical", "palm", "palms", "beach"},
        any={"caucasus", "mountain", "mountains", "gorge", "canyon", "ravine", "valley", "cliff", "cliffs", "rock", "rocks",
             "granite", "stone", "stones", "cave", "grotto", "overhang", "moss", "lichen", "river", "stream", "mountain river",
             "waterfall", "horse", "horses", "mare", "foal", "stallion", "herd", "wild horse", "wild horses", "mustang",
             "przewalski", "mane", "steppe", "grassland", "meadow", "pasture", "hills", "hill", "kurgan", "mound", "clay",
             "ochre", "pigment", "red", "dust", "light", "torch", "lantern", "night", "stars", "sky", "clouds", "fog", "mist",
             "sunrise", "sunset", "snow", "elbrus", "glacier"},
        note="Caucasus and horses: Caucasus mountains, gorges, mountain rivers, granite rocks, rock shelters, caves, moss and "
             "lichen, horses grazing/running free, foals, herds, steppe and hills, clay/ochre, mist and night sky allowed; no "
             "people/faces/hands, riding/saddles/races/farms/fences/zoos, toys/CGI/paintings/street art, roads/cars, ski "
             "resorts, religious buildings, weapons, bones; 16:9, no black bars"),
    "iberia-prehistory": dict(   # 020 Orce wall: dry Andalusian hills, stone walls/ruins, pottery, grain/mills, weaving, fire, ivory animals
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person", "face", "portrait",
                "tourist", "tourists", "hiker", "worker", "farmer", "city", "traffic", "car", "cars", "road", "highway",
                "street", "truck", "tractor", "jeep", "motorbike", "bicycle", "hotel", "resort", "pool", "golf", "alhambra",
                "seville", "madrid", "barcelona", "cathedral", "church", "mosque", "temple", "monastery", "cross", "chapel",
                "flag", "castle", "fortress", "knight", "medieval", "roman", "colosseum", "rome", "greece", "greek",
                "acropolis", "egypt", "pyramid", "pyramids", "maya", "inca", "machu picchu", "angkor", "china",
                "great wall", "skull", "skeleton", "bones", "grave", "cemetery", "tomb", "mummy", "dead", "death", "blood",
                "weapon", "sword", "war", "soldier", "battle", "hunt", "hunting", "zoo", "circus", "cage", "riding",
                "safari", "tusk trade", "pub", "bar", "beer glass", "bottle", "glass", "restaurant", "plastic",
                "factory", "industrial", "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "halloween",
                "horror", "christmas", "fireworks", "concert", "festival", "wedding", "tropical", "palm", "palms",
                "jungle", "beach", "snow", "ski", "explosion", "wildfire", "forest fire", "burning house", "firefighter"},
        any={"spain", "andalusia", "granada", "hills", "hill", "dry", "arid", "desert", "badlands", "steppe", "olive",
             "olives", "almond", "mountain", "mountains", "valley", "river", "plateau", "stone", "stones", "rock", "rocks",
             "wall", "walls", "stone wall", "ruins", "ruin", "ancient", "prehistoric", "archaeology", "excavation", "pottery",
             "clay", "ceramic", "pot", "pots", "jar", "vessel", "grain", "wheat", "barley", "flour", "mill", "millstone",
             "grinding", "loom", "weaving", "thread", "yarn", "wool", "fire", "embers", "flame", "flames", "campfire",
             "grass", "straw", "basket", "wicker", "seeds", "ivory", "elephant", "elephants", "hippo", "hippopotamus",
             "deer", "lake", "reeds", "sky", "clouds", "sunset", "sunrise", "night", "stars", "sea", "mediterranean",
             "coast", "copper", "silver", "metal", "button", "buttons", "beads"},
        note="Prehistoric Iberia: dry Andalusian hills, badlands, olive/almond country, stone walls and ruins (no famous "
             "monuments), pottery and clay, grain/flour/millstones, looms and threads, embers and campfires, grass and "
             "baskets, elephants/hippos/deer in the wild, lakes with reeds allowed; no people/faces, cities/roads/cars, "
             "churches/castles/famous ruins of other countries, graves/bones, weapons, zoos/circus, bars/bottles; 16:9"),
    "wisent-mountains": dict(   # 021 wisent scout: European bison, Caucasus mountains, beech/fir forests, alpine meadows, snow
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person", "face", "portrait",
                "tourist", "tourists", "hiker", "hikers", "climber", "skier", "farmer", "cowboy", "rodeo", "ranch", "farm",
                "cow", "cows", "cattle", "dairy", "yak", "buffalo", "water buffalo", "american bison", "yellowstone",
                "prairie", "plains", "grand teton", "wyoming", "montana", "dakota", "custer", "zoo", "enclosure", "cage",
                "circus", "city", "traffic", "car", "cars", "road", "highway", "street", "truck", "tractor", "jeep",
                "motorbike", "bicycle", "hotel", "resort", "ski", "skiing", "snowboard", "lift", "cable car", "flag",
                "church", "mosque", "temple", "monastery", "cross", "castle", "dead", "death", "carcass", "skull",
                "skeleton", "bones", "blood", "hunt", "hunting", "hunter", "rifle", "gun", "weapon", "war", "soldier",
                "meat", "steak", "burger", "leather", "toy", "toys", "cartoon", "3d", "animation", "render", "cgi",
                "statue", "sculpture", "painting", "halloween", "horror", "christmas", "fireworks", "concert", "tropical",
                "palm", "palms", "beach", "desert"},
        any={"bison", "wisent", "european bison", "bison bonasus", "zubr", "aurochs", "herd", "horns", "caucasus",
             "mountain", "mountains", "alpine", "meadow", "meadows", "pasture", "valley", "ridge", "peak", "slope", "pass",
             "plateau", "forest", "beech", "fir", "spruce", "woods", "trees", "river", "stream", "mountain river",
             "waterfall", "lake", "mountain lake", "fog", "mist", "clouds", "snow", "winter", "frost", "sunrise",
             "sunset", "sky", "stars", "night", "grass", "trail", "path", "rocks", "rock", "moss", "camera trap", "wildlife",
             "nature", "black sea", "sea", "coast"},
        note="Wisent and mountains: European bison (wild-looking, no zoo/enclosure), Caucasus/alpine mountains, beech and "
             "fir forests, alpine meadows, mountain lakes and rivers, snow, fog, night sky allowed; no people/faces/hikers, "
             "American bison/prairies/Yellowstone, cattle/farms, zoos, roads/cars, ski resorts, hunting/carcasses, "
             "religious buildings, toys/CGI/paintings; 16:9, no black bars"),
    "tiger-moth": dict(   # 022 hidden bear moth: tiger moths, woolly bear caterpillars, bats at night, mountain tundra, larch taiga, museum insect drawers
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person", "face", "portrait",
                "tourist", "tourists", "hiker", "hikers", "climber", "skier", "hand", "hands", "finger", "fingers", "holding",
                "pet", "zoo", "cage", "city", "traffic", "car", "cars", "road", "highway", "street", "truck", "building",
                "hotel", "resort", "ski", "skiing", "lift", "flag", "church", "temple", "castle", "dead", "death", "squashed",
                "blood", "pest", "pesticide", "spray", "cabbage", "vegetable", "garden pest", "food", "eating", "vampire",
                "halloween", "horror", "scary", "spooky", "witch", "christmas", "fireworks", "concert", "toy", "toys",
                "cartoon", "3d", "animation", "render", "cgi", "ai", "illustration", "painting", "drawing", "statue",
                "tropical", "palm", "palms", "beach", "desert", "swallowtail", "monarch", "morpho", "tattoo", "jewelry"},
        any={"moth", "moths", "tiger moth", "garden tiger", "wood tiger", "arctia", "caterpillar", "caterpillars", "woolly bear",
             "hairy caterpillar", "larva", "insect", "insects", "butterfly", "lepidoptera", "wings", "night", "dusk", "lamp",
             "light", "bat", "bats", "flying", "tundra", "mountain", "mountains", "alpine", "ridge", "peak", "slope", "valley",
             "larch", "taiga", "forest", "birch", "dwarf birch", "blueberry", "bilberry", "cloudberry", "moss", "lichen",
             "rocks", "rock", "stone", "lake", "river", "fog", "mist", "clouds", "snow", "winter", "frost", "ice", "autumn",
             "fall", "leaves", "leaf", "grass", "flowers", "meadow", "sky", "stars", "sunset", "sunrise", "siberia", "arctic",
             "museum", "collection", "specimen", "pinned", "drawer", "cabinet", "microscope", "laboratory", "dna",
             "nature", "wildlife", "macro"},
        note="Tiger moths and woolly bears: moths/caterpillars (macro), bats flying at dusk/night, mountain tundra, larch "
             "taiga, dwarf birch/berries, snow and frost, autumn leaves, museum insect collections and microscopes allowed; "
             "no people/faces/hands, pests on vegetables, dead insects, Halloween/vampires, tropical butterflies, "
             "toys/CGI/paintings; 16:9, no black bars"),
    "tapir-cerrado": dict(   # 023 piebald tapir: tapirs, Brazilian savanna (Cerrado), buriti palms, wetlands, caves, magpies, pied cows/horses
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person", "face", "portrait",
                "tourist", "tourists", "hiker", "hikers", "climber", "farmer", "cowboy", "rodeo", "rider", "riding",
                "jockey", "saddle", "hand", "hands", "holding", "feeding", "pet", "cage", "fence", "enclosure", "circus",
                "city", "traffic", "car", "cars", "road", "highway", "street", "truck", "tractor", "jeep", "building",
                "hotel", "resort", "pool", "flag", "church", "temple", "castle", "dead", "death", "carcass", "skull",
                "skeleton", "bones", "blood", "kill", "prey", "hunt", "hunting", "hunter", "attack", "rifle", "gun",
                "weapon", "war", "meat", "steak", "slaughter", "pig", "pigs", "piglet", "boar", "wild boar", "hog",
                "malayan tapir", "jaguar", "puma", "cougar", "leopard", "tiger", "lion", "fire", "burning", "flames",
                "smoke", "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "statue", "sculpture", "painting",
                "halloween", "horror", "christmas", "fireworks", "concert", "beach", "resort", "snow", "winter", "ski",
                "elephant", "giraffe", "zebra", "antelope", "gazelle", "impala", "kudu", "oryx", "gemsbok", "wildebeest",
                "gnu", "meerkat", "hyena", "cheetah", "rhino", "rhinoceros", "hippo", "hippopotamus", "africa", "african",
                "safari", "kenya", "tanzania", "serengeti", "namibia", "botswana", "sheep", "goat", "kangaroo", "penguin",
                "sri lanka", "sigiriya", "vietnam", "cappadocia", "iceland", "norway", "dolomites", "alps", "deforestation",
                "logging", "clearcut", "burned-forest", "balloon", "hot air balloon", "vulture", "australian magpie",
                "aurora", "borealis", "ruin", "ruins", "tower", "dolmen", "redwood", "sequoia", "greenhouse"},
        any={"tapir", "tapirs", "anta", "tapirus", "brazil", "brazilian", "cerrado", "savanna", "savannah", "grassland",
             "palm", "palms", "palm tree", "palm trees", "buriti", "swamp", "marsh", "wetland", "wetlands", "pantanal",
             "river", "stream", "creek", "water", "pond", "lake", "mud", "forest", "jungle", "rainforest", "amazon",
             "trees", "tree", "leaves", "leaf", "fruit", "fruits", "seed", "seeds", "grass", "dusk", "sunset", "sunrise",
             "dawn", "evening", "night", "sky", "stars", "clouds", "mist", "fog", "cave", "caves", "canyon", "rock",
             "rocks", "cliff", "magpie", "bird", "cow", "cows", "cattle", "holstein", "horse", "horses", "pinto",
             "piebald", "deer", "fox", "nature", "wildlife", "camera trap"},
        note="Tapirs and the Cerrado: lowland tapirs (wild-looking; zoo clips only without fences/people), Brazilian savanna, "
             "buriti palms, wetlands/rivers, dusk and night, caves/canyons (no tourists), magpies, pied cows/horses, deer "
             "allowed; no people/faces/riders, Malayan tapirs, pigs/boars, big cats/hunting/prey, fire, roads/cars, "
             "toys/CGI/paintings; 16:9, no black bars"),
    "drowned-city": dict(   # 024 Augusta under the Seyhan reservoir: lakes/reservoirs, low water, dry mud, Roman ruins, columns, theaters, coins
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person", "face", "portrait",
                "tourist", "tourists", "crowd", "selfie", "hiker", "swimmer", "swimming", "diver", "bride", "wedding",
                "colosseum", "rome", "roman forum", "pompeii", "vatican", "athens", "acropolis", "parthenon", "petra",
                "city", "traffic", "car", "cars", "road", "highway", "street", "truck", "bus", "building", "skyscraper",
                "hotel", "resort", "pool", "beach", "boat", "boats", "ship", "yacht", "kayak", "fishing", "fisherman",
                "flag", "church", "mosque", "temple", "cross", "statue", "dead", "death", "skull", "blood", "flood victims",
                "disaster", "war", "soldier", "gun", "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "ai",
                "illustration", "painting", "drawing", "halloween", "horror", "christmas", "fireworks", "concert",
                "tropical", "palm", "palms", "snow", "ski"},
        any={"lake", "reservoir", "dam", "water", "river", "shore", "shoreline", "drought", "dry", "mud", "cracked",
             "low water", "ruins", "ruin", "ancient", "roman", "columns", "column", "colonnade", "theater", "theatre",
             "amphitheater", "stone", "stones", "marble", "archaeology", "excavation", "coin", "coins", "history",
             "valley", "hills", "fields", "mist", "fog", "clouds", "sky", "sunset", "sunrise", "night", "moon", "stars",
             "underwater", "waves", "reflection", "turkey", "anatolia", "landscape", "nature"},
        note="Drowned Roman city: lakes and reservoirs, low water and cracked mud, Roman ruins/columns/theaters (no famous "
             "sites, no people), coins, valleys, mist, underwater stones allowed; no people/faces/tourists/divers, Rome/"
             "Pompeii/Athens, cities/roads/buildings, boats, religious buildings, statues, disasters; 16:9, no black bars"),
    "fish-vision": dict(   # 025 fish in prism goggles: aquarium fish, cichlids, fish eyes, feeding pellets, prisms/light, mantises, cuttlefish, shrimp
        # vessels=True only so that fish tagged "swimming" pass; every boat/diver word is in "forbid" instead
        allow=set(), vessels=True,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person", "face", "portrait",
                "eye exam", "optometrist", "glasses", "sunglasses", "spectacles", "eyeglasses", "hand", "hands", "finger",
                "fingers", "holding", "diver", "diving", "scuba", "snorkel", "snorkeling", "swimmer", "mermaid",
                "fishing", "fisherman", "angler", "hook", "rod", "bait", "catch", "net", "dead", "death", "kill", "blood",
                "seafood", "sushi", "cooking", "cook", "grill", "fried", "restaurant", "market", "food market", "dish",
                "plate", "meal", "knife", "shark", "sharks", "orca", "whale", "dolphin", "city", "traffic", "car", "cars",
                "road", "street", "building", "hotel", "resort", "pool", "beach", "boat", "boats", "ship", "flag", "church",
                "temple", "shrine", "statue", "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "ai",
                "illustration", "painting", "drawing", "halloween", "horror", "christmas", "fireworks", "concert", "party",
                "disco", "laser show", "logo", "brand", "advertising", "text", "screen", "monitor", "computer", "phone",
                "smartphone", "tv", "cinema", "movie theater", "snake", "spider", "cockroach", "worm", "parasite",
                "foot", "feet", "leg", "legs", "spa", "pedicure", "swimmer", "boat", "ship", "ships", "yacht", "yachts",
                "sailboat", "sailing", "motorboat", "speedboat", "ferry", "trawler", "cruise", "kayak", "canoe", "vessel",
                "cargo", "tanker", "liner", "catamaran", "surfing", "surfer"},
        any={"fish", "aquarium", "fish tank", "cichlid", "cichlids", "tropical fish", "freshwater", "underwater", "water",
             "swim", "swims", "eye", "eyes", "macro", "close-up", "closeup", "feeding", "fish food", "pellet", "pellets",
             "flakes", "prism", "rainbow", "light", "refraction", "glass", "lens", "spectrum", "mantis", "praying mantis",
             "insect", "cuttlefish", "squid", "octopus", "cephalopod", "shrimp", "prawn", "lake", "river", "stream", "rocks",
             "stones", "plants", "nature", "laboratory", "lab", "science", "microscope", "japan", "kyoto", "autumn",
             "forest", "bubbles", "reflection", "sunlight", "rays"},
        note="Fish vision: aquarium and freshwater fish, cichlids, fish eyes close up, feeding pellets, prisms and light, "
             "mantises, cuttlefish, shrimp, rivers/lakes, labs without people; no people/hands/glasses-wearers, fishing, "
             "dead fish, seafood/cooking, sharks/whales, screens/brands, cities/roads, 16:9, no black bars"),
    "steppe-rockart": dict(   # 026 Semyonov's lost petroglyphs: Tian Shan / Kazakh mountains, steppe, boulders, deer, ibex, old notebooks, gold
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "hand", "hands", "tourist", "tourists", "hiker", "hikers", "climber", "climbing", "camper", "camping", "tent",
                "selfie", "rider", "riding", "horseback", "saddle", "jockey", "race", "racing", "rodeo", "cowboy", "polo",
                "kokpar", "farm", "ranch", "fence", "paddock", "zoo", "enclosure", "cage", "hunt", "hunting", "hunter",
                "dead", "death", "skull", "skeleton", "bones", "blood", "carcass", "meat", "weapon", "gun", "rifle", "sword",
                "war", "soldier", "battle", "fire", "wildfire", "city", "traffic", "car", "cars", "road", "highway", "truck",
                "jeep", "motorbike", "bicycle", "building", "skyscraper", "hotel", "resort", "ski", "skiing", "snowboard",
                "lift", "cable car", "flag", "church", "mosque", "temple", "monastery", "cross", "statue", "sculpture",
                "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "ai", "illustration", "painting", "drawing",
                "graffiti", "street art", "mural", "spray", "jewelry store", "ring", "wedding", "bride", "necklace", "coins",
                "money", "bitcoin", "gold bar", "gold bars", "bullion", "christmas", "santa", "reindeer", "halloween",
                "horror", "fireworks", "concert", "party", "tropical", "palm", "palms", "beach", "sea", "ocean", "boat",
                "boats", "ship", "logo", "brand", "text", "laptop", "computer", "phone", "smartphone", "screen"},
        any={"mountain", "mountains", "tian shan", "kazakhstan", "kyrgyzstan", "almaty", "altai", "peak", "snow", "glacier",
             "ridge", "valley", "gorge", "canyon", "cliff", "cliffs", "rock", "rocks", "boulder", "boulders", "stone",
             "stones", "lichen", "moss", "steppe", "grassland", "meadow", "pasture", "prairie", "hills", "hill", "river",
             "mountain river", "stream", "lake", "desert", "deer", "red deer", "stag", "maral", "antlers", "ibex",
             "goat", "goats", "mountain goat", "argali", "sheep", "horse", "horses", "herd", "eagle", "notebook", "book",
             "books", "old book", "paper", "old paper", "map", "old map", "ink", "pen", "pencil", "quill", "candle",
             "letter", "diary", "journal", "gold", "golden", "museum", "ancient", "archaeology", "history", "sky",
             "clouds", "fog", "mist", "sunrise", "sunset", "night", "stars", "autumn", "landscape", "nature", "wind"},
        note="Semyonov's lost rock art: Tian Shan and Kazakh mountains, steppe and pastures, boulders and lichen, mountain "
             "rivers and lakes, deer/stags, ibex and wild goats, argali, free horses, eagles, old notebooks/maps/ink, gold "
             "close-ups allowed; no people/faces/hands, riding/farms/zoos, hunting/dead animals, weapons, roads/cars/"
             "buildings, ski resorts, religious buildings, toys/CGI/paintings/graffiti, jewelry shops/coins/bullion, "
             "Christmas reindeer, sea; 16:9, no black bars"),
    "deep-sea": dict(   # 016 dragon mollusc: deep sea, dark water, seabed mud, bubbles, deep-sea animals, ROVs, microscopes (no people)
        allow=set(), vessels=True,
        forbid={"diver", "diving", "scuba", "snorkel", "snorkeling", "snorkelling", "swimmer", "swimming", "freediving",
                "mermaid", "coral reef", "reef", "tropical fish", "clownfish", "nemo", "aquarium", "fish tank", "tank", "pet",
                "zoo", "shark", "sharks", "orca", "killer whale", "dead", "death", "kill", "killed", "blood", "prey", "hunt",
                "hunting", "eat", "eating", "food", "seafood", "sushi", "cooking", "restaurant", "market", "fishing",
                "fisherman", "fishing boat", "trawler", "net", "oil", "oil rig", "platform", "pollution", "plastic", "garbage",
                "trash", "spill", "shipwreck", "wreck", "sunken", "titanic", "military", "navy", "warship", "submarine",
                "torpedo", "beach", "resort", "hotel", "pool", "swimming pool", "surfing", "surfer", "yacht", "cruise",
                "jet ski", "jetski", "speedboat", "dragon", "anime", "cartoon", "toy", "toys", "3d", "animation", "render",
                "cgi", "virus", "covid", "coronavirus", "hospital", "syringe", "vaccine", "medical", "doctor", "nurse",
                "halloween", "horror", "monster", "alien", "ufo", "christmas", "fireworks", "city", "traffic", "car", "cars",
                "tsunami", "storm damage", "flood", "disaster", "lava", "eruption", "volcano", "explosion", "flower", "flowers",
                "allium", "ornamental onion", "church", "cathedral", "salad", "vegetable", "pig", "boar", "birch", "autumn",
                "forest", "garden", "bridge", "container", "container-ship", "cargo-ship", "hand", "hands", "finger"},
        any={"deep sea", "deep", "ocean", "sea", "underwater", "seabed", "sea floor", "seafloor", "ocean floor", "bottom",
             "sand", "mud", "sediment", "bubbles", "bubble", "gas", "dark", "darkness", "abyss", "light", "rays",
             "sunbeams", "jellyfish", "medusa", "ctenophore", "comb jelly", "plankton", "squid", "octopus", "crab", "shrimp",
             "starfish", "sea cucumber", "clam", "clams", "mussel", "mussels", "shell", "shells", "snail", "worm", "worms",
             "tube worm", "anemone", "sponge", "rov", "robot", "research", "research vessel", "ship", "vessel", "waves",
             "horizon", "microscope", "microscopy", "bacteria", "cells", "cell", "microorganism", "plankton", "algae",
             "onion"},
        note="Deep sea: dark deep water, seabed, mud and sand, gas bubbles, real deep-sea animals (jellyfish, crabs, shrimp, "
             "octopus, clams, mussels, snails, worms), ROVs and research ships (no crew close), microscopes and real "
             "microscopy, onions cut open allowed; no people/faces, divers, coral reefs/tropical fish/aquariums, sharks, "
             "fishing/seafood, oil rigs, wrecks, submarines, dragons/anime/CGI, medical/virus stock; 16:9, no black bars"),
    "bats-pyrenees": dict(   # 027 northern bat: bats flying at dusk/night, moths, Pyrenees mountains/forests, caves, Lapland midnight sun, streetlights
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "people", "person", "face", "portrait",
                "tourist", "tourists", "hiker", "hikers", "climber", "skier", "ski", "skiing", "lift", "hand", "hands",
                "finger", "fingers", "holding", "pet", "zoo", "cage", "traffic", "car", "cars", "truck", "highway",
                "hotel", "resort", "flag", "church", "temple", "castle", "dead", "death", "blood", "bite", "rabies",
                "virus", "covid", "coronavirus", "disease", "vampire", "dracula", "halloween", "horror", "scary", "spooky",
                "witch", "ghost", "pumpkin", "batman", "superhero", "christmas", "fireworks", "concert", "party", "toy",
                "toys", "cartoon", "3d", "animation", "render", "cgi", "ai", "illustration", "painting", "drawing",
                "statue", "fruit bat", "flying fox", "megabat", "tropical", "palm", "palms", "beach", "desert",
                "baseball", "cricket", "tattoo", "jewelry", "food", "eating", "hunting", "hunter", "gun"},
        any={"bat", "bats", "flying", "flight", "wings", "moth", "moths", "insect", "insects", "night", "dusk", "twilight",
             "evening", "dark", "moon", "full moon", "stars", "starry", "milky way", "sky", "cave", "caves", "cavern",
             "mountain", "mountains", "pyrenees", "alpine", "ridge", "peak", "cliff", "cliffs", "rock", "rocks", "valley",
             "slope", "meadow", "forest", "pine", "pines", "fir", "spruce", "beech", "birch", "trees", "woods", "lake",
             "river", "stream", "fog", "mist", "clouds", "snow", "winter", "frost", "ice", "glacier", "tundra", "arctic",
             "lapland", "scandinavia", "norway", "sweden", "finland", "midnight sun", "sunset", "sunrise", "sun",
             "streetlight", "street light", "street lamp", "lamp", "lantern", "light", "lights", "road", "nature",
             "wildlife", "macro"},
        note="Bats: bats flying at dusk/night, moths and night insects, moon/stars, Pyrenean mountains, pine/beech forests, "
             "cliffs, caves (no people), lakes, snow and glaciers, Lapland/Scandinavian midnight sun, streetlights and an "
             "empty road at night allowed; no people/faces/hands, vampires/Halloween/Batman, fruit bats/flying foxes, "
             "disease/virus stock, dead animals, toys/CGI/paintings; 16:9, no black bars"),
    "gazelles-steppe": dict(   # 028 goitered gazelles in Tuva: Central Asian steppe/desert, Altai/Mongolian mountains, snow, gazelles, wolves, fences
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "hand", "hands", "tourist", "tourists", "hiker", "hikers", "climber", "camper", "camping", "tent", "yurt",
                "selfie", "rider", "riding", "horseback", "saddle", "race", "racing", "rodeo", "cowboy", "farm", "ranch",
                "zoo", "enclosure", "cage", "hunt", "hunting", "hunter", "kill", "prey", "attack", "dead", "death", "skull",
                "skeleton", "bones", "blood", "carcass", "meat", "weapon", "gun", "rifle", "war", "soldier", "military",
                "army", "border guard", "police", "fire", "wildfire", "city", "traffic", "car", "cars", "truck", "jeep",
                "motorbike", "bicycle", "building", "skyscraper", "hotel", "resort", "ski", "skiing", "snowboard", "lift",
                "flag", "church", "mosque", "temple", "monastery", "statue", "sculpture", "toy", "toys", "cartoon", "3d",
                "animation", "render", "cgi", "ai", "illustration", "painting", "drawing", "christmas", "santa", "reindeer",
                "halloween", "fireworks", "concert", "party", "tropical", "palm", "palms", "beach", "sea", "ocean", "boat",
                "boats", "ship", "logo", "brand", "text", "phone", "screen", "africa", "african", "safari", "kenya", "tanzania",
                "serengeti", "masai", "mara", "botswana", "namibia", "savanna", "savannah", "lion", "lions", "cheetah",
                "leopard", "hyena", "zebra", "giraffe", "elephant", "rhino", "hippo", "impala", "springbok", "thomson",
                "wildebeest", "kudu", "oryx", "dorcas", "arabia", "dubai", "camel", "camels", "deer", "red deer", "roe deer",
                "fawn", "elk", "moose", "reindeer", "caribou", "kangaroo", "pronghorn"},
        any={"steppe", "grassland", "prairie", "pasture", "meadow", "desert", "semi-desert", "gobi", "sand", "sand dunes",
             "dunes", "gravel", "dry", "drought", "dry grass", "cracked", "arid", "plain", "plains", "mongolia", "altai",
             "tuva", "siberia", "kazakhstan", "mountain", "mountains", "peak", "ridge", "valley", "hills", "hill", "slope",
             "snow", "snowy", "winter", "frost", "ice", "glacier", "blizzard", "wind", "gazelle", "gazelles", "antelope",
             "antelopes", "saiga", "herd", "wolf", "wolves", "eagle", "argali", "ibex", "fence", "barbed wire", "wire",
             "railway", "railroad", "rails", "lake", "salt lake", "river", "sky", "clouds", "sunrise", "sunset", "dusk",
             "dawn", "landscape", "nature", "wildlife", "aerial", "drone", "stones", "rocks", "rock"},
        note="Gazelles/steppe: Central Asian steppe and desert, Altai/Mongolian mountains, snow, dry grass, wolves, gazelles/"
             "antelopes far away (never African ones), fences/railways in the steppe without people; no people/faces, "
             "soldiers/border guards, hunting/dead animals, Africa/savanna/safari animals, deer, camels, towns/cars, "
             "toys/CGI/paintings; 16:9, no black bars"),
    "howler-hornero": dict(   # 029 howler monkeys eat a hornero nest: New World monkeys in trees, mud nests, birds, macaws at clay banks, a small town
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "tourist", "tourists", "hiker", "selfie", "hand", "hands", "holding", "feeding", "pet", "cage", "enclosure",
                "zoo", "captive", "leash", "circus", "costume", "dress", "macaque", "macaques", "baboon", "baboons", "langur",
                "gibbon", "orangutan", "lemur", "mandrill", "snub-nosed", "proboscis", "japanese macaque", "snow monkey",
                "india", "indian", "bali", "thailand", "nepal", "sri lanka", "monkey temple", "temple", "monkey forest",
                "africa", "african", "safari", "kenya", "tanzania", "lion", "elephant", "giraffe", "zebra", "dead", "death",
                "carcass", "skull", "skeleton", "bones", "blood", "kill", "prey", "hunt", "hunting", "attack", "fight",
                "fighting", "aggressive", "snake", "eagle", "hawk", "harpy", "jaguar", "weapon", "gun", "war", "fire",
                "burning", "smoke", "electric", "electrocution", "traffic", "highway", "car", "cars", "truck", "motorbike",
                "police", "flag", "church", "statue", "sculpture", "toy", "toys", "cartoon", "3d", "animation", "render",
                "cgi", "ai", "illustration", "painting", "drawing", "halloween", "horror", "christmas", "fireworks",
                "concert", "party", "beach", "resort", "pool", "snow", "winter", "ski", "logo", "brand", "text", "phone",
                "screen", "pottery", "potter", "ceramic", "brick", "bricks", "kiln", "pizza", "bread", "bakery", "chef",
                "cooking", "kitchen", "food", "restaurant", "plate"},
        any={"monkey", "monkeys", "howler", "howler monkey", "primate", "primates", "brazil", "paraguay", "argentina",
             "pantanal", "costa rica", "amazon", "rainforest", "jungle", "forest", "tree", "trees", "branch", "branches",
             "canopy", "leaves", "leaf", "fruit", "mango", "avocado", "palm", "palms", "bird", "birds", "nest", "mud",
             "clay", "soil", "earth", "dirt", "hornero", "ovenbird", "parrot", "parrots", "macaw", "macaws", "scarlet macaw",
             "riverbank", "river", "wetland", "wetlands", "swamp", "marsh", "lake", "water", "roof", "roofs", "town",
             "village", "wires", "power lines", "pole", "fence", "post", "dog", "chimpanzee", "gorilla", "sky", "clouds",
             "sunset", "sunrise", "dawn", "dusk", "rain", "nature", "wildlife", "aerial", "drone"},
        note="Howlers and the hornero: New World monkeys (howlers best) in trees, tails on branches, leaves/mango/avocado, "
             "rufous hornero and mud nests, other birds, macaws and parrots at clay banks, rivers/wetlands of Paraguay, "
             "roofs/power lines of a small town without people, calm dogs; no people/faces/hands, zoo/cage/pet monkeys, "
             "Old World monkeys (macaques, baboons, temples of India/Bali), predators/attacks/dead animals, electricity, "
             "pottery/ovens/bakeries, toys/CGI/paintings; 16:9, no black bars"),
    "iceland-manuscript": dict(   # 030 lac dye from India in the Icelandic manuscript Stjórn: old books/vellum, pigments, Iceland, insects on branches, ships, Bergen
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "tourist", "tourists", "crowd", "selfie", "hiker", "hand", "hands", "finger", "fingers", "viking", "vikings",
                "costume", "cosplay", "warrior", "knight", "sword", "helmet", "battle", "war", "soldier", "weapon", "gun",
                "fantasy", "dragon", "magic", "wizard", "witch", "spell", "potion", "fairy", "game", "film", "movie", "cinema",
                "fire", "burning", "flames", "flame", "smoke", "explosion", "disaster", "dead", "death", "skull", "skeleton",
                "blood", "grave", "cemetery", "halloween", "horror", "christmas", "santa", "gift", "wedding", "valentine",
                "laptop", "computer", "keyboard", "phone", "smartphone", "tablet", "office", "notebook", "notepad", "typing",
                "student", "school", "classroom", "exam", "newspaper", "magazine", "text", "logo", "brand", "bible study",
                "quran", "koran", "arabic", "islam", "mosque", "torah", "hebrew", "chinese", "japanese", "hindu", "buddha",
                "buddhist", "temple", "holi", "festival", "nail", "nails", "manicure", "makeup", "cosmetics", "lipstick",
                "tattoo", "cochineal", "cactus", "ladybug", "ladybird", "beetle", "spider", "cockroach", "mosquito",
                "cruise", "liner", "yacht", "speedboat", "motorboat", "ferry", "container", "tanker", "plane", "airplane",
                "aircraft", "car", "cars", "traffic", "road", "highway", "truck", "bus", "neon", "toy", "toys", "cartoon",
                "3d", "animation", "render", "cgi", "ai", "illustration", "tropical", "palm", "palms", "beach", "resort", "pool"},
        any={"book", "books", "old book", "manuscript", "parchment", "vellum", "page", "pages", "paper", "ancient", "medieval",
             "monastery", "abbey", "library", "candle", "candles", "feather", "quill", "ink", "pen", "calligraphy",
             "pigment", "pigments", "paint", "paints", "powder", "brush", "color", "colors", "colour", "pink", "red",
             "purple", "violet", "mineral", "minerals", "crystal", "stone", "gold", "insect", "insects", "branch", "branches",
             "tree", "trees", "forest", "resin", "sap", "india", "iceland", "icelandic", "fjord", "coast", "sea", "ocean",
             "waves", "north atlantic", "cows", "cattle", "calf", "sheep", "horse", "horses", "farm", "turf", "grass",
             "mountains", "landscape", "ship", "sailing", "sail", "norway", "bergen", "bryggen", "harbour", "harbor",
             "wharf", "wooden", "warehouse", "fish", "dried fish", "microscope", "laboratory", "science", "light",
             "window", "sky", "clouds", "aurora", "reykjavik", "nature", "aerial", "drone"},
        note="Old books, vellum, quills/ink, pigments and minerals, Iceland (north coast, farms, cattle, sheep, sea), "
             "insects/resin on branches, Indian forests, sailing ships far away, Bergen/Bryggen; no people/faces/hands, "
             "Vikings/costumes/fantasy, fire, religion of other faiths/scripts (Arabic, Hebrew, Chinese), modern offices/phones, "
             "nail polish/makeup, cochineal/cactus, other insects (beetles, ladybugs), modern ships/planes/cars, "
             "toys/CGI/paintings; 16:9, no black bars"),
    "penguin-ice": dict(   # 031 emperor penguin bone from Antwerp: Antarctic ice/sea/penguins (wild), polar night, ice floes
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "hand", "hands", "tourist", "tourists", "crowd", "selfie", "diver", "divers", "scuba", "snorkel", "hunt",
                "hunting", "hunter", "kill", "prey", "attack", "dead", "death", "skull", "blood", "carcass", "meat", "injured",
                "seal attack", "orca attack", "weapon", "gun", "war", "soldier", "military", "fire", "burning", "flames",
                "explosion", "christmas", "santa", "xmas", "gift", "hat", "scarf", "costume", "plush", "toy", "toys", "cartoon",
                "3d", "animation", "render", "cgi", "ai", "illustration", "drawing", "painting", "figurine", "statue",
                "sculpture", "logo", "brand", "text", "phone", "screen", "tropical", "palm", "palms", "resort", "pool",
                "cruise", "liner", "yacht", "speedboat", "jet ski", "kayak", "surfing", "surfer", "skiing", "ski", "snowboard",
                "halloween", "fireworks", "concert", "party", "zoo", "aquarium", "enclosure", "cage", "captivity", "glass", "city", "harbor", "harbour", "port",
                "dock", "crane", "cranes", "container", "tanker", "car", "cars", "road", "building", "africa", "african penguin",
                "jackass", "boulders beach", "south africa", "cape town", "galapagos", "humboldt", "magellanic", "little penguin",
                "fairy penguin", "penguin parade", "puffin", "puffins", "auk", "flamingo", "polar bear", "arctic fox",
                "walrus", "husky", "sled dog", "reindeer"},
        any={"penguin", "penguins", "emperor", "antarctica", "antarctic", "ice", "iceberg", "icebergs", "sea ice", "ice floe",
             "pack ice", "glacier", "snow", "snowy", "blizzard", "storm", "wind", "frozen", "cold", "winter", "polar",
             "south pole", "southern ocean", "sea", "ocean", "waves", "water", "underwater", "night", "dark", "moon",
             "stars", "aurora", "sky", "clouds", "sunset", "dusk", "colony", "chick", "egg", "seal", "seals", "whale",
             "ship", "sailing", "sail", "expedition", "nature", "wildlife", "aerial", "drone"},
        note="Antarctic ice and sea, wild penguins (no zoo/aquarium, no African/Galapagos/little penguins, no puffins), "
             "snow, polar night, seals at a distance; no people/faces/divers, hunting/dead animals/meat, Christmas/toys/CGI, "
             "harbours/cities/cars, Arctic animals (polar bears, reindeer); 16:9, no black bars"),
    "antwerp-port": dict(   # 031: port of Antwerp, the Scheldt, docks, dredgers, sand, fossils, old ships, Norwegian islands
        allow={"city", "town", "house", "houses", "skyline", "cityscape"}, vessels=True,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "hand", "hands", "tourist", "tourists", "crowd", "selfie", "diver", "divers", "scuba", "snorkel", "hunt",
                "hunting", "hunter", "kill", "prey", "attack", "dead", "death", "skull", "blood", "carcass", "meat", "injured",
                "seal attack", "orca attack", "weapon", "gun", "war", "soldier", "military", "fire", "burning", "flames",
                "explosion", "christmas", "santa", "xmas", "gift", "hat", "scarf", "costume", "plush", "toy", "toys", "cartoon",
                "3d", "animation", "render", "cgi", "ai", "illustration", "drawing", "painting", "figurine", "statue",
                "sculpture", "logo", "brand", "text", "phone", "screen", "tropical", "palm", "palms", "resort", "pool",
                "cruise", "liner", "yacht", "speedboat", "jet ski", "kayak", "surfing", "surfer", "skiing", "ski", "snowboard",
                "halloween", "fireworks", "concert", "party", "zoo", "aquarium", "cage", "night club", "bar", "pub", "beer", "restaurant", "shop", "market",
                "traffic", "car", "cars", "bus", "taxi", "tram", "truck", "highway", "neon", "advertising", "billboard",
                "skyscraper", "skyscrapers", "police", "ambulance", "accident", "crash", "flood", "storm damage",
                "london", "paris", "amsterdam", "rotterdam", "hamburg", "new york", "venice", "dubai", "singapore",
                "shanghai", "hong kong", "tokyo", "istanbul", "lisbon", "barcelona", "rome", "prague"},
        any={"antwerp", "belgium", "scheldt", "port", "harbor", "harbour", "dock", "docks", "quay", "pier", "crane", "cranes",
             "dredger", "dredging", "ship", "ships", "boat", "sailing", "sail", "sailboat", "tall ship", "river", "water",
             "sand", "dune", "dunes", "mud", "beach", "shell", "shells", "fossil", "fossils", "tooth", "teeth", "shark",
             "bone", "bones", "sieve", "museum", "old", "history", "historic", "warehouse", "brick", "industry",
             "industrial", "sunset", "sunrise", "fog", "mist", "clouds", "sky", "norway", "lofoten", "finnmark", "island",
             "islands", "fjord", "coast", "rocks", "sea", "ocean", "waves", "mountains", "aerial", "drone"},
        note="Port of Antwerp and the Scheldt (docks, cranes, dredgers, ships, warehouses), sand and fossils (shells, shark "
             "teeth, bones), old sailing ships, Norwegian islands and coasts; no people/faces/hands, other famous cities, "
             "traffic/cars/advertising, bars/shops, accidents, CGI/toys; 16:9, no black bars"),
    "penguin-zoo": dict(   # 031 suspect_zoo only: penguins in captivity (zoo/aquarium) without people
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "hand", "hands", "tourist", "tourists", "crowd", "selfie", "diver", "divers", "scuba", "snorkel", "hunt",
                "hunting", "hunter", "kill", "prey", "attack", "dead", "death", "skull", "blood", "carcass", "meat", "injured",
                "seal attack", "orca attack", "weapon", "gun", "war", "soldier", "military", "fire", "burning", "flames",
                "explosion", "christmas", "santa", "xmas", "gift", "hat", "scarf", "costume", "plush", "toy", "toys", "cartoon",
                "3d", "animation", "render", "cgi", "ai", "illustration", "drawing", "painting", "figurine", "statue",
                "sculpture", "logo", "brand", "text", "phone", "screen", "tropical", "palm", "palms", "resort",
                "cruise", "liner", "yacht", "speedboat", "jet ski", "kayak", "surfing", "surfer", "skiing", "ski", "snowboard",
                "halloween", "fireworks", "concert", "party", "puffin", "puffins"},
        any={"penguin", "penguins", "zoo", "aquarium", "enclosure", "captivity", "pool", "water", "swimming", "bird", "birds"},
        note="Penguins in a zoo or aquarium, without visitors or keepers in the frame; no faces/hands, toys/CGI; 16:9, no black bars"),
    "bill-birds": dict(   # 032 birds that clap their bills: storks, shoebill, owls, frogmouths, albatrosses, crows, sparrows, wetlands, snow
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face", "portrait",
                "hand", "hands", "finger", "holding", "tourist", "tourists", "crowd", "selfie", "hiker", "photographer",
                "baby", "babies", "newborn", "pregnant", "pregnancy", "diaper", "birth", "christmas", "santa", "xmas", "gift",
                "pet", "pets", "cage", "caged", "parrot", "parrots", "budgie", "budgerigar", "cockatiel", "pet shop", "feeding",
                "hunt", "hunting", "hunter", "kill", "killing", "prey", "attack", "attacking", "catch", "catching", "eating",
                "dead", "death", "skull", "skeleton", "blood", "carcass", "meat", "injured", "wounded", "mouse", "rat",
                "weapon", "gun", "machine gun", "rifle", "war", "soldier", "military", "fire", "burning", "flames", "explosion",
                "smoke", "plush", "toy", "toys", "cartoon", "3d", "animation", "render", "cgi", "ai", "illustration",
                "drawing", "painting", "figurine", "statue", "sculpture", "logo", "brand", "text", "phone", "screen",
                "halloween", "horror", "scary", "spooky", "fireworks", "concert", "party", "car", "cars", "traffic", "highway",
                "falconry", "falconer", "glove", "leash", "circus", "costume", "tropical resort", "pool", "beach umbrella",
                "kite-flying", "stunt-kite", "dragon-kite", "kitesurfing", "tornado", "monkey", "macaque", "penguin", "horse",
                "tractor", "train", "railway", "book", "reading", "puffin", "rhinoceros", "sheep", "frog", "butterfly"},
        any={"bird", "birds", "stork", "storks", "white stork", "nest", "nests", "shoebill", "owl", "owls", "owlet", "owlets",
             "frogmouth", "albatross", "albatrosses", "seabird", "seabirds", "crow", "crows", "hooded crow", "raven", "jay",
             "sparrow", "sparrows", "finch", "kite", "red kite", "wings", "flight", "flying", "feathers", "beak", "bill",
             "wetland", "wetlands", "swamp", "marsh", "lake", "river", "papyrus", "reeds", "savanna", "africa", "uganda",
             "snow", "winter", "spring", "birch", "forest", "tree", "trees", "branch", "branches", "tundra", "norway",
             "finnmark", "lapland", "mountains", "hare", "rabbit", "roof", "roofs", "chimney", "village", "meadow", "field",
             "ocean", "sea", "island", "atoll", "waves", "sky", "clouds", "sunset", "sunrise", "dawn", "dusk", "night",
             "moon", "nature", "wildlife", "aerial", "drone"},
        note="Birds that clap their bills: white storks on nests, shoebills in wetlands, owls and frogmouths on branches, "
             "albatrosses and seabirds on islands, crows and jays, sparrows/finches in the wild, Arctic Norway in spring snow, "
             "hares; no people/faces/hands, babies or 'stork brings the baby', Christmas, pets/cages/parrots, hunting/prey/dead "
             "animals, weapons, toys/CGI/paintings; 16:9, no black bars"),
    "atacama-lizard": dict(   # 033 Liolaemus lithium: Atacama salt flat, Laguna Chaxa, flamingos, volcanoes, desert scrub (no other lizards)
        allow=set(), vessels=False,
        forbid={"palm", "palms", "palm tree", "coconut", "tropical", "maldives", "caribbean", "hawaii", "thailand", "bali",
                "lizard", "lizards", "gecko", "iguana", "chameleon", "komodo", "monitor", "bearded dragon", "dragon", "agama",
                "skink", "snake", "snakes", "crocodile", "alligator", "turtle", "tortoise", "frog",
                "child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face",
                "portrait", "hand", "hands", "finger", "fingers", "holding", "tourist", "tourists", "crowd", "selfie", "hiker",
                "photographer", "couple", "yoga", "swimming", "swimmer", "floating", "bikini",
                "pet", "pets", "pet shop", "terrarium", "zoo", "cage", "aquarium", "toy", "toys", "cartoon", "3d", "animation",
                "render", "cgi", "ai", "illustration", "drawing", "painting", "logo", "brand", "text", "phone", "screen",
                "dead", "death", "kill", "killed", "killing", "prey", "blood", "skull", "skeleton", "hunt", "hunting",
                "halloween", "horror", "scary", "monster", "christmas", "fireworks", "concert", "party",
                "city", "traffic", "car", "cars", "road", "highway", "truck", "jeep", "4x4", "motorbike", "bicycle", "bus",
                "hotel", "resort", "pool", "spa", "factory", "excavator", "protest", "flag", "military", "war",
                "arizona", "utah", "nevada", "california", "texas", "mexico", "saguaro", "joshua tree", "monument valley",
                "death valley", "bonneville", "sahara", "egypt", "dubai", "morocco", "namibia", "camel", "camels", "australia",
                "uluru", "india", "kenya", "tanzania", "florida", "flamingo zoo", "lawn flamingo", "plastic", "inflatable",
                "eruption", "lava", "explosion", "ufo", "alien", "spaceship"},
        any={"atacama", "chile", "chilean", "bolivia", "uyuni", "salar", "salt", "salt flat", "salt flats", "salt lake",
             "salt crust", "crystals", "altiplano", "andes", "volcano", "volcanoes", "licancabur", "flamingo", "flamingos",
             "lagoon", "lagoons", "lake", "wetland", "water", "reflection", "vicuna", "vicunas", "llama", "desert", "dry",
             "sand", "dune", "dunes", "rock", "rocks", "stones", "mountain", "mountains", "valley", "canyon", "shrub",
             "shrubs", "bush", "bushes", "scrub", "grass", "fly", "flies", "insect", "insects", "sky", "clouds", "sun",
             "sunrise", "sunset", "dawn", "dusk", "stars", "milky way", "night", "aerial", "drone", "nature", "wildlife"},
        note="Atacama salt flat: Salar de Atacama, Laguna Chaxa and other Andean lagoons, salt crust, flamingos (wild), "
             "vicunas, volcanoes, desert scrub, aerial views allowed; no lizards/reptiles of other species (our lizard only "
             "from Commons photos and labelled reconstructions), no people/faces/hands/tourists, pets/terrariums/zoos, "
             "CGI/toys, US/Sahara/Australian deserts, cars/roads/trucks, factories, eruptions; 16:9, no black bars"),
    "okhotsk-whales": dict(   # 035 whale survey in the western Sea of Okhotsk: whales, porpoises, cold sea, sea ice, fog, research ship
        allow=set(), vessels=True,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face",
                "portrait", "hand", "hands", "tourist", "tourists", "crowd", "selfie", "couple", "diver", "divers", "scuba",
                "snorkel", "swimmer", "swimming with", "surfer", "surfing", "kayak", "jet ski", "cruise", "liner", "yacht",
                "speedboat", "party", "concert", "festival", "whaling", "harpoon", "hunt", "hunting", "hunter", "kill",
                "dead", "death", "carcass", "stranded", "beached", "blood", "injured", "net", "entangled", "plastic",
                "pollution", "oil spill", "trash", "garbage", "attack", "shark attack", "prey", "zoo", "aquarium", "tank",
                "captivity", "show", "seaworld", "pool", "beluga show", "tropical", "palm", "palms", "coral", "reef",
                "maldives", "caribbean", "hawaii", "thailand", "bali", "beach resort", "sand beach", "antarctica",
                "antarctic", "penguin", "penguins", "polar bear", "war", "military", "warship", "navy", "submarine",
                "soldier", "weapon", "gun", "flag", "fire", "burning", "smoke", "explosion", "storm damage",
                "cartoon", "3d", "animation", "render", "cgi", "ai", "illustration", "drawing", "toy", "plush", "logo",
                "brand", "text", "phone", "screen", "christmas", "santa", "halloween", "fireworks", "city", "harbor",
                "harbour", "port", "container", "tanker", "crane", "car", "cars", "road", "building"},
        any={"whale", "whales", "humpback", "fin whale", "gray whale", "grey whale", "blue whale", "sperm whale", "minke",
             "orca", "orcas", "killer whale", "dolphin", "dolphins", "porpoise", "porpoises", "fluke", "tail", "blow",
             "spout", "breach", "breaching", "sea", "ocean", "waves", "wave", "water", "open sea", "north pacific",
             "pacific", "cold", "ice", "sea ice", "ice floe", "ice floes", "drift ice", "snow", "fog", "mist", "storm",
             "horizon", "clouds", "sky", "sunset", "sunrise", "dawn", "dusk", "aerial", "drone", "coast", "cliffs",
             "island", "islands", "kamchatka", "sakhalin", "hokkaido", "kuril", "siberia", "volcano", "seals", "seal",
             "sea lion", "sea lions", "seabirds", "gulls", "puffin", "research ship", "research vessel", "ship", "bow",
             "deck", "binoculars", "nature", "wildlife", "underwater", "krill", "plankton"},
        note="Western Sea of Okhotsk whale survey: whales (fin, gray, humpback, sperm, minke, killer whales), porpoises and "
             "dolphins, cold northern sea, waves, fog, sea ice, Kamchatka/Sakhalin/Hokkaido/Kuril coasts, seabirds, a research "
             "ship from the deck (boats allowed); no people/faces/divers/tourists, whaling/hunting/dead or stranded animals/"
             "nets/pollution, aquariums/shows/captivity, tropical seas/reefs, Antarctica/penguins, war/navy, ports/cities."),
    "baked-stone": dict(   # 037 heat-treated chert at Coves del Fem (Montsant, Catalonia): flint/stones, fire/embers, Montsant cliffs and river, wheat, pottery, coasts
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face",
                "portrait", "tourist", "tourists", "crowd", "selfie", "couple", "family", "friends", "hiker", "hikers",
                "climber", "climbing", "camping", "tent", "marshmallow", "sausage", "barbecue", "bbq", "grill", "beer",
                "wine glass", "party", "festival", "concert", "christmas", "santa", "candle", "candles", "fireworks",
                "wildfire", "forest fire", "burning house", "firefighter", "explosion", "bomb", "war", "military", "soldier",
                "weapon", "weapons", "gun", "knife attack", "blood", "hunting", "hunter", "kill", "dead", "death", "skull",
                "skeleton", "caveman", "costume", "cosplay", "fantasy", "dragon", "magic", "witch", "halloween", "horror",
                "cartoon", "3d", "animation", "render", "cgi", "ai", "illustration", "drawing", "logo", "brand", "text",
                "phone", "screen", "car", "cars", "road", "traffic", "city", "town", "village", "house", "building",
                "church", "chapel", "cross", "religious", "statue", "factory", "steel", "welding", "foundry", "forge",
                "blacksmith", "glass blowing", "pizza", "restaurant", "kitchen", "chef", "cooking", "desert", "cactus",
                "tropical", "palm", "palms", "usa", "arizona", "utah"},
        any={"flint", "stone", "stones", "rock", "rocks", "pebble", "pebbles", "chert", "quartz", "mineral", "minerals",
             "fire", "flame", "flames", "embers", "ember", "coal", "coals", "ash", "campfire", "bonfire", "hearth",
             "fireplace", "smoke", "heat", "furnace", "kiln", "cliff", "cliffs", "mountain", "mountains", "canyon",
             "cave", "rock shelter", "river", "stream", "water", "valley", "forest", "pine", "olive", "vineyard",
             "vineyards", "spain", "catalonia", "mediterranean", "coast", "sea", "waves", "beach", "shell", "shells",
             "wheat", "grain", "field", "barley", "pottery", "clay", "ceramic", "archaeology", "excavation", "museum",
             "laboratory", "microscope", "science", "sunset", "sunrise", "nature", "landscape", "south africa"},
        note="Heat-treated chert at Coves del Fem (Montsant, Catalonia, ~7,400 years ago): flint/stones/pebbles, fire, embers, "
             "hearths, furnaces/kilns, Montsant-like conglomerate cliffs and rivers, Mediterranean hills/vineyards, wheat, "
             "pottery/clay, shells, coasts (Pinnacle Point), labs/microscopes without faces; no people/faces/tourists, "
             "barbecue/camping/parties, wildfires/explosions, weapons/hunting/blood, cavemen costumes, forges/foundries, "
             "kitchens/pizza ovens, cities/churches; 16:9, no black bars"),
    "cave-harvestmen": dict(   # 036 new Ischyropsalis harvestmen from caves of Cantabria and Asturias: caves, karst, underground rivers, harvestmen, snails, Cantabrian coast/mountains
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face",
                "portrait", "hand", "hands", "tourist", "tourists", "crowd", "selfie", "couple", "caver", "cavers",
                "caving", "speleologist", "climber", "climbing", "diver", "divers", "diving", "scuba", "swimmer", "hiker",
                "hikers", "helmet", "headlamp", "flashlight", "torch", "tarantula", "black widow", "spider bite", "bite",
                "horror", "scary", "creepy", "halloween", "spooky", "haunted", "skull", "skeleton", "bones", "zombie",
                "monster", "costume", "spiderman", "spider-man", "superhero", "toy", "plush", "insecticide", "pest control",
                "spray", "kill", "dead", "death", "prey", "eating", "zoo", "cage", "terrarium", "pet shop", "aquarium",
                "bat", "bats", "cave painting", "rock art", "altamira", "church", "chapel", "shrine", "religious", "statue",
                "concert", "party", "lights show", "led", "neon", "colored lights", "illuminated", "show cave", "stairs",
                "railing", "walkway", "boardwalk", "restaurant", "hotel", "city", "town", "village", "house", "building",
                "car", "cars", "road", "traffic", "bridge", "war", "military", "bunker", "mine", "mining", "tunnel train",
                "metro", "subway", "sewer", "fire", "burning", "smoke", "explosion", "cartoon", "3d", "animation", "render",
                "cgi", "ai", "illustration", "drawing", "logo", "brand", "text", "phone", "screen", "christmas", "santa",
                "tropical", "palm", "palms", "desert", "cactus", "thailand", "vietnam", "mexico", "cenote", "usa", "utah",
                "arizona"},
        any={"cave", "caves", "cavern", "grotto", "karst", "limestone", "stalactite", "stalactites", "stalagmite",
             "stalagmites", "underground", "underground river", "darkness", "dark", "rock", "rocks", "cliff", "cliffs",
             "water drop", "drops", "dripping", "spring", "stream", "river", "waterfall", "moss", "fern", "ferns",
             "forest", "beech", "fog", "mist", "mountains", "mountain", "valley", "coast", "sea", "waves", "cantabria",
             "asturias", "spain", "picos de europa", "harvestman", "harvestmen", "daddy longlegs", "opiliones", "spider",
             "arachnid", "insect", "macro", "leaf", "leaves", "snail", "snails", "slug", "shell", "beetle", "nature",
             "microscope", "laboratory", "dna", "museum", "jar", "jars", "specimen", "specimens"},
        note="New Ischyropsalis harvestmen from caves of Cantabria and Asturias: natural caves (no lights/walkways), karst, "
             "limestone, stalactites, dripping water, underground streams, harvestmen/daddy longlegs, snails, mossy beech "
             "forests, Cantabrian coast and mountains, microscopes/labs/specimen jars without faces; no people/cavers/"
             "headlamps, tarantulas/horror/Halloween, bats, show caves with coloured lights, cave art, mines/tunnels, "
             "tropical caves/cenotes; 16:9, no black bars"),
    "alhambra-granada": dict(   # 034 possible Nasrid palace on the Cerro del Sol above the Alhambra: Alhambra, Generalife, Granada, gardens, water, pine hills
        allow=set(), vessels=False,
        forbid={"child", "children", "kid", "kids", "girl", "boy", "woman", "man", "men", "people", "person", "face",
                "portrait", "hand", "hands", "finger", "fingers", "tourist", "tourists", "crowd", "selfie", "couple",
                "wedding", "bride", "dancer", "dance", "flamenco", "guitar", "musician", "concert", "party", "festival",
                "procession", "easter", "semana santa", "church", "cathedral", "cross", "christmas", "nativity",
                "mosque prayer", "prayer", "praying", "imam", "minaret call", "flag", "protest", "military", "war", "soldier",
                "knight", "sword", "battle", "fire", "burning", "smoke", "earthquake", "ruins war", "destroyed",
                "car", "cars", "traffic", "road", "highway", "bus", "taxi", "train", "motorbike", "scooter", "bicycle",
                "restaurant", "food", "tapas", "wine", "bar", "shop", "market", "souvenir", "hotel", "resort", "pool party",
                "swimming", "swimmer", "beach", "bikini", "ski", "skier", "snowboard",
                "seville", "sevilla", "cordoba", "mezquita", "madrid", "barcelona", "valencia", "malaga", "morocco",
                "marrakech", "fez", "istanbul", "dubai", "india", "taj mahal", "persia", "iran", "turkey",
                "excavator", "bulldozer", "construction site", "crane", "tractor",
                "cartoon", "3d", "animation", "render", "cgi", "ai", "illustration", "logo", "brand", "text", "phone", "screen",
                "drone show", "fireworks", "night club", "halloween", "horror", "skull", "skeleton", "grave", "cemetery", "tomb"},
        any={"alhambra", "generalife", "granada", "albaicin", "albayzin", "sierra nevada", "andalusia", "andalucia",
             "nasrid", "moorish", "islamic architecture", "arabesque", "arch", "arches", "courtyard", "patio", "palace",
             "fortress", "tower", "walls", "garden", "gardens", "fountain", "fountains", "pool", "pond", "reflection",
             "water", "channel", "stream", "river", "irrigation", "well", "cypress", "cypresses", "pine", "pines",
             "pine forest", "olive", "olive trees", "orchard", "terraces", "hill", "hills", "mountain", "mountains",
             "valley", "path", "trail", "stone", "stones", "brick", "bricks", "plaster", "tiles", "mosaic", "ruins",
             "archaeology", "excavation", "sunset", "sunrise", "dawn", "dusk", "clouds", "sky", "aerial", "drone",
             "nature", "landscape", "flowers", "roses", "myrtle", "leaves"},
        note="Alhambra, Generalife, Granada and the pine hills above them: Nasrid architecture, courtyards, fountains, water "
             "channels, gardens, cypresses, pines, olive orchards, Sierra Nevada; aerial views allowed; no people/faces/hands/"
             "tourists, weddings/flamenco/festivals/processions, religious services, flags/war/knights, fire/earthquake "
             "imagery, cars/roads, food/shops, other cities (Seville, Cordoba, Morocco, Istanbul…), machines, CGI; "
             "16:9, no black bars"),
}
PROFILES = {
    "open-water": {"note": "Only open water: no land, rocks, coast, islands, boats (except 'research ship' shots), no people/houses; "
                           "16:9 only, no black bars", "label": "open water only"},
    "nature-lake": {"note": "Nature/lake: salt lakes, flamingos, birds, savanna, branches, salt crust, volcanoes, red water allowed; "
                            "no people/faces, houses/towns, boats, vehicles, smoke, logos; 16:9 only, no black bars", "label": "nature-lake"},
    "north-sea": {"note": "North Sea / Doggerland: cold sea, coast, dunes, bogs, reeds, forest, ice, tundra, deer allowed; "
                          "no tropics/Africa, people/faces, towns, roads, farms, boats (except 'vessels' shots), 'prehistoric' stock, "
                          "disasters; 16:9 only, no black bars", "label": "north-sea"},
}
PROFILES.update({k: {"note": v["note"], "label": k} for k, v in TOPIC_PROFILES.items()})
DEFAULT_PROFILE = "open-water"
BLOCKLIST_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "stock_blocklist.json")
ASPECT = 16 / 9
ASPECT_TOL = 0.03   # clips that are not 16:9 (within 3 %) are dropped: they come with bars or need a heavy crop


def blocklist():
    try:
        return {int(k): v for k, v in json.load(open(BLOCKLIST_PATH, encoding="utf-8")).get("ids", {}).items()}
    except (OSError, ValueError):
        return {}


OPEN_WATER_NOTE = PROFILES["open-water"]["note"]


def profile_of(shot):
    p = shot.get("stock_profile") or DEFAULT_PROFILE
    if p not in PROFILES:
        raise SystemExit(f"unknown stock_profile {p!r} (known: {', '.join(PROFILES)})")
    return p


def key():
    return os.environ["PIXABAY_API_KEY"]


def api(params):
    url = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode(dict(params, key=key()))
    for attempt in range(6):   # Pixabay allows ~100 requests/min: on 429 wait and try again (several episodes search at once)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r).get("hits", [])
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 5:
                print("Pixabay 429 (rate limit), waiting 65 s", flush=True)
                time.sleep(65)
                continue
            print("Pixabay error", e.code, e.read()[:200])
            raise


def slim(h):
    """Keep only what we need (this is what the pool cache stores)."""
    vids = {k: {"url": v.get("url"), "width": v.get("width"), "height": v.get("height")} for k, v in (h.get("videos") or {}).items()}
    return {"id": h["id"], "tags": h.get("tags", ""), "duration": h.get("duration", 0), "page": h.get("pageURL"),
            "type": h.get("type", "film"), "user": h.get("user"), "videos": vids}


def search(q):
    hits = []
    for page in (1, 2):   # 100 hits per query: the open-water filter drops most of them
        hits += [slim(h) for h in api({"q": q, "per_page": 50, "page": page, "safesearch": "true", "order": "popular"})]
        time.sleep(0.7)
    return hits


def good(h, words):
    tags = h.get("tags", "").lower()
    return (h.get("type", "film") == "film" and not any(b in tags for b in BAD) and all(w in tags for w in words)
            and h.get("duration", 0) >= 5)


def tag_words(h):
    """Single words and whole comma-separated tags ("palm tree", "rain-forest")."""
    tags = [t.strip() for t in h.get("tags", "").lower().split(",") if t.strip()]
    return set(tags) | {w for t in tags for w in t.split()}


def vessels_allowed(shot):
    """Boats/ships are allowed only in 'research ship' shots (or with "vessels": true in the storyboard)."""
    return bool(shot.get("vessels")) or "research ship" in " ".join([shot.get("query", "")] + list(shot.get("queries") or [])).lower()


def open_water(h, allow_vessels=False):
    w = tag_words(h)
    return not (w & LAND_WORDS) and not (w & COMMON_FORBID) and (allow_vessels or not (w & VESSEL_WORDS))


def nature_lake(h):
    w = tag_words(h)
    return not (w & COMMON_FORBID) and not (w & VESSEL_WORDS) and not (w & NATURE_FORBID)


def north_sea(h, allow_vessels=False):
    w = tag_words(h)
    return not (w & COMMON_FORBID) and not (w & NORTH_FORBID) and (allow_vessels or not (w & VESSEL_WORDS))


def topic_ok(h, profile, allow_vessels=False):
    r = TOPIC_PROFILES[profile]
    w = tag_words(h)
    return (not (w & (COMMON_FORBID - r["allow"])) and not (w & r["forbid"])
            and (allow_vessels or r["vessels"] or not (w & VESSEL_WORDS)))


def profile_ok(h, profile=DEFAULT_PROFILE, allow_vessels=False):
    if profile in TOPIC_PROFILES:
        return topic_ok(h, profile, allow_vessels)
    if profile == "nature-lake":
        return nature_lake(h)
    if profile == "north-sea":
        return north_sea(h, allow_vessels)
    return open_water(h, allow_vessels)


def shot_ok(h, shot):
    return profile_ok(h, profile_of(shot), vessels_allowed(shot))


def query_words(q):
    return [w[:5] for w in q.lower().split() if len(w) > 2 and w not in STOP]


def aspect_ok(v):
    w, h = v.get("width") or 0, v.get("height") or 0
    return bool(w and h) and abs(w / h - ASPECT) <= ASPECT * ASPECT_TOL


def rendition(h):
    """Best usable 16:9 file: 'large' if >=1920 wide, else 'medium' if >=1280, else None."""
    v = h["videos"].get("large") or {}
    if v.get("url") and (v.get("width") or 0) >= 1920 and aspect_ok(v):
        return "large", v
    v = h["videos"].get("medium") or {}
    if v.get("url") and (v.get("width") or 0) >= 1280 and aspect_ok(v):
        return "medium", v
    return None


def filter_hits(hits, query, allow_vessels=False, profile=DEFAULT_PROFILE):
    words = query_words(query)
    blocked = blocklist()
    return [h for h in hits if h["id"] not in blocked and good(h, words) and rendition(h) and profile_ok(h, profile, allow_vessels)]


def assign_candidates(shots, pool, taken=(), n=N_CANDIDATES, accept=None, relaxed=False):
    """shots: [{"id", "query", "queries"?}]. pool: {query: [hits]}. Returns ({shot_id: [hits]}, [shortage messages]).
    No clip is a candidate for two shots (so the picks can never collide), and `taken` ids (already picked) are skipped.
    relaxed (pilot autopick): shots that are still short are filled with any clip that passes every other filter (open water,
    16:9, no bars, blocklist), best tag overlap with the query first, instead of requiring every query word in the tags."""
    used = set(taken)
    out, short = {}, []
    if relaxed:
        n = 1   # autopick needs one clip per shot; taking 3 for early shots would use the small open-water pool up
    for s in shots:
        got = []
        allow = vessels_allowed(s)
        prof = profile_of(s)
        for q in [s["query"]] + list(s.get("queries") or []):
            for h in filter_hits(pool.get(q, []), q, allow, prof):
                if h["id"] not in used and h["id"] not in {g["id"] for g in got} and (accept is None or accept(h)):
                    got.append(h)
                    if len(got) == n:
                        break
            if len(got) == n:
                break
        for h in got:
            used.add(h["id"])
        out[s["id"]] = got
        if len(got) < n:
            short.append(f"{s['id']} ({s['query']!r}): only {len(got)} unique clip(s) instead of {n}")
    if relaxed:
        everything = {}
        for hits in pool.values():
            for h in hits:
                everything.setdefault(h["id"], h)
        blocked = blocklist()
        for s in shots:
            got = out[s["id"]]
            if got:
                continue   # relaxed fill only guarantees ONE clip per shot, so the 231-clip pool is not used up by early shots
            prof = profile_of(s)
            topical = ({"sea", "ocean"} if prof == "open-water" else NORTH_ANY if prof == "north-sea"
                       else TOPIC_PROFILES[prof]["any"] if prof in TOPIC_PROFILES else NATURE_ANY)
            words = set(query_words(s["query"]))
            ranked = sorted((h for h in everything.values() if h["id"] not in used and h["id"] not in blocked and good(h, []) and (topical & tag_words(h))
                             and rendition(h) and shot_ok(h, s) and (accept is None or accept(h))),
                            key=lambda h: -sum(1 for w in words if w in h.get("tags", "").lower()))
            for h in ranked[:1]:
                got.append(h)
                used.add(h["id"])
    if relaxed:
        short = [f"{s['id']} ({s['query']!r}): no clip at all" for s in shots if not out[s["id"]]]
    return out, short


def stock_shots(sb):
    out = []
    prof = sb.get("stock_profile") or DEFAULT_PROFILE
    for sc in sb["scenes"]:
        for k, s in enumerate(sc["shots"]):
            if s.get("type") == "stock":
                out.append(dict(s, id=s.get("id") or f"{sc['scene']}-{k + 1}", scene=sc["scene"],
                                stock_profile=s.get("stock_profile") or prof))
    return out


def font(size):
    from PIL import ImageFont
    import matplotlib
    p = os.path.join(matplotlib.get_data_path(), "fonts", "ttf", "DejaVuSans-Bold.ttf")
    try:
        return ImageFont.truetype(p, size)
    except OSError:
        return ImageFont.load_default()


def black_bars(mp4, seconds=8, limit=18):
    """True if the picture itself has black bars (letterbox / pillarbox), even when the file is 16:9.
    ffmpeg cropdetect keeps the largest non-black area seen over the first seconds; bars = it is clearly smaller than the frame."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-t", str(seconds), "-i", mp4, "-vf", f"cropdetect=limit={limit}:round=2:reset=0", "-f", "null", "-"],
                       capture_output=True, text=True)
    full = re.search(r"Stream #0.*?Video:.*?, (\d{2,5})x(\d{2,5})", r.stderr)
    crops = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r.stderr)
    if not full or not crops:
        return False
    fw, fh = int(full.group(1)), int(full.group(2))
    cw, ch = int(crops[-1][0]), int(crops[-1][1])
    return cw < fw * 0.96 or ch < fh * 0.96


def preview_mp4(h, cache_dir):
    v = h["videos"].get("tiny") or h["videos"].get("small") or h["videos"].get("medium") or {}
    mp4 = os.path.join(cache_dir, f"{h['id']}.mp4")
    if not os.path.exists(mp4):
        for attempt in range(4):   # the CDN also answers 429 when many previews are fetched at once: wait and retry
            try:
                with urllib.request.urlopen(urllib.request.Request(v["url"], headers=UA), timeout=90) as r:
                    open(mp4, "wb").write(r.read())
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == 3:
                    raise
                print("Pixabay preview 429 (rate limit), waiting 65 s", flush=True)
                time.sleep(65)
    return mp4


def preview_frames(h, cache_dir):
    """3 frames (15%, 50%, 85%) from the smallest rendition; returns PNG paths."""
    from PIL import Image  # noqa: F401
    mp4 = preview_mp4(h, cache_dir)
    paths = []
    for i, f in enumerate((0.15, 0.5, 0.85)):
        p = os.path.join(cache_dir, f"{h['id']}_{i}.png")
        if not os.path.exists(p):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{h['duration'] * f:.2f}", "-i", mp4, "-frames:v", "1",
                            "-vf", "scale=213:120:force_original_aspect_ratio=increase,crop=213:120", p], check=True)
        paths.append(p)
    return paths


def make_sheets(rows, outdir, cache_dir, per_page=5):
    """rows: [(shot, [hits])]. One row per shot: header, then 3 candidates x 3 frames. Returns sheet paths."""
    from PIL import Image, ImageDraw
    W, FW, FH, HEAD, LAB = 1920, 213, 120, 34, 26
    row_h = HEAD + LAB + FH + 8
    paths = []
    for page, i in enumerate(range(0, len(rows), per_page), 1):
        chunk = rows[i:i + per_page]
        im = Image.new("RGB", (W, row_h * len(chunk)), (18, 20, 24))
        d = ImageDraw.Draw(im)
        for r, (shot, hits) in enumerate(chunk):
            y = r * row_h
            prof = profile_of(shot)
            rule = PROFILES[prof]["label"] if prof != "open-water" else "research ship: boats allowed" if vessels_allowed(shot) else "open water only"
            d.text((8, y + 6), f"{shot['id']}   «{shot['query']}»   [{rule}]   {shot.get('note', '')}"[:150], font=font(18), fill=(255, 220, 90))
            for c, h in enumerate(hits):
                x0 = c * (W // N_CANDIDATES) + 6
                d.text((x0, y + HEAD + 3), f"pix:{h['id']} · {h['duration']}s · {h['tags']}"[:64], font=font(14), fill=(220, 220, 220))
                for j, p in enumerate(preview_frames(h, cache_dir)):
                    im.paste(Image.open(p).convert("RGB"), (x0 + j * (FW + 2), y + HEAD + LAB))
            if not hits:
                d.text((8, y + HEAD + LAB + 40), "NO CANDIDATES", font=font(28), fill=(255, 90, 90))
        p = os.path.join(outdir, f"sheet-{page:02d}.jpg")
        im.save(p, quality=85)
        paths.append(p)
    return paths


def cmd_candidates(sb_path, outdir):
    sb = sb2.load(sb_path)
    errs, _ = sb2.validate_structure(sb)
    if errs:
        sys.exit("STORYBOARD ERROR:\n" + "\n".join(errs))
    os.makedirs(outdir, exist_ok=True)
    cache_dir = os.path.join(outdir, "previews")
    os.makedirs(cache_dir, exist_ok=True)
    pool_path = os.path.join(outdir, "pool.json")
    pool = json.load(open(pool_path, encoding="utf-8")) if os.path.exists(pool_path) else {}
    shots = stock_shots(sb)
    picked = {sb2.pick_id(s.get("pick")) for s in shots if sb2.pick_id(s.get("pick"))}
    for s in shots:
        for q in [s["query"]] + list(s.get("queries") or []):
            if q not in pool:
                pool[q] = search(q)
                print(f"searched {q!r}: {len(pool[q])} hits", flush=True)
    json.dump(pool, open(pool_path, "w", encoding="utf-8"), ensure_ascii=False)
    todo = [s for s in shots if not sb2.pick_id(s.get("pick"))]
    bars_path = os.path.join(outdir, "bars.json")
    bars = json.load(open(bars_path, encoding="utf-8")) if os.path.exists(bars_path) else {}

    def no_bars(h):  # looks at the real pixels of the preview video (cached per clip)
        k = str(h["id"])
        if k not in bars:
            bars[k] = black_bars(preview_mp4(h, cache_dir))
            if bars[k]:
                print(f"dropped pix:{h['id']}: black bars", flush=True)
        return not bars[k]

    cands, short = assign_candidates(todo, pool, taken=picked, accept=no_bars, relaxed=bool(os.environ.get("STOCK_RELAXED")))
    json.dump(bars, open(bars_path, "w"))
    rows = [(s, cands[s["id"]]) for s in todo]
    sheets = make_sheets(rows, outdir, cache_dir)
    summary = {sid: [{"pick": f"pix:{h['id']}", "page": h["page"], "duration": h["duration"], "tags": h["tags"]} for h in hs]
               for sid, hs in cands.items()}
    profs = sorted({profile_of(s) for s in shots}) or [DEFAULT_PROFILE]
    json.dump({"rule": " | ".join(PROFILES[p]["note"] for p in profs), "profile": profs, "candidates": summary, "shortage": short}, open(os.path.join(outdir, "candidates.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{len(todo)} shots need a pick; sheets: {', '.join(sheets)}")
    if short:
        print("NOT ENOUGH UNIQUE CLIPS (nothing was repeated; add 'queries' alternatives or change the query):")
        for m in short:
            print("  -", m)


def cmd_fetch(sb_path, stockdir):
    sb = sb2.load(sb_path)
    errs, _ = sb2.validate_structure(sb)
    mp = sb2.missing_picks(sb)
    if mp:
        errs.append("no clip chosen (pick) for stock shots: " + ", ".join(mp))
    if errs:
        sys.exit("STORYBOARD ERROR:\n" + "\n".join(dict.fromkeys(errs)))
    os.makedirs(stockdir, exist_ok=True)
    bad_picks, got = [], {}   # report every refused pick at once (one rebuild instead of one per clip; 013-en had two in a row)
    for s in stock_shots(sb):
        pid = sb2.pick_id(s["pick"])
        hits = got[pid] = [slim(h) for h in api({"id": pid})]
        if not hits:
            bad_picks.append(f"{s['id']}: Pixabay has no clip {pid}")
        elif pid in blocklist():
            bad_picks.append(f"{s['id']}: pix:{pid} is on the blocklist ({blocklist()[pid]})")
        elif [b for b in BAD if b in hits[0].get("tags", "").lower()]:
            bad = [b for b in BAD if b in hits[0].get("tags", "").lower()]
            bad_picks.append(f"{s['id']}: pix:{pid} is tagged {', '.join(bad)} (AI/CGI stock is not allowed)")
    if bad_picks:
        sys.exit("PICK ANOTHER CLIP:\n" + "\n".join(bad_picks))
    sources = {}
    for s in stock_shots(sb):
        pid = sb2.pick_id(s["pick"])
        hits = got[pid]
        if not hits:
            sys.exit(f"{s['id']}: Pixabay has no clip {pid}")
        h = hits[0]
        if pid in blocklist():
            sys.exit(f"{s['id']}: pix:{pid} is on the blocklist ({blocklist()[pid]}) - pick another clip")
        bad = [b for b in BAD if b in h.get("tags", "").lower()]
        if bad:   # a hand pick from the pool skips the candidate filter (017: pix:307220 «ai generated» was picked)
            sys.exit(f"{s['id']}: pix:{pid} is tagged {', '.join(bad)} (AI/CGI stock is not allowed) - pick another clip")
        r = rendition(h)
        if not r:
            sys.exit(f"{s['id']}: pix:{pid} has no 1280+ wide rendition")
        if not shot_ok(h, s):
            print(f"WARN: {s['id']}: pix:{pid} has tags the stock profile {profile_of(s)!r} forbids ({h['tags']})")
        path = os.path.join(stockdir, s["id"] + ".mp4")
        with urllib.request.urlopen(urllib.request.Request(r[1]["url"], headers=UA), timeout=180) as resp:
            open(path, "wb").write(resp.read())
        sources[s["id"]] = {"query": s["query"], "pixabay_id": pid, "page": h["page"], "duration": h["duration"], "tags": h["tags"],
                            "rendition": r[0]}
        if black_bars(path):
            sys.exit(f"{s['id']}: pix:{pid} has black bars (letterbox) - pick another clip")
        print(s["id"], "->", h["page"], flush=True)
        time.sleep(0.5)
    json.dump(sources, open(os.path.join(stockdir, "stock.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def cmd_autopick(sb_path, candidates_json, out_path):
    """PREVIEW ONLY: take the first candidate for every shot without a pick. Real episodes are picked by ChatGPT."""
    sb = sb2.load(sb_path)
    cands = json.load(open(candidates_json, encoding="utf-8"))["candidates"]
    for sc in sb["scenes"]:
        for k, s in enumerate(sc["shots"]):
            sid = s.get("id") or f"{sc['scene']}-{k + 1}"
            if s.get("type") == "stock" and not sb2.pick_id(s.get("pick")):
                if not cands.get(sid):
                    sys.exit(f"no candidate for {sid}")
                s["pick"] = cands[sid][0]["pick"]
    json.dump(sb, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("auto-picked (preview only) ->", out_path)


if __name__ == "__main__":
    if sys.argv[1:2] == ["autopick"] and len(sys.argv) == 5:
        cmd_autopick(*sys.argv[2:])
    elif len(sys.argv) != 4 or sys.argv[1] not in ("candidates", "fetch"):
        sys.exit(__doc__)
    else:
        {"candidates": cmd_candidates, "fetch": cmd_fetch}[sys.argv[1]](sys.argv[2], sys.argv[3])
