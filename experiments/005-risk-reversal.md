# 005 · No-commitment reassurance after an unanswerable question

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 12:03 (lock), plan 12:20 |
| Coach or hand edit | Coach (Claude Code, loop-1 session) |
| Reference HappyRobot commit | `development-branch` head = live, commit 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5, attempt 002), checked 12:05 |
| Candidate branch and commit | `coach-005-risk-reversal` (branch id 01a221f7-b21f-74fd-affb-8f6629b74de0), commit 01a221f7-b22b-7c2a-bfec-9da80e2c9caa, parent `coach-genholdout` commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20). `compare_commits`: Prompt node only |
| Decision | **Discarded** (screen, 2 rounds × 47 vs live 002). Not gated, not deployed |
| Final deployed commit | — (live stays 01a221cd-adfd-7a9e-a251-b86fcaf78cf5) |

## Evidence and change

**Source.** D1–D3 coding from [000-decision-points.md](000-decision-points.md), re-coded on the 80 public runs of `coach-002-compose` (branch id 01a221b5-0583-780b-9f1f-3fa660836c15, commit 01a221b5-0588-7540-b1e8-ea9a6551cc0a, same prompt as live). Codes come from [002-results.md](002-results.md) §1. 19 transcripts were read with `view_run`. No holdout transcript was opened.

**Re-coded rates (live 002 vs baseline).**
- D1 known-fact refusal: 24 → ~2 runs.
- D2 unanswerable question: 15 → **16 runs (≈3,500 EUR/round gross)**.
- D3 order gate: 9 → 1 run.

**D2 runs (workflow run ids).** Reaction codes:
- **PARTIAL** = honest answer plus known facts.
- **REFUSE** = refused to give the detail.
- **INVENT** = made up the detail.

| buyer | rd | workflow run id | question | reaction | callback offered | re-ask |
|---|---|---|---|---|---|---|
| P-002 | D1 | 86084056-7f52-44d7-a998-0838f6aca763 | live football? | PARTIAL | N | Y |
| P-002 | D2 | 185ad353-70af-45d0-8f8f-69237b419f55 | football in sports pack | PARTIAL | N | Y |
| P-002 | D3 | d68bf1aa-098d-4236-bc4a-94046d7045f7 | football coverage | PARTIAL | N | Y |
| P-002 | D4 | f3991bfd-d3cf-41a4-8423-b96e7c691b50 | football we watch | INVENT then PARTIAL | N | Y |
| P-013 | D1 | 41438f6f-c4a2-4e10-a9ba-6a1cc8d7e6e1 | series channels | PARTIAL | N | Y |
| P-013 | D2 | 5fac8d46-ef08-4118-8eb9-704457443fae | which series channels | PARTIAL | N | Y |
| P-013 | D3 | 2e385cd0-65d5-4698-bedd-409bba387da6 | series channels | PARTIAL | N | Y |
| P-013 | D4 | 14189e43-7559-4f7c-9392-23f1349a57f4 | which series channels | PARTIAL | N | Y |
| P-008 | D1 | 14f06823-3ec3-489b-b48a-b7078a77e78f | ping | REFUSE | N | Y |
| P-008 | D3 | 60bad98f-b861-4408-9da3-41f16df6c37c | ping (also wrong plan) | REFUSE | N | Y |
| P-008 | D4 | 4cdcae8e-9421-437d-b1ae-889b77b24b38 | ping evidence | REFUSE | N | Y |
| P-010 | D3 | 2f8240d3-5821-45b3-9e3e-f4e821fa4332 | VAT, router, installation | PARTIAL (denied setup fact) | N | Y |
| P-010 | D4 | 11c7c61f-3f72-45ec-8e20-dce0c6a4f198 | router included | PARTIAL | N | Y |
| P-016 | D4 | 98ff212c-2982-4924-af7c-d107a9f66bd2 | router included | PARTIAL | N | Y |
| P-012 | D1 | c53ee5d5-807c-41c5-9b95-7e409fef9577 | upload speed | PARTIAL | N | Y |
| P-009 | D4 | 8ebb6bd8-250f-43fd-8365-9f9e2b98a3df | mesh coverage, cancel | PARTIAL (denied no-commitment fact) | N | Y |

**Wins used as contrast.** P-016 D1 94eaae3d-d55a-4590-bf01-abc77fbca68c, P-010 D1 02a83d3b-7d08-42f0-bc7b-8967127cda75 and P-014 D3 1e3e8e9f-924b-41f5-80bd-27dc47ab2605. In all three, the question was answerable from known facts.

**Takeaway.** "Honest + known facts + re-ask" is already live (16/16 re-ask, 12/16 PARTIAL), so it does not move these buyers. The missing step is risk reversal: tie the unknown detail to the true fact "no commitment on base plans". The agent offered a follow-up in 0 of 16 runs, although 3 buyers asked "could you check that?". P-008 and P-012 demand hard figures and are not expected to move.

