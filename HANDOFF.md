# HANDOFF · Team 1 experiment lock

This file is the team lock. Only the owner below may create HappyRobot branches, run seller simulations or deploy.
To take the lock: `git pull`, check that the status is `free` or that the owner has released it, write yourself in, then commit and push **before** any HappyRobot write.
If `git push` is rejected, someone else changed this file first: pull, reread it and stop if the lock is taken.

## Current lock

| Field | Value |
| --- | --- |
| Status | `taken` (`free` / `taken`) |
| Owner (person + session) | Jordi · Claude Code coach session (loop-1 session), handed over on Jordi's request at 12:03 |
| Attempt | 005 · decision points on live 002 (slug set after diagnosis), input [000-decision-points](experiments/000-decision-points.md) |
| HappyRobot branch | none yet, will be `coach-005-<slug>` forked from `development-branch` head 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 |
| Started (Madrid) | 2026-11-28 12:03 |
| Current step | Read-only: re-coding D1–D3 rates on live 002 runs before picking the hypothesis |
| Next action | Write the 005 plan, get Jordi's review, then fork the branch |
| Last updated (Madrid) | 2026-11-28 12:03 |

## Live reference (verify in HappyRobot before every experiment)

- `development-branch` head = live development deployment = merge commit `01a221cd-adfd-7a9e-a251-b86fcaf78cf5` ("Deployment af78cf5", attempt 002), checked 2026-11-28 11:58. Fork new candidates from it.

## Deploy queue (fast lane until 15:15, see CLAUDE.md loop step 6)

Add a row when a 1-round screen beats live. The lock holder takes the top row.

| Candidate | Branch and commit | Owner | Screen EUR vs live | Status |
| --- | --- | --- | --- | --- |
| 004 · price guard (tool descriptions) + objection handling | `coach-004-price-guard` (branch id 01a221d1-8be2-7b6a-86ec-acf2aa21a722), commit 01a221d1-8be8-7b11-a095-ca391b7c6566 | Jordi · revenue-anatomy session | Public 7,719.0 vs 6,580.9 (+1,138.1); holdout 1,279.8 vs 766.6 (+513.2); 1 round; 0 hard-rule breaks; [report](experiments/004-price-guard-objections.md) | **Not ready.** 004b S2: public 6,100.0 (below live), holdout 180.0. The fix removed the invented statements but likely suppressed MESH quotes. Do not gate 004/004b; **004c (01a221dd-841c) screening, S3 running** |
| 003 · price_quote trap fix (one of each extra, base plan meets speed, worked examples) | to be forked from `development-branch` | Coach session | — | To build |
| exp-3 v7 · list first, cheapest combo, discount last | `coach-exp-3` 01a221bc-a959-7a25-b33c-3b73a50a0f88 | Alicia | screen being scored | Screening |

## Waiting on teammates

- `coach-exp-2` (Priscilla) and `coach-exp-3` (Alicia) ran without being logged here. Their owners must add attempt reports with run IDs and a decision (see the branch registry in [experiments/README.md](experiments/README.md#happyrobot-branch-registry)).
