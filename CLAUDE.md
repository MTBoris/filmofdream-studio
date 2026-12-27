# CLAUDE.md — Film of Dream studio

Read this first, then `docs/HANDOFF.md` (current state, decisions, next steps).

## Project
- YouTube channel **Film of Dream** (@FilmOfDream, ~60k subscribers). Google account: shuttleride25.
- **Language: English from episode 018 on (Boris, 2026-12-12).** Reason: YouTube shows no ads in Russia, Russian views earn almost nothing; 28 days before the switch: 3,095 views, avg 1:01. Episodes 001–017 stay Russian. Each episode sets `"language": "en"` (or `"ru"`) in meta.json; voice, recogniser, YouTube language fields and labels follow it (`scripts/lang.py`).
- Goal: get monetization back with original 8–15 min videos made by code. Owner: Boris (not a developer; give him step-by-step instructions, copyable text in code blocks).
- This repo is **public** (free GitHub Actions). Never commit secrets. Scripts become public — fine.
- **Separate project.** Never mix code, keys, accounts, names or data with GiftMorrow (mtirallc/giftmorrow) or RESTHE (MTBoris/resthe).

## Roles (Boris's decision 2026-11-11)
| Who | Does |
|---|---|
| Claude (coordinator, claude.ai project "Film of Dream") | topics, script and narration text, stress marks, fact-checking against sources, `meta.json` |
| Claude Code (session on this repo) | storyboard, automatic stock selection (filters + stock profile), maps/overlays/thumbnail by code, build, QA with frame-sheet review, **unlisted** upload, pipeline engineering (scripts, tests, CI) |
| ChatGPT | **only on request** (e.g. a reconstruction image or a second opinion on visuals); not in the default loop |
| Boris | approves topics; watches the unlisted video; **sets the public status himself** |

## Workflow
- Claude writes `narration.txt` / `script.md` / `meta.json` → Claude Code: small PR → green CI → merge (Claude Code merges its own PRs after green CI).
- Claude Code makes `storyboard.json` from `script.md`, picks stock automatically, builds, reviews the frame sheets, uploads **unlisted** and writes the link to `build/youtube_url.txt` and `docs/HANDOFF.md`.
- Public status: only Boris, by hand. Deleting a video only after Boris's "да".
- Before a link goes to Boris: frame-sheet review (frame every 2 s) and the homograph guard must pass.

## Money
- $0 by default: Azure Speech F0 (free 0.5M chars/month, no billing on F0), Pixabay (free), GitHub Actions (public repo).
- OpenAI images are not needed by default (visuals are stock + code). If ChatGPT images are requested: **max $10/month**. Anything else that costs money needs Boris's "да".
- **AI video reconstructions:** Google **Gemini Omni Flash** (`gemini-omni-1.2-flash`, Interactions API) via Gemini API, secret `GEMINI_API_KEY` (Boris's «ок делай» 2026-12-06; Veo was switched off in the Gemini Developer API in Nov 2026 — the Veo «да» of 2026-12-05 carries over). Price $0.07/s at 720p (≈ $0.49 for a 7 s clip). **Cap: $40 per month** (raised from $30 by Boris's «да» 2026-12-23; hard counter `data/veo_spend.json` + `config/veo.json`; the generator refuses to run past it). If the prepaid balance on Google runs out, Boris is ready to top it up — but the cap in code is never raised without his «да». Pilot on 1–2 episodes, then compare audience retention before raising the cap.

## Content rules
- English (from 018), 8+ minutes, hook in first 10 s, answer at the end, moods rotate (amazing / funny / mysterious / touching / eerie).
- Subscribe call exactly twice (Boris, 2026-12-04): (1) right after the hook question, ~30–45 s, never inside the first 10 s; (2) in the finale after the comment question. Both say what the channel gives the viewer, not a bare «subscribe». Channel name in narration: «Film of Dream» (Russian episodes used «Фильм оф Дрим»).
- No tragedies, no other people's films/music, no AI-generated stock that looks fake, no faces of real private people, no copyrighted characters.
- **The picture follows the story (Boris, 2026-12-05).** When the narration names a real object, place or document, show the real one, not a mood shot. Sources in order: (1) free real photos/scans — Wikimedia Commons (PD / CC0 / CC BY / CC BY-SA only, author + license in the description), museum open access (CC0), NASA (PD); animated by code (slow push-in/pan, caption); (2) stock video — Pixabay, Pexels; (3) AI reconstruction (Gemini Omni Flash) only where no footage can exist (prehistory, lost places, past events): 2–4 inserts of 5–8 s per video, caption «RECONSTRUCTION» on screen (Russian episodes: «РЕКОНСТРУКЦИЯ»), `containsSyntheticMedia: true`, no real people's faces, never presented as real footage. Real footage stays the base of every video (YouTube "inauthentic content" risk).
- Claude marks in `script.md` for every scene which real photo/document to show and which scenes need a reconstruction (with a prompt).
- **Topic choice (Boris, 2026-12-05):** priority 1 — topics with no video on YouTube at all (usually discoveries of the last 1–2 weeks; publish them first, as fast as possible); priority 2 — at most 1–2 videos in other languages and none in English (local stories found in local-language sources). Before each script Claude checks YouTube (all languages) and records the result in `script.md` («Почему эта тема»). Topics already covered in English are not taken (from 018 the audience is English-speaking; a Russian-only video does not block a topic, but the YouTube check is still recorded).
- **Titles and thumbnail text (Boris, 2026-12-27).** Thumbnail text: 2–4 words, readable on a phone, never repeats the title, is the main hook (Boris: few people read titles; the big words on the picture make them click; titles are for search and stay keyword-rich) — a contradiction («GAZELLES IN SIBERIA?!»), a short punchy story with a character («PENGUIN SWAM TO BELGIUM?», «KILLED BY A TRUCK»), a twist («300 YEARS… THEN A TRUCK») or an open question. No bare numbers («4.5 METERS», «80 : 1»): a number only together with its meaning («BORN IN 1891. STILL ALIVE»). The badge must not repeat the text. Every `thumbnail.json` carries `"variants"` with 2 alternative texts (rendered as thumbnail_b/_c.jpg by `scripts/thumbs_refresh.py`) for YouTube «Test & Compare», which Boris sets up by hand. Title: the surprising part in the first 5–6 words, ≤ 60 characters where possible, don't start with «Scientists…».
- Every fact checked against a source; sources go into the description.
- Audiobooks, kids content and tragic news are excluded (bad for monetization).

## Technical facts
- Voice: English episodes Azure `en-US-AndrewNeural`, rate -5% (no stress marks, no homograph guard). Russian episodes `ru-RU-DmitryNeural`, rate -5%. Stress (Russian only): `+` before the stressed vowel in narration.txt → IPA `<phoneme>` (the only method that worked). Dictionary: `voices/pronunciations.json`. Meaning-dependent words: `voices/homographs.json` — the build stops if one is unmarked.
- Secrets (GitHub Actions): `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` (Google Cloud project `filmofdream-studio`, OAuth app in production), `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`, `PIXABAY_API_KEY`.
- Music: `music/ghost-1.mp3`, `music/ghost-2.mp3` (Boris's), `music/light-awash-kevin-macleod.mp3` (CC BY 4.0 — credit in every description).
