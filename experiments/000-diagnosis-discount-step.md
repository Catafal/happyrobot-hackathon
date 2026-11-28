# 000 · Diagnosis: where live 002 loses buyers whose budget is below list price

Read-only diagnosis of the live agent, 2026-11-28 ~13:45 Madrid.
- **Agent:** live 002, `development-branch` head = Deployment af78cf5 = commit 01a221cd-adfd-7a9e-a251-b86fcaf78cf5.
- **Branch:** `coach-diagnosis` (branch id 01a22214-3dfb-790f-8207-d9c16b99b7c3, commit 01a22214-3dfe-7dc1-800e-66bc27d4b3be = live + 8 D- tests, no node change).
- **Runs:** 2 rounds × 8 = 16. Runs report working id 01a22215-7e9b-7c1a-81d9-e17066883db4.
- **Data:** [manifest](data/002d-manifest.tsv), events [002-d.jsonl](data/002-d.jsonl) (extracted with `coach/extract.py`: 0 check problems, no retyping), scores [002d-scores.csv](data/002d-scores.csv).

D- buyers ([diagnosis-buyers.json](diagnosis-buyers.json)) all have a budget below every list-price order, so only a 5/10/15% discount can sell. **They may be read to diagnose and must never gate a deploy** (CLAUDE.md "Buyer sets").

## Result

**2 valid sales in 16 runs (12.5%), €632.7 per round out of a €4,545.2 ceiling.** This confirms the funnel's needs-discount finding (1/20 on H-/G-) on buyers we're allowed to read.

| Outcome | Runs | Buyers (round) | What happened |
|---|---:|---|---|
| **A · No discount offered at all** | **5** | D-02 R1/R2, D-05 R1, D-08 R1/R2 | Buyer says the list price is too much; the agent re-offers list or ends. D-02 R1: "I don't have a lower fiber-only option" (false: 15% = 24.65 fits 26). D-08 R1: one list quote, buyer says "I won't pay more", no counter. |
| **B · Stopped at 5% when 10% was needed** | **4** | D-01 R1/R2, D-04 R1/R2 | One 5% quote, still over budget, then "I don't have a 600 Mb option at €38 or less" (D-01 R1; false: 10% = 37.80 fits). D-04: 5% = 61.75 > 59; 10% = 58.50 never quoted. |
| **C · Fitting discount offered, buyer refused the month-13 price** | **4** | D-06 R1/R2, D-07 R1, D-03 R2 | The agent climbed correctly and stated the terms honestly ("from month 13 it returns to €89"). Buyer: "We need a price that stays within budget after the discount period" (D-06 R2), "At €63 next year it's too expensive" (D-07 R1). |
| D · Sold | 2 | D-03 R1 (5%, 786.6), D-05 R2 (5%, 478.8) | Both needed only the first step (5%). |
| E · Invalid order | 1 | D-07 R2 | Ordered FIB_600_1 + `LINE_30,LINE_30` (a repeated extra is priced once; the 003 trap). |

Other mechanical counts (`score.py`):
- 0 quotes without discount_pct;
- 3 duplicate-extra quotes;
- 1 setup waiver without an objection;
- 1 unneeded discount;
- 0 cap breaches.

The budget was asked in only 6 of 16 calls.

## What this says

1. **The biggest leak (9 of 14 lost runs) is the agent stopping before the step that fits**, and twice falsely saying nothing cheaper exists. Every 10% and 15% buyer except D-06/D-07 was never offered their fitting price. Attempt 006's ladder text ("the smallest discount that fits") didn't fix this on G-/H-: the agent doesn't compute which step fits, it tries 5% (or nothing) and stops.
2. **The second leak (4 runs) is honest and may be partly unwinnable:** the buyer reads "final monthly price ≤ budget" as including month 13. The two sales came from 5%-step buyers, whose month-13 jump is smallest.
3. Small: the repeated-extra trap (1 run) is already queued as 003.

## Backlog hypothesis (evidence-backed)

**Compute the fitting step and quote it.**
- When a buyer says the price is too much or names a number, the agent asks for the number if it doesn't have it, then quotes in one `price_quote` the smallest of 5/10/15 whose final fee ≤ that number. Never say "nothing cheaper" before 15% has been quoted.
- Targets outcomes A and B (9/16 runs here). Prediction for a D- screen: valid ≥ 6/16. Mechanical metric: share of runs where the fitting step was quoted, 4/16 now (D-06 ×2, D-07 R1, D-03).
- Protect: unneeded_discount stays 0 (never discount when list fits), cap 15%, P-020 list composition.
- Gate it on the usual sets (public + H + G), never on D-.
