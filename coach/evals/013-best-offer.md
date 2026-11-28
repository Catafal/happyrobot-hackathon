# 013 · best_offer tool (screen, not deployed)

| Field | Value |
| --- | --- |
| Date (Madrid) | 2026-11-28 14:50 |
| Owner | Alicia (Claude Code, evals session). Screen on own branch (team rule 10); lock held by Jordi for the BlueWave set, not needed for a screen |
| Reference | live 008b, `development-branch` head = merge commit 01a22244-7cda-7628-acf9-92f769d0eb09 |
| Candidate branch | `coach-013-best-offer` (branch id 01a22269-8526-7c76-9a09-7316eaa6fddb), forked from the 008b head |
| Candidate commit | 01a22269-853b-74e1-9f8d-49a8b3be0116 |
| Decision | pending |

## Why

Backtest on 988 runs (`backtest.md`): EV-13 (reach an offer that covers and fits) and EV-03 (fit) separate sold from lost (0-3% vs 56-59% conversion); a first fitting offer converts 64% at list vs 27% with a discount. Reachable public+generated+holdout CR is 53.5%; fixing EV-13 losses would give ~60%, plus fit/list problems ~67%. The model computing combinations by hand is where those losses happen.

## Change (workflow, allowed since 13:45; WF-1..WF-4 checked)

- New tool `best_offer` (node 72a3b2fa-20d9-40cd-8899-23d2bcb757aa) under the agent prompt, params: fiber_mb, mobile_lines, unlimited_data, tv, wifi_mesh, budget.
- Behind it a read-only Twin SQL node `Find best offer` (01a2226c-5d03-773a-8cfb-068577c6bf7b) that reads catalog, extras and discount_policy and returns the lean plan + extras that cover the needs: list price first; else the smallest policy step (5, 10; max_pct) that fits; `fits_budget=false` when nothing legal fits (e.g. B-03). Extra lines only up to the need, LINE_UNL only if unlimited is needed, TV/MESH only if needed, no repeated extras.
- The tool description carries the call order (call before the first price_quote, then price_quote with the exact values, then ask for the decision), the commitment answer (fixed 12 months, list_fee from month 13, no other fees) and the BlueWave rule (competitor price = budget).
- Unchanged: prompt, initial message, get_catalog / price_quote / create_order (names, params, one create_order).

SQL checked against the Twin before wiring, 6/6 as expected: P-011 FIB_300+LINE_30 37 list · H-02 FIB_600_2+LINE_30 57 list · H-07 FIB_1G_2 -5% 65.55 · B-03 no legal fit · P-004 MOB_1 15 · H-01 FIB_1G_2+MESH 74.

## Runs

Smoke (1 run each): P-011 694e3d6d-fbf2-4b65-be4f-c1df1b01484c · H-07 3db47276-0b34-4c98-91b5-8932933cbc15 · D-01 bd630ea9-3f21-4b61-bef5-95e3f0c9f51f.

## R1 + R2 (v1: commit labelled 01a2226f-0b3a, SQL v1, rows exposed) · 110 runs launched 14:57-15:02

Extracted with main's `coach/EXTRACT.md` + `extract.py` (patched copy `extract_emptysteps.py`: an empty tool result `{"steps":[]}` crashed the original). P + G scored (D + H still extracting):

| variant | set | runs | CR | EUR/run | avg ticket | hard fails |
|---|---|---|---|---|---|---|
| 008b live (4 rounds) | P | 80 | 56% | 326 | 652 | 1 |
| 013 v1 | P | 40 | 53% | 292 | 614 | 4 |
| 008b live | G | 80 | 57% | 310 | 637 | 4 |
| 013 v1 | G | 40 | 32% | 228 | 830 | 7 |

**v1 is worse: not for the queue.** Two causes, both fixed on the branch:
1. **SQL v1 fixed the fiber tier before checking lines**: 300 Mb + 2 lines (or 4 unlimited lines) returned no row; 11 of 120 best_offer calls came back empty (7 runs). v2 (commit 01a2226f-0b3a) takes the lowest tier among combos that cover; checked on the Twin (G-10 -> FIB_600_1+LINE_30+TV 60, G-04 -> FIB_1G_4 -10% 80.10, H-07 unchanged).
2. **The agent flipped `setup_waived` to true in create_order** on plans with no setup fee (MOB_1, FIB_300, FIB_600_1) after quoting false: same price, but order != last quote, so strict = 0 (11 runs, all the 013 hard fails). v3 tool description: setup_fee 0 is not a waiver; copy every field from the last price_quote.

Counterfactual (same runs, setup_waived copied from the quote): P CR 64% (23/36) vs 008b 56%; G 50% (17/34) vs 57% (G still carries the v1 empty-SQL losses). Needs a v3 round to confirm.

## R3 (v3: commit 01a22281-9d32-7615-80e7-66dd28b8efea = SQL v2 + setup_waived rule) · launched 15:16-15:18

27 runs, **G and H only** (`data/013-R3-launch.tsv`); the 20 public buyers were not launched by mistake. Not extracted yet: the extraction subagents stopped at 15:30 on the workspace API usage limit (D+H extract stopped at 13/30 lines, `data/013-DH.jsonl`, D only).

## Status at 15:35

- v1 (R1+R2) is worse than live 008b: do not deploy.
- v3 has both v1 failure causes fixed; the counterfactual on the v1 runs says public CR 64% vs 56%, but there is no v3 measurement yet. With the deploy cutoff at 15:55, Jordi holding the lock, and no extraction capacity, v3 is **not a candidate for today's deploy** unless a teammate extracts R3 and runs a public round now.
- Branch `coach-013-best-offer` stays open (never merged); WF-1..WF-4 hold on every commit.
