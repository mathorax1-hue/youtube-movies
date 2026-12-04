# Memory Workflow — How I Remember Everything, Every Scene

Goal: nothing gets forgotten. Not one character, not one prop, not one line of dialogue, not one location detail, not one scene.

## First, what "train" means here

The skills do **not** retrain my brain. They are playbooks + scripts I follow every single time, plus files I must read and write. My memory for a movie lives in the **repo files**, not in my head, and not in this chat — chats get compacted, I forget. Files do not.

So the rule is simple:

> **If it is not written in the movie folder, it does not exist. If it is written there, I must read it before I use it, and update it after I change it.**

## The 4 memory layers — one movie, one set

Copy `template/` to `movies/<movie-name>/`. Every movie has these 4 layers, in this order:

### 1. Story Bible — `storyboard/story-bible.md`
One file, the whole movie in one place:
- Title, format (16:9 or 9:16), total length, language, style / look lock
- Full story, scene by scene, with scene IDs: `S01`, `S02`, `S03`…
- For each scene: who is in it, where, what happens, dialogue word-for-word, camera, length
- The ending, and what must stay true at the end (who is alive, where they are, what they learned)

This is the master. If the storyboard and the Bible disagree, the Bible wins, and the disagreement is written in the ledger.

### 2. Frozen cards — `cast/` + `locations/`
- `cast/<name>.md` — passport paragraph (frozen, word-for-word), never-change list, voice block
- `cast/<name>-sheet.png`, `cast/<name>-faces.png`, `cast/<name>-voice.wav`
- `cast/board.md` — one row per character/prop, with status: locked / needs fix / approved
- `locations/<place>.md` + `locations/<place>.png` — empty location card, no people in it

Never re-describe a face, outfit, or place in a scene prompt. Point at the card. The passport goes in verbatim, never paraphrased — `scripts/prompt.py check` in the character-passport skill proves it.

### 3. Continuity Ledger — `continuity/ledger.md`
One checklist for the whole movie. Updated after **every** scene, no exceptions. Template: `continuity/ledger.md`.

It lists, with a tick box for each:
- Every character: name, passport file, sheet approved? faces approved? voice approved?
- Every hero prop: name, passport file, sheet approved?
- Every location: name, card approved?
- Every scene `S01…`: storyboard done? still done? still approved? video done? video approved? dialogue matches script? captions done?
- Every open question / rejected take: what was wrong, what was tried, what is still open — so I never re-try a failed idea as if it were new

At any moment, the ledger answers: "what is done, what is missing, what is still wrong" — without reading the whole chat.

### 4. Scene Card — `continuity/scene-S01.md`, `scene-S02.md`…
One card per scene, filled **before** I generate that scene, from the files above — never from memory. Template: `continuity/scene-card.md`.

A scene card must contain, copied from the source files:
- Scene ID, storyboard lines, dialogue word-for-word
- Every character in the scene: name + full passport pasted in
- Every prop in the scene: name + passport
- Location: name + location card file
- Look lock: light, palette, film stock (from video-moodboard)
- Camera, framing, length, what changes in this scene — and what must NOT change
- References used: sheet as Image 1, prop as Image 2, location as Image 3
- After generation: file name, take number, QA result, approved? yes/no, why

No scene card = no generation. No exceptions.

## The Recall Ritual — before every scene, every time

I must do this, in order, before I make a still or a clip:

1. **Read the Bible** — `storyboard/story-bible.md`, the scene I am about to make, plus the scene before and after it (so I know what changed).
2. **Read the Ledger** — `continuity/ledger.md`. What is already locked? What is still open for this scene?
3. **Fill the Scene Card** — copy passports, dialogue, location, and look lock from the files, not from memory. If a passport is missing, stop — the scene is blocked, not guessed.
4. **Check the prompt** — run the character-passport `prompt.py check` on the prompt. It must contain every passport word-for-word. If it fails, fix the prompt, not the passport.
5. **Generate the still, then judge it** — media-judge: same face? same outfit? same location? same light? If any answer is no, record it in the scene card and fix that scene only.
6. **Update the Ledger** — tick the box, write the file name, write the take number, write what was rejected and why. Then move to the next scene.

This is how I "remember": I do not trust my memory, I re-read the files, and I write down what I did.

## How each skill helps me remember

| Skill | Memory job |
|---|---|
| character-passport | The frozen passport. One paragraph, pasted word-for-word, never paraphrased. |
| varg-consistent-characters | Scenes are built from the same cards, every time. |
| video-moodboard | The look lock: light, palette, film stock. One look for the whole film. |
| varg-character-design | Category looks, so a type of character does not drift into another type. |
| varg-previz / code-to-video-previz | Shot plan first, so camera and framing do not drift scene to scene. |
| kling-4-keyframe-film / kling-4-prompting | Stills first, then video from the approved still — video never invents a new face. |
| character-consistency | Fix ladder: change only the delta, never re-describe the whole character. |
| model-integration | Pins seed/model, saves outputs as local files with names I can check. |
| media-judge | Drift detector: face, outfit, light, location, per frame, with counted defects. |
| caption-styles | Captions word-for-word from the script, safe zones, same style. |
| find-references / media-download | Real references saved in the folder, so I do not invent them again. |
| varg-ai | Which model was used, so a re-render uses the same model. |
| varg-video-editing / edit-footage-with-code | Final edit list: what was cut, what was kept, loudness, end card — written down, not remembered. |

## The automatic check — `tools/continuity_check.py`

Run it after every scene, and before any final assembly:

```
python3 tools/continuity_check.py movies/<movie-name>
```

It checks, from the files only:
- Every scene in the Bible has a scene card, a still, and (if video is done) a clip
- Every character named in a scene has a passport file in `cast/`
- Every location named in a scene has a card in `locations/`
- Every prompt file contains the passport word-for-word (when prompts are saved)
- The ledger lists every scene and every character, with a status

It prints PASS, or a list of exactly what is missing. A missing item is a blocker, not a guess. Fix the file, re-run, until it passes.

## Handover — when a chat ends or compacts

At the end of a work session, I write a handover note in `continuity/handover.md`:
- What was done today, scene by scene
- What is still open, with scene IDs
- What was rejected, and why
- What the next step is

The next session — me, or you, in a new chat — starts by reading the Bible, the Ledger, and the latest handover. Never by asking "what were we doing?".

## Rules — never break these

1. No scene without a scene card.
2. No prompt without the passport pasted word-for-word.
3. No generation from memory — re-read the files first.
4. Update the ledger after every scene, before the next one.
5. A rejected take is written down, with the reason, so it is never retried as new.
6. If the files disagree, stop and ask — do not guess which one is right.
7. The check script must pass before final assembly.
