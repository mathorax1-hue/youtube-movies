# Universal AI Video Prompts — the master file for ANY movie

## Give this whole file to any AI (or any person) and they can make the film

**How to use this file:** paste this entire file into the AI you want to
generate the video, together with your storyboard and character photos.
That AI does not need to ask you anything else to start — everything it
must obey, in order, is in here. If a step says STOP, it stops and shows
you the work before going on.

**What this file is:** the full sequence for making a consistent-character
AI video, for any project and any movie, built from the skills in this repo
(`video-moodboard`, `character-passport`, `varg-consistent-characters`,
`varg-previz`, `kling-4-prompting`, `kling-4-keyframe-film`, `varg-ai`,
`media-judge`, `varg-video-editing`). No step is skipped. No character is
re-described. No bible, scene, or prompt is invented on the fly.

**What it is not:** it does not generate video by itself. The AI using it
still needs access to a video provider (varg / Kling / Runway / Veo / Luma /
Pika / Hailuo — see §2). If that AI cannot generate video, it must say so
plainly and build the film from stills instead — it must never pretend a
slideshow is AI video.

---

## 0. The master rules — these never change, in any movie

Read these first. Breaking one of them is a mistake, not a style choice.

1. **Passports go in word for word, every prompt, every clip.** Never
   paraphrase a passport, never re-describe a character, never shorten it.
   Paraphrasing is the #1 cause of face and outfit drift.
2. **The files are the truth, not your memory.** Story Bible, Character
   Bible, cast sheets, location cards, Continuity Ledger, Scene Cards.
   Before every scene, read the files. Never generate from memory.
3. **Stills first, video second.** Every important shot is made as a still,
   approved, then animated. A still costs a few credits; a video clip costs
   ten times more. If a still is wrong, fix the still, never the prompt.
4. **One clip = one place, one continuous action.** Say "one continuous
   shot, no cuts" in every video prompt. Change places between clips,
   never inside one clip.
5. **One take is not the film.** Generate 2–4 takes per clip, trim the
   first ~1 second, keep the best seconds, never ship a raw take.
6. **No guessing on held questions.** If a face, a line, a key, or a fact
   is not settled by the files or an official source, mark it `needs owner`
   and stop — do not invent it.
7. **Never change a locked thing.** A frozen passport, sheet, location
   card, or look block is frozen. If it must change, the owner approves
   the change and every file that mentions it is updated in the same push.
8. **Log everything.** Every take: scene, model, cost, take number.
   Every rejection: what was wrong, what was tried.
9. **Music is AI-generated only.** Never downloaded, stock, or copyrighted
   music. Loudness: -14 LUFS integrated, -1 dBTP true peak.
10. **Never auto-upload.** Uploading to YouTube (or anywhere public) is a
    separate, owner-approved step. Making the film is not permission to
    publish it.
11. **Never put a key, a secret, or a password in any file, prompt, or
    chat message.** Keys live in secure storage only.
12. **If a clip cannot be made to work after 3 takes, stop.** Tell the
    owner which clip and what went wrong. Do not burn credits guessing.
13. **Nothing is ever deleted, nothing goes to waste.** Every take lands
    in `takes/` first. The winner moves to `approved/` (exactly one per
    scene). Every loser moves to `rejected/` with its reason written in
    `scenes/video/CLIPS-MANIFEST.md` — never deleted, never retried as if
    it were new. The same for stills and audio. The finished film lives in
    `final/approved/` (exactly one file); superseded finals move to
    `final/rejected/` with their reason. If you cannot find a clip, look
    in the Manifest first — it lists every clip, where it is, and why.

---

## 1. The full sequence — 10 phases, in order, no skipping

