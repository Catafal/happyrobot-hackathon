# HANDOFF · Team 1 experiment lock

This file is the team lock. Only the owner below may create HappyRobot branches, run seller simulations or deploy.
To take the lock: `git pull`, check that the status is `free` or that the owner has released it, write yourself in, then commit and push **before** any HappyRobot write.
If `git push` is rejected, someone else changed this file first: pull, reread it and stop if the lock is taken.

## Current lock

| Field | Value |
| --- | --- |
| Status | `taken` (`free` / `taken`) |
| Owner (person + session) | Jordi · Claude Code coach session |
| Attempt | 002 · [compose before discount](experiments/002-compose-before-discount.md) (001 discarded, see [results](experiments/001-results.md)) |
| HappyRobot branch | `coach-002-compose` (branch id 01a221b5-0583-780b-9f1f-3fa660836c15, commit 01a221b5-0588-7540-b1e8-ea9a6551cc0a) |
| Started (Madrid) | 2026-11-28 ~11:35 |
| Current step | 002 deployed via fast lane at 11:58 (Deployment af78cf5, commit 01a221cd-adfd) |
| Next action | Take the top of the deploy queue and run `/pr-gate <NNN> fast` against af78cf5 |
| Last updated (Madrid) | 2026-11-28 11:58 |

## Live reference (verify in HappyRobot before every experiment)

- `development-branch` head = live development deployment = merge commit `01a221cd-adfd-7a9e-a251-b86fcaf78cf5` ("Deployment af78cf5", attempt 002), checked 2026-11-28 11:58. Fork new candidates from it.

## Deploy queue (fast lane until 15:15, see CLAUDE.md loop step 6)

Add a row when a 1-round screen beats live. The lock holder takes the top row.

| Candidate | Branch and commit | Owner | Screen EUR vs live | Status |
| --- | --- | --- | --- | --- |
| 003 · price_quote trap fix (one of each extra, base plan meets speed, worked examples) | to be forked from `development-branch` | Coach session | — | To build |
| exp-3 v7 · list first, cheapest combo, discount last | `coach-exp-3` 01a221bc-a959-7a25-b33c-3b73a50a0f88 | Alicia | screen being scored | Screening |

## Waiting on teammates

- `coach-exp-2` (Priscilla) and `coach-exp-3` (Alicia) ran without being logged here. Their owners must add attempt reports with run IDs and a decision (see the branch registry in [experiments/README.md](experiments/README.md#happyrobot-branch-registry)).
