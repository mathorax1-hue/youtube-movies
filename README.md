# youtube-movies

Public YouTube movie studio: workflow, skills, storyboard templates, and Actions that build consistent-character movies.

No private data or generated videos here. Generated videos, character sheets, storyboards, and private movie data live in the private repo: `youtube-movies-private`.

## New here? Start here

**If Muse is not available, or you are new to this project, read [START-HERE.md](START-HERE.md) first, then [ONBOARDING.md](ONBOARDING.md).** They tell you, in order, how to set up, learn the skills, learn one movie, and do the same work — without forgetting anything. Every character, storyboard, ledger, and check is stored in the repos, so a new person can train themself from the files alone.

## How it works

See [WORKFLOW.md](WORKFLOW.md) for the full workflow:

1. Lock the cast — one frozen passport per character, turnaround sheet, 6 expressions, measured voice.
2. Lock the locations — one empty location card per place.
3. Scenes as stills first, approved, then stills to video.
4. Judge, rank, fix cheapest first — with media-judge, for YouTube.
5. Final assembly, only then upload to YouTube.

## Skills

See [SKILLS.md](SKILLS.md) for the 5 skills used and how to install them.

## Layout

```
START-HERE.md     read this first if Muse is not available
ONBOARDING.md     train yourself, step by step
WORKFLOW.md
WORKFLOW-MEMORY.md
WORKFLOW-MULTI-MOVIE.md
AGENT-RULES.md
SKILLS.md
skills/           vendored copies of all 17 skills used, so they can be reused again and again, directly from this repo
  character-passport/
  character-consistency/
  media-judge/
  model-integration/
  varg-consistent-characters/
tools/
  TOOLS.md        tools checked, versions, and what is still missing
  setup.sh        re-checks all tools on a new machine
  requirements.txt
  NEEDS.md        skills and tools not yet installed
template/
  character-bible.md  every character + prop in one file
  movie-readme.md     one-page summary of a movie
  cast/           passports, sheets, faces, voices, board.md
  locations/      empty location cards
  storyboard/     storyboard + story-bible.md
  continuity/     ledger.md + scene cards + handover.md
  scenes/stills/  approved scene stills
  scenes/video/   clips per scene
  qa/             judge reports, rankings, overrides
  final/          assembled movie + captions
.github/workflows/
  validate.yml    public Actions check: structure + no private files
  movie-validate.yml  reusable workflow, called by the private repo
```

Copy `template/` to `movies/<movie-name>/` in the private repo for each new movie.

## Actions

`.github/workflows/validate.yml` runs on push and pull requests. It only checks structure — that WORKFLOW.md and SKILLS.md exist, and that no video, audio, or private-data files were accidentally pushed here. It generates nothing and needs no secrets or API keys.
