# HANDOFF — Film of Dream (state on 2026-12-05)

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

- **Category:** Boris switched to Entertainment (24) on 2026-12-05 (#77, another session) while these builds ran. 005, 007, 008 went up with
  Education (27) — Boris can change it in YouTube Studio (or ask for a metadata update script; none exists yet).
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
- Visuals: real stock video (Pixabay; Pexels API keys are paused) + code graphics only for maps/numbers. AI/fantasy/3D clips filtered out; every query word must be in clip tags.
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
