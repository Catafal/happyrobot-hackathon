# 005 · No-commitment reassurance after an unanswerable question

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 12:03 (lock), plan 12:20 |
| Coach or hand edit | Coach (Claude Code, loop-1 session) |
| Reference HappyRobot commit | `development-branch` head = live, commit 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5, attempt 002), checked 12:05 |
| Candidate branch and commit | `coach-005-risk-reversal` (branch id 01a221f7-b21f-74fd-affb-8f6629b74de0), commit 01a221f7-b22b-7c2a-bfec-9da80e2c9caa, parent `coach-genholdout` commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20). `compare_commits`: Prompt node only |
| Decision | Screening: 2 rounds × 47 (public + holdout + generated) in parallel with 006, on Jordi's request at ~12:55. Run without the lock (rule 10) |
| Final deployed commit | — |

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

Not run yet.
