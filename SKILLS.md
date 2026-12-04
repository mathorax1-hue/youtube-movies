# Skills used

Install with the `skills` CLI (`npx skills add ...`).

Vendored copies of all 17 skills are also stored in this repo under `skills/`, so a movie can be rebuilt from this repo alone, again and again, without re-downloading them. Re-install from source with the commands below to get updates.

## vargHQ/skills

```
npx skills add vargHQ/skills --skill character-passport --skill varg-consistent-characters --skill media-judge
```

- **character-passport** — locks each character: frozen passport paragraph, turnaround sheet, 6 expressions, measured voice line.
- **varg-consistent-characters** — scene pipeline: profile card + empty location card, scenes built from those cards, stills first, then still-to-video.
- **media-judge** — QA: measures every frame, ranks takes by counted defects, checks face/outfit/light drift, YouTube upload simulation, captions, voice vs script.

## GenielabsOpenSource/style-consistency-ai

```
npx skills add GenielabsOpenSource/style-consistency-ai
```

That repo installs two skills:

- **character-consistency** — fix ladder: simplest fix first, guideline → closest reference → dataset → pipeline → training. Prompt the delta only.
- **model-integration** — execution layer: finds which image/video model is available, routes by reference-following strength, pins seed/model, saves outputs as local files.

## More vargHQ skills — installed 4 Dec 2026

All of these were installed on the user's go-ahead, after the earlier execution-risk warning, and vendored here the same way.

```
npx skills add vargHQ/skills --skill video-moodboard --skill varg-ai --skill varg-character-design --skill varg-previz --skill code-to-video-previz --skill kling-4-keyframe-film --skill kling-4-prompting --skill caption-styles --skill find-references --skill media-download --skill varg-video-editing --skill edit-footage-with-code
```

- **video-moodboard** — locks the whole film look: light, palette, film stock, before characters are made.
- **varg-ai** — sign-in, models, and rendering on varg.
- **varg-character-design** — model sheets for category looks, when a character is made from a type not a photo.
- **varg-previz** — plans shots and camera moves first, so scenes do not drift.
- **code-to-video-previz** — previz rendered from code.
- **kling-4-keyframe-film** — full short-film route on Kling 4: stills first, then 30-second takes.
- **kling-4-prompting** — prompting for Kling 4.
- **caption-styles** — YouTube / Shorts captions, word-by-word, safe zones.
- **find-references** — real references, before generating.
- **media-download** — download reference videos / media.
- **varg-video-editing** — final edit on varg.
- **edit-footage-with-code** — final edit: dead-air removal, captions, loudness, end card.

## Notes

- The first 5 skills were installed on 4 Dec 2026 and verified in Muse's custom skills. The 12 above were installed the same day, on the user's "yes install all of the missing tools" reply.
- The vargHQ skills were flagged medium in the skills.sh audit (Snyk, 1 issue each); the Genielabs skills were low / not flagged.
- No image/video API keys are required for the workflow itself. To use the exact varg pipeline (Nano Banana / Kling on varg), connect varg with a `VARG_API_KEY` or the varg MCP. Without it, generation uses Muse's built-in image/video tools, with the same passports, sheets, and scene structure.
