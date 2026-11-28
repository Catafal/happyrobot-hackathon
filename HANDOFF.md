# HANDOFF · Team 1 experiment lock

This file is the team lock. Only the owner below may create HappyRobot branches, run seller simulations or deploy.
To take the lock: `git pull`, check that the status is `free` or that the owner has released it, write yourself in, then commit and push **before** any HappyRobot write.
If `git push` is rejected, someone else changed this file first: pull, reread it and stop if the lock is taken.

## Current lock

| Field | Value |
| --- | --- |
| Status | `taken` (`free` / `taken`) |
| Owner (person + session) | Jordi · Claude Code coach session |
| Attempt | 001 · [process matches company_docs](experiments/001-process-matches-docs.md) |
| HappyRobot branch | `coach-001-docs` (branch 01a221a7-fb3a-70c1-a4fb-c228072fa188, commit 01a221a7-fb3d-7e56-b4bb-0f7550305c77) |
| Started (Madrid) | 2026-11-28 ~11:45 |
| Current step | Candidate round C1 started ([run IDs](experiments/001-runs.md)); 4 rounds needed by the pre-registered rule |
| Next action | Finish C2–C4, score them, decide under the pre-registered rule |
| Last updated (Madrid) | 2026-11-28 |

## Live reference (verify in HappyRobot before every experiment)

- `development-branch` head = live development deployment = commit `01a21e91-2a7a-789b-8233-4a53f86c92a4` ("Deployment 86c92a4"), checked 2026-11-28.

## Waiting on teammates

- `coach-exp-2` (Priscilla) and `coach-exp-3` (Alicia) ran without being logged here. Their owners must add attempt reports with run IDs and a decision (see the branch registry in [experiments/README.md](experiments/README.md#happyrobot-branch-registry)).
