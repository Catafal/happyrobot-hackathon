# 006 · Fit-the-budget ladder (pre-registered)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 ~12:50 |
| Coach or hand edit | Coach (revenue-anatomy session) |
| Reference HappyRobot commit | Live `development-branch` 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (002). Reference data: `experiments/data/002-{a,b,h,g}.jsonl` |
| Candidate branch and commit | `coach-006-budget-ladder` (branch id 01a221f6-5732-74cc-bc20-1ac1120c22b9), commit 01a221f6-5737-7459-91aa-e407a54dba8e, parent `coach-genholdout` 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20). `compare_commits` vs parent: Prompt only |
| Decision | pending (2-round screen launched 12:43–12:47, 94 runs, [manifest](data/006-manifest.tsv)) |
| Final deployed commit | — |

## Evidence and change

Evidence: [000-conversion-funnel.md](000-conversion-funnel.md), fix rank 1. Buyers whose budget is below list price convert 1/20 on live (H-02, H-06, H-07, G-04, G-05, G-16, G-20), and 7 of 22 reachable public losses never reached a fitting quote. Jordi chose this over 005 at 12:39 ([plan](../.claude/tasks/006-fit-budget-ladder.md)), after the [004 retro](004-price-guard-objections.md#retro).

Exact edit (prompt only, `find_replace` on 002's own text; both anchors matched):
1. 002's sentence "If the list price is above what they can pay, first build another combination at list price … Quote it with price_quote (discount_pct 0)." is replaced by:
   - If you don't know what they can pay, ask before quoting a discount. If the list price of the plan that covers the needs is above their budget, climb this ladder and stop at the first step that fits:
     1. Another combination at list price that still covers every need (a smaller base plan plus an extra line, or fewer extras; never add a line the plan already includes). Quote it with discount_pct 0.
     2. The smallest discount that fits (5, then 10, then 15). In the same turn say: "That price is fixed for 12 months with a 12-month commitment, then it goes back to the list price of X. There are no other fees."
   - Then ask for the decision on that exact quote. Never offer a discount when the list price already fits the budget.
2. "Only if no combination fits, offer" becomes "Only at ladder step 2 (no combination fits at list price), offer".

## Pre-registered rule (from funnel §6, unchanged)

2 rounds × 47 (20 public + 7 holdout + 20 generated), scored with `coach/score.py` and `coach/funnel.py`. Pass needs all of:
1. Needs-discount cohort (H-02, H-06, H-07, G-04, G-05, G-16, G-20): conversion ≥ 5/14 (live 1/20), and a fit quote in ≥ 12/14 runs.
2. Fits-at-list conversion (public + H + G) falls no more than 5 points from 60%.
3. EUR per valid public sale ≥ €595, and `unneeded_discount` = 0.
4. Zero hard-rule breaks; no new invented claims.
5. `score.py` agrees with Northstar on every ordered run.

Fast-gate checks for the lock holder: public mean ≥ live 6,580.9; holdout ≥ live − 600; P-004/P-007/P-017 not 0/2.
**Falsified** if fit quotes rise but conversion doesn't (buyers then reject the 12-month and month-13 terms).

## Results

(pending)
