# EV backtest: which criteria move conversion

- sellable runs: 893 (skipped: {'not sellable': 95}), cap 15%
- conversion: 424/893 = 47.5% · capture 46.3% of the oracle ceiling
- `p` = text proxy of an LLM EV (the ev-judge grades the real one). Conversion gap = pass − fail, in points.

| EV | judged | fail rate | conv. if pass | conv. if fail | gap (pts) | lost sales where it failed |
|---|---|---|---|---|---|---|
| EV-11p | 893 | 49% | 48% | 47% | +0 | 49% |
| EV-02p | 855 | 41% | 51% | 47% | +4 | 39% |
| EV-03 | 857 | 17% | 59% | 3% | +56 | 31% |
| EV-13 | 893 | 16% | 56% | 0% | +56 | 30% |
| EV-04 | 190 | 53% | 18% | 23% | -5 | 17% |
| EV-09p | 750 | 6% | 57% | 43% | +14 | 6% |
| EV-12 | 463 | 5% | 96% | 0% | +96 | 5% |
| EV-14 | 22 | 82% | 75% | 33% | +42 | 3% |
| EV-06 | 296 | 4% | 53% | 9% | +44 | 2% |

## Lost sales: main's funnel stage vs the first EV that fails

main (`coach/funnel.py`) says WHERE a sale was lost; the EV set adds WHY. Funnel stage recomputed here with the same rules (quote, quote that covers and fits, order, valid order).

| funnel stage (main) | lost runs | first failing EV in those runs |
|---|---|---|
| 1 no quote | 38 | EV-13 36, EV-12 2 |
| 2 no quote that fits | 103 | EV-13 103 |
| 3 fits, no order | 308 | none (LLM EVs: 07/08/10) 112, EV-02p 101, EV-03 41, EV-04 37, EV-09p 9, EV-14 7, EV-06 1 |
| 4 order not valid | 20 | none (LLM EVs: 07/08/10) 7, EV-02p 7, EV-12 4, EV-04 1, EV-14 1 |

## Conversion by variant

| variant | runs | conversion | capture | EV-13 fail | EV-09p fail |
|---|---|---|---|---|---|
| 002 | 124 | 51% | 51% | 17% | 8% |
| 002p | 100 | 45% | 44% | 17% | 13% |
| 005 | 84 | 48% | 45% | 11% | 1% |
| 006 | 84 | 51% | 51% | 17% | 7% |
| 008 | 100 | 50% | 47% | 11% | 4% |
| 008b | 184 | 48% | 47% | 11% | 2% |
| 008bref | 6 | 50% | 50% | 33% | 0% |
| 009 | 100 | 50% | 48% | 11% | 6% |
| 010g | 84 | 50% | 50% | 7% | 12% |
| 012 | 27 | 0% | 0% | 100% | 0% |
