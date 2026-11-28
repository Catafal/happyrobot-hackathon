# Plan · Attempt 006 · fit-the-budget ladder

Status: **draft, waiting for Jordi's review.** Nothing built, no HappyRobot write. Written 2026-11-28 12:40 Madrid.
Decision behind it: Jordi chose the ladder for the next lock slot over 005 (12:39), after the 004 retro.
Evidence: [000-conversion-funnel.md](../../experiments/000-conversion-funnel.md) §2 and §5 (fix rank 1) and §6 (pre-registered predictions, adopted here unchanged).

## Why this one

- Buyers whose budget is below list price convert **1 time in 20** on live 002 (H-02, H-06, H-07, G-04, G-05, G-16, G-20). They are 28% of the unseen-like buyers and absent from the public 20, so the public leaderboard can't see the gain, but the 35% unseen score can.
- 7 of 22 reachable public losses are the same failure (P-003, P-008 ×2, P-011 ×2, P-020 ×2): no fitting quote is reached.
- The effect is visible in tool calls (fit quote reached, discount step used), so a 2-round screen can show it without relying on EUR noise.
- Nobody else is building it. 003 (queued) covers only the repeated-extra half; this plan doesn't touch the repeated-extra rule, so the two stay independent.

## The change (prompt only; tools untouched)

Fork `coach-006-budget-ladder` from **`coach-genholdout`** (branch id 01a221df-ea87-7c4e-9665-277f68e563be, commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 = live 002 + 20 generated tests G-01..G-20), so one branch carries public, holdout and generated tests. First check that it still equals live plus tests only.

Edit by `find_replace` on 002's own sentences, which are known from [002-compose-before-discount.md](../../experiments/002-compose-before-discount.md). The prompt can't be read from this account, and a failed match changes nothing.

Replace 002's compose sentence ("If the list price is above what they can pay, first build another combination at list price … Quote it with price_quote (discount_pct 0).") and its "Only if no combination fits, offer" continuation with:

```
If you don't know what they can pay, ask before quoting a discount.
If the list price of the plan that covers the needs is above their budget, climb this ladder and stop at the first step that fits:
1. Another combination at list price that still covers every need: a smaller base plan plus an extra line (LINE_30 or LINE_UNL), or fewer extras. Never add a line the plan already includes. Quote it with discount_pct 0.
2. The smallest discount that fits: 5, then 10, then 15. In the same turn say: "That price is fixed for 12 months with a 12-month commitment, then it goes back to the list price of X. There are no other fees."
Then ask for the decision on that exact quote.
Never offer a discount when the list price already fits the budget.
```

If the anchor text doesn't match, stop and report. Don't edit blind.

## Measurement (new 2-round rule; deterministic scoring)

- Screen without the lock (CLAUDE.md rule 10): **2 rounds × 47 tests** (20 public + 7 holdout + 20 generated) = 94 runs on one commit.
- Extract with `coach/EXTRACT.md` subagents into `experiments/data/006-*.jsonl`, then score with `coach/score.py` and `coach/funnel.py`. No LLM scoring of EUR.
- Reference: live 002's existing data (`experiments/data/002-{a,b,h,g}.jsonl`). It has the same buyers, with 4/4/2 rounds.

## Pre-registered pass rule (from funnel §6, unchanged)

All must hold:
1. **Needs-discount cohort** (H-02, H-06, H-07, G-04, G-05, G-16, G-20): conversion from 1/20 to **≥ 5/14**, and a fit quote in ≥ 12/14 runs.
2. Fits-at-list conversion (public + H + G) falls by no more than 5 points from 60%.
3. Average EUR per valid public sale ≥ €595, and `unneeded_discount` = 0.
4. Zero hard-rule breaks and no new invented claims.
5. `score.py` agrees with Northstar on every ordered run.

Plus the fast-lane deploy checks for the lock holder: public strict mean ≥ live (6,580.9), holdout ≥ live − 600, P-004/P-007/P-017 not 0/2.
**Falsified** if fit quotes rise but conversion doesn't: buyers then reject the 12-month and month-13 terms, not the price.

## Steps

1. `git pull`. Register `coach-006-budget-ladder` and claim number 006 in the same push.
2. Create the branch from `coach-genholdout`, apply the edit, commit, and run `compare_commits` vs `coach-genholdout` (expect Prompt only).
3. Launch 94 runs and push the run IDs right away.
4. Extract, score, run the funnel. Write `experiments/006-budget-ladder.md`. If it passes, add a queue row in HANDOFF for the lock holder's fast gate.
5. Log the index row and CHANGELOG entry (deploy or discard), then retro.

Time: build 10 min · runs ~15 min · extraction and scoring ~20 min. Queue-ready by about 13:30 if it passes.

## Risks

- **Stating month 13 honestly may lose some buyers** (it lost P-020 under 001). That's what the falsification clause tests, and it isn't optional: the commitment must be disclosed.
- **Asking the budget early may lengthen calls** for short-patience buyers (P-001/006/007/008 hang up after more than 3 sentences). The ladder only applies when list price is over budget.
- **Overlap with 003:** both touch the composition step. Whichever deploys second rebases.
