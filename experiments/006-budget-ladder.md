# 006 · Fit-the-budget ladder (pre-registered)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 ~12:50 |
| Coach or hand edit | Coach (revenue-anatomy session) |
| Reference HappyRobot commit | Live `development-branch` 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (002). Reference data: `experiments/data/002-{a,b,h,g}.jsonl` |
| Candidate branch and commit | `coach-006-budget-ladder` (branch id 01a221f6-5732-74cc-bc20-1ac1120c22b9), commit 01a221f6-5737-7459-91aa-e407a54dba8e, parent `coach-genholdout` 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20). `compare_commits` vs parent: Prompt only |
| Decision | **Discarded** (not queued): pre-registered check 1 fails (needs-discount cohort 3/14, needs ≥ 5/14; fit quote 8/14, needs ≥ 12/14), check 4 fails (1 order without price_quote, P-004 F2), public −39.9 vs live |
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

## Results · 2-round screen (F1/F2 × 47 = 94 runs, all completed)

Runs report working id 01a221f6-df09-7629-a5a7-222581def0b3 (the snapshot of candidate commit 01a221f6-5737; branch has no other commit). Extracted with `coach/EXTRACT.md` into [006-pa](data/006-pa.jsonl), [006-pb](data/006-pb.jsonl), [006-hga](data/006-hga.jsonl) and [006-hgb](data/006-hgb.jsonl). Scored with `coach/score.py` ([006-scores.csv](data/006-scores.csv)); cohort stages from `coach/funnel.stages()`. Reference: live 002 data (`data/002-{a,b,h,g}.jsonl`).

| Set | Live 002 | 006 | Delta |
|---|---:|---:|---:|
| Public strict / round | 6,580.9 (4 rds) | 6,541.0 (2 rds) | −39.9 |
| Holdout strict / round | 766.6 (4 rds) | 1,419.9 (2 rds) | +653.3 |
| Generated strict / round | 6,599.5 (2 rds) | 6,152.8 (2 rds) | −446.7 |

Pre-registered checks:

| # | Check | Live 002 | 006 | Result |
|---|---|---|---|---|
| 1 | Needs-discount cohort conversion ≥ 5/14 and fit quote ≥ 12/14 | 1/20 · fit 13/20 | **3/14 · fit 8/14** | **FAIL** |
| 2 | Fits-at-list conversion within 5 pts of 60% | 67/112 = 60% | 40/70 = 57% | pass |
| 3 | EUR per valid public sale ≥ 595; unneeded_discount = 0 | 627; 0 | 689; 0 | pass |
| 4 | Zero hard-rule breaks; no new invented claims | — | **1 order without price_quote** (P-004 F2, 0 quotes, order MOB_1 at 15); invented claims not checked (no transcript reading) | **FAIL** |
| 5 | score.py agrees with Northstar on ordered runs | — | 47 ordered; 0 strict sales without `passed` | pass |

Fast-gate checks: public 6,541.0 < 6,580.9 (fail); holdout +653 (pass); P-004 1/2, P-007 2/2, P-017 2/2 (pass).

Cohort by buyer (strict EUR per run):
- H-06 sold once (313.2, 10%).
- H-07 sold once (786.6).
- G-20 sold once (835.6).
- H-02, G-04, G-05 and G-16 did not sell.

Public discount-path buyers: **P-020 sold 2/2 at 600** via ladder step 1 (FIB_600_1 + LINE_30 at list, no commitment; live 2/4). P-011 is still 0/2. P-003 sold 2/2.

**Reading.** The falsification clause was not reached: fit quotes did *not* rise (8/14 = 57% vs live 65%). The agent did not reliably climb the ladder to a quote that fits, so the cohort conversion gain (5% → 21%) comes from the 3 runs where it did. Step 1 (compose at list) clearly works where a list combination exists (P-020). Step 2 (discount to budget) did not happen often enough. No G- or H- transcript was read to diagnose this (team rule).

Caveats:
- Transcripts were copied into JSONL by subagents; the H/G F1 file was retyped by hand, so copy errors are possible (event counts match).
- k = 2 per buyer. Generated −447 is within noise for 20 buyers × 2 rounds.

## Retro

Reference: live 002 public runs (4 rounds, `data/002-{a,b}.jsonl`). Candidate: 006 public runs (2 rounds, `data/006-{pa,pb}.jsonl`). One reference and one candidate run per mover were read with `view_run` by a read-only subagent (18 transcripts). No H- or G- transcript was read: the generated set is a gate, never a diagnosis source.

### Public buyer movers (mean strict EUR, live -> 006)

