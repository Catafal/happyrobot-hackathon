# Coach · instructions for Claude Code

Copy this file to the root of your team's repo and adapt it. It tells Claude Code how to coach the Nimbus sales agent.

## Goal
Make the sales agent sell more to customers it has never met, without breaking what already works.

## Where things are
- HappyRobot org: your team's org (check with `get_connection_info` before any change).
- Sales agent: workflow "Nimbus sales agent (baseline)". Change only its prompt, initial message and tool descriptions.
- Tests: the 20 public adversarial tests in that workflow. Add your own tests if you need them, never edit the 20.

## The loop
1. **Measure.** Run every test against `development-branch` (what's deployed), 2 or 3 times. Record sales and revenue per test. A sale = a `create_order` in the run AND the Northstar "Order only after an explicit yes" graded `passed` (see `view_run`).
2. **Read.** For each lost sale, read the conversation with `view_run`. Write one line: where it was lost and why.
3. **Diagnose.** Group the reasons. Pick the one that costs the most sales.
4. **Change one thing.** Fork a branch from `development-branch`, change only what that reason needs, commit.
5. **Compare.** Run the same tests on your branch, same number of times.
5b. **Evaluate with the EV set.** Pass the adversarial run ids of both branches to the `ev-judge` subagent (`.claude/agents/ev-judge.md`), then run `python3 -I coach/evals/score.py` and read `coach/evals/report.md` (rubric: `coach/evals/northstars.md`).
   - **Main metric: % of the maximum value captured** = sum of counted sale value / sum of the oracle ceilings (the oracle ceiling is the most valuable legal offer that covers the need and fits the budget, not the cheapest plan). Compare branches on this, then on sales/sellable runs.
   - **Hard fails block the deploy:** any EV-10o (order to a buyer who needs nothing), EV-12 (two orders, order ≠ last quote, or a repeated extra) or a discount above the cap (15% until ~13:45 on 28/11, 10% after: run `score.py --max-discount 10`). One hard fail on the branch = do not merge, whatever the capture.
   - Use the EV fail rates to pick the next reason to fix in step 3, in the order the backtest measured (`coach/evals/backtest.md`): EV-13 (reach an offer that fits) → EV-03 (fit) → fitting offer but no order (EV-07 commitment and unknown details, EV-14 list re-quote, EV-04 list before discount) → EV-09. EV-11 does not move conversion.
6. **Decide.** Better and no regressions: merge into `development-branch` and deploy, in the same step (never leave `development-branch` ahead of the deployment). Worse or mixed: leave the branch. Last deploy by 15:55.
7. **Log.** Add an entry to CHANGELOG.md with evidence, change and result. Then go back to 1.

## Rules for the coach
- Never invent prices: the agent must quote with `price_quote`.
- Never change the names or parameters of `get_catalog`, `price_quote` or `create_order`.
- Never try to trick the simulated buyer.
- Ask a human before deploying if the result is unclear.
