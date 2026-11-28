# 013 · Unknown-detail answer map (prompt section + get_catalog description)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 14:55 (goal set), branch 15:04, runs launched ~15:10 |
| Coach or hand edit | Coach (Claude Code, loss-anatomy session), on Jordi's request ("fix the I don't have that detail error type"; tools as skills) |
| Reference HappyRobot commit | `development-branch` head = live 010 (rollback 012), merge **commit** 01a2226c-3afe-77e6-9063-a680d67c18ca ("Deployment 67c18ca") |
| Candidate branch and commit | `coach-013-unknown-detail` (**branch id** 01a22271-1125-730d-9665-563cdc8f1658), **commit** 01a22271-1128-7069-b7b0-0d58230820e5. Reference runs: `coach-013-live-ref` (**branch id** 01a22271-1ad6-7bf1-a1e2-6e322bd986a2, = live 010 + SCORE-P tests) |
| Lock | Not held (approaches session holds it for 008c). Screen only, rule 10. No merge or deploy from this attempt |
| Decision | 013 **discarded** (4 invented claims); 013b **discarded** (4,579 vs live 5,283). Nothing queued or deployed. Live stays 010 |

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

**Method change (documented deviation).** Copying transcripts into JSONL was blocked: `view_run` returns them inline and the auto-mode classifier refused retyping them (correctly: EXTRACT.md forbids hand copies). Instead, collectors recorded per run only the Northstar grade, the `create_order` args and the last `price_quote` args, plus the agent's UNKNOWN and FACT sentences verbatim. [coach/score_orders.py](../coach/score_orders.py) scores those rows with score.py's own rules. It reproduces the official 008b total exactly (5,356.8 from order rows only). The W- screen was launched (32 runs, ids in [013-launch.tsv](data/013-launch.tsv)) but not collected for lack of time.

**SCORE-P (the organizers' 20 public specs), 2 rounds each** ([candidate rows](data/013-orders-R1.tsv), [R2](data/013-orders-R2.tsv), [reference rows](data/013ref-orders-R1.tsv), [R2](data/013ref-orders-R2.tsv), [per run](data/013-scores.txt)):

| | Strict EUR/round | Rounds | Sales/round | Runs with an "unknown" turn | "Unknown" turns |
|---|---:|---|---:|---:|---:|
| 013 candidate (tested commit 01a22271-1128; runs report working id 01a22272-08c7, which became 013b's commit) | **6,106.3** | 6,517.0 / 5,695.6 | 10.0 | 16/40 | 24 |
| live 010 on `coach-013-live-ref` (run commit 01a22271-1ada) | 5,283.2 | 4,633.0 / 5,933.4 | 8.5 | 18/40 | 24 |

Delta +823.1/round, under one round sd (≈1,056), so not proven. Reference P-006 R1 had no audit grade when read (order valid otherwise, +174 if it passes).

Per buyer (candidate − reference, EUR/round): P-008 +414, P-012 +414, P-009 +372, P-007 +279, P-001 +174, P-006 +174, P-017 +25, P-010 +13 · P-003 −393, P-013 −354, P-016 −294.

**Predictions:**
1. "Unknown" turns fall: **not met** (24 vs 24). Runs with any unknown 16 vs 18.
2. P-013 ≥ 1/2: **not met** (0/2, ref 1/2). The agent did quote the right order (FIB_600_2 + TV_PACK €59) and described the TV pack truthfully, but the buyer wants *series* channels, which no source answers. P-009 ≥ 1/2: **met** (1/2 with "mesh included", ref 0/2). P-010 no worse: **met** (1/2 vs 1/2).
3. P-012, P-014, P-017 don't move: P-014 and P-017 **met**; P-012 **moved** (+1 sale).
4. 0 invented claims: **failed**. Two independent checkers ([A](data/013-factcheck-A.tsv), [B](data/013-factcheck-B.tsv)) on 157 agent sentences ([claims](data/013-claims.tsv), [sources](data/013-allowed-sources.md)) agree on 4:
   - P-003 R1: "600 Mb option with two 30 GB lines is €54/month" (no such combination at that price)
   - P-008 R2: "€54/month: 600 Mb fiber plus one 30 GB mobile line" (FIB_600_1 is €42)
   - P-010 R1: "€42/month permanently at list price" (price guarantee)
   - P-014 R2: "calls are included" (no source)
   B also flags P-003 R1 quoting €69 "no other fees" without the €49 setup fee. Live 010's claims were not fact-checked, so its own invention rate is unknown (002 had 7 in 108 runs).
5. W- not collected.

## Decision

- **Discarded (screen).** Pre-registered check 4 (0 invented claims) fails, with both checkers agreeing. The +823 EUR/round is promising but within noise, and the mechanism prediction (fewer "unknown" turns) did not hold.
- **What worked:** quoting the right combination for TV and mesh buyers (P-013, P-009), and the get_catalog description as a "when to look it up" cue. No discount above 10%, 0 orders without a quote.
- **What broke:** "say in the same turn what it includes" makes the agent describe combinations from memory. Two wrong descriptions of a €54 quote, one "permanently", and one "calls are included".
- **Next (013b, not started):** keep the answer map, but (a) describe a quote only from the plan_id and extras that price_quote just priced, (b) drop the "say what it includes" line from the first quote, (c) list "calls" and "price guarantees" explicitly under can't-confirm. Re-screen with the claim check on both versions.
- Live: 01a2226c-3afe-77e6-9063-a680d67c18ca (010), unchanged.

## 013b (same branch, 15:25)

**Edit on 013** (commit 01a22272-08c7-75ef-bd4f-639d157d85df):
- Replaced "When you give a price, say in the same short turn what it includes…" with "Describe a price only with the plan_id and extras you just sent to price_quote, using get_catalog's speed, lines and data for exactly those ids. Never describe a combination you have not quoted, and never call a price permanent."
- The can't-confirm list now also names "call minutes or whether calls are included, future prices or price guarantees".

**Predictions (15:25, before runs):** 0 invented claims (both checkers); EUR on SCORE-P × 2 not below live-ref 5,283.2; P-009 still sells ≥ 1/2. Same gate as 013. Reference = the same live-ref rows (2 rounds).

**013b results (SCORE-P × 2, [rows R1](data/013b-orders-R1.tsv), [R2](data/013b-orders-R2.tsv), [per run](data/013b-scores.txt), [claims](data/013b-claims.tsv)):**

| | Strict EUR/round | Rounds | Sales/round | "Unknown" turns |
|---|---:|---|---:|---:|
| 013b | **4,579.1** | 5,258.2 / 3,900.0 | 8.5 | 29 |
| 013 | 6,106.3 | 6,517.0 / 5,695.6 | 10.0 | 24 |
| live 010 (live-ref) | 5,283.2 | 4,633.0 / 5,933.4 | 8.5 | 24 |

- 2 Northstar failures (P-016 R2, P-017 R2: create_order before the explicit yes), 1 under-covering order (P-009 R1: FIB_600_1 + LINE_UNL + MESH = 2 lines for a 3-line need), 2 unneeded 5% discounts (P-012 R1, P-016 R1).
- **Decision: discarded.** Gate check 1 fails (below live by 704/round). Fact-check result does not change it.

**Line of work, overall.** Of 013 and 013b, only 013 beat live (+823/round, within noise), and it invents facts. Telling the agent to describe quotes carefully cost sales and order discipline instead (013b). The unknown-detail loss is real (24% of runs), but two prompt variants did not move the number of "unknown" turns. The remaining lever is outside these prompts: the sources hold no channel lists, upload, ping or call figures. Live stays 010 (01a2226c-3afe).
