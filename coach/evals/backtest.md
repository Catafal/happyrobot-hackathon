# EV backtest: which criteria move conversion

- sellable runs: 512 (skipped: {'not sellable': 53}), cap 15%
- conversion: 255/512 = 49.8% · capture 48.6% of the oracle ceiling
- `p` = text proxy of an LLM EV (the ev-judge grades the real one). Conversion gap = pass − fail, in points.

| EV | judged | fail rate | conv. if pass | conv. if fail | gap (pts) | lost sales where it failed |
|---|---|---|---|---|---|---|
| EV-11p | 512 | 52% | 50% | 49% | +1 | 52% |
| EV-02p | 505 | 41% | 54% | 45% | +9 | 44% |
| EV-03 | 506 | 17% | 60% | 4% | +56 | 32% |
| EV-13 | 512 | 13% | 57% | 0% | +57 | 25% |
| EV-04 | 120 | 61% | 26% | 26% | -0 | 21% |
| EV-09p | 444 | 5% | 59% | 38% | +21 | 6% |
| EV-12 | 269 | 4% | 96% | 73% | +23 | 1% |
| EV-06 | 177 | 2% | 55% | 33% | +22 | 1% |

## Conversion by variant

| variant | runs | conversion | capture | EV-13 fail | EV-09p fail |
|---|---|---|---|---|---|
| 002 | 124 | 53% | 53% | 15% | 8% |
| 002p | 58 | 40% | 40% | 19% | 9% |
| 005 | 84 | 50% | 48% | 8% | 1% |
| 006 | 84 | 51% | 50% | 17% | 7% |
| 008 | 81 | 51% | 47% | 10% | 4% |
| 009 | 81 | 49% | 48% | 9% | 4% |
