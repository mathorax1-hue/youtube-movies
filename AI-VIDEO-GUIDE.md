# AI Video Guide — for the person or AI who CAN generate AI video

## Why this guide exists

Muse, the main generator in this studio, cannot generate AI video in its
country/region — its video tool returns 403, a lasting restriction, and
retrying will not help. What Muse CAN do is everything around the video:
storyboard, characters, stills, prompts, assembly, music, QA.

This guide is for the person (or AI) who DOES have permission and access to
an AI video provider. Follow it top to bottom and you can generate a film
without hesitation, with no guessing, and with the characters staying the
same in every shot.

Worked example: `The Pearl of the Wayfarer` — its movie-specific guide is
in the private repo at `movies/pearl-of-the-wayfarer/AI-VIDEO-GUIDE.md`,
with copy-paste prompts for all 6 clips in
`movies/pearl-of-the-wayfarer/scenes/prompts/clip-prompts.md`.

**For any movie, not just this one:** use `UNIVERSAL-AI-VIDEO-PROMPTS.md`
— the master file with the full 10-phase sequence, the master rules, and
every copy-paste template. Give that whole file to any AI with the movie
files and it can make the film. Blank templates to start a new movie from:
`template/universal/`.

## 1. What you need

### 1.1 Access — pick ONE route

| Route | What you need | Where |
|---|---|---|
| varg (recommended) | VARG_API_KEY | https://varg.ai/dashboard/api — new accounts get 50 free credits on first sign-in |
| Kling direct / fal | fal API key | https://fal.ai |
| Runway / Luma / Pika / Hailuo / Veo | An account on that service | Their website |

**Keep the key safe.** Never paste a raw key into a chat, a file in this
repo, or an email. On varg, save it to `~/.varg/credentials` (mode 0600)
— see the `varg-ai` skill for the exact command — or use the varg MCP at
https://mcp.varg.ai/mcp instead of a key.

### 1.2 The skills this guide is built on

All of them are vendored in this repo under `skills/` — read them before
you generate, they are the method:

- `character-passport` — passports, turnaround sheets, six expressions,
  props. The passport goes in word for word, every prompt.
- `varg-consistent-characters` — cards, then composites, approval pass,
  then image-to-video, then cloud render and QA.
- `kling-4-prompting` — Kling 4: compose in pixels, animate with Kling.
  Short director's prompt + key frames. The exact varg call.
- `kling-4-keyframe-film` — a whole short film with this method.
- `varg-previz` — plan shots and camera moves first.
- `video-moodboard` — the film's look (light, palette, film stock).
- `media-judge` — judge a finished clip by measuring it, rank takes on
  counted defects. No score out of 10.
- `varg-ai` — models, prices, setup, the varg API and MCP.
- `varg-video-editing` — cut, join, mix and caption with ffmpeg.

### 1.3 Cost — price first, every time

- On varg, run `estimate_cost` with the exact body you will send, and get
  the owner's go-ahead on the number before generating.
- Indicative Kling 4 prices (Oct 2026, check current): 15 s at 720p ≈
  $2.36; 30 s at 1080p ≈ $7.05.
- Plan 2–4 takes per clip. Budget roughly 2x–3x the one-pass price.
- Draft at 720p (or Kling 4 Flash), rerun only the winning take at 1080p.
- Log every take: scene, model, cost, take number (`template/qa/cost-log.csv`).

## 2. The method — do not improvise around it

1. **Passports, word for word.** One paragraph per character and hero prop,
   every visible detail, pasted word for word into every prompt. Never
   paraphrase. Paraphrasing is the #1 cause of face and outfit drift.
2. **Stills first, video second.** Make every important shot as a still
   first (composition, lens, light, grade), get it approved, then animate
   it. A still costs a few credits; a video clip costs ten times more.
   If a still is wrong, fix the still, never the prompt.
3. **One clip = one place, one continuous action.** Say "one continuous
   shot, no cuts" in every prompt. Change places between clips, never
   inside one clip.