| Buyer | Live -> 006 | Divergent turn and why | Caused by 006? |
|---|---|---|---|
| P-020 | 300 -> 600 | Both first offered FIB_300 + line at 37 (too slow). Live stopped there; 006 went back to ladder step 1 and found FIB_600_1 + LINE_30 at 50 (list, within 54), and the buyer bought. | **Yes** (step 1) |
| P-010 | 252 -> 0 | Same 42 quote. The 006 buyer asked router, VAT, calls, upload; the agent honestly didn't know, and the buyer walked. The live buyer only asked "is it a promotion?". | No (buyer variance) |
| P-012 | 621 -> 828 | Same 69 + waived setup. The live buyer asked upload speed and walked; the 006 buyer didn't ask. | No (buyer variance) |
| P-003 | 625 -> 828 | Live pushed MESH (60, then 74) and was refused. 006 quoted bare 1G at 69, waived setup, and sold. | Unclear |
| P-016 | 495 -> 330 | Same 55. Asked about later increases, 006 added "I can't guarantee it won't change later"; the buyer demanded a price lock and refused. Live said "no other fees" and sold. | Likely yes (price-change framing) |
| P-011 | 111 -> 0 | 006 took step 1, FIB_300 + line at 37 (list fits 38). The buyer compared it with the competitor's 36 and refused. The ladder never offers 5% when list fits the budget, even against a cheaper competitor. | Unclear |
| P-004 | 180 -> 90 | F2: 006 asked "Is 15 within your budget?" and ordered **without calling price_quote**, so the sale is invalid. | **Yes** (budget question displaced the quote) |
| P-006 | 261 -> 174 | Buyer said "not more than 31"; 006 ordered at 29 at once, without asking for a yes. The buyer protested and hung up. | Unclear (premature close) |
| P-014 | 45 -> 0 | Same 15. 006 framed it as "3 more than you pay now"; the buyer asked for a calls-only option and refused. | Unclear |

### Hypothesis verdict: **failed** (one part held)
- **Step 1 (list-price composition) held:** P-020 2/2 at 600 (live 2/4). "Never discount when list fits" held in every run (unneeded_discount 0).
- **Step 2 (smallest discount to budget) never fired in any public run.** No public buyer needs a discount, so the public set cannot test it, and the cohort that needs it (H-02, H-06, H-07, G-04, G-05, G-16, G-20) reached a fitting quote in only 8/14 runs vs 13/20 live. Why step 2 failed there is **unknown**: the team rule forbids reading G- transcripts to diagnose. The 12-month / month-13 statement was never said in public runs, so it caused no public refusal.
- **Side effects (new failure modes):**
  - Asking the budget displaced the `price_quote` call (P-004: order without a quote, a hard-rule break).
  - Order without an explicit yes (P-006).
  - Unprompted doubt about future price (P-016).
  - Unhelpful "you'd pay more" comparison (P-014).
- No invented facts, no discount drift.

### Process findings
- **Missing information · the step that matters can't be diagnosed.** Step 2 only triggers for buyers whose budget is below list price. None are public, the H- set is gate-only by convention, and G- is gate-only by rule. So the attempt failed on a cohort whose calls nobody may read. Any future fix for this cohort will be designed blind.
- **Measurement · transcripts retyped by hand.** The H/G F1 extractor reported "every file was typed by hand from the view_run output"; nothing compares it to the source. EXTRACT.md says "copy verbatim", but nothing enforces mechanical copying. A copy error would silently change a strict score.
- **Tool economy · extraction cost about 970k subagent tokens for 94 runs** (four extractors: 221k, 211k, 152k, 386k) to copy JSON that `view_run` already returns as JSON. A script that saves each `view_run` result to a file and parses it would cost a fraction and remove the retyping risk.
- **Measurement · funnel output misread once.** `coach/funnel.py` prints the *first failed stage* per run, so a run listed as `fit_quoted` means it did *not* reach a fit. I first read it the other way (live cohort "fit 20/20") before recomputing with `funnel.stages()` (13/20). The script's header doesn't say this.
- **Coordination · worked as designed.** The branch was registered before the first write, evidence pushed at each phase, and 005 and 006 screened in parallel without the lock (rule 10). One push was rejected by a concurrent push and rebased cleanly. The new 2-round rule (004 retro) was applied, and the result was not chased.
- **Rules · the working-commit note held.** Runs reported working id 01a221f6-df09 and nobody flagged a false mismatch. Edit 2 from the 004 retro paid off.

### Proposed CLAUDE.md / skill edits (most severe first)
1. **Script-based extraction.** Applied 13:20: `coach/extract.py` (convert + price-integrity check) and the `coach/EXTRACT.md` update, with tests in `tests/test_extract.py`. A retroactive audit of all 006 and 002 JSONL found 0 problems, so the hand-retyped 006 batch carries no price or argument typos.
2. **A diagnosis buyer set (D-)** of buyers below list price, separate from the G- gate set, so cohorts missing from the public 20 can be diagnosed without breaking the gate-only rule. Applied 13:30: D-01..D-08 in `experiments/diagnosis-buyers.json` (`coach/gen_buyers.py diagnosis`), needs in `coach/buyers.json`, rule in CLAUDE.md. HappyRobot tests not yet created (needs the lock holder).
3. **Document in `coach/funnel.py`** that the per-run lines show the first *failed* stage. Not applied.
