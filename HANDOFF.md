# HANDOFF · Team 1 experiment lock

This file is the team lock. Only the owner below may create HappyRobot branches, run seller simulations or deploy.
To take the lock: `git pull`, check that the status is `free` or that the owner has released it, write yourself in, then commit and push **before** any HappyRobot write.
If `git push` is rejected, someone else changed this file first: pull, reread it and stop if the lock is taken.

## Current lock

| Field | Value |
| --- | --- |
| Status | `taken` (`free` / `taken`) |
| Owner (person + session) | Jordi · Claude Code "approaches" session, taken 13:40 for attempts 008 + 009 |
| Attempt | 008 forced ladder + 009 docs-complete nested on 008 ([plan](.claude/tasks/008-009-ladder-and-docs.md)) |
| HappyRobot branch | `coach-008-forced-ladder` (01a22224-782a), `coach-009-docs-complete` (01a22226-5276), `coach-010-cap10-hotfix` (01a22237-3651, merged), `coach-008b-ladder10-competitor` (01a22238-796b, commit 01a22238-796f-7c73-8bda-19912a6096d8) |
| Started (Madrid) | 2026-11-28 13:40 |
| Current step | 13:55 hotfix 010 deployed (cap 10). 008b screen launching (2 x 55). 008/009 + live re-measure 002p being extracted |
| Next action | Screen 2 rounds × 55 per branch, score, fast gate on the winner |
| Last updated (Madrid) | 2026-11-28 13:40 |

## Live reference (verify in HappyRobot before every experiment)

- `development-branch` head = live development deployment = merge commit `01a22238-26fd-74b5-8eca-530bc4a2673d` ("Deployment 4a2673d", attempt 010 = 002 + 10% cap hotfix), checked 2026-11-28 13:56. Previous: 01a221cd-adfd (002). Fork new candidates from it.

## Deploy queue (fast lane until 15:15, see CLAUDE.md loop step 6)

Add a row when a 2-round screen (same commit) beats live on its public mean. The lock holder takes the top row.

| Candidate | Branch and commit | Owner | Screen EUR vs live | Status |
| --- | --- | --- | --- | --- |
| 003 · repeated-extra trap only (narrowed 12:40): `price_quote` charges a repeated extra once, so "two LINE_30" quotes are wrong (5 of 002's 7 invented statements; 2 calls on the generated buyers). Tell the agent one of each extra per order and the base plan must meet the speed need. The `discount_pct` guard and objection handling are NOT in it: 004 tested them and found them EUR-neutral | to be forked from `coach-genholdout` (01a221df-ea87, = live 002 + 20 generated tests) | Coach session (deep-loop) | — | Waiting for the lock. Gate: generated set ≥ 6,599.5/round paired by buyer, real at ≥ 674 over 3 rounds; dup-extras column 0; public no worse beyond noise ([000-generated-holdout](experiments/000-generated-holdout.md)) |
| exp-3 v7 · list first, cheapest combo, discount last | `coach-exp-3` 01a221bc-a959-7a25-b33c-3b73a50a0f88 | Alicia | screen being scored | Screening |

## Waiting on teammates

- **Out-of-lock activity (coach deep-loop session, disclosed 12:40):** while loop-1 held the lock, this session created HappyRobot branch `coach-genholdout` (01a221df-ea87-7c4e-9665-277f68e563be, forked from `development-branch`, commit 01a221df-ea97: 20 generated holdout tests G-01..G-20, agent unchanged) and ran 40 seller simulations on it (2 rounds × 20, ~12:15–12:30). Nothing was merged or deployed; live stays af78cf5. Runs: `experiments/data/002g-manifest.tsv`. No further HappyRobot writes from this session until it holds the lock.

- `coach-exp-2` (Priscilla) and `coach-exp-3` (Alicia) ran without being logged here. Their owners must add attempt reports with run IDs and a decision (see the branch registry in [experiments/README.md](experiments/README.md#happyrobot-branch-registry)).
