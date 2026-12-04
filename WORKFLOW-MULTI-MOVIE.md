# Multi-Movie Workflow — 1 or 2 Movies, No Merging, No Mistakes

Goal: two movies in the same repos, completely separate. No character from Movie A ever appears in Movie B, no scene, no dialogue, no file, no commit mixes them.

## The one rule

> **One movie = one folder, one ledger, one story bible, one branch of work at a time. Nothing is shared between movies unless it is in `template/`, `skills/`, or `tools/` — and those are never edited while working on a movie.**

## Folder layout

Public repo — shared, no movie data:
```
youtube-movies/
  skills/           17 skills, shared, read-only during a movie
  tools/            scripts, shared, read-only during a movie
  template/         empty movie template, copied — never edited for one movie
  WORKFLOW.md
  WORKFLOW-MEMORY.md
  WORKFLOW-MULTI-MOVIE.md   this file
  AGENT-RULES.md            rules every agent must follow
```

Private repo — movie data, one folder per movie:
```
youtube-movies-private/
  movies/
    <movie-slug>/          e.g. lion-king-short, space-rescue
      storyboard/story-bible.md
      cast/
      locations/
      continuity/ledger.md
      continuity/scene-S01.md …
      scenes/stills/
      scenes/video/
      qa/
      final/
    <other-movie-slug>/
      … same structure, completely separate …
  movies/README.md         list of movies, which one is active
```

A movie slug is short, lowercase, hyphens only, e.g. `lion-king-short`. It is used everywhere: folder name, scene IDs, file names, commit messages.

## Scene and character IDs are namespaced

Inside one movie, scenes are `S01`, `S02`… — but in any shared list, commit, or check, they are always written as `<slug>-S01`, e.g. `lion-king-short-S01`.

Characters are the same: a character file is `movies/<slug>/cast/ana.md`, never just `ana.md` in a shared place. If two movies both have a character called Ana, they are two different Anas, in two different folders, with two different passports. Never copy a passport from one movie to another — write a new one, or write in the ledger that it is deliberately the same character in a shared universe, with the owner's yes.

## Working on one movie at a time

Even if there are 2 movies, I work on **one active movie at a time**.

1. **Start:** read `movies/README.md`, find the active movie, write its slug down. Read that movie's Story Bible + Ledger + latest handover. Do not read the other movie's files for this work.
2. **Work:** all reads and writes stay inside `movies/<active-slug>/`. If I need a skill or a tool, I read it from the public repo — I do not copy movie files into `skills/` or `tools/`.
3. **Finish / switch:** update the active movie's Ledger + Handover, run the checks for that movie only, commit with `[<slug>]` in the message, then switch. Switching means: close the old movie's handover, open the new movie's Bible + Ledger fresh. Never carry a character, a line, or a prompt from the last movie into the next one without writing it down as a deliberate, approved reuse.

## Branches — one movie, one branch, in the private repo

Work in progress lives on a branch named `movie/<slug>`, e.g. `movie/lion-king-short`. `main` is only for approved, checked work.

- Start a movie: create `movie/<slug>` from `main`, copy `template/` to `movies/<slug>/`.
- Work, commit, push — commit messages start with `[<slug>]`, e.g. `[lion-king-short] S01 still approved`.
- Never commit two movies in one commit. Never push a branch for Movie A with Movie B files in it.
- Merge to `main` only after: continuity check passes, multi-movie check passes, and the owner approves the cast / stills.

The public repo does not use movie branches — it has no movie data. Its `main` is for skills, tools, templates, and workflows only.

## The checks — run before every push

For the active movie only:
```
python3 tools/continuity_check.py movies/<slug>
python3 tools/multi_movie_check.py movies/
```

`multi_movie_check.py` checks, from the files only:
- Every movie folder has its own Bible, Ledger, cast, locations — no missing folder
- No movie slug is duplicated, no two movies share a folder
- No file in Movie A references `movies/<other-slug>/`, or a character/prop/location file from another movie
- No scene card in Movie A names a character that only exists in Movie B
- No commit / ledger lists a scene ID without its movie slug in a shared list

Both checks must pass. A FAIL is a blocker, not a guess. Fix the file, re-run, until both pass.

## What is shared, and what is never shared

Shared (public repo, read-only during a movie):
- Skills, tools, templates, workflows, AGENT-RULES.md

Never shared between movies:
- Story Bible, storyboard, dialogue, captions
- Cast passports, sheets, faces, voices
- Location cards
- Stills, clips, QA reports, final movie
- Ledger, scene cards, handover notes

If something *should* be shared — same character in a sequel, same location — that is a deliberate decision, written in both movies' ledgers, with the owner's yes. Otherwise it is a mistake, and the check will flag it.

## If a mistake happens

1. Stop. Do not generate more.
2. Write it in the affected movie's Ledger under "Mistakes": what was mixed, which files, which scenes.
3. Fix only the affected movie's files. Do not touch the other movie to "fix" it.
4. Re-run both checks. Only continue when both pass.
