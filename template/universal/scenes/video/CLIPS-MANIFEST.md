# Clips Manifest — <Title>

One line per clip. This file is the truth about what is approved, what was
rejected and why, and what is still open. Nothing is deleted — a rejected
take is MOVED to `rejected/` with its reason, never deleted, never retried
as a new take.

## Rules

- `takes/` — every new take lands here first, named `scene-S<NN>-take-<N>.mp4`
- `approved/` — exactly ONE take per scene. Only the owner (or the QA
  checklist) moves a take here.
- `rejected/` — every rejected take, with its reason in the table below.
  Do NOT regenerate a rejected take as if it were new.
- `archive/` — intermediate assemblies, concat lists, bookkeeping files.
- `final/approved/` — the current finished film, exactly one file.
- `final/rejected/` — superseded finished films, kept, with reason.

## Stills

| Scene | Approved still | Status |
|---|---|---|
| S01 <name> | `scenes/stills/approved/scene-S01-take-1.jpg` | approved / open |
| S02 <name> | `scenes/stills/approved/scene-S02-take-1.jpg` | approved / open |

## Video clips

| Scene | Approved take | Rejected takes + reason |
|---|---|---|
| S01 <name> | `scenes/video/approved/scene-S01-take-<N>.mp4` | take-<N> — <reason> |
| S02 <name> | `scenes/video/approved/scene-S02-take-<N>.mp4` | take-<N> — <reason> |

## Audio

| Track | Approved file | Status |
|---|---|---|
| <music / voice> | `scenes/audio/approved/<file>` | approved / open |

## Final film

| File | Status |
|---|---|
| `final/approved/<movie>-final.mp4` | **current final** — <length>, <size> |
| `final/rejected/<movie>-final-take<N>.mp4` | rejected — <reason> |

## Directory map (where everything lives)

```
movies/<movie-slug>/
  README.md, character-bible.md
  storyboard/         story-bible.md, moodboard.md (story + look)
  cast/               <id>.md, <id>-sheet.jpg, board.md
  locations/          <place>.jpg (master plate, no people)
  continuity/         ledger.md, scene-card-S01.md …, handover.md
  scenes/
    stills/
      approved/       the approved stills (one per scene)
      takes/          new stills land here first
      rejected/       rejected stills + reason (in ledger)
    video/
      approved/       the approved clips (one per scene)
      takes/          new takes land here first
      rejected/       rejected takes + reasons (in this file)
      archive/        silent assemblies, concat lists, bookkeeping
      CLIPS-MANIFEST.md   this file
    prompts/          clip-prompts.md (copy-paste prompts)
    audio/
      approved/       approved music / voice tracks
      takes/          new audio takes land here first
      rejected/       rejected audio + reason
  qa/                 cost-log.csv, audio-check.md, frame grabs
  final/
    approved/         the current finished film (one file)
    rejected/         superseded finished films, kept
    archive/          old finals, kept
  AI-VIDEO-GUIDE.md   guide for anyone who CAN generate AI video
```

## Open

- <what is still open, per scene>
