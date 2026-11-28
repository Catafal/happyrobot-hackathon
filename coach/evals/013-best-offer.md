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
