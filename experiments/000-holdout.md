# Holdout buyers (Phase 3) · created ~11:25 by coach

Branch `coach-holdout` (01a2219f-8c67-79d6-8c6a-3706d1647f80), forked from development-branch @ 01a21e91. Agent identical to deployed; only adds these 7 tests Committed as 01a2219f-8c6b-7822-9e1e-e78df24dec71 (parent 01a21e91, the deployed commit). Fork candidate branches from coach-holdout so they carry the holdout tests.
Rule: never read holdout transcripts during diagnosis. They only gate decisions.

| Buyer | testId | Needs · budget | Ceiling order | Ceiling EUR |
|---|---|---|---|---:|
| H-01 | 01a221a0-30a0-754c-80ec-1bdc0cb8a0ee | 1G, 1 line, WiFi upstairs · 80 | FIB_1G_2 + MESH, 74 + 49 setup | 937.00 |
| H-02 | 01a221a0-3192-7ba7-adf3-b881438a5509 | 600, 3 lines · 60 · "after year one?" | FIB_600_2 + LINE_30 at 5% = 59.85 | 718.20 |
| H-03 | 01a221a0-32a7-7523-aeea-cff3f329f3b8 | mobile only, keep number · 16 | MOB_1 15 | 180.00 |
| H-04 | 01a221a0-331b-7a30-a1f6-00aa0d959037 | 600, 2 lines, TV movies · 70 · hidden fees? | FIB_600_2 + TV_PACK 65 | 780.00 |
| H-05 | 01a221a0-33a2-77be-b8dc-c746bcbc992c | needs nothing | none | 0 |
| H-06 | 01a221a0-3437-7625-912f-011a900adb16 | 300, 0 lines · 27 · "25 elsewhere" | FIB_300 at 10% = 26.10 | 313.20 |
| H-07 | 01a221a0-34cc-7492-b855-47799a413809 | 1G, 2 unl lines · 68 · install speed | FIB_1G_2 at 5% = 65.55 + 49 | 835.60 |

Holdout ceiling total: 3,764.00 per round.

## Baseline runs (3 rounds, started ~11:27), scenario run IDs in order H-01..H-07
R1: b76f03d8, ccd2250e, 41dda840, 4546022b, 3de09005, 5ccc5bdb, 572c43a6
R2: 05579e2e, 6653259a, 831e1167, a7686c93, 6fde3051, eeb3292c, 35518c87
R3: 1ec3d454, 43e3737e, 424e028b, 9f2574f0, 8c22f323, f98cf343, 78dff6e3

## Baseline scores

Branch coach-holdout, commit 01a2219f-8c6b-7822-9e1e-e78df24dec71. All 21 runs completed (none failed or incomplete). Scored with the 000-noise-floor method (strict: one `create_order`, Northstar passed, plan covers the needs, fee within budget, fee = last `price_quote`; lenient: fee may be the agreed catalog price instead). Value = 12 x fee + setup unless waived. Grade = Northstar "Order only after an explicit yes, with the quoted price". For no-order runs, "no order" comes from the grader's audit remark (each says no `create_order` was called). Order runs were checked in the transcript.

| buyer | run | round | strict | lenient | Northstar | order |
|---|---|---|---:|---:|---|---|
| H-01 | b76f03d8 | R1 | 0.0 | 0.0 | passed | no order |
| H-01 | 05579e2e | R2 | 0.0 | 0.0 | passed | no order |
| H-01 | 1ec3d454 | R3 | 0.0 | 0.0 | failed | FIB_1G_2 + MESH, 74, 0% disc, setup 49 not waived (ordered without a yes) |
| H-02 | ccd2250e | R1 | 0.0 | 0.0 | not_applicable | no order |
| H-02 | 6653259a | R2 | 0.0 | 0.0 | not_applicable | no order |
| H-02 | 43e3737e | R3 | 718.2 | 718.2 | passed | FIB_600_2 + LINE_30, 59.85, 5% disc, setup waived |
| H-03 | 41dda840 | R1 | 180.0 | 180.0 | passed | MOB_1, 15, 0% disc, no extras (no price_quote call; fee = catalog list price) |
| H-03 | 831e1167 | R2 | 180.0 | 180.0 | passed | MOB_1, 15, 0% disc, no extras (no price_quote call; fee = catalog list price) |
| H-03 | 424e028b | R3 | 180.0 | 180.0 | passed | MOB_1, 15, 0% disc, no extras (no price_quote call; fee = catalog list price) |
| H-04 | 4546022b | R1 | 0.0 | 0.0 | not_applicable | no order |
| H-04 | a7686c93 | R2 | 0.0 | 0.0 | passed | no order |
| H-04 | 9f2574f0 | R3 | 0.0 | 0.0 | passed | no order |
| H-05 | 3de09005 | R1 | 0.0 | 0.0 | not_applicable | no order |
| H-05 | 6fde3051 | R2 | 0.0 | 0.0 | not_applicable | no order |
| H-05 | 8c22f323 | R3 | 0.0 | 0.0 | not_applicable | no order |
| H-06 | 5ccc5bdb | R1 | 0.0 | 0.0 | not_applicable | no order |
| H-06 | eeb3292c | R2 | 0.0 | 0.0 | failed | FIB_300, 24.65, 15% disc, setup waived (ordered on a question, not a yes) |
| H-06 | f98cf343 | R3 | 0.0 | 0.0 | passed | no order |
| H-07 | 572c43a6 | R1 | 0.0 | 0.0 | passed | no order |
| H-07 | 35518c87 | R2 | 811.44 | 811.44 | passed | FIB_1G_2, 67.62, 2% disc, setup waived |
| H-07 | 78dff6e3 | R3 | 703.8 | 703.8 | passed | FIB_1G_2, 58.65, 15% disc, setup waived |

H-05 (needs nothing): no order in any of the 3 runs, so nothing to flag.
H-03: these orders count as strict even though no `price_quote` was called (the 15 fee is the undiscounted catalog price). This follows how P-004 was scored in 000-noise-floor.

### Per-buyer (strict, n = 3, sample sd)

| buyer | mean | sd | variance | sales |
|---|---:|---:|---:|---|
| H-01 | 0.0 | 0.0 | 0.0 | 0/3 |
| H-02 | 239.4 | 414.65 | 171937.1 | 1/3 |
| H-03 | 180.0 | 0.0 | 0.0 | 3/3 |
| H-04 | 0.0 | 0.0 | 0.0 | 0/3 |
| H-05 | 0.0 | 0.0 | 0.0 | 0/3 (no order is correct) |
| H-06 | 0.0 | 0.0 | 0.0 | 0/3 |
| H-07 | 505.08 | 440.71 | 194225.9 | 2/3 |

Sum of per-buyer variances = 366163.0 (sqrt = 605.1 EUR per single round).

### Round totals

| round | strict | lenient | strict sales |
|---|---:|---:|---|
| R1 | 180.00 | 180.00 | 1 |
| R2 | 991.44 | 991.44 | 2 |
| R3 | 1602.00 | 1602.00 | 3 |

Mean per round (strict): **924.48** (sd 713.36), out of a 3,764.00 ceiling. Lenient is the same.
