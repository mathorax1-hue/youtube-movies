# START HERE — If Muse Is Not Available

Read this file first. It tells you, in order, everything you need to do the same work Muse does, on the same projects, without forgetting anything.

You do not need to ask Muse. You do not need to know the whole history. Follow the steps below, in order.

## In 30 seconds

- **Public repo** `youtube-movies` — the shared studio: skills, tools, templates, workflows. No movie data here. https://github.com/mathorax1-hue/youtube-movies
- **Private repo** `youtube-movies-private` — the vault: every movie, its storyboard, characters, stills, clips, QA, final movie. https://github.com/mathorax1-hue/youtube-movies-private
- **One movie = one folder** in the private repo: `movies/<movie-slug>/`
- **Memory lives in files, not in anyone's head.** If it is not written in the movie folder, it does not exist.

## Read in this order (about 30 minutes)

1. This file — you are reading it.
2. `README.md` — what the two repos are, and the folder map.
3. `WORKFLOW.md` — how a movie is made, Step 1 to Step 6.
4. `UNIVERSAL-AI-VIDEO-PROMPTS.md` — the master file for ANY movie: the full 10-phase sequence, the master rules, and every copy-paste template (brief, passport, prop, location, Scene Card, still prompt, video prompt, music prompt). Give this whole file to any AI and it can make the film. Blank templates to start a new movie from: `template/universal/`.
5. `WORKFLOW-MEMORY.md` — how nothing gets forgotten: Story Bible, Ledger, Scene Cards.
5. `WORKFLOW-MULTI-MOVIE.md` — how 1 or 2 movies stay separate.
6. `AGENT-RULES.md` — the rules every worker must follow. Read all 8.
7. `ONBOARDING.md` — train yourself: setup, checks, and a practice scene.
8. `SKILLS.md` + `tools/TOOLS.md` — the 17 skills and the tools, what each one does, and what is still missing (API keys).

Then, for the movie you are about to work on, read in the private repo, in order:

9. `movies/README.md` — which movie is active, and the list of movies.
10. `movies/<slug>/README.md` — that movie in one page.
11. `movies/<slug>/storyboard/story-bible.md` — the whole movie.
12. `movies/<slug>/character-bible.md` — every character and prop in one file.
13. `movies/<slug>/continuity/ledger.md` — what is done, what is missing, what is still wrong.
14. `movies/<slug>/continuity/handover.md` — the latest handover note: done today, open, rejected, next step.

Only then start work. Do not start from memory, do not start from a chat.

## Where everything lives — the map

| What | Where | Repo |
|---|---|---|
| Skills (17, vendored) | `skills/` | public |
| Tools, setup, checks | `tools/` | public |
| Templates | `template/` | public |
| Workflows + rules | `WORKFLOW*.md`, `AGENT-RULES.md`, this file | public |
| One movie | `movies/<slug>/` | private |
| Story Bible | `movies/<slug>/storyboard/story-bible.md` | private |
| Character Bible | `movies/<slug>/character-bible.md` | private |
| Cast passports, sheets, voices | `movies/<slug>/cast/` | private |
| Locations | `movies/<slug>/locations/` | private |
| Continuity Ledger + Scene Cards | `movies/<slug>/continuity/` | private |
| Stills / clips / QA / final | `movies/<slug>/scenes/`, `qa/`, `final/` | private |

## The 3 checks you must run before every push

```
python3 tools/continuity_check.py movies/<slug>
python3 tools/multi_movie_check.py movies/
tools/setup.sh
```

All must pass. A FAIL is a blocker. Fix the file, re-run, until it passes. Do not push a FAIL.

## If you get stuck

- Files disagree? Stop, do not guess. Write it in the Ledger under "Open questions", and ask the owner.
- A character, a line, or a scene is missing? It is blocked, not guessed. Write it in the Ledger.
- You do not know which movie is active? Stop. Read `movies/README.md` and ask the owner. Do not mix movies.

## The one sentence to remember

**Read the Bible, the Character Bible, and the Ledger first. Fill a Scene Card before you generate. Update the Ledger after you generate. Run the checks before you push.**