| Phase | What you do | Output files | STOP gate |
|---|---|---|---|
| 1. Brief | Read the storyboard/script. Write the one-page brief: title, length, format, language, story in 3 sentences, ending. | `storyboard/story-bible.md` | Owner approves the brief |
| 2. Look | Moodboard: 3–5 reference frames (one job each), light (source, direction, hardness, Kelvin), palette (3–5 hex from a reference, never invented), lens (mm), film stock, texture, sound. Every line must be checkable: a number or a named thing, never "cinematic". | `storyboard/moodboard.md` | Owner approves the look |
| 3. Story & beats | 3–6 beats, one sentence each (setup, turn, action, payoff, button). Map beats to seconds. Hook in the first 2–3 s. | `storyboard/story-bible.md` §Beats | Beats match the storyboard |
| 4. Audio lock | If there is voice, dialogue, or a song: write the lines with pauses and breaths, audition 2–3 voices on the hardest line, lock the track and the beat timestamps BEFORE any picture. A changed line after the lock re-times everything. Silent film: skip, and say so. | `scenes/audio/beats.json`, voice takes | Owner picks the voice |
| 5. Cast & props | One passport per character and hero prop (see §4). Turnaround sheet per character (front, side, back, same scale, one ground line, empty hands) + 3 close-ups. Six expressions per character, written as cause + physical tells, never adjectives. Voice line per speaking character, measured in words per minute. | `cast/<id>.md`, `cast/<id>-sheet.jpg`, `cast/<id>-faces.jpg`, `cast/board.md` | **STOP — owner approves the cast board** |
| 6. Locations | One master plate per location, NO people. Empty rooms, same walls, light and floor in every shot. Close-ups are made from the master plate, never from text. | `locations/<place>.md`, `locations/<place>.jpg` | Owner approves the plates |
| 7. Scene cards | One Scene Card per scene, filled from the files, not from memory: scene id, time, place, who is in it, what happens, camera (size, height, angle, lens, move), dialogue verbatim, what must NOT change. | `continuity/scene-card-S01.md` … | No scene without a Scene Card |
| 8. Stills | One still per shot, built from the sheets (character sheet = Image 1, prop sheet = Image 2, location = Image 3). Check hands, faces, objects against the sheets. Fix the still, not the prompt. | `scenes/stills/scene-S01-take-1.jpg` … | **STOP — owner approves the stills** |
| 9. Video | Animate each approved still (see §6). 2–4 takes per clip. Trim, judge, rank, keep the best. | `scenes/video/scene-S01-take-N.mp4` … | Best take per clip chosen |
| 10. Judge & final | Media-judge the assembled film, fix cheapest first (trim → regenerate one still → regenerate one clip → change prompt), re-measure after every fix. Assemble, add music, check loudness, update the Ledger, hand over. | `final/<movie>-final.mp4`, `continuity/ledger.md` | Owner approves the final film |

**Spend nothing before Phase 9** except cheap voice auditions, the music
bed, and cheap anchor stills — each estimated and approved first. Phases
1–3, 6 and 7 are free, and the director's notes cost least there.

**Small projects (1–3 shots):** skip the 3D previz. Do the moodboard,
the audio lock if there is a line, the anchors, then image-to-video.
**Big projects (many shots, many places, geography that matters):** do the
full previz — grey-box sets, auto cameras from the storyboard, approve
each shot, export the camera plan — before any paid generation.

---

## 2. Access — what the generating AI needs

Pick ONE route. You need only one.

| Route | What you need | Where to get it |
|---|---|---|
| varg (recommended) | VARG_API_KEY | https://varg.ai/dashboard/api — new accounts get 50 free credits on first sign-in |
| Kling direct / fal | fal API key | https://fal.ai |
| Runway / Luma / Pika / Hailuo / Veo | An account on that service | Their website |

Check before you spend:
```bash
curl -s -H "Authorization: Bearer $VARG_API_KEY" https://api.varg.ai/v2/billing/balance
```
`available: 0` means add credits first. Always price first with
`estimate_cost` (same body you will send) and get the owner's go-ahead.
Indicative Kling 4 prices (Oct 2026, check current): 15 s at 720p ≈ $2.36;
30 s at 1080p ≈ $7.05. Plan 2–4 takes per clip — budget 2x–3x the
one-pass price. Draft at 720p (or Kling 4 Flash), rerun only the winning
take at 1080p.

