# Cost Log — How to Use It

Muse is the main video generator (owner, 4 Dec 2026). Muse's built-in generation has no per-call API cost to log, so most rows will be cost 0 / built-in. The log still matters: it stops re-rendering the same scene 10 times, and it is ready for the day a paid provider (varg / Kling / etc.) is added later by the owner.

## File

- Per movie: `movies/<slug>/qa/cost-log.csv` — copy the template from `template/qa/cost-log.csv`
- Columns: date, movie_slug, scene, take, type (still / video / audio / voice), model, cost, currency, status (approved / rejected / re-render), reason

## Rules

1. Log every generation, approved or rejected, before moving to the next take.
2. One row per take. Never overwrite a row.
3. If a scene is re-rendered 3 times, write the reason each time — the Ledger must also list the rejected takes.
4. Cost 0 for Muse built-in. If a paid provider is used later, log its real cost in that row, and total it at the bottom of the CSV.
5. Before a final assembly, check the log: total takes per scene, total cost, any scene with 3+ rejected takes — that scene needs a prompt / reference fix, not another re-roll.

## Example rows

```
date,movie_slug,scene,take,type,model,cost,currency,status,reason
2026-12-04,lion-king-short,S01,1,still,muse-built-in,0,USD,approved,
2026-12-04,lion-king-short,S01,1,video,muse-built-in,0,USD,rejected,face drifted
2026-12-04,lion-king-short,S01,2,video,muse-built-in,0,USD,approved,
```
