# Clip prompts — <Title> (copy-paste pack)

Use these exactly. Do NOT paraphrase the passports. Do NOT re-describe the
characters in your own words. The passports go in word for word, every time.

## Files you need

- Character sheets: `cast/<id>-sheet.jpg` (one per character)
- Stills (first frames, approved): `scenes/stills/scene-S01-take-1.jpg` …
- Location: `locations/<place>.jpg`

## Passports (paste word for word)

<Name>:
> <passport, word for word>

<Name>:
> <passport, word for word>

<Hero prop>:
> <prop passport, word for word>

## Look block (paste into every prompt)

> <aspect>, <style>, <location>, <light>, <palette>. <Dialogue / no dialogue>.
> <Sound>. No slow motion, everything moves at real speed, motion blur.

## How to run each clip

- Model: Kling 4 (`kling_v4`), image-to-video, 1080p, <N> seconds, audio on
- First frame: the clip's still
- References: character sheets as `@Image` / element references
- One clip = one place, one continuous action. One continuous shot, no cuts.
- Generate 2–4 takes per clip. Trim the first ~1 second.
- Never ship a raw take.

## S01 — <name> (0–<N>s)

First frame: `scenes/stills/scene-S01-take-1.jpg`

> One continuous shot, no cuts. <What happens, present tense>.
> <PASSPORT 1, word for word> — <what they do in this clip>.
> <PASSPORT 2, word for word> — <what they do in this clip>.
> <Camera move>. <Look block>. <Dialogue in quotes, if any>.
> No slow motion, everything moves at real speed, motion blur. <N> seconds.

## S02 — <name>

First frame: `scenes/stills/scene-S02-take-1.jpg`

> <same shape as S01>

## What good looks like (per clip — check before you accept a take)

- S01: <the action that must visibly happen>
- S02: <...>

## Reject and regenerate if you see

- Face changes, hair changes, coat colour changes, prop missing
- Six fingers, warped hands, warped objects
- Slow motion
- A cut to a different place inside one clip
- The hero prop turning another colour or disappearing
- The location changing (different set, modern parts)
