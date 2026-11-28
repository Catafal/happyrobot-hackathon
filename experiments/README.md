# Team 1 experiments

Keep one Markdown file per attempted change. Copy the [experiment template](TEMPLATE.md) to a numbered file such as `001-quote-timing.md`. Add it to the index when the coach makes a decision, including attempts that stop after a screen.

When the starting runs are available, save them in `000-baseline.md` and link it below. Record the original HappyRobot commit, buyer IDs, repetitions, run IDs, valid sales, and estimated EUR per buyer. Use the original commit for overall uplift and the current deployed version for each new decision.

## Experiment index

| Attempt | Status | Comparison | Estimated EUR delta | Deployed commit |
| --- | --- | --- | ---: | --- |
| 000 · Starting baseline | Done | Commit 01a21e91 on 20 public buyers × 4 rounds ([noise floor](000-noise-floor.md), [round-3 runs](000-baseline-round3-runs.md)) and 7 holdout buyers × 3 ([holdout](000-holdout.md)). Analysis: [ceiling](000-ceiling.md), [diagnosis](000-diagnosis.md) | — | 01a21e91 (live) |
| 000 · [Revenue anatomy](000-revenue-anatomy.md) | Done (read-only) | 408 public runs across 7 variants vs needs-only ceiling ([runs CSV](000-revenue-anatomy-runs.csv)) | — (analysis) | — |
| 000 · [Diagnosis: discount step](000-diagnosis-discount-step.md) | Done (read-only, D- buyers) | Live 002 on D-01..D-08 × 2 | 2/16 valid; 9/14 losses = discount step never reached | — |
| v2 · Nimbus facts block (`coach-exp-1`, no attempt file) | Discarded | Full public set, 20 × 2 | ≈ +€162 (inside noise) | — ([CHANGELOG](../CHANGELOG.md#v2--1053--rolled-back-never-deployed)) |
| 001 · [Process matches company_docs](001-process-matches-docs.md) ([results](001-results.md)) | Discarded | Full public set 20 × 4 + holdout 7 × 4, vs baseline 4 public / 3 holdout rounds | Public +481.6/round (threshold 1,464), holdout +214.2. Failed checks 1, 3 (P-020 0/4), 5 (invented facts) | — (01a21e91 stays live) |
| 002 · [Compose before discount](002-compose-before-discount.md) ([results](002-results.md)) | **Deployed (fast lane)**; strict gate FAIL | Full public set 20 × 4 + holdout 7 × 4 | Public +1,302.5/round (threshold 1,464), holdout −157.9. Strict checks 1, 2, 3, 5 failed; fast-lane checks passed | 01a221cd-adfd (live 11:58) |
| 004 · [Price guard + objections](004-price-guard-objections.md) | **Discarded** | 3 one-round screens × 27 vs live 01a221cd-adfd (004, 004b, 004c) | Screen mean: public −5.2, holdout −220.0 (S1 +1,138 was noise) | — (live stays 01a221cd-adfd) |
| 005 · [No-commitment reassurance](005-risk-reversal.md) | **Discarded** | 2 rounds × 47 (public + holdout + generated) vs live 002 | Public −723.9, holdout −586.6, generated −50.5; targets P-002/P-013 stayed 0 | — (live stays 01a221cd-adfd) |
| 006 · [Fit-the-budget ladder](006-budget-ladder.md) | **Discarded** | 2 rounds × 47 (public + holdout + generated) vs live 002 | Public −39.9, holdout +653.3, generated −446.7; cohort 3/14 (needs 5/14); 1 order without quote | — (live stays 01a221cd-adfd) |
| exp-2 · Priscilla, answer objections (`coach-exp-2`, scored by Jordi's session) | Discarded | Public 20 × 3, no holdout | Public −1,045/round ([results](exp2-results.md)) | — |

Use **deployed**, **discarded**, or **incomplete** for completed reports. State whether a delta covers a screen or the full public set. Summarize deploys and discards in the [submission changelog](../CHANGELOG.md) and link each entry to its detailed attempt.

## HappyRobot branch registry

Every branch in the "Nimbus sales agent (baseline)" workflow gets a row here, added in the same push that creates it. Last synced with HappyRobot on 2026-11-28 12:20 Madrid. Branch-name timestamps on `zz-scorer-*` are UTC.

| Branch | Branch ID | Head commit | Owner | Purpose | Status |
| --- | --- | --- | --- | --- | --- |
| `development-branch` | 01a21e8f-6b4e-7374-aff0-07f028e1ddd1 | 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 | Team | Release branch. **Auto-deploys on every commit and merged PR.** Carries the holdout tests since 002 | **Live** (Deployment af78cf5), keep |
| `coach-004-price-guard` | 01a221d1-8be2-7b6a-86ec-acf2aa21a722 | 01a221d2-bbf6-7a49-a455-980c51444e25 | Jordi (coach session) | 004 + 004b: price_quote/create_order descriptions (always send discount_pct, order = last quote), objection handling, extras only add lines. Forked from live | Active candidate, no report in GitHub yet |
| `coach-006-budget-ladder` | 01a221f6-5732-74cc-bc20-1ac1120c22b9 | forked from coach-genholdout 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20) | Jordi (revenue-anatomy session) | Attempt 006: fit-the-budget ladder ([plan](../.claude/tasks/006-fit-budget-ladder.md)), commit 01a221f6-5737 | Discarded, keep for evidence |
| `coach-diagnosis` | 01a22214-3dfb-790f-8207-d9c16b99b7c3 | forked from development-branch 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (live) | Jordi (revenue-anatomy session) | Diagnosis buyers D-01..D-08 (budget below list; readable, never a deploy gate). Agent unchanged. Commit 01a22214-3dfe-7dc1-800e-66bc27d4b3be (8 tests added, no node change); test ids in [diagnosis-buyers.json](diagnosis-buyers.json) | Test branch, keep. Baseline on live 002: 16 runs ([diagnosis](000-diagnosis-discount-step.md)) |
| `coach-005-risk-reversal` | 01a221f7-b21f-74fd-affb-8f6629b74de0 | forked from coach-genholdout 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20) | Jordi (loop-1 session) | Attempt 005: no-commitment reassurance after an unanswerable detail ([plan](../.claude/tasks/005-risk-reversal.md)) | Discarded 13:21, keep for evidence |
| `coach-combo-gaps` | 01a221c1-51d3-7e2a-be20-71723bd1d63c | 01a221c1-c0cf-7f80-91b6-ae88fb71ed70 | Alicia | One prompt combining 001 + 002 + exp-3 + gap fixes (v1, v2). Forked from `coach-holdout`, so it does **not** contain live 002 | Active candidate, not logged |
| `coach-exp-3` | 01a2219d-f3eb-709d-a5a0-0e9cce5f599c | 01a221bc-a959-7a25-b33c-3b73a50a0f88 | Alicia | v2–v7: facts, explicit-yes close, catalog check, objections, discovery, list-first pricing. **Open PR #1 into development-branch** | Screened by Jordi's session: v7 6,424.7/round, below live 002 (6,580.9) ([results](exp3-results.md)). PR #1 should not be merged as is |
| `coach-exp-4-pb1-facts` | 01a221c4-1e21-7869-a030-14782ad6c012 | 01a221c4-1e24-71d2-859c-0e2c42299427 | Alicia | v7 + answer fee / price-guarantee / after-12-months questions from company docs | Active, not logged (her own measure: 26/39 sales) |
| `coach-exp-5-pb2-fit` | 01a221de-2b1d-70fe-80db-939943dfba0f | 01a221c4-1e24-71d2-859c-0e2c42299427 | Alicia (probably) | New, no commits of its own yet (same head as exp-4) | Just created, not logged |
| `coach-002-compose` | 01a221b5-0583-780b-9f1f-3fa660836c15 | 01a221b5-0588-7540-b1e8-ea9a6551cc0a | Jordi | Attempt 002 | Merged (PR #2) and live. **Archive** |
| `coach-001-docs` | 01a221a7-fb3a-70c1-a4fb-c228072fa188 | 01a221a7-fb3d-7e56-b4bb-0f7550305c77 | Jordi | Attempt 001 | Inside the 002 merge. **Archive** |
| `coach-holdout` | 01a2219f-8c67-79d6-8c6a-3706d1647f80 | 01a2219f-8c6b-7822-9e1e-e78df24dec71 | Jordi | Old live agent + 7 holdout tests | Inside the 002 merge. **Archive** (check `coach-combo-gaps` no longer needs it as a base) |
| `coach-exp-1` | 01a22183-909f-789e-a851-4007c74008e4 | 01a22183-90a3-7626-a826-ce8d266a5f77 | Coach (v2) | Nimbus facts block | Discarded, results in CHANGELOG v2. **Archive** |
| `coach-exp-2` | 01a2218c-7c62-7695-aa18-38825268bc25 | 01a2218c-7c65-7898-a6ad-30c03f80c79e | Priscilla | Answer objections, ask for the decision | Discarded: −1,045/round ([results](exp2-results.md)). Priscilla to archive |
| `zz-scorer-public-20261128-111503` | 01a221dd-a736-7eac-a88f-9bae43f9b161 | 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 | Leaderboard scorer | Snapshot of the live commit at 11:15 UTC (12:15 Madrid) for public scoring | Do not touch |
| `zz-scorer-public-20261128-091502` | 01a2216f-cb8b-748b-a680-3a65895f874d | 01a21e91-2a7a-789b-8233-4a53f86c92a4 | Leaderboard scorer | Snapshot of the baseline at 09:15 UTC (10:15 Madrid) | Do not touch |
| `staging-branch`, `production-branch` | — | 01a21e8f-6c9d-7345-9cf6-c00a48a7d166 | Org setup | Not used by the hackathon | Do not touch |

**Open HappyRobot PRs:** #1 `coach-exp-3` → `development-branch` (Alicia, open since 11:37). Because development auto-deploys on merge, merging it would replace live 002 with a version that scored lower.

## Potential improvements

Add a row once a transcript or tool call gives you a hypothesis. Prioritize recurring failures where a suitable offer was available and the seller could plausibly have secured it.

| Observed failure | Evidence and affected buyers | Proposed change | Existing wins or rules to protect | Attempt |
| --- | --- | --- | --- | --- |
| Agent stops before the discount step that fits (or says "nothing cheaper") | [D- diagnosis](000-diagnosis-discount-step.md) on live 002: 9 of 14 lost runs. A: no discount at all (D-02 ×2, D-05, D-08 ×2); B: stopped at 5% when 10% fits (D-01 ×2, D-04 ×2). Fitting step quoted in 4/16 | When the buyer names a number or says too much: quote, in one price_quote, the smallest of 5/10/15 whose fee ≤ that number; never say nothing cheaper before 15% was quoted | unneeded_discount 0; cap 15%; P-020 list composition | [diagnosis](000-diagnosis-discount-step.md) |
| Asking the budget displaces the price_quote call or the explicit yes | 006 retro: P-004 F2 ordered with 0 quotes after "Is 15 within your budget?"; P-006 F2 ordered on "not more than 31" without a yes | After any budget answer, still call price_quote for the exact order and ask for an explicit yes before create_order | P-004/P-006/P-007 clean list sales | [006 retro](006-budget-ladder.md#retro) |
| Unprompted doubt about future price at list ("can't guarantee it won't change") | 006 retro: P-016 F1 lost after this line; live said "no other fees" and sold. Same family as the 004 hedging row | When asked about price changes at list price, say only confirmed facts (list price, not a promotion, no commitment, no other fees) | No invented price guarantees | [006 retro](006-budget-ladder.md#retro) |
| Discount step for buyers below list price never reaches a fitting quote | 006: cohort fit 8/14 (live 13/20); step 2 fired in 0 public runs; cause unknown (no readable transcripts) | First build a readable diagnosis set (D- buyers, budget below list) separate from the G- gate set, then design the fix from it | G- set stays gate-only | [006 retro](006-budget-ladder.md#retro) |
| Unknown detail -> agent hedges ("can't guarantee", "don't have that") and offers nothing confirmed | 004 retro: P-016 (call limits, 2x non-answer), P-010 ("can't guarantee it indefinitely" vs live "list price, not a promotion") | When a detail is unknown, answer with the confirmed positive in the same sentence (list price, not a promotion; no commitment; no other fees), then ask for the decision | No invented facts (002 had 6) | [004 retro](004-price-guard-objections.md#retro) |
| Competitor-price objection answered with features, not a price lever | P-011 0 in 6 of 7 variants; 004 S1 listed features at 37 vs 36 | Against a cheaper competitor, quote once the smallest discount step that beats it (5% -> 35.15) or the cheapest list combination | P-020 5% path; cap 15% | [004 retro](004-price-guard-objections.md#retro) |
| Agent switches to Spanish mid-call with English buyers | 004 S1-S3: P-003, P-015, P-017; also 001 (P-004, P-006, P-019) | Investigate the cause first (prompt language? voice?), then "reply in the language the customer uses" | Spanish-speaking buyers keep Spanish | [004 retro](004-price-guard-objections.md#retro) |
| `price_quote` called without `discount_pct` -> silent 15% on every sale; order != last quote | exp-3 v7 25/25 ordered runs at 15% (run 3f52c13f-252a-4b9e-a067-7da9ef401428), v6 12 sold; ~€1,079/round leak + P-018 0/2. All buyers | H1: tool descriptions only — always pass discount_pct (0 = list); create_order right after an identical price_quote | P-020 5% step/compose; 0 cap breaches | [anatomy §4](000-revenue-anatomy.md) |
| Unanswered factual/commitment questions (gate: concrete argument) | FACT is the top gap in all 7 variants; exp-2 (no facts) €3,469 vs facts variants €6,378–6,581 | H2: facts block + list price first (shared by 002, v6, v7) | P-020 4/4 live, holdout ≥ 924.5, no invented facts | [anatomy §2](000-revenue-anatomy.md) |
| D2: dead end after a question no source answers (channels, ping, router, VAT) | Re-coded on live 002: 16 runs, ≈€3,500/round gross (P-002, P-008, P-010, P-013); [decision points §4](000-decision-points.md) | Honest "unknown" + confirmed facts, then still ask for the decision | No invented facts, P-020 | [005](005-risk-reversal.md) |
| Agent never asks the budget before discounting | 0 of 59 baseline runs asked; drives jumps to 10–15% (P-009, P-020); [decision points §4](000-decision-points.md). Not yet re-coded on live 002; check overlap with 004 / exp-3 v7 | Ask budget before any discount; smallest step that fits | P-020 5% step, 0 cap breaches. Gate with holdout specs H-08..H-13 ([decision points §5](000-decision-points.md)) | — |
| Concrete-argument gate fails (9/18 public buyers, pooled sale rate 0.42) | P-009/010/011/012/016/020; P-002/P-013 unreachable (channel lists) | H3: Alicia's exp-3 v5 "Handling objections" (answer once before accepting a no; take the text from her branch) + answer in ≤2 sentences with a quoted number + one confirmed fact, then ask for decision. v6/v7 lead the gate at 0.52/0.61 sale rate vs 0.36 live (confounded) | Brevity gate (P-001/006/007/008), no invented facts | [anatomy §1, §6](000-revenue-anatomy.md) |

## Comparing simulated sales value

- Score an eligible order at 12 × its final monthly fee plus any unwaived setup fee. Check the buyer’s explicit consent, the Northstar grade, the catalog and last quote, buyer fit, and budget. Duplicate orders score €0. Discounts above policy incur the €200 penalty in the [official rules](../README.md#7-how-youre-scored).
- For each buyer, average the run values for each version across the same number of completed repetitions. Sum those buyer averages over the matched set. Subtract the reference total from the candidate total to get the attempt’s estimated EUR delta. Write down the buyers and repetitions alongside every total.
- Mark missing runs or unverified outcomes as incomplete. Keep screen and confirmation totals on separate rows. Report overall uplift against the original baseline when both totals use comparable buyers and repetitions.