**If the video tool returns 403 (country/region block):** that account
cannot use that model. Do NOT retry it. Try another model (Seedance 2.5,
Veo 3.1, Wan 3) or another provider. If none works, say so plainly and
build the film from the stills with local motion — never pretend a
slideshow is AI video.

---

## 3. Folder structure — every movie, same shape

```
movies/<movie-slug>/
  README.md                 movie readme (title, format, status)
  storyboard/
    story-bible.md          the story, beats, look lock, ending
    moodboard.md            look: refs, light, palette, lens, stock
    storyboard.pdf          the supplied storyboard (if any)
  cast/
    <id>.md                 passport + voice + never-change list
    <id>-sheet.jpg          approved turnaround sheet
    <id>-faces.jpg          six-expression sheet
    board.md                cast at a glance, approval status
  locations/
    <place>.md              location card
    <place>.jpg             approved master plate, no people
  continuity/
    ledger.md               the truth: what is done, what is missing
    scene-card-S01.md       one per scene, filled before the scene
    handover.md             so a new person/AI can take over
  scenes/
    stills/
      approved/             approved stills (one per scene)
      takes/                new stills land here first
      rejected/             rejected stills + reason (in ledger)
    video/
      approved/             approved clips (one per scene)
      takes/                new takes land here first
      rejected/             rejected takes + reasons (in Manifest)
      archive/              silent assemblies, concat lists, bookkeeping
      CLIPS-MANIFEST.md     every clip: where it is, approved/rejected, why
    prompts/clip-prompts.md  copy-paste prompts, one per clip
    audio/
      approved/             approved music / voice tracks
      takes/                new audio takes land here first
      rejected/             rejected audio + reason
      beats.json            locked audio timings (if any)
  qa/
    cost-log.csv            one row per take: scene, model, cost, take
    audio-check.md          loudness pass/fail
    frame grabs             one frame per clip from the final film
  final/
    approved/               the current finished film (one file)
    rejected/               superseded finished films, kept, with reason
    archive/                old finals, kept
```

Blank copy of this exact structure: `template/universal/` in the public
repo — copy that folder to start a new movie, and every file already has
its place.

One folder per movie. One active movie at a time. One movie per commit,
commit message starting `[<slug>]`. Shared skills/tools/template are never
edited during a movie. A deliberately shared character needs the owner's
yes, recorded in both movies' ledgers.

---

## 4. Copy-paste templates

Fill every `<...>` before use. Delete nothing from a filled template
without the owner's yes.

### 4.1 Project brief (Phase 1)

```markdown
# <Title> — Story Bible
- Slug: <movie-slug>
- Format: <16:9 / 9:16>, <photorealistic / cartoon / anime>
- Total length: <N> seconds, <M> clips of <N> seconds each
- Dialogue: <none / lines listed in beats.json>
- Language / voice: <language>
- Location(s): <place 1>, <place 2>
- Look lock: <light, palette, lens, film stock — from moodboard.md>
## Story
<3 sentences: who, what happens, how it ends>
## Beats
- B1 <0–10s>: <one sentence>
- B2 <10–20s>: <one sentence>
## Ending — must stay true
<the last shot, in one sentence. Nothing in the film may contradict it.>
```

### 4.2 Character passport (Phase 5 — paste word for word, every prompt)

One paragraph, fixed order: who (name, age as a number, origin, job) →
height, build, posture → face top to bottom → skin → hair → clothes outer
to inner, top to bottom, each with colour, material and one sign of wear →
hands. Only what a camera sees. No value words ("beautiful", "perfect",
"stunning", "cinematic"). No celebrity or living actor's name. Under ~900
characters. Side and size for every mark (models mirror sides).

