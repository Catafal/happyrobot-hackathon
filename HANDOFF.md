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
| Current step | Rounds D1–D2 launched ([run IDs](experiments/002-runs.md), not yet pushed by the running session); 4 rounds needed by the pre-registered rule |
| Next action | Finish D3–D4, score, run `/pr-gate 002`, then `/coach-retro 002`. `/coach-retro 001` still owed |
| Last updated (Madrid) | 2026-11-28 11:40 |

## Live reference (verify in HappyRobot before every experiment)

- `development-branch` head = live development deployment = commit `01a21e91-2a7a-789b-8233-4a53f86c92a4` ("Deployment 86c92a4"), checked 2026-11-28.

## Waiting on teammates

- `coach-exp-2` (Priscilla) and `coach-exp-3` (Alicia) ran without being logged here. Their owners must add attempt reports with run IDs and a decision (see the branch registry in [experiments/README.md](experiments/README.md#happyrobot-branch-registry)).
