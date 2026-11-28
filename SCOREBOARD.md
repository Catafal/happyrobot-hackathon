# Team 1 scoreboard

## Development deployment

Live: **v15 · 016 = 010 prompt on claude-fable-5-1**, merge commit `01a2229d-d1c7-77cd-8ca7-280fc0f07756` ("Deployment 0f07756"), 15:47 Madrid. Smoke-tested only. See [CHANGELOG v15](CHANGELOG.md). Previous: v14 010 on gpt-5.6-luna `01a2228c-5236`.

## Internal results

Estimated valid simulated sales in EUR. Each row states the test set and repetitions. Compare rows with matched buyers and repetitions using the [scoring guide](experiments/README.md#comparing-simulated-sales-value).

| Version | Decision | Test coverage | Estimated EUR per round | Delta vs. reference | Uplift vs. starting agent | Evidence |
| --- | --- | --- | ---: | ---: | ---: | --- |
| v1 · Starting Pablo | Original baseline, replaced at 11:58 | 20 public buyers × 2 | €5,321.80 | — | €0.00 | [Baseline runs](CHANGELOG.md#v1--1036--starting-agent-baseline) |
| v2 · Nimbus facts and policy | Discarded | 20 public buyers × 2 | €5,484.00 | ≈ +€162 | ≈ +€162 | [Comparison and regressions](CHANGELOG.md#v2--1053--rolled-back-never-deployed) |
| v3 · 001 process matches company_docs | Discarded | 20 public × 4 (reference: baseline 4 rounds, €5,278.40) + 7 holdout × 4 | €5,760.00 public, €1,138.70 holdout | +€481.60 public (below the 1,464 noise threshold), +€214.20 holdout | +€481.60 vs the 4-round baseline | [001 results](experiments/001-results.md) |
| v4/v5 · 002 compose before discount | Strict gate FAIL; **deployed 11:58 via fast lane** | 20 public × 4 + 7 holdout × 4 | €6,580.90 public, €766.60 holdout | +€1,302.50 public (threshold 1,464), −€157.90 holdout | +€1,302.50 vs the 4-round baseline | [002 results](experiments/002-results.md) |
| exp-2 · answer objections (Priscilla) | Discarded | 20 public × 3, no holdout | €4,233.40 | −€1,045.00 | −€1,045.00 | [exp-2 results](experiments/exp2-results.md) |
| v10 · 008 forced ladder / 009 docs-complete | Discarded / superseded | 20 public × 2 + 7 holdout × 2 + 20 generated × 2, vs live re-measure 002p (new catalog, cap 10) | 008: €6,273.70 public, €1,013.90 holdout; 009: €5,937.00 / €839.80 | 008 +€875.40 public; 009 −€336.70 vs 008 | — (new catalog, not comparable to the morning baseline) | [008](experiments/008-forced-ladder.md), [009](experiments/009-docs-complete.md) |
| v11 · 008b ladder cap 10 + competitor | **Deployed 14:08 (fast lane)** | 20 public × 2 + 7 holdout × 2 vs live re-measure 002p (new catalog, cap 10) | €6,385.00 public, €1,281.80 holdout (live 002p €5,398.30 / €90.00) | +€986.70 public, +€1,191.80 holdout | — (new catalog, not comparable to the morning baseline) | [008b](experiments/008b-ladder10-competitor.md) |
| v11 re-measure · 008b vs 010 | **008b stays live** | 20 public + 7 holdout + 20 generated × 4 rounds each (010 pooled from 002p + 010g) | 008b total €13,625.50 (public €6,517.40, holdout €901.90, generated €6,206.10) | +€589.90 vs 010 pooled, +€48.90 vs fresh 010g | — (new catalog) | [008b re-measure](experiments/008b-ladder10-competitor.md) |
| v12 · BlueWave set (W- × 2) | 008b rolled back to 010 | 16 BlueWave generated buyers × 2 (12 cite BlueWave 45, 4 controls) | 008b €3,766.60, 010 €4,707.40 | 010 +€940.80 | — | [report](experiments/008b-ladder10-competitor.md) |
| v13 · 008c ladder 5 → 10, no competitor line | **Deployed 15:10 (fast lane)** | W- × 2 + 20 public × ~2 + 7 holdout × 2 vs live 010 | W €5,002.90, public €6,754.30, holdout €1,320.00 | W +€295.50; public +€1,008 vs 010 pooled; holdout +€457 pooled / −€316 fresh | — (new catalog) | [report](experiments/008b-ladder10-competitor.md) |
| v8 · 005 no-commitment reassurance | Discarded (screen) | 20 public × 2 + 7 holdout × 2 + 20 generated × 2, vs live 002 | €5,857.00 public, €180.00 holdout, €6,549.00 generated | −€723.90 public, −€586.60 holdout, −€50.50 generated vs live | — (not deployed) | [005 report](experiments/005-risk-reversal.md) |
| v15 · 016 Fable | **Deployed 15:47, final** | Official snapshot only (20 SCORE P- × 1) | €5,341.00 (9 sales) | 010 official readings 5,581 / 7,825 / 2,737 | — (new catalog) | [017 audit](experiments/017-fable-fixes.md) |
| 017 · Fable fixes | Incomplete (freeze) | none run | — | — | — | [017](experiments/017-fable-fixes.md) |

Add each candidate's decision and link its evidence. Label incomplete or screen-only results and use fresh-buyer rows when available. Update the deployment entry from HappyRobot after verifying a new live commit.

## Public leaderboard observations

Record the displayed score and rank once the scoreboard refreshes after a deployment. If it shows a scored commit or refresh time, capture it here. The public board uses deployed development and refreshes about every 15 minutes. Finalist selection uses uplift on the organizers' unseen buyers. [Official scoring rules](README.md#7-how-youre-scored)

| Observed at (Madrid) | Displayed team rank | Displayed EUR | Scored commit or refresh time, if shown | Observation source |
| --- | ---: | ---: | --- | --- |
| ~13:05–13:30 (exact time not noted) | not noted | ~6,100 | Board did not show it; live was 002 `01a221cd-adfd` (morning buyers) | Jordi, in chat |
| ~14:00 (exact time not noted) | not noted | 5,445 (9 orders, 40% conversion, €681 avg) | Not shown; first board after the 13:45 BlueWave re-score. Live was 002 until 13:55, then 010, so it scored one of them. 8 × 681 ≈ 5,445 suggests 1 of 9 orders counted 0 (not confirmed) | Jordi, in chat |
| 15:12 | not noted | 7,824 (12 orders, 60% conversion, €652 avg) | Not shown. 008c went live at 15:10 and the board refreshes about every 15 minutes, so this most likely scored **010** `01a2226c-3afe` (live 14:50–15:10). Confirm 008c on the next refresh | Jordi, in chat |
| ~15:20 (reported by Jordi) | not noted | ~4,200 | Snapshot `zz-scorer-public-20261128-141502` = **008c** `01a2227c-a5a2` (confirmed from the branch list) | Jordi, in chat |
| ~15:35 (reported by Jordi) | not noted | ~2,700 (6 orders, 25% conversion, €547 avg) | Snapshot `zz-scorer-public-20261128-143005` = commit `01a2228c-5236` = **010**, the same agent as the 7,824 reading (`compare_commits` 01a22238-26fd → 01a2226c-3afe → 01a2228c-5236: no changes). Pure board variance | Jordi, in chat |
| ~15:55 (reported by Jordi) | not noted | ~5,300 (9 orders, 45% conversion, €593 avg) | Snapshot ran at 14:45 UTC on a branch forked right after merge commit `01a2229d-d1c7` (**016 · Fable**); run session commit `01a2229d-ebd1` (snapshot working commit). First board reading on Fable; 010's three readings were 5,581 / 7,824 / 2,737 | Jordi, in chat |
