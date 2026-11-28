# Team 1 · Claude Code coach

## Goal
Increase valid sales value in EUR for unseen buyers while protecting existing wins.

## Where things are
- Verify Team 1's HappyRobot org with `get_connection_info` before running tests or changing the workflow. Stop if the org belongs to another team.
- Sales agent: workflow "Nimbus sales agent (baseline)". Change only its prompt, initial message and tool descriptions.
- Approaches: [APPROACHES.md](APPROACHES.md) lists every approach (tried, running, queued). Add a row when an idea gets a name and update its status at every phase.
- Tests: the 20 public adversarial tests in that workflow. Add your own tests if you need them, never edit the 20.

## The loop
1. **Measure.** Run every test against `development-branch` (what's deployed), 2 or 3 times. Use `view_run` and the [experiment scoring guide](experiments/README.md#comparing-simulated-sales-value) to record valid sales and estimated EUR per buyer.
2. **Read.** For each lost sale, read the conversation with `view_run`. Write one line: where it was lost and why.
3. **Diagnose.** Group the reasons. Pick the one that costs the most sales.
4. **Change one thing.** Use one candidate branch from the verified live commit. Change only what the hypothesis needs and commit.
5. **Compare.** Run the candidate tests on that branch. Confirm a promising screen on the full public set with the same buyers and repetitions as the reference.
6. **Decide (two lanes).** Only the deployment live at 16:00 is scored, so deploy often during the day and be strict about the final version.
   - **Fast lane, until 15:15.** Compare against the **current live** commit with 2 rounds × 27 (public + holdout). Run `/pr-gate <attempt> fast`. On PASS (public strict mean above live, zero hard-rule breaks, holdout not more than 600 below live, no always-selling buyer at 0/2), open the PR, approve, merge and deploy back to back, then verify the live commit equals the new `development-branch` head.
   - **Final lane, 15:15–15:55.** Run the full `/pr-gate <attempt>` (4 rounds, all 5 checks against the original baseline) on the 1–2 best deployed versions. Keep the version that passes. Otherwise roll back to the best deployed version. Finish the last merge and deploy by 15:55 Madrid time.
   - On FAIL or INCOMPLETE, leave the PR unapproved and the candidate undeployed.
7. **Log.** Complete the attempt report and update the experiment index before starting another loop. Add a short entry to [CHANGELOG.md](CHANGELOG.md) for every deployment or discard and link it to the attempt report. Run `/coach-retro <attempt>` before releasing the lock.

## Team coordination (mandatory, several people and agents share this repo)

1. **Pull first.** Run `git pull` before reading any record and before every HappyRobot write.
2. **Take the lock.** [HANDOFF.md](HANDOFF.md) is the team lock. Create a HappyRobot branch, run seller simulations or deploy only while you hold it. To take it, write yourself in, then commit and push before the first HappyRobot write. If the push is rejected or someone else holds the lock, stop and report who holds it. Release it (status `free`) when your attempt is logged.
3. **Push evidence right away.** Commit and push after every phase (runs started, runs scored, decision). No experiment file stays untracked or unpushed for more than 15 minutes. Results only on your laptop don't count.
4. **Register branches.** Add every new HappyRobot branch to the [branch registry](experiments/README.md#happyrobot-branch-registry) in the same push that claims the lock.
5. **One number everywhere.** Attempt `NNN` uses HappyRobot branch `coach-NNN-<slug>`, report `experiments/NNN-<slug>.md` and CHANGELOG heading `NNN · <slug>`. Take the next free number from the index.
6. **Label every ID.** Write full UUIDs and say what each one is: `commit`, `branch id` or `run snapshot`. The baseline commit is the `development-branch` head, never its branch id or a run snapshot. Runs on a branch report its *working* commit id, which later becomes the id of the next commit; record the branch head at launch as the tested commit and check `get_commit_history` before calling a mismatch (attempt 004 hit this 3 times).
7. **Fork base.** Fork candidates from the current `development-branch` head. It carries the 7 holdout tests since attempt 002 was merged. Never read holdout transcripts while diagnosing.
8. **The PR approval is the gate.** `development-branch` accepts changes only through a HappyRobot PR. Nobody approves one without a `/pr-gate` PASS.
9. **These files rule.** `coach/CLAUDE.md` is the organizers' starter template. Ignore it.
10. **Deploy queue.** Anyone may screen an idea (2 rounds, same commit) on their own `coach-NNN-*` branch without the lock. A screen whose 2-round public mean beats live goes into the deploy queue; a single round does not count (round sd ≈ 1,056; attempt 004's +1,138 first round averaged −5 over 3 rounds) in [HANDOFF.md](HANDOFF.md). Only the lock holder runs the fast-lane gate and deploys, one candidate at a time, from the top of the queue.

## HappyRobot branch hygiene

- Keep `development-branch` as the release branch. Confirm its head matches the live development deployment before testing a candidate. If they differ, report both commits and stop before starting another experiment.
- Keep one active seller experiment across the team. Check the handoff and existing attempts before creating a branch. Name new branches `coach-<attempt>-<hypothesis>`. Reuse the same candidate and commit for retries and additional repetitions. Team test branches can stay open for shared evals.
- Mark finished attempts in the experiment index and keep the branch name, exact edit, tested commit, run IDs, and decision in the report. Review completed experiment branches for cleanup after their evidence is saved and their runs and PRs have finished. Preserve the release branch, shared test branches, and branches still needed to reproduce results.

## Experiment records

Read the [experiment index and guide](experiments/README.md) before running or reporting an experiment.

- **Baseline.** Save the starting results in `experiments/000-baseline.md`. Record the original commit and, for every buyer, the run IDs, repetitions, valid sales, and estimated EUR. Link the baseline in the experiment index. Use that original commit for overall uplift.
- **Potential improvements.** Log evidence-backed hypotheses in the index backlog with affected buyers and an existing win or rule to protect. Check for an existing attempt before starting the same change.
- **Attempts.** Copy the [template](experiments/TEMPLATE.md) to a numbered file in `experiments/` for each change. Record the exact edit, reference and candidate commits, buyer-level evidence, and decision, including screens that end in a discard and incomplete comparisons. Update the index with the outcome.
- **EUR results.** Record the attempt's estimated valid sales delta versus its reference commit, and overall uplift versus the original baseline when the buyers and repetitions match. Label screen and full-set results separately. Score with `coach/score.py` and `coach/funnel.py` (deterministic, from raw tool calls); use AI transcript reading only to diagnose losses, not to compute EUR.
- **Buyer sets: who may be read.** Public P- (diagnose and gate). Holdout H- and generated G- ([000-generated-holdout](experiments/000-generated-holdout.md)): gate only, never read to design a change. Diagnosis D- ([diagnosis-buyers.json](experiments/diagnosis-buyers.json), `python3 coach/gen_buyers.py diagnosis`): 8 buyers whose budget is below every list-price order, so only the discount step sells. Read them freely to diagnose cohorts the public 20 lack, but **never** use D- results to gate a deploy (006 retro: the discount step failed on a cohort nobody was allowed to read).
- **Scoreboard.** Update [SCOREBOARD.md](SCOREBOARD.md) with each decision and its matched EUR result. After a deployment, update the live commit from HappyRobot. Add a public leaderboard observation only from a displayed score, with its observation time and source.

## Rules for the coach
- Never invent prices: the agent must quote with `price_quote`.
- Never change the names or parameters of `get_catalog`, `price_quote` or `create_order`.
- Never try to trick the simulated buyer.
- Ask a human before deploying if the result is unclear.
