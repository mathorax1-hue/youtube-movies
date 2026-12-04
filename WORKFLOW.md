# YouTube Movie Workflow — Consistent Characters, Every Scene

Goal: one movie, same characters, same backgrounds, same look, from first frame to last. No character changing face, outfit, or age between scenes.

## The 5 skills, and what each one does here

- **character-passport** — locks each character. One frozen paragraph (the passport), a turnaround sheet, 6 expressions, a measured voice line. Pasted word-for-word into every prompt, never paraphrased.
- **varg-consistent-characters** — the scene pipeline. Profile card + empty location card, then every scene is built from those same cards. Stills approved first, then still-to-video.
- **character-consistency** — the fix ladder. Simplest fix first: guideline → closest reference → dataset → pipeline → training. Prompt the delta only, never re-describe the style.
- **model-integration** — the execution layer. Finds which image/video model is actually available, routes by reference-following strength, pins seed/model, saves outputs as local files.
- **media-judge** — QA before upload. Measures every frame, ranks takes by counted defects, checks face/outfit/light drift, YouTube upload simulation, captions, and voice vs script. No score out of 10, just facts + fixes.

## What you send me for each movie

1. Storyboard — scene by scene: what happens, who is in it, dialogue, camera (close-up / wide), how long each scene is.
2. Characters — a photo for each main character, or a full description: name, age, face, hair, height/build, outfit, one big signature detail.
3. Locations / backgrounds — where each scene happens, or a photo/description of the place.
4. Style + format — realistic / cartoon / anime, 16:9 long video or 9:16 Shorts, total length, language/voice, music or no music.

## Step 1 — Lock the cast (nothing moves before you approve)

For each character and hero prop:
- `cast/<name>.md` — premise, passport paragraph, never-change list, voice block.
- `cast/<name>-sheet.png` — turnaround: front, side, back, same scale, plus 3 close-ups.
- `cast/<name>-faces.png` — 6 expressions, written as cause + physical tells, never just adjectives.
- `cast/<name>-voice.wav` — approved voice take, pace measured in words per minute.
- `cast/board.md` — one row per character/prop with sheet, faces, voice, status.

STOP for your approval here. No scenes until the cast board is a yes.

## Step 2 — Lock the locations

One empty location card per place, no people in it:
- `locations/<place>.png` — same walls, light, floor, and props in every scene that uses it.
- Scenes reuse this card. Never describe the location from scratch again.

## Step 3 — Scenes as stills first (cheap)

For each storyboard scene:
- One image, built from: character sheet as Image 1, prop sheet as Image 2, location card as Image 3.
- The prompt only says what changes: framing, pose, gesture, expression.
- Save to `scenes/stills/scene-01.png`, `scene-02.png`, etc.
- You approve the stills. Fix one scene at a time — only that scene regenerates.

## Step 4 — Stills to video

- Each approved still becomes one video clip, with its dialogue written verbatim in the prompt.
- Save to `scenes/video/scene-01.mp4`, etc.
- Trim dead air at the start/end, keep dialogue tight.
- **If Muse cannot generate AI video here** (its video tool is blocked in this country/region, 403): do NOT retry it. Build the film from the stills with local motion (see the Pearl of the Wayfarer take 2), and hand the work to someone who CAN generate AI video using `AI-VIDEO-GUIDE.md` — the full guide, with the exact varg/Kling 4 call, costs, QA checklist, and copy-paste prompts. The movie-specific version lives in the private repo with each movie.

## Step 5 — Judge, rank, fix cheapest first

Run media-judge on the assembled movie with `--platform youtube --one-character` (or the right flags for your cast), plus the script for voice checking.
- Check per frame: same face/hair/body, outfit exactly as on the card, location matches, framing matches the storyboard, captions readable.
- Fix order: trim (free) → regenerate one scene image → regenerate one clip → change the prompt/reference → only then a bigger fix.
- Re-measure after every fix. A fix is not done until the same check stops flagging it.

## Step 6 — Final

- Assembled movie + captions in `final/`.
- QA report in `qa/`.
- Only then upload to YouTube.

## Two movies at once — no merging

See `WORKFLOW-MULTI-MOVIE.md` and `AGENT-RULES.md`. Short version: one folder per movie in the private repo (`movies/<slug>/`), one active movie at a time, work on a branch `movie/<slug>`, one movie per commit (`[<slug>] …`), and run both `tools/continuity_check.py` and `tools/multi_movie_check.py` before every push. The multi-movie check flags any file that references another movie, or uses a character that only exists in another movie.

## Memory — how I remember everything

See `WORKFLOW-MEMORY.md`. Short version: memory lives in the movie folder, not in my head.

- Story Bible (`storyboard/story-bible.md`) — whole movie, scene by scene, S01, S02…
- Frozen cards (`cast/`, `locations/`) — passports word-for-word, never paraphrased.
- Continuity Ledger (`continuity/ledger.md`) — tick box for every character, prop, location, and scene. Updated after every scene.
- Scene Card (`continuity/scene-S01.md`…) — filled **before** each scene, from the files, never from memory. No scene card = no generation.
- Automatic check: `python3 tools/continuity_check.py movies/<movie-name>` — PASS, or a list of exactly what is missing.

## Consistency rules — never break these

1. Same passport, word for word, in every prompt.
2. Never re-describe a face, outfit, or location in a scene prompt — point at the card instead.
3. One change per fix. If a face drifts, fix that scene only.
4. Smallest edit first. Don't re-roll the whole movie for one bad scene.
5. Stills before video. Video costs far more than a still.

## Folder per movie

Copy `template/` to `movies/<movie-name>/`:

```
movies/<movie-name>/
  storyboard/     your storyboard + story-bible.md
  cast/           passports, sheets, faces, voices, board.md
  locations/      empty location cards
  continuity/     ledger.md + scene-S01.md cards + handover.md
  scenes/stills/  approved scene stills
  scenes/video/   clips per scene
  qa/             judge reports, rankings, overrides
  final/          assembled movie + captions
```

## Current setup note

Muse is the main video generator, using Muse's built-in image/video tools. Varg skills are used as the method only — passports, sheets, shot plans, prompts — with APIs skipped. No varg API key, no varg API calls. The passports, sheets, and scene structure stay the same.