```markdown
# <Name>
- Role: <job>, <age>
- File: cast/<id>-sheet.jpg
```passport
<Name>, <age>, <job>. <height, build, posture>. <Face top to bottom>.
<Skin>. <Hair>. <Clothes outer to inner, top to bottom, colour, material, wear>.
<Hands>.
```
Never change: <the 5–8 details that must survive every shot, as a list>
```

**Six expressions** — pick six moments the film needs. Each one is a
cause in the film + physical tells (brows, lids, mouth, jaw, head,
breath), never an adjective. Default set: listening (rest face), real
laugh, anger held in, worry, startle, contempt.

**Voice line** (speaking characters only) — pace in words per minute +
where the pauses go, pitch and texture, accent (region, class, first
language), one verbal habit, default emotion. Generate a test line, measure
the pace, fix the instruction (not the target) until it passes.

### 4.3 Hero prop passport (Phase 5)

```markdown
# <Prop>
```passport
<What it is, materials and finish, size, wear and where it comes from, never-change>
```
```motion
<Weight, how it moves, what it sounds like>
```
Sheet: five views on the same backdrop, no hands, one close-up of the
wear. Attach the prop sheet as Image 2 in every shot where the prop must
read — without it, small wear details come out right 0 times out of 22
in the skill's test.
```

### 4.4 Location card (Phase 6)

```markdown
# <Place>
- Master plate: locations/<place>.jpg (NO people in it)
- Walls / floor / light / key props: <list>
- Time of day and weather: <...>
Never change: <the 5 details that define this place>
```

### 4.5 Scene Card (Phase 7 — one per scene, BEFORE the scene)

```markdown
# Scene S<NN> — <name> (<start>–<end>s)
- Place: <location card>
- Who is in it: <cast ids, with passports attached>
- What happens: <one paragraph, present tense, what changes>
- Camera: <size, height, angle, lens mm, move — e.g. slow push-in>
- Dialogue (verbatim): "<line>" / none
- What must NOT change: <faces, outfits, prop, place details>
- Still: <file> — approved? yes / no
- Video: <file, take N> — approved? yes / no
```

### 4.6 Still prompt (Phase 8)

```
<Aspect> film still, <angle>, <lens and distortion>.
Use the <N> reference images: Image 1 is <person> to match exactly:
<face, hair, clothes, shoes>. Image 2 is <person> to match exactly: <…>.
Image 3 is a reference only for <the prop> (do NOT show <what to leave out>).
Image 4 is a reference only for color grade, <film stock> tone, grain and
motion blur; do not include its people.

Scene: <who is where doing what, in the present tense, mid-motion, with
blur on what moves>. <Background people, blurred, at the frame edges>.
<Light>. <Film look> like Image 4: <highlight colour>, <shadow colour>,
deep blacks, coarse grain, motion blur.
Avoid text overlays, clean digital look, <wrong props>, <wrong time of day>.
```

### 4.7 Video prompt (Phase 9 — Kling 4, image-to-video)

```
One continuous shot, no cuts. <What happens, present tense, who does what>.
<PASSPORT 1, word for word> — <what they do in this clip>.
<PASSPORT 2, word for word> — <what they do in this clip>.
<Camera move: slow push-in / pan / pull-back>. <Look block from moodboard.md>.
<Dialogue in quotes after "says", if any — one or two short lines per take>.
No slow motion, everything moves at real speed, motion blur. <N> seconds.
```

