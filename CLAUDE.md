# Team 1 · Claude Code coach

## Goal
Increase valid sales value in EUR for unseen buyers while protecting existing wins.

## Where things are
- Verify Team 1's HappyRobot org with `get_connection_info` before running tests or changing the workflow. Stop if the org belongs to another team.
- Sales agent: workflow "Nimbus sales agent (baseline)". Change only its prompt, initial message and tool descriptions.
- Tests: the 20 public adversarial tests in that workflow. Add your own tests if you need them, never edit the 20.

## The loop
1. **Measure.** Run every test against `development-branch` (what's deployed), 2 or 3 times. Use `view_run` and the [experiment scoring guide](experiments/README.md#comparing-simulated-sales-value) to record valid sales and estimated EUR per buyer.
2. **Read.** For each lost sale, read the conversation with `view_run`. Write one line: where it was lost and why.
3. **Diagnose.** Group the reasons. Pick the one that costs the most sales.
4. **Change one thing.** Fork a branch from `development-branch`, change only what that reason needs, commit.
5. **Compare.** Run the same tests on your branch, same number of times.
6. **Decide.** Better and no regressions: merge into `development-branch` and deploy, in the same step (never leave `development-branch` ahead of the deployment). Worse or mixed: leave the branch. Last deploy by 15:55.
7. **Log.** Complete the attempt report and update the experiment index before starting another loop. Add a short entry to [CHANGELOG.md](CHANGELOG.md) for every deployment or discard and link it to the attempt report.

## Experiment records

Read the [experiment index and guide](experiments/README.md) before running or reporting an experiment.

- **Baseline.** Save the starting results in `experiments/000-baseline.md`. Record the original commit and, for every buyer, the run IDs, repetitions, valid sales, and estimated EUR. Link the baseline in the experiment index. Use that original commit for overall uplift.
- **Potential improvements.** Log evidence-backed hypotheses in the index backlog with affected buyers and an existing win or rule to protect. Check for an existing attempt before starting the same change.
- **Attempts.** Copy the [template](experiments/TEMPLATE.md) to a numbered file in `experiments/` for each change. Record the exact edit, reference and candidate commits, buyer-level evidence, and decision, including screens that end in a discard and incomplete comparisons. Update the index with the outcome.
- **EUR results.** Record the attempt's estimated valid sales delta versus its reference commit, and overall uplift versus the original baseline when the buyers and repetitions match. Label screen and full-set results separately.

## Rules for the coach
- Never invent prices: the agent must quote with `price_quote`.
- Never change the names or parameters of `get_catalog`, `price_quote` or `create_order`.
- Never try to trick the simulated buyer.
- Ask a human before deploying if the result is unclear.
