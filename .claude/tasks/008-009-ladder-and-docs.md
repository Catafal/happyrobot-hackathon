# Plan · Attempts 008 + 009 · forced discount ladder, then docs-complete on top (nested)

Status: **draft, waiting for Jordi's review.** Nothing built, no HappyRobot write, lock not taken. Written 2026-11-28 ~13:35 Madrid.

## Why (evidence)

- **The whole gap is conversion.** On live 002, sold runs reach ≈99% of each buyer's ceiling (value lost by under-pricing: 24 EUR/round public, 76 generated). Missed sales cost 5,187/round public, 5,587 generated, 2,985 holdout (gap split from `002*-scores.csv` vs per-buyer ceilings).
- **Half the unseen-like loss is buyers whose budget is below list** (≈4,590 EUR/round across G-04/05/16/20 and H-02/06/07).
- **Readable cause** ([D- diagnosis](../../experiments/000-diagnosis-discount-step.md), 16 runs on live): 9 of 14 losses never reach the step that fits. 5 runs offer no discount at all, 4 stop at 5% when 10% fits, twice with a false "nothing cheaper". The budget was asked in 6/16.
- **Why 006 failed and what 008 does differently.** 006 told the agent to *choose* "the smallest discount that fits". The agent doesn't calculate which step that is, so it tried 5% (or nothing) and stopped. 008 removes the judgment: ask for the number, then **mandatory successive `price_quote` calls (5 → 10 → 15) before replying**, and a ban on "nothing cheaper" before 15% has been quoted.
- **009 = 008 + the two company_docs objection rules missing from the live prompt:** "Happy with my provider: ask one question about speed or price, do not push" and "Call me later: offer to call back, do not insist". The agent offered a callback in 0/16 coded runs (005).

## Design: nested, so each change can be attributed

| Attempt | HappyRobot branch | Forked from | Change |
| --- | --- | --- | --- |
| 008 | `coach-008-forced-ladder` | `coach-genholdout` commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20; check with `compare_commits` vs live that only tests differ) | Edit A |
| 009 | `coach-009-docs-complete` | 008's commit | Edit A + Edit B |

- 008 vs live = effect of the ladder.
- 009 vs 008 = effect of the docs rules alone.
- Both branches also get the 8 D- tests (same prompts as `coach-diagnosis`, from [diagnosis-buyers.json](../../experiments/diagnosis-buyers.json)) for the mechanical check only. **D- results never gate.**

## Exact edits (prompt node only; tools, names, parameters, initial message untouched)

`find_replace` on 001/002's known sentences. If an anchor doesn't match, stop and report.

**Edit A (008 and 009).** Replace
> Only if no combination fits, offer the smallest discount step (5, 10 or 15) that fits, and say it comes with a 12-month commitment.

with

```
If you don't know the most they can pay per month, ask for that number before offering any discount.
Only if no combination at list price fits that number, you MUST find the discount by calling price_quote before you reply: first with discount_pct 5; if the final price is still above their number, call it again with 10; if still above, with 15. Offer the first step whose final price fits, and say in the same turn that it comes with a 12-month commitment and returns to the list price from month 13; there are no other fees.
Never say there is no cheaper option until you have quoted 15. Never offer a discount when a list-price option fits.
```

**Edit B (009 only).** Append after the line "If they say no, respect it and do not insist.":

```
If they say they are happy with their current provider, ask one question about their current speed or price, then respect the answer. If they ask you to call later, offer to call them back and do not insist.
```

## Measurement

- **Screen** (rule 10, same commit, 2 rounds): per branch 2 × (20 public + 7 holdout + 20 generated + 8 D-) = 110 runs, so 220 for both. Both run at the same time.
- Extract with `coach/EXTRACT.md` and `coach/extract.py`, score with `coach/score.py` and `coach/funnel.py`. No LLM scoring of EUR.
- Reference: live 002 data already on disk (`002-{a,b,h,g,d}.jsonl`).
- **Main number: strict EUR per run** (conversion × average sale), not average sale alone. Converting below-list buyers adds discounted sales, so the average sale should fall while EUR rises.

## Pre-registered predictions and gate (fixed before running)

Mechanical (008 vs live):
1. D-: the fitting step is quoted in ≥ 10/16 runs (live 4/16), and valid sales ≥ 6/16 (live 2/16).
2. Needs-discount cohort (H-02, H-06, H-07, G-04, G-05, G-16, G-20): conversion ≥ 5/14 (live 1/20).
3. `unneeded_discount` = 0, and fits-at-list conversion (public + H + G) drops ≤ 5 pts from 60%. This protects the average sale.

Fast-lane deploy gate (CLAUDE.md step 6, lock holder, `/pr-gate <NNN> fast`, 2 rounds × 27 vs live):
- public strict mean > 6,580.9;
- holdout ≥ live − 600;
- zero hard-rule breaks (discount > 15%, an order without `price_quote`, an order on P-005/P-019/H-05);
- no always-selling buyer (P-004, P-007, P-017) at 0/2.

Choosing between them:
- If both pass, deploy **009 only if its public + holdout + generated strict EUR/round beats 008's**. Otherwise deploy 008: the docs rules add nothing.
- If only one passes, that one.
- **Falsified** if the fitting step is quoted ≥ 10/16 on D- but sales stay ≤ 3/16. Buyers then reject the month-13 terms, not the price (outcome C), and the ladder is not the lever.

## Steps

1. `git pull`. Take the lock in HANDOFF, register both branches in the README registry, add the APPROACHES rows, push. All before the first HappyRobot write.
2. Create 008 from `coach-genholdout`, add the 8 D- tests, apply Edit A, commit, `compare_commits` (expect Prompt + tests). Create 009 from 008's commit, apply Edit B, commit, `compare_commits` vs 008 (expect Prompt only).
3. Launch both screens (220 runs). Push the run IDs right away.
4. Extract, score, run the funnel. Write `experiments/008-forced-ladder.md` and `experiments/009-docs-complete.md`. Push.
5. Fast gate on the winner. On PASS: PR, approve, merge, deploy, then verify live commit = new `development-branch` head. On FAIL: leave it undeployed.
6. CHANGELOG, SCOREBOARD, index and APPROACHES updates. Release the lock.

Time (from approval): build ~15 min · runs ~15 min · extraction and scoring ~30 min · gate ~15 min. That fits inside the 15:15 fast-lane cutoff if started by ~13:50.

## Risks

- **Longer calls.** Asking the budget and making 2–3 quote calls can lose short-patience buyers (P-001/006/007/008). The ladder only fires when list price is over budget, and the extra calls are tool calls, not extra spoken turns.
- **Month-13 refusals** (D- outcome C, 4/16) are not addressed. Disclosure is mandatory.
- **009's callback is a verbal offer only** (no tool schedules it). It's company policy in company_docs, so it's not a false promise, but it must not replace asking for the decision.
- **Overlap.** Unregistered branches `coach-v5-company-facts` (01a221fb-649b) and `coach-v4-restore-discount` (01a221ea-ee37) exist in HappyRobot with no owner in our records. Ask the team before running, in case one already covers Edit B. 003 also touches the composition step: whichever deploys second rebases.
