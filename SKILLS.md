# Skills used

Install with the `skills` CLI (`npx skills add ...`).

Vendored copies of all 5 skills are also stored in this repo under `skills/`, so a movie can be rebuilt from this repo alone, again and again, without re-downloading them. Re-install from source with the commands below to get updates.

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

## Notes

- The skills above were installed on 4 Dec 2026 and verified in Muse's custom skills.
- The vargHQ skills were flagged medium in the skills.sh audit (Snyk, 1 issue each); the Genielabs skills were low / not flagged.
- No image/video API keys are required for the workflow itself. To use the exact varg pipeline (Nano Banana / Kling on varg), connect varg with a `VARG_API_KEY` or the varg MCP. Without it, generation uses Muse's built-in image/video tools, with the same passports, sheets, and scene structure.