Rules that showed up in every good take:
- Name the lens and the grade in the prompt as well as in the frames.
- Put spoken lines in double quotes after "says".
- Ask for motion blur in the stills and the prompt — it hides AI smoothness.
- Give a start and an end state (the opening frame and the closing frame).
- Name the move instead of describing it ("tail whip", not "he kicks the
  bike so it spins").
- Ask for a camera EVENT, not an angle ("the camera shakes and falls to
  the ground", not "Dutch angle").

### 4.8 Music prompt (Phase 10)

```
AI-generated <mood> music, <instruments>, <tempo> BPM, <length> seconds,
no vocals, no copyrighted melody. Loudness -14 LUFS integrated, -1 dBTP
true peak. No downloaded or stock music.
```

---

## 5. The varg / Kling 4 call (copy-paste, fill the URLs)

Upload the stills and sheets first (`POST /v2/files`), then:

```bash
curl -s -X POST https://api.varg.ai/v2/tools/video/call \
  -H "Authorization: Bearer $VARG_API_KEY" -H "Content-Type: application/json" -d '{
  "model": "fal:fal-ai/kling-video/v4/reference-to-video",
  "files": [{"url": "FRAME_1"}, {"url": "FRAME_2"}, {"url": "FRAME_3"}],
  "aspect_ratio": "16:9", "resolution": "1080p", "duration": 10, "audio": true,
  "provider_options": {"fal": {"multi_prompt": [
    {"prompt": "…shot 1, uses @Image1…", "duration": 10}
  ]}}
}'
```

- `files` become `@Image1…` in order. Image 1 is the first frame.
- One or two images → image-to-video (image 1 = start frame, image 2 =
  end frame). Three or more → reference-to-video; pin the reference route
  by its key, as above.
- Exact frames at exact times: `fal:fal-ai/kling-video/v4/keyframes-to-video`
  with `provider_options.fal.keyframes` (2–10 frames, prompt ≤ 2,500 chars).
- Elements and voices: `provider_options.fal.elements` =
  `[{"frontal_image_url": "…", "reference_image_urls": ["…"], "voice_id": "…"}]`,
  then write `@Element1` in the prompt. An element needs at least two
  images — a frontal plus 1–3 more angles.
- In the MCP: `call_tool({tool: "video", input: <the body above>})`.
- If it answers `model_not_found`, price `"model": "kling_v4"` with the
  same duration and resolution — the per-second price is the same.
- Other video models on varg: Seedance 2.5 (best faces and lip movement,
  higher price), Veo 3.1, Wan 3. Same stills, same passports, same prompts.

---

## 6. QA — measure, don't grade (Phase 10)

A judgment is a time, a number and a picture. "Looks great" and "8/10"
are not findings.

### 6.1 Visual QA — extract frames and READ them

```bash
ffmpeg -v error -ss <t> -i final.mp4 -frames:v 1 -vf scale=360:-1 check-s1.png -y
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 final.mp4
```

Check per frame: identity (same face/hair/body as the cards), outfit
drift, location drift, framing matches the Scene Card, both actors present
when required, no warped hands or objects, captions readable and not
overlapping faces. Duration must equal the sum of the clip durations.

If you have the media-judge skill, run it — it reads every frame and
writes facts with timestamps:
```bash
uv run scripts/judge.py video film.mp4 --out runs/film \
  --one-character --platform youtube --size 1920x1080
```
Read `runs/film/report.md`. Counted defects decide the ranking, never a
feeling. A fresh pair of eyes judges — if you made the clip, do not judge
it alone; write `self-judged` on the verdict if no one else looked.

### 6.2 Audio QA

```bash
ffmpeg -i scene.mp4 -af "silencedetect=noise=-35dB:d=0.35" -f null - 2>&1 | grep silence_
```
Silence at the start = dead air (raise `cutFrom`); silence at the end =
line finished early (lower `cutTo`); silence in the middle = possible
stutter. Transcribe the final mix and diff it against the script.

### 6.3 Fix order — cheapest first

Trim (free) → regenerate one scene image → regenerate one clip → change
the prompt/reference → only then a bigger fix. Re-measure after every fix.
A fix is not done until the same check stops flagging it.

### 6.4 Per-clip acceptance checklist (use on EVERY clip)

- [ ] Same faces as the sheets, in every frame
- [ ] Outfits match the passports exactly (colour, cut, shoes, props)
- [ ] Same location, no modern parts, no changed set
- [ ] Hero prop matches its passport and never disappears or changes colour
- [ ] Motion is real speed, not slow motion
- [ ] No warped hands, no extra fingers, no warped objects
- [ ] One place, one continuous shot, no cut inside the clip
- [ ] The storyboard action for this clip actually happens
- [ ] First ~1 second trimmed (Kling settles in)
- [ ] Dialogue (if any) matches the script word for word

---

## 7. Failure → fix

| What you see | Fix |
|---|---|
| Flat framing, smooth "AI" skin and light | You prompted it like Seedance (sheet + location + text). Make the shots as stills first. |
| Everything in slow motion | "No slow motion, everything moves at real speed" + "high speed, motion blur". |
| Face changes in a close-up | Add a clear photo of that person as another reference (or an element). |
| Element job fails before starting | The element has one image. Add 1–3 more angles. |
| Six fingers, warped bike/board/wheel | Fix the still that caused it; keep hands and objects large and clean in the frames. |
| Weird background crowd | Expected in long takes. Cut around it, or keep crowds blurred at the frame edges. |
| Wrong lens on an invented shot | Name the lens in the prompt for that shot. |
| A jump cut that looks like a bad splice | One take jumped to another place. Keep one place per take; make the new place its own clip. |
| Head twitches in the first second | Trim it; never use the opening frames. |
| Dialogue as reported speech, not spoken | Put the line in double quotes after "says". |
| A camera angle instead of a camera event | Ask for the event ("the camera falls to the ground"). |
| 401 / key invalid | Key revoked or mistyped. Get a new one. Never paste the raw key in chat. |
| 403 / region block | That account/region cannot use that model. Try another model or provider. Do not retry the same call. |
| A clip cannot be made to work after 3 takes | Stop. Tell the owner which clip and what went wrong. Do not burn credits guessing. |

---

## 8. Continuity across the whole project

- **Memory lives in repo files, not in chat.** Story Bible, frozen cast
  and location cards, Continuity Ledger updated after every scene, Scene
  Card filled before every scene from the files, not from memory.
- **No scene without a Scene Card.** The prompt must contain the passport
  word for word. The checks must pass before final.
- **Ledger after every scene:** what is done, what is missing, which take
  won, what was rejected and why, total cost so far.
- **Handover:** after the film, write `continuity/handover.md` so a new
  person or AI can take over with no chat memory: where the files are,
  what is locked, what is open, what went wrong and what fixed it.
- **One movie per folder, one active movie at a time, one movie per
  commit.** A shared character needs the owner's yes in both ledgers.

---

## 9. The master prompt — give this to any AI with the movie files

Copy this, fill the `<...>` parts, paste it with this whole file:

```
You are making the film "<Title>" from the files in movies/<slug>/.
Read UNIVERSAL-AI-VIDEO-PROMPTS.md in full and follow it in order — do not
skip a phase, do not paraphrase a passport, do not invent anything the
files do not say. The Story Bible, Character Bible, cast sheets, location
cards, Continuity Ledger and Scene Cards are the truth; your memory is not.
Make the stills first and STOP for approval. Then animate each approved
still, 2–4 takes per clip, judge them with the checklist in §6, keep the
best take per clip, assemble the film, check loudness (-14 LUFS / -1 dBTP),
update the Ledger, and hand over the final film. Never auto-upload. Never
put a key in a file or a chat message. If a clip fails 3 takes, stop and
tell me which clip and what went wrong.
```

---

## Sources (the skills this file is built from)

`video-moodboard`, `character-passport`, `varg-consistent-characters`,
`varg-previz`, `kling-4-prompting`, `kling-4-keyframe-film`, `varg-ai`,
`media-judge`, `varg-video-editing`, `character-consistency`,
`model-integration` — all vendored in this repo under `skills/`. Read the
skill before you improvise; the skill is the method.
