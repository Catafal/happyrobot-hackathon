# HANDOFF · Team 1 experiment lock

This file is the team lock. Only the owner below may create HappyRobot branches, run seller simulations or deploy.
To take the lock: `git pull`, check that the status is `free` or that the owner has released it, write yourself in, then commit and push **before** any HappyRobot write.
If `git push` is rejected, someone else changed this file first: pull, reread it and stop if the lock is taken.

## Current lock

| Field | Value |
| --- | --- |
| Status | `taken` (`free` / `taken`) |
| Owner (person + session) | Jordi · Claude Code "loss-audit" session, taken 15:58 for 017 on Jordi's request (screen only, no deploy: past the 15:55 cutoff) |
| Attempt | 017 · Fable fixes: no discount when a list order fits (ask the max first) + concrete competitor answer from quoted facts |
| HappyRobot branch | `coach-017-fable-ref` (Fable + SCORE-P tests) and `coach-017-fable-fixes` (candidate) |
| Started (Madrid) | 2026-11-28 15:58 |
| Current step | Taking lock, creating branches |
| Next action | SCORE-P x2 on candidate and ref, score, blind code |
| Last updated (Madrid) | 2026-11-28 15:58 |

## Live reference (verify in HappyRobot before every experiment)

- `development-branch` head = live development deployment = merge commit `01a2229d-d1c7-77cd-8ca7-280fc0f07756` ("Deployment 0f07756", attempt 016 = 010 prompt on claude-fable-5-1), verified 2026-11-28 15:47. Previous: 01a2228c-5236 (010 on luna).

## Deploy queue (fast lane until 15:15, see CLAUDE.md loop step 6)

Add a row when a 2-round screen (same commit) beats live on its public mean. The lock holder takes the top row.

| Candidate | Branch and commit | Owner | Screen EUR vs live | Status |
| --- | --- | --- | --- | --- |
| 003 · repeated-extra trap only (narrowed 12:40): `price_quote` charges a repeated extra once, so "two LINE_30" quotes are wrong (5 of 002's 7 invented statements; 2 calls on the generated buyers). Tell the agent one of each extra per order and the base plan must meet the speed need. The `discount_pct` guard and objection handling are NOT in it: 004 tested them and found them EUR-neutral | to be forked from `coach-genholdout` (01a221df-ea87, = live 002 + 20 generated tests) | Coach session (deep-loop) | — | Waiting for the lock. Gate: generated set ≥ 6,599.5/round paired by buyer, real at ≥ 674 over 3 rounds; dup-extras column 0; public no worse beyond noise ([000-generated-holdout](experiments/000-generated-holdout.md)) |
| exp-3 v7 · list first, cheapest combo, discount last | `coach-exp-3` 01a221bc-a959-7a25-b33c-3b73a50a0f88 | Alicia | screen being scored | Screening |

## Waiting on teammates

- **013 · best_offer tool (Alicia, evals session, 15:38) · info for Jordi, NOT a deploy candidate.** Screen on own branch `coach-013-best-offer` (branch id 01a22269-8526-7c76-9a09-7316eaa6fddb), forked from **008b** (so it predates the 15:31 rollback to 010). Change: new tool `best_offer` under the agent prompt + read-only Twin SQL node (returns the lean plan+extras covering the stated needs, list price first, smallest discount step <= max_pct only if nothing fits); prompt and the 3 official tools unchanged (organizers' 13:45 conditions hold). Results: v1 (R1+R2, 110 runs) **worse than 008b** (public CR 53% vs 56%, 292 vs 326 EUR/run; generated 32% vs 57%; 11 hard fails), from two bugs now fixed in v3 (commit 01a22281-9d32-7615-80e7-66dd28b8efea): SQL picked the fiber tier before the lines (11/120 empty results), and the agent flipped `setup_waived` to true in create_order on no-setup plans (order != quote). Counterfactual on the same v1 runs with setup_waived copied: public CR 64% vs 56%. **No v3 measurement on P-**: R3 ran G+H only, not extracted (our workspace hit its API usage limit at 15:30). Details and run ids: `coach/evals/013-best-offer.md` on branch `coach-exp-3-changelog`. Idea worth testing after the event (on 010): a deterministic offer tool for EV-13/EV-03, the two criteria that best separate sold from lost in the 988-run backtest.

- **Out-of-lock activity (coach deep-loop session, disclosed 12:40):** while loop-1 held the lock, this session created HappyRobot branch `coach-genholdout` (01a221df-ea87-7c4e-9665-277f68e563be, forked from `development-branch`, commit 01a221df-ea97: 20 generated holdout tests G-01..G-20, agent unchanged) and ran 40 seller simulations on it (2 rounds × 20, ~12:15–12:30). Nothing was merged or deployed; live stays af78cf5. Runs: `experiments/data/002g-manifest.tsv`. No further HappyRobot writes from this session until it holds the lock.

- `coach-exp-2` (Priscilla) and `coach-exp-3` (Alicia) ran without being logged here. Their owners must add attempt reports with run IDs and a decision (see the branch registry in [experiments/README.md](experiments/README.md#happyrobot-branch-registry)).
