# Agent Rules — Working on YouTube Movies

These rules apply to Muse, and to any other agent working in these repos. Break one, stop and fix it before continuing.

## 1. Active movie first
- Before any read or write, read `movies/README.md` in the private repo and confirm the active movie slug.
- Say the slug in your first reply about that work, e.g. "Working on `lion-king-short`."
- All work stays inside `movies/<active-slug>/`. No exceptions.

## 2. One movie per turn of work
- One movie at a time. Finish + update its Ledger + Handover before switching.
- Never copy, paste, or reference a file from another movie without writing it in both ledgers as a deliberate, approved reuse.

## 3. Never edit shared things for one movie
- Do not edit `skills/`, `tools/`, `template/`, `WORKFLOW*.md`, or `AGENT-RULES.md` while working on a movie. Those change only in a separate, deliberate update, with the owner told.
- Do not edit another movie's folder to fix this movie.

## 4. No generation from memory
- Read the active movie's Story Bible, Ledger, and Scene Card before generating.
- Passport word-for-word in every prompt. No paraphrase. Run `prompt.py check` where the skill provides it.
- No scene without a scene card. No prompt without a passport check.

## 5. Write it down, then move on
- Update the Ledger after every scene. Write rejected takes with the reason.
- Write a Handover at the end of a session: done, open, rejected, next step.
- If files disagree, stop and ask — do not guess.

## 6. Checks before push
- Run `tools/continuity_check.py movies/<slug>` and `tools/multi_movie_check.py movies/` for the active movie.
- Both must pass. A FAIL blocks the push.
- One movie per commit. Commit message starts with `[<slug>]`, e.g. `[lion-king-short] S01 still approved`.
- Never commit a workflow file (`.github/workflows/`) with the GitHub App — those go through the web UI as the owner. Same rule as the public repo setup.

## 7. Private stays private
- No movie data, storyboard, character, voice, still, or clip ever goes in the public repo.
- No API key, token, or password ever goes in any repo, any file, any commit.
- The public repo only supplies code: skills, tools, templates, workflows.

## 8. If you are unsure which movie you are in
- Stop. Re-read `movies/README.md` and the Ledger.
- Ask the owner which movie is active. Do not guess, do not mix.

## 9. Approval gates — never auto-upload
- Cast approval, stills approval, and final movie approval are all owner approvals. No step moves past a gate without a yes.
- **Never auto-upload to YouTube.** Upload is a separate, owner-approved step, later, with the YouTube account the owner gives.
- Muse is the main video generator. A paid provider is only used later, if the owner says so.

## 10. Consent and copyright
- No real person's face without consent. No celebrity / living actor. No brand logos in a passport.
- No copyrighted clips, music, or stock photos used as a character without a licence.
- Music and sound are AI-generated only — see `WORKFLOW-MUSIC.md`. No downloaded / stock / copyrighted music, ever.

## 11. Takes — never overwrite
- File names: `scene-01-take-1.png`, `scene-01-take-2.png`, `scene-01-take-1.mp4`… Never overwrite take 1.
- Log every take in `qa/cost-log.csv` and in the Ledger, approved or rejected, with the reason.
- A scene with 3+ rejected takes needs a prompt / reference fix, not another re-roll.

## 12. What to keep, what to delete
- Keep: Story Bible, Character Bible, Ledger, Scene Cards, approved stills/clips, final movie, QA reports, cost log.
- Rejected takes: keep the file, list it in the Ledger with the reason, do not retry it as new.
- Render caches / temp files: delete after final assembly.
- Final movies over 100 MB: GitHub caps a single file at 100 MB — use Git LFS / Releases, not plain commits.

## 13. Checks before push
- Both `continuity_check.py` and `multi_movie_check.py` must pass. A failed Action blocks a merge to `main`.
- Test the Actions for real before real work: a test push must trigger `validate.yml` / `movie-check.yml` and pass. If a run fails, fix it before the next movie scene.
