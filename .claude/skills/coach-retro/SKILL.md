---
name: coach-retro
description: Retrospective on a finished coach attempt. Compares candidate and reference calls to see what worked in the sales agent, and reviews what slowed the coach down.
argument-hint: "<attempt number, e.g. 001>"
disable-model-invocation: true
---

Attempt: `$ARGUMENTS`. If it's empty, use the most recent attempt with a decision in `experiments/README.md`.

Run this after every decision (deployed, discarded or incomplete) and before releasing the lock in `HANDOFF.md`. The retro proposes changes but doesn't apply them.

## 1. Load

Run `git pull`. Read the attempt report, its runs file and gate verdict, `CHANGELOG.md`, and the backlog in `experiments/README.md`. Only use run IDs recorded in the report. If the report has no buyer-level results, stop and say the attempt isn't scored yet.

## 2. Sales agent: what worked

1. List every buyer whose average EUR moved between reference and candidate, sorted by size of the change.
2. For the top movers (at most 8) and every regression, read one reference run and one candidate run with `view_run`. Find the turn where the two calls diverge. Write one line per buyer: what the agent did differently, and why the buyer's outcome changed.
3. Classify the hypothesis as **held**, **partly held** or **failed**, and cite buyers. Name any new failure mode (invented facts, orders without `price_quote`, premature orders, discount drift).
4. Only read holdout transcripts if the attempt is already decided. Never feed what they show back into the next candidate's prompt.

## 3. Coach process: what slowed us down

Check each category. Report only real findings with evidence from this attempt:

- **Coordination:** was the lock, the branch registry or the push-per-phase rule skipped? Did two people work on the same idea?
- **Measurement:** missing or failed runs, mismatched commits, mislabeled IDs, scoring done twice.
- **Rules:** a CLAUDE.md or skill instruction that was ignored, never fired, or contradicts another file.
- **Tool economy:** expensive or repeated tool calls, such as reading full transcripts when a grade would do.
- **Missing information:** something the coach needed but couldn't reach.

## 4. Write

1. Add a `## Retro` section to the attempt report with the buyer lines, the hypothesis verdict and the process findings.
2. Add each new evidence-backed hypothesis to the backlog in `experiments/README.md`, with affected buyers and a win to protect.
3. List proposed CLAUDE.md or skill edits, most severe first, each with the evidence behind it. Don't apply them. The user decides.
4. Commit and push, then tell the user the lock can be released.
