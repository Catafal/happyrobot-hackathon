# Plan · Attempt 006 · fit-the-budget ladder

Status: **draft, waiting for Jordi's review.** No HappyRobot write yet. Lock not taken (see §5).
Input: [000-conversion-funnel.md](../../experiments/000-conversion-funnel.md) (commit 74291f7).

## 1. Evidence

- Buyers whose budget is below the list price of the cheapest fitting plan convert **1 of 20 runs** on holdout + generated buyers (H-02, H-06, H-07, G-04, G-05, G-16, G-20). Buyers who fit at list convert 50–68%.
- In that cohort a fitting quote is reached in only 13 of 20 runs.
- On public buyers, NO_FIT_QUOTE is 7 of 22 reachable losses (two coders agree):
  - P-011 stopped at 5% when 15% fits (×2);
  - P-003 was never quoted 1G + MESH at 5%.
- **The live prompt already says the ladder.** Its quote line, from 002: "...Only if no combination fits, offer the smallest discount step (5, 10 or 15) that fits, and say it comes with a 12-month commitment."
- The agent doesn't execute it, for two reasons:
  - it never asks for the buyer's maximum (discovery asks only "what they pay today");
  - it treats "smallest step" as "offer 5% and stop".

## 2. Hypothesis

If the agent asks for the monthly maximum during discovery and walks the steps (quote each one, never stop above the maximum), then needs-discount buyers reach a fitting quote and convert more often. Fits-at-list buyers and average sale value stay as they are, because the ladder only starts when list price is above the maximum.

## 3. Exact edit (prompt node only; tools, names, parameters and initial message unchanged)

1. **Discovery line.** Replace "...and what they pay today." with "...what they pay today, and the most they want to pay per month."
2. **Quote line.** After "...and say it comes with a 12-month commitment." append: "Go up the steps in order and quote each with price_quote: if the price is still above their maximum, quote the next step, up to 15. Never ask for a decision on a price above their maximum. If even 15 does not fit, say so honestly and do not order."

Deliberately left out, to keep this one change:
- spare-line or extra-line wording (004c showed it resists prompt fixes; 003 owns repeated extras);
- month-13 disclosure (already in the facts block);
- risk reversal (005).

## 4. Build and test

1. `git pull`. Confirm `development-branch` head = live = commit `01a221cd-adfd-7a9e-a251-b86fcaf78cf5`.
2. Fork HappyRobot branch `coach-006-budget-ladder` from `coach-genholdout` (branch id 01a221df-ea87-7c4e-9665-277f68e563be, commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 = live 002 + the 20 generated tests). Register it in the branch registry in the same push that takes the lock.
3. One `update_prompt` with the two edits above, then commit. `compare_commits` vs `coach-genholdout` should show exactly 1 node (Prompt) modified.
4. **Screen, 2 rounds × 47 tests** (20 public + 7 holdout + 20 generated) = 94 runs. This is the team's current minimum for the deploy queue.
5. Extract runs per `coach/EXTRACT.md` into `experiments/data/006-*.jsonl`. Score with `coach/score.py` and `coach/funnel.py`, paired against live 002 (public 4 rounds, holdout 4, generated 2).

## 5. Pre-registered decision (copied from the funnel report §6; vs live 002)

Queue for the fast gate only if all hold:
1. Needs-discount cohort: conversion **≥ 5/14** (live 1/20), and a fit quote in ≥ 12/14 runs.
2. Fits-at-list conversion (public + H + G) not more than 5 points below 60% (67/112).
3. Average EUR per valid public sale ≥ €595, and `unneeded_discount` = 0.
4. Zero hard-rule breaks (discount > 15%, an order without `price_quote`, an order on a no-need buyer) and no new invented claims.
5. `score.py` agrees with Northstar on every ordered run. Public strict mean is not below live (6,580.9) beyond noise.

Falsified if the fit-quote rate rises but conversion doesn't. That would mean buyers reject the 12-month and month-13 terms, not the price.

## 6. Open decisions for Jordi

- **Lock.** `HANDOFF.md` shows the lock held by the loop-1 session for 005 (plan unreviewed since 12:20). 003 is also waiting for it. Do I take the lock for 006, putting 005 and 003 behind it?
- **Overlap check.** Alicia's `coach-exp-5-pb2-fit` was just created (no commits yet). If it's the same idea, coordinate before I fork.

## 7. Log (after the screen)

`experiments/006-budget-ladder.md` from TEMPLATE, index row, APPROACHES status, CHANGELOG on decision, HANDOFF queue row if it passes. Push after every phase.
