# APPROACHES · Team 1

One row per approach the team has tried, is running, or has queued, whoever owns it. This is the one-page map; details live in the linked files.

**Rule:** add a row the moment an idea gets a name (even before a branch exists), and update its status at every phase (queued → building → screening → gated → deployed / discarded). Then `git pull`, commit and push.

Live now: **016 · 010 prompt on claude-fable-5-1**, commit `01a2229d-d1c7-77cd-8ca7-280fc0f07756` (15:47). Smoke-tested only.

## Agent changes

| # | Approach (one line) | Owner | HappyRobot branch | Status | Result vs reference (EUR/round) | Details |
| --- | --- | --- | --- | --- | --- | --- |
| v1 | Starting agent | Organizers | `development-branch` @ 01a21e91 | Replaced 11:58 | €5,321.80 public (20 × 2) | [baseline](experiments/000-noise-floor.md) |
| v2 | Nimbus facts + policy block in prompt | Coach | `coach-exp-1` | Discarded | ≈ +€162 public (noise) | [CHANGELOG v2](CHANGELOG.md#v2--1053--rolled-back-never-deployed) |
| exp-2 | Answer objections, ask for the decision | Priscilla | `coach-exp-2` | Discarded | −€1,045 public (20 × 3) | [exp-2 results](experiments/exp2-results.md) |
| exp-3 | Facts + order only after explicit yes + no-commitment price; v7 = list first, cheapest combo, discount last | Alicia | `coach-exp-3` | Screening v7 (in deploy queue) · **no report yet** | pending | [HANDOFF queue](HANDOFF.md) |
| 001 | Process matches company_docs | Jordi | `coach-001-docs` | Discarded | +€481.6 public, +€214.2 holdout | [001](experiments/001-process-matches-docs.md) |
| 002 | Compose before discount (on top of 001) | Jordi | `coach-002-compose` | **Deployed (fast lane)** | +€1,302.5 public, −€157.9 holdout | [002](experiments/002-compose-before-discount.md) |
| 003 | Repeated-extra trap only (one of each extra, base plan meets speed); narrowed after 004 found the discount_pct guard EUR-neutral | Coach (deep-loop session) | not forked yet (will fork from `coach-genholdout`) | Queued, waiting for the lock | — | [HANDOFF queue](HANDOFF.md) |
| gen-holdout | 20 generated buyers from the public template (stand-in for unseen buyers); 002 bar 6,599.5/round, detectable ~674 over 3 rounds | Coach (deep-loop session) | `coach-genholdout` | Ready to use as a gate | 002: 6,599.5 generated | [generated holdout](experiments/000-generated-holdout.md) |
| 004 | Price guard in tool descriptions (H1) + objection handling (H3) | Jordi (revenue-anatomy session) | `coach-004-price-guard` | Discarded 12:30 | 3 screens average = live; H1 guard works but EUR-neutral, H3 failed | [004](experiments/004-price-guard-objections.md) |
| 005 | Risk reversal: no-commitment reassurance after a question the agent can't answer | Jordi (loop-1 session) | `coach-005-risk-reversal` | Discarded 13:21 (screen 2 × 47) | −723.9 public, −586.6 holdout, −50.5 generated; targets P-002/P-013 stayed 0 | [005](experiments/005-risk-reversal.md) |
| 006 | Fit-the-budget ladder: buyers below list price convert 1/20 on live 002 | Coach (revenue-anatomy session) | `coach-006-budget-ladder` | Discarded 13:05 (screen 2 × 47) | −39.9 public, +653.3 holdout, −446.7 generated; cohort 3/14 (needed 5/14) | [006](experiments/006-budget-ladder.md) |
| 008 | Forced discount ladder: ask the max, then MUST call price_quote 5 → 10 → 15 before replying; never "nothing cheaper" before 15 | Jordi (approaches session) | `coach-008-forced-ladder` | Superseded by 008b 14:05 (15% step breaks the new cap) | vs live re-measure: +875 public, +924 holdout, −133 generated | [008](experiments/008-forced-ladder.md) |
| 009 | Docs-complete, nested on 008: + "happy with provider → one question" + "call me later → offer callback" | Jordi (approaches session) | `coach-009-docs-complete` | Discarded 14:05 | vs 008: −337 public, −174 holdout; 2 orders at 15% | [009](experiments/009-docs-complete.md) |
| 008b | 008 with the ladder capped at 10 + "a cheaper competitor offer counts as their number" (BlueWave 45 vs 49 at 10% = 44.10) | Jordi (approaches session) | `coach-008b-ladder10-competitor` | Deployed 14:08, rolled back 14:50 (BlueWave set: −941 vs 010) | vs live re-measure: +987 public, +1,192 holdout, 0 rule breaks | [CHANGELOG v10](CHANGELOG.md) |
| 010 | Hotfix: discount steps "5 or 10" after the organizers' 10% cap | Jordi (approaches session) | `coach-010-cap10-hotfix` | Deployed 13:55, replaced by 008b at 14:08 | rule-compliance, not measured | [CHANGELOG v9](CHANGELOG.md) |
| 008c | 008b without the competitor line (ladder 5 → 10 only) | Jordi (approaches session) | `coach-008c-ladder10-only` | Deployed 15:10, rolled back 15:27 (official ~4,200 vs 010 7,824) | vs 010: W +296, public +1,008, holdout +457 pooled | [008b report](experiments/008b-ladder10-competitor.md) |
| 012 | Rollback to 010 (revert of 008b) | Jordi (approaches session) | `coach-012-rollback-010` | Deployed 14:50, replaced by 008c at 15:10 | — | [CHANGELOG v12](CHANGELOG.md) |
| 016 | Agent model gpt-5.6-luna → claude-fable-5-1 on the 010 prompt (Jordi's call after board variance 2.7k–7.8k) | Jordi (approaches session) | `coach-016-fable` | **Deployed 15:47** (smoke: 2/2 valid sales) | — | [CHANGELOG v15](CHANGELOG.md) |
| 017 | Fable fixes: ask the max and never discount when list fits (discount quotes sold 0/7 on official runs) + concrete objection answer from quoted facts instead of "I don't have details about BlueWave" | Jordi (loss-audit session) | `coach-017b-fable-fixes` (01a222aa-e879) + `coach-017b-fable-ref` (01a222aa-9514) | **Incomplete**: built 15:58–16:00, first run refused at 16:00:08 (organizers' freeze). Never run, never deployed | — | [017](experiments/017-fable-fixes.md) |
| 011 | Competitor rule only, on live 010: named cheaper rival (BlueWave 45) -> quote the smallest step that beats it (10% = 44.10), never above 10%. Isolates the competitor answer from 008b's forced ladder | Jordi (competitor-drop side session) | `coach-011-competitor-rule` (01a2223f-a6c2), commit 01a2223f-a8cd | Discarded 14:20: superseded by 008b (live 14:08, same competitor lever); screen not scored | — | [011](experiments/011-competitor-rule.md) |
| 012 | Agent model upgrade only, on live 008b: gpt-5.6-luna (cost tier) -> gpt-6.1-sol. Losses are instruction-following misses (ladder not climbed, order != quote, hedging) the prompt already covers | Jordi (competitor-drop side session) | `coach-012-model-sol` (01a2224b-7e9f), commit 01a2224b-7ea8 | Discarded 14:28: hard fail, agent silent after its opening with gpt-6.1-sol (0 orders in 30/30) | public 0 vs 6,385.0 | [012](experiments/012-model-sol.md) |
| 013 | Unknown-detail answer map: get_catalog description says when to call it; prompt answers sourced/derived details with the fact, admits only true unknowns once | Jordi (coach session, loss-anatomy) | `coach-013-unknown-detail` (01a22271-1125) + `coach-013-live-ref` (01a22271-1ad6) | Discarded (screen): 013 had 4 invented claims; 013b 4,579 vs live 5,283 | 013 +823 (noise), 013b −704; unknown turns not reduced | [013](experiments/013-unknown-detail.md) |

## Conversion vs average sale, compared with live 002

Public set, the 18 sellable buyers (P-005 and P-019 excluded: selling to them breaks a rule). Conversion = orders ÷ runs. Average sale = EUR per round ÷ orders per round. EUR per round ≈ 18 × conversion × average sale. Source: the per-buyer tables in each results file.

| Version | Rounds | EUR/round | Conversion | vs live | Avg sale (EUR) | vs live |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v1 baseline | 4 | 5,278.4 | 48.6% | −9.7 pts | 603 | −24 |
| exp-2 | 3 | 4,233.4 | 38.9% | −19.4 pts | 605 | −22 |
| 001 | 4 | 5,760.0 | 54.2% | −4.1 pts | 591 | −36 |
| **002 (live)** | 4 | **6,580.9** | **58.3%** | — | **627** | — |
| 004 screen S1 only | 1 | 7,719.0 | 72.2% | +13.9 pts | 594 | −33 |
| 005 screen | 2 | 5,857.0 | 52.8% | −5.5 pts | 617 | −10 |
| 006 screen | 2 | 6,541.0 | 52.8% | −5.5 pts | 689 | +62 |

**Reading:** every gain so far came from **conversion**. Average sale stays at about €590–630 per order, and only 002 moved it up (+€24 vs baseline, by composing the plan before discounting). 004's S1 conversion jump was noise: its 3 screens averaged the same EUR as live (6,575.7 vs 6,580.9). Per-screen order counts for S2/S3 aren't in the report.

**Where the headroom is:** on live 002, holdout conversion is 29% (generated buyers 53%) against 58% on the public set, and buyers whose budget is below list price convert 1 time in 20 ([funnel](experiments/000-conversion-funnel.md)). So 006 targets conversion. It trades average sale for it, since the ladder sells at a discount: watch that the average doesn't fall faster than conversion rises.

## Active agents (snapshot 12:50 Madrid)

Claude Code sessions on Jordi's laptop, all sharing this checkout. Update this table when a session starts, changes job or ends.

| Session | Role | Doing now |
| --- | --- | --- |
| Claude Community hackathon coaching loop | **loop-1, holds the lock** | Parked 005 (risk reversal) per Jordi 12:39. Waits for Jordi to confirm the order, then runs the fast gate on 006 if its screen passes |
| Agent reverse engineering | revenue-anatomy session | Ran and discarded 004 (+ retro). Wrote 006 plan A, [006-fit-budget-ladder.md](.claude/tasks/006-fit-budget-ladder.md), waiting for Jordi's review |
| Conversion rate improvements strategy | conversion-funnel session | Found the 1/20 needs-discount funnel. Wrote 006 plan B, [006-budget-ladder.md](.claude/tasks/006-budget-ladder.md), waiting for Jordi's review. **Duplicate of plan A: pick one** |
| Gradient session depth analysis | deep-loop session | Built the generated holdout; owns 003 (repeated-extra trap). Waiting for the lock; still thinks it is queued behind 005 |
| HappyRobot sales agent optimization | 004 gate checker | Checked 004b's gate status at 12:20. Done (004 discarded) |
| Agent repo ORGANIZATION, Agent model selection | — | Idle, no current task |
| Tracking approaches | this file | Keeps APPROACHES.md current |

## Ideas not yet attempted

Hypotheses with evidence but no attempt number. Full evidence in the [backlog](experiments/README.md#potential-improvements).

| Idea | Evidence | Covered by |
| --- | --- | --- |
| H1 · always pass `discount_pct` (silent 15% default) | ~€1,079/round leak in exp-3 v7 | 004 |
| H2 · facts block + list price first | FACT gap top in all variants | 002 (partly) |
| H3 · answer the objection once with a concrete number, then ask again | concrete-argument gate fails 9/18 buyers | 004 |
| H4 · fit-the-budget ladder (composition at list, then smallest 5/10/15 step that fits, state 12 months then list) | needs-discount buyers convert 1/20 on holdout + generated; NO_FIT_QUOTE = 7/22 reachable public losses | 006 ([conversion funnel](experiments/000-conversion-funnel.md)) |

## Analysis and tooling (no agent change)

| What | Owner | Status | Details |
| --- | --- | --- | --- |
| Noise floor, ceiling, diagnosis, holdout tests | Coach | Done | [README index](experiments/README.md#experiment-index) |
| Revenue anatomy (408 runs, 7 variants) | Jordi | Done | [revenue anatomy](experiments/000-revenue-anatomy.md) |
| Deterministic scorer (`coach/score.py`, 18 tests) | Coach | Done: all 108 runs of 002 re-scored, 0 disagreements | [data README](experiments/data/README.md) |
| Conversion funnel of live 002 (`coach/funnel.py`, 30 losses double-coded, 27/30 agree) | Jordi (coach session) | Done | [conversion funnel](experiments/000-conversion-funnel.md) |
| Fast-lane deploy process + `/pr-gate` | Jordi | Done | [CHANGELOG v5](CHANGELOG.md) |
| 007 · Diagnostic Northstars: 5 judge criteria, one per funnel loss code, on a never-merged copy of live (`coach-007-diag-northstars`, not created yet) to auto-label why each run is lost | Jordi (Northstar-strategy session) | Plan waiting on Jordi's review; needs the lock or loop-1's OK | [plan](.claude/tasks/007-diag-northstars.md) |
| Loss anatomy of live 008b on the organizers' own public runs (40 runs, 2 blind coders, 37/40 agree). Scorer buyers = our P- with BlueWave objections in 16/20; top causes: bare "I don't have that detail" (≈2,300/round), competitor rule discounting when list fits | Jordi (coach session) | Done 15:00 | [loss anatomy](experiments/000-loss-anatomy-008b.md) |
| Leaderboard dashboard (`dashboard/`) | — | Done (committed in 69b0803) | [dashboard](dashboard/README.md) |
