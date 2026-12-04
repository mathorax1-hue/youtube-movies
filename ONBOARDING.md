# Onboarding — Train Yourself to Do This Work

For a new person, or a new agent, taking over a movie. Follow it in order. Tick each box as you finish it. Do not skip a step because it looks easy — the steps are what stop forgetting.

## Step 0 — Get access (5 minutes)
- [ ] You can open the public repo: https://github.com/mathorax1-hue/youtube-movies
- [ ] You can open the private repo: https://github.com/mathorax1-hue/youtube-movies-private
- [ ] You have read `START-HERE.md` in full

## Step 1 — Set up your machine (15 minutes)
- [ ] Clone both repos, or open them in the workspace.
- [ ] Run `tools/setup.sh` in the public repo. It lists every tool and says OK or MISSING.
- [ ] Install anything marked MISSING. See `tools/TOOLS.md` for how:
  - `uv` — for Python packages
  - Python venv: `uv venv venv && uv pip install --python venv/bin/python -r tools/requirements.txt` — this gives you OpenCV, faster-whisper, Pillow, numpy
  - Static ffmpeg with libvmaf — download from https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz, put `ffmpeg` + `model/` in `tools/ffmpeg-libvmaf/` (local only, 77 MB, NOT in GitHub)
- [ ] Run `tools/setup.sh` again. Everything should say OK.
- [ ] No API keys go in any file. If you need varg / Gemini / Fal / Replicate / OpenAI / xAI, ask the owner to connect one. Without it, use Muse's built-in image/video tools, with the same passports and sheets.

## Step 2 — Learn the skills (30 minutes)
- [ ] Read `SKILLS.md`. There are 17 skills, vendored in `skills/`.
- [ ] Read these 5 first, in order: `video-moodboard`, `character-passport`, `varg-consistent-characters`, `character-consistency`, `media-judge`.
- [ ] Then read the rest: `varg-ai`, `varg-character-design`, `varg-previz`, `code-to-video-previz`, `kling-4-keyframe-film`, `kling-4-prompting`, `caption-styles`, `find-references`, `media-download`, `varg-video-editing`, `edit-footage-with-code`, `model-integration`.
- [ ] For each skill, write one line in your own words: what it does, and when you use it. Keep that note in the movie's Handover if you are working on a movie, or in your own notes if you are just learning.

## Step 3 — Learn one movie (30 minutes)
- [ ] Pick the active movie from `movies/README.md` in the private repo. Write its slug down.
- [ ] Read, in order: `movies/<slug>/README.md`, `storyboard/story-bible.md`, `character-bible.md`, `continuity/ledger.md`, `continuity/handover.md`.
- [ ] Can you answer, without looking again: who is in the movie, where does it happen, how many scenes, which scenes are done, which are still open, what was rejected and why? If not, re-read the Ledger and the Character Bible. That is the test.
- [ ] Run the checks for that movie:
  ```
  python3 tools/continuity_check.py movies/<slug>
  python3 tools/multi_movie_check.py movies/
  ```
  Both must pass, or the output tells you exactly what is missing. Fix the file, re-run.

## Step 4 — Practice scene (do not use a real movie first)
- [ ] Copy `template/` to a practice folder, e.g. `movies/practice-test/`, in the private repo — or in a local folder only, never push a practice movie to `main`.
- [ ] Fill a Scene Card (`continuity/scene-S01.md`) from the template, with a made-up character and location.
- [ ] Generate one still, judge it with the media-judge checklist (face same? outfit same? location same? light same?), update the Ledger, run the checks.
- [ ] Delete the practice folder when you are done, or keep it clearly named `practice-` so no one mistakes it for a real movie.

## Step 5 — Do real work, the same way every time
- [ ] Work on one movie at a time. Confirm the slug first.
- [ ] Before a scene: read the Bible + Ledger, fill the Scene Card, check the prompt contains the passport word-for-word.
- [ ] After a scene: update the Ledger, write the file name, take number, QA result, and what was rejected.
- [ ] Before a push: run both checks. One movie per commit, message starts with `[<slug>]`.
- [ ] At the end of a session: write a Handover (`continuity/handover.md`): done, open, rejected, next step, check results.

## Step 6 — Hand over to the next person
- [ ] Your Ledger is up to date. Your Handover is written. Your checks pass.
- [ ] The next person can start at `START-HERE.md` and, by reading the movie's README + Bible + Character Bible + Ledger + Handover, do the next scene without asking you anything.
- [ ] If they cannot, the missing thing is a file you did not write. Write it, do not explain it in chat.

## Glossary — words used in these repos
- **Passport** — one frozen paragraph describing a character/prop, pasted word-for-word into every prompt.
- **Sheet** — turnaround image: front, side, back, plus close-ups.
- **Story Bible** — whole movie, scene by scene, in one file.
- **Character Bible** — every character and prop in one file, with links to their individual files.
- **Ledger** — checklist: what is done, missing, still wrong.
- **Scene Card** — one card per scene, filled before generating it.
- **Handover** — end-of-session note: done, open, rejected, next step.
- **Slug** — short movie name, lowercase, hyphens only, e.g. `lion-king-short`.
- **Take** — one generated version of a still or clip. Rejected takes are written down, never retried as new.
