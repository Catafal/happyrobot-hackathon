# EV backtest: which criteria move conversion

- sellable runs: 692 (skipped: {'not sellable': 72}), cap 15%
- conversion: 335/692 = 48.4% · capture 46.6% of the oracle ceiling
- `p` = text proxy of an LLM EV (the ev-judge grades the real one). Conversion gap = pass − fail, in points.

| EV | judged | fail rate | conv. if pass | conv. if fail | gap (pts) | lost sales where it failed |
|---|---|---|---|---|---|---|
| EV-11p | 692 | 51% | 50% | 47% | +2 | 52% |
| EV-02p | 682 | 41% | 51% | 46% | +5 | 42% |
| EV-03 | 684 | 18% | 59% | 3% | +55 | 33% |
| EV-13 | 692 | 14% | 56% | 0% | +56 | 27% |
| EV-04 | 158 | 63% | 22% | 20% | +2 | 22% |
| EV-09p | 591 | 6% | 58% | 43% | +15 | 6% |
| EV-12 | 365 | 5% | 96% | 0% | +96 | 5% |
| EV-14 | 19 | 84% | 67% | 38% | +29 | 3% |
| EV-06 | 237 | 3% | 52% | 17% | +35 | 1% |

## Lost sales: main's funnel stage vs the first EV that fails

main (`coach/funnel.py`) says WHERE a sale was lost; the EV set adds WHY. Funnel stage recomputed here with the same rules (quote, quote that covers and fits, order, valid order).

| funnel stage (main) | lost runs | first failing EV in those runs |
|---|---|---|
| 1 no quote | 10 | EV-13 8, EV-12 2 |
| 2 no quote that fits | 89 | EV-13 89 |
| 3 fits, no order | 244 | none (LLM EVs: 07/08/10) 81, EV-02p 79, EV-04 44, EV-03 28, EV-14 6, EV-09p 5, EV-06 1 |
| 4 order not valid | 14 | none (LLM EVs: 07/08/10) 5, EV-02p 5, EV-12 2, EV-04 1, EV-14 1 |

## Conversion by variant

| variant | runs | conversion | capture | EV-13 fail | EV-09p fail |
|---|---|---|---|---|---|
| 002 | 124 | 51% | 50% | 17% | 8% |
| 002p | 100 | 45% | 43% | 17% | 13% |
| 005 | 84 | 48% | 45% | 11% | 1% |
| 006 | 84 | 51% | 51% | 17% | 7% |
| 008 | 100 | 50% | 46% | 11% | 4% |
| 008b | 100 | 44% | 42% | 14% | 1% |
| 009 | 100 | 50% | 47% | 11% | 6% |
