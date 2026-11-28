# Run data and deterministic scores

Reading and judging are separated:
1. **Extract (subagents, copy only).** `coach/EXTRACT.md` tells a subagent to copy each run's events verbatim from `view_run` (messages, tool calls with raw args, quote results) into one JSONL line per run. No scoring, no paraphrase.
2. **Score (code, no AI).** `coach/score.py` replays the `price_quote` SQL (distinct extras, omitted `discount_pct` = 15%, half-up rounding) and applies README §7. Buyer needs and budgets live in `coach/buyers.json`. Tests: `python3 -m unittest discover -s tests` (18 tests).

```bash
python3 coach/score.py experiments/data/002-*.jsonl --csv experiments/data/002-scores.csv --md experiments/data/002-summary.md
```

## Validation (2026-11-28 ~12:25)

All 108 runs of 002 (`coach-002-compose`, 4 rounds × 27 tests) re-scored by the script: **0 disagreements** with the earlier subagent scores (`002-results.md`) on strict and lenient EUR, run by run.

| variant | set | runs | strict EUR/round | lenient EUR/round | sales/round | quotes w/o discount_pct | orders ≠ last quote | dup extras | waived w/o objection | unneeded discount | cap breach | no-need order |
|---|---|---:|---:|---:|---:|---|---|---:|---:|---|---:|---:|
| 002 | public | 80 | 6,580.9 | 6,784.9 | 10.50 | 0/104 | 1/43 | 2 | 0 | 0/43 | 0 | 0 |
| 002 | holdout | 28 | 766.6 | 766.6 | 1.75 | 0/51 | 0/7 | 0 | 0 | 0/7 | 0 | 0 |

Files: `002-manifest.tsv` (run ids), `002-{a,b,h}.jsonl` (events), `002-scores.csv` (per run), `002-summary.md`.

## Not scored

`excluded/`: the baseline extraction. Only one baseline run per test is still listable (the listing returns the newest 25 runs per test), and the extractor inferred Northstar grades instead of reading them. Baseline figures elsewhere (5,278/round) remain subagent-scored.

## Using it for a new candidate

1. Run the tests; save `buyer, round, scenario_run_id, target_run_id, northstar` to `<variant>-manifest.tsv` (northstar from the run listing's grade or result_state).
2. Extract with `coach/EXTRACT.md` into `<variant>-*.jsonl`.
3. `python3 coach/score.py experiments/data/<variant>-*.jsonl experiments/data/002-*.jsonl` prints both side by side. The behaviour columns should be 0 for anything we deploy.
