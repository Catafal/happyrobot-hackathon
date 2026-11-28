# 013 · Unknown-detail answer map (prompt section + get_catalog description)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 14:55 (goal set), branch 15:04, runs launched ~15:10 |
| Coach or hand edit | Coach (Claude Code, loss-anatomy session), on Jordi's request ("fix the I don't have that detail error type"; tools as skills) |
| Reference HappyRobot commit | `development-branch` head = live 010 (rollback 012), merge **commit** 01a2226c-3afe-77e6-9063-a680d67c18ca ("Deployment 67c18ca") |
| Candidate branch and commit | `coach-013-unknown-detail` (**branch id** 01a22271-1125-730d-9665-563cdc8f1658), **commit** 01a22271-1128-7069-b7b0-0d58230820e5. Reference runs: `coach-013-live-ref` (**branch id** 01a22271-1ad6-7bf1-a1e2-6e322bd986a2, = live 010 + SCORE-P tests) |
| Lock | Not held (approaches session holds it for 008c). Screen only, rule 10. No merge or deploy from this attempt |
| Decision | pending |

## Evidence

**Leak size** (`python3 coach/unknown_leak.py experiments/data/*.jsonl`, no AI; holdout counted in aggregates only):
1,017 sellable runs today across all variants. **241 (24%) contain an agent turn admitting it doesn't know or can't confirm. Those runs sell 7%; the other 776 sell 60%.** Part of the gap is pickier buyers, not only the reply.

| Topic of the buyer question | Runs | Sold | Sale rate |
|---|---:|---:|---:|
| channels / TV content | 62 | 0 | 0% |
| coverage / WiFi reach | 52 | 6 | 12% |
| router | 44 | 1 | 2% |
| calls / minutes | 28 | 1 | 4% |
| upload | 22 | 0 | 0% |
| price guarantee | 16 | 2 | 12% |
| cancel / commitment terms | 11 | 0 | 0% |
| ping / latency | 10 | 0 | 0% |

Official runs ([loss anatomy](000-loss-anatomy-008b.md)): UNKNOWN_DETAIL is the largest loss code, ≈€2,300/round on the organizers' SCORE-P buyers, double-coded 37/40.

**Cause in the prompt.** Live 010 contains, since 001: "If asked something not listed here, say in one sentence that you don't have that detail, then continue with the offer and ask for the decision." `get_catalog` is described only as "Returns Nimbus plans.", so the agent doesn't treat it as the place to look up what a plan or extra includes.

## Answer map (Twin text only)

| Question kind | Class | Answer the agent may give | Source |
|---|---|---|---|
| TV, channels, series, football | sourced (+ unknown channel list) | TV pack is sports and movies, €10; quote with TV_PACK | extras `TV_PACK` name "TV pack (sports and movies)", fits "Families and sports fans"; company_docs facts |
| WiFi in every room, big home | sourced | Mesh adds 2 extra points, for big homes; included in the quoted price when quoted with MESH | extras `MESH` "WiFi mesh (2 extra points)", fits "Big homes and remote workers" |
| Router, equipment, extra costs | derived | No other fees; quoted monthly price (+ 1 Gb setup fee) is everything | company_docs facts "There are no other fees." |
| Cancelling, penalties | sourced | At list price no commitment; with a discount 12 months | company_docs facts "No commitment on base plans; a 12-month commitment applies only when a discount is given" |
| Lines, data per line, unlimited | sourced | From get_catalog (`lines`, `mobile_gb_per_line`, 999 = unlimited) | catalog |
| Upload speed, ping, call minutes, coverage at an address | unknown | Say once it can't be confirmed, give the plan's confirmed speed/lines/data, ask | none |

## Exact edit (Turbo workspace, 2 find-and-replace edits; tool names and parameters unchanged)

1. Prompt, "Nimbus facts" section. The sentence "If asked something not listed here, say in one sentence that you don't have that detail, then continue with the offer and ask for the decision." is replaced by a section "## Answering questions about details":
   - When giving a price, say in the same short turn what it includes (speed, lines and data, extras), no commitment at list price, no other fees.
   - Check get_catalog before saying you don't know something about a plan or extra.
   - TV/channels/series/football → TV pack is sports and movies, quote with TV_PACK; no channel list (say so only if asked again).
   - WiFi every room/big home/thick walls → mesh adds 2 extra points for big homes; quote with MESH, say it's included in that price.
   - Router/equipment/extra costs → no other fees; monthly price (+ 1 Gb setup fee) is everything.
   - Cancelling/penalties → at list price no commitment; with a discount the 12-month commitment applies.
   - Only for figures no source gives (upload, ping, call minutes, address coverage): say once you can't confirm that figure, give the plan's confirmed speed/lines/data; never guess, never repeat.
   - Then ask for the decision on the plan and the quoted price.
   The following sentence ("Do not promise anything else: no price guarantees beyond these facts, and describe a plan only with what get_catalog returns.") is kept.
2. `get_catalog` description "Returns Nimbus plans." → "Returns every Nimbus plan (fiber speed in Mb, number of mobile lines, data per line in GB where 999 means unlimited, monthly fee, setup fee, notes) and every extra (name, monthly fee, what it is for). Call it before answering any question about what a plan or an extra includes, instead of saying you don't have the detail."

## Predictions (written 15:12, before any 013 run finished)

On SCORE-P, 2 rounds each, candidate vs `coach-013-live-ref`:
1. "Unknown" turns per run fall (script) and the sale rate of runs with a detail question rises.
2. **P-013** sells at least 1/2 (FIB_600_2 + TV_PACK €59), **P-009** at least 1/2 (mesh named as included), **P-010** no worse.
3. **P-012, P-014, P-017 do not move** beyond noise (upload, call minutes, router: no source).
4. **0 invented claims** (two independent fact-checkers vs the Twin text), 0 hard-rule breaks, 0 discounts above 10%.
5. W- set (BlueWave, 2 rounds) no worse than live 010's 4,707.4/round (`010g-W*`, approaches session) beyond noise.

Gate for the deploy queue: public SCORE-P strict mean above live-ref, W- not lower beyond noise, 0 invented claims, 0 rule breaks.

## Results

pending

## Decision

pending
