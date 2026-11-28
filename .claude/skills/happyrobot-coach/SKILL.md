---
name: happyrobot-coach
description: Review Team 1’s experiment history or run one HappyRobot coaching attempt.
argument-hint: "[review|run]"
disable-model-invocation: true
---

Mode: `$ARGUMENTS`. Use `review` when no mode is supplied. For other arguments, show the two modes and stop.

## Load the handoff

1. Run `git pull`. Then read the repository's `HANDOFF.md`, `CLAUDE.md`, `SCOREBOARD.md`, `experiments/README.md`, and `CHANGELOG.md`. Read the baseline and latest attempt from the index. If the index is incomplete, use the corresponding changelog entries and flag any evidence gaps.
2. If `.claude/tasks/coach-experiment.md` exists, check it for active runs and the next queued decision. Treat a deployment recorded in Git as the last known version until verified in HappyRobot.

## Review

Use the repository records in read-only mode. Report the original baseline, last recorded deployed commit, latest attempt's estimated EUR delta and comparison scope, why the coach kept or discarded it, and the next evidence-backed experiment. Include the latest observed public rank and EUR with its timestamp if recorded. Flag incomplete results and identify recorded run IDs needed for follow-up.

## Run

1. Continue an attempt already assigned to this session or start the next evidence-backed attempt in the backlog. Take the lock in `HANDOFF.md` and push it before any HappyRobot write. If someone else holds the lock, report who holds it and the handoff point, then stop.
2. Verify the connected Team 1 org and that the live development deployment matches `development-branch` through HappyRobot MCP. Apply the branch hygiene rules and deployment cutoff in `CLAUDE.md`. Reuse existing run IDs when they cover the same cases, repetitions, and commit.
3. Commit the edit on the candidate branch. Run the simulations against that branch and compare them with the verified reference. If the candidate qualifies under `CLAUDE.md`, merge its PR into `development-branch`, deploy the new head, and verify the live commit. Otherwise record the candidate as discarded or incomplete and keep the current deployment.
4. Save the experiment report and update the index, scoreboard, and changelog according to `CLAUDE.md`. Record the branch, exact edit, candidate and live commit IDs, buyer-level run IDs, and estimated EUR. Keep full transcripts in HappyRobot and cite their run IDs.
5. Report the decision and the files a teammate should read to take over. Include the attempt's estimated EUR delta versus its reference and, when comparable, overall uplift versus the starting agent. Commit and push the records after every phase without waiting to be asked (CLAUDE.md, Team coordination). Release the lock in `HANDOFF.md` once the attempt is logged.