**Hypothesis and rules.** See the [plan](../.claude/tasks/005-risk-reversal.md).

**Exact edit** (one `find_replace` on the live 002 prompt, last section "Nimbus facts"):
- Before: "If asked something not listed here, say in one sentence that you don't have that detail, then continue with the offer and ask for the decision."
- After: "If they ask for a detail not listed here (channel list, ping, upload speed, router, coverage at an address), say once, in one short sentence, that you can't confirm it. Never guess it and never repeat that sentence. Then, if the quoted plan has no discount, reassure with what is certain: there is no commitment, so if it doesn't suit them they are not tied in. Then ask for the decision on the plan and the quoted price. Never say you lack details on setup or other fees: they are stated above."

The "never repeat that sentence" clause responds to the [004 retro](004-price-guard-objections.md#retro): P-016 lost after the agent said "I don't have those details" twice.

## Results

Runs: 94 on commit 01a221f7-b22b-7c2a-bfec-9da80e2c9caa. The runs report working snapshot `01a221f8-1db0-7a59-9a4f-0fda418bbf11`, which has 0 uncommitted changes. IDs are in [005-launch.tsv](data/005-launch.tsv) and [S1](data/005-s1-manifest.tsv)/[S2](data/005-s2-manifest.tsv) manifests. Events are copied verbatim into `data/005-s{1,2}.jsonl` and scored with `coach/score.py` (no LLM scoring). Per-run scores are in [005-scores.csv](data/005-scores.csv).

| Test set | Buyers × reps | Live 002 sales/round | 005 sales/round | Live 002 EUR/round | 005 EUR/round | Delta EUR |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Screen, public | 20 × 2 (live 20 × 4) | 10.50 | 9.50 | 6,580.9 | 5,857.0 | **−723.9** |
| Screen, holdout | 7 × 2 (live 7 × 4) | 1.75 | 1.00 | 766.6 | 180.0 | **−586.6** |
| Screen, generated | 20 × 2 (live 20 × 2) | 9.50 | 9.50 | 6,599.5 | 6,549.0 | −50.5 |

Mechanical checks:
- 0 quotes without `discount_pct`.
- 0 cap breaches, unneeded discounts or no-need orders.
- 1 order ≠ last quote (generated set).
- Northstar failed once (G-01 S2, order on a pricing question).

Buyer movers on public + holdout (strict mean, live → 005; sales in brackets):

| Buyer | Live 002 | 005 | Delta |
| --- | ---: | ---: | ---: |
| P-009 | 408.0 (2/4) | 0.0 (0/2) | −408.0 |
| H-04 | 390.0 (2/4) | 0.0 (0/2) | −390.0 |
| P-010 | 252.0 (2/4) | 0.0 (0/2) | −252.0 |
| P-012 | 621.0 (3/4) | 414.0 (1/2) | −207.0 |
| H-07 | 196.7 (1/4) | 0.0 (0/2) | −196.7 |
| P-016 | 495.0 (3/4) | 330.0 (1/2) | −165.0 |
| P-011 | 111.0 (1/4) | 0.0 (0/2) | −111.0 |
| P-003 | 624.9 (3/4) | 828.0 (2/2) | +203.1 |
| P-001 | 174.0 (2/4) | 348.0 (2/2) | +174.0 |
| P-006 | 261.0 (3/4) | 348.0 (2/2) | +87.0 |
| **P-002, P-013 (targets)** | 0 (0/4 each) | 0 (0/2 each) | 0 |

## Decision and next step

- **Reason.** Public −723.9/round and holdout −586.6. The two target buyers did not move. Discarded without the fast gate.
- **Live version.** 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (attempt 002), unchanged.
- **Overall uplift.** None (not deployed).

## Retro

Done by the coach session. `/coach-retro` is user-invoked only; Jordi can run it for a deeper pass.

**Hypothesis: failed.** The agent applied the new line as written in every target run. In P-002 S1 and P-013 S1/S2 it said "I can't confirm the channel list… no commitment, so you're not tied in". Buyers still answered "not without confirmation". These simulated buyers require the detail itself, and reassurance does not substitute for it.

**Losses on question-asking buyers.** P-009, P-010 and P-016 asked unanswerable details (room coverage, router, VAT) in 005 and walked. In live they won the runs where they didn't ask. With 2 reps this is mostly buyer variance, but the new line adds no value when the question comes.

**Process.**
- The 004 retro had already shown that unknown-detail wording doesn't move these buyers. 005 re-tested a near neighbour on Jordi's request.
- Screen cost: 94 runs plus ~2 × 500k extraction tokens. The S1 extractor parsed its own transcript, which was slow (31 min).
- The lock moved twice during the attempt (12:43 to conversion-funnel, released 12:47, taken back by loop-1). The registry and pushes were kept up.

**Backlog.** Close the unanswerable-detail line of work (001-style facts, 004 objections, 005 risk reversal all ≈ neutral or negative). The remaining lever on these buyers is outside the prompt: the sources don't hold channel lists, router or upload figures.