4. **Short director's prompt.** One paragraph: what happens, who does it,
   the camera move, the look, "No slow motion, everything moves at real
   speed, motion blur", the duration. The pictures do the work.
5. **Elements need two photos.** A Kling character element needs a frontal
   image PLUS 1–3 more reference images. One photo fails before the job
   starts.
6. **Never ship a raw take.** Generate 2–4 takes per clip, trim the first
   ~1 second (Kling settles in), cut the best moments together.

## 3. Step by step

1. **Check access and balance.** On varg:
   `curl -s -H "Authorization: Bearer $VARG_API_KEY" https://api.varg.ai/v2/billing/balance`
   If `available` is 0, add credits first.
2. **Read the movie.** Story Bible, Character Bible, Continuity Ledger,
   Scene Cards. Open the character sheets and the stills — they are the
   truth, not your memory of them.
3. **Generate ONE clip first, as a test.** 2 takes. Stop. Judge it with
   the checklist in §5 before touching the next clip.
4. **Generate the rest, 2–4 takes each.** Log every take. Name files
   `scene-S0X-take-N.mp4`, never overwrite take 1.
5. **Pick the best take per clip** with the media-judge method: counted
   defects decide, never a feeling. A fresh pair of eyes judges.
6. **Assemble with ffmpeg.** Trim, concat, add music, fade in/out.
   Duration must equal the sum of the clips — check with `ffprobe`.
7. **Final QA.** One frame per clip from the final film, loudness
   -14 LUFS / -1 dBTP, ledger updated. **Do NOT upload to YouTube** —
   upload is a separate, owner-approved step.

## 4. The varg call (Kling 4, reference-to-video)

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
- In the MCP: `call_tool({tool: "video", input: <the body above>})`.
- If it answers `model_not_found`, price `"model": "kling_v4"` with the same
  duration and resolution — the per-second price is the same.
- Other video models on varg: Seedance 2.5 (best faces and lip movement,
  higher price), Veo 3.1, Wan 3. Same stills, same passports, same prompts.

## 5. QA checklist (every clip, before you accept it)

- [ ] Same faces as the sheets, in every frame
- [ ] Outfits match the passports exactly (colour, cut, shoes, props)
- [ ] Same location, no modern parts, no changed set
- [ ] Hero prop matches its passport and never disappears or changes colour
- [ ] Motion is real speed, not slow motion
- [ ] No warped hands, no extra fingers, no warped objects
- [ ] One place, one continuous shot, no cut inside the clip
- [ ] The storyboard action for this clip actually happens
- [ ] First ~1 second trimmed

## 6. If something goes wrong

| What you see | Fix |
|---|---|
| Flat framing, smooth "AI" skin | You prompted it like Seedance (sheet + location + text). Make the shots as stills first. |
| Everything in slow motion | "No slow motion, everything moves at real speed" + "high speed, motion blur". |
| Face changes in a close-up | Add that person's photo as another reference. |
| Element job fails before starting | The element has one image. Add 1–3 more angles. |
| Six fingers, warped object | Fix the still that caused it; keep hands/objects large and clean in the frame. |
| Jump cut inside one clip | One take jumped to another place. Keep one place per take. |
| Head twitches in the first second | Trim it; never use the opening frames. |
| 401 / key invalid | Key revoked or mistyped. Get a new one. Never paste the raw key in chat. |
| 403 / region block | That account/region cannot use that model. Try another model or provider. Do not retry the same call. |
| A clip cannot be made to work after 3 takes | Stop. Tell the owner which clip and what went wrong. Do not burn credits guessing. |

## 7. Rules that do not change

- Passports go in word for word, every prompt, every clip.
- Stills approved first, video second.
- One clip = one place, one continuous action.
- Generate 2–4 takes per clip, keep the best, never ship a raw take.
- Log every take in the cost log.
- Music is AI-generated only. Never downloaded, stock, or copyrighted.
- Never auto-upload to YouTube. The owner approves the final film first.
- Never put a key, a secret, or a password in any file in this repo.
