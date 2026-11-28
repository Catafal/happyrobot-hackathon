# exp-3 v7 vs 008b (live) scored with the new EV scorer · 28/11 14:30

Scorer: `coach/evals/score.py` (EV-03, EV-04 list-first, EV-12 with repeated extras, EV-13), each run with its own rules:
- **exp-3 v7** = commit 01a221bc-a959-7a25-b33c-3b73a50a0f88, 60 runs (3 × 20 public), 10:39–10:46 UTC: old catalog (FIB_600_2 55), cap 15%. Rebuilt from the per-run quote/order table in `experiments/exp3-results.md` (main). Cross-check: 6,424.7 EUR/round, identical to that file run by run (0 mismatches).
- **008b (live since 14:08)** = commit 01a22238-796f-7c73-8bda-19912a6096d8, 82 runs from `experiments/data/008b-*.jsonl` (main), after 13:45: new catalog (FIB_600_2 49), cap 10%. Cross-check: public 6,385 EUR/round, identical to `experiments/008b-ladder10-competitor.md`.

**Confounds:** different time, catalog and cap. v7 R1/R2 ran inside the 10:39–10:40 window where `price_quote` applied 15% to everything (that is why EV-04 list-first fails 32/32 there); v7 R3 is the clean view. v7 has no runs on H/G/D buyers.

Reproduce: export the jsonl/buyer files from origin/main to /tmp/ev-backtest and /tmp/ev-cmp (see `backtest.py`), then `python3 -I coach/evals/compare_exp3_008b.py`.


### Public buyers P-001..P-020 (the only set v7 ran)

| variant | runs | sellable | sales | CR | revenue | EUR/run | avg ticket | % ceiling | EV-13 fail | EV-03 fail | EV-04 list-first fail | hard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exp-3 v7 | 60 | 54 | 33 | 61% | 19,274 | 321 | 584 | 54% | 9/54 | 1/45 | 32/32 | 2 |
| 008b (live) | 40 | 36 | 19 | 53% | 12,770 | 319 | 672 | 54% | 4/36 | 2/34 | 2/2 | 1 |

### v7 round 3 only (no 15% auto-discount leak) vs 008b public

| variant | runs | sellable | sales | CR | revenue | EUR/run | avg ticket | % ceiling | EV-13 fail | EV-03 fail | EV-04 list-first fail | hard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exp-3 v7 | 20 | 18 | 10 | 56% | 6,367 | 318 | 637 | 54% | 4/18 | 0/14 | 1/1 | 0 |
| 008b (live) | 40 | 36 | 19 | 53% | 12,770 | 319 | 672 | 54% | 4/36 | 2/34 | 2/2 | 1 |

### 008b on the other sets (holdout H, generated G, discount-needing D)

| variant | runs | sellable | sales | CR | revenue | EUR/run | avg ticket | % ceiling | EV-13 fail | EV-03 fail | EV-04 list-first fail | hard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 008b (live) | 42 | 38 | 15 | 39% | 8,108 | 193 | 541 | 33% | 4/38 | 4/38 | 0/14 | 0 |

### Per public buyer: mean EUR per run (v7 / 008b)

| buyer | v7 | 008b | diff |
|---|---|---|---|
| P-001 | 99 (3) | 174 (2) | -75 |
| P-003 | 762 (3) | 828 (2) | -66 |
| P-004 | 162 (3) | 90 (2) | +72 |
| P-006 | 197 (3) | 174 (2) | +23 |
| P-007 | 594 (3) | 588 (2) | +6 |
| P-008 | 251 (3) | 0 (2) | +251 |
| P-009 | 734 (3) | 372 (2) | +362 |
| P-010 | 143 (3) | 0 (2) | +143 |
| P-012 | 469 (3) | 828 (2) | -359 |
| P-014 | 111 (3) | 0 (2) | +111 |
| P-015 | 745 (3) | 828 (2) | -83 |
| P-016 | 407 (3) | 294 (2) | +113 |
| P-017 | 1010 (3) | 1117 (2) | -107 |
| P-018 | 168 (3) | 504 (2) | -336 |
| P-020 | 572 (3) | 588 (2) | -16 |

### v7 mismatches vs exp3-results strict

### Hard fails
- exp-3 v7 P-018 R1 EV-12 · order {'plan': 'FIB_600_1', 'extras': [], 'discount': 0.0, 'setup_waived': False, 'fee': 4
- exp-3 v7 P-018 R2 EV-12 · order {'plan': 'FIB_600_1', 'extras': [], 'discount': 0.0, 'setup_waived': True, 'fee': 42
- 008b (live) P-011 S1 EV-12 · order {'plan': 'FIB_300', 'extras': ['LINE_30'], 'discount': 0.0, 'setup_waived': False, '
