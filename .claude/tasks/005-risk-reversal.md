# Plan · Attempt 005 · no-commitment reassurance after an unanswerable question

Status: **parked (12:42).** Per Jordi at 12:39, 006 fit-the-budget ladder takes the next slot. 004's similar objection section showed no lift and made P-016/P-010 hedge more ([004 retro](../../experiments/004-price-guard-objections.md#retro)). Re-check this hypothesis against that retro before reviving it. Lock taken (HANDOFF.md, commit 72db226). No HappyRobot write yet.
Written 2026-11-28 ~12:20 Madrid. Input: [000-decision-points.md](../../experiments/000-decision-points.md) (D1–D3), re-coded on live 002 runs.
Evidence: [experiments/005-risk-reversal.md](../../experiments/005-risk-reversal.md).

## 0. What the re-code on live 002 showed (80 public runs, 4 rounds of coach-002-compose = live prompt)

| Decision point | Baseline (000-decision-points) | Live 002 | Verdict |
|---|---|---|---|
| D1 known-fact refusal | 24 runs | ~2 runs (P-010 D3 said "no details" on setup, which is 0; P-009 D4 said "no details" on cancelling, though there is no commitment) | Mostly fixed by 001+002 |
| D2 dead end after an unanswerable question | 15 runs | **16 runs**, ≈ **3,500 EUR/round gross** (P-002 ×4, P-013 ×4, P-008 ×3, P-010 ×2, P-016, P-012, P-009) | **Largest remaining loss** |
| D3 order gate broken | 9 runs | 1 run (P-009 D1, order ≠ last quote) | Fixed |
| Budget asked | 0 of 59 | 1 of 16 D2 runs | Belongs to 003 / 004 / exp-3 (objection "ask what they pay today") |

How the live agent handles D2 (16 lost runs, transcripts read):
- It already gives the honest answer plus known facts plus a re-ask: PARTIAL in 12, REFUSE in 3 (all P-008), INVENT in 1 (P-002 D4). It re-asks for the decision in 16 of 16.
- **So the "honest + facts + re-ask" fix from 000-decision-points (fix 3) is already live. It won't move these buyers.** 004 Part B also contains that bullet.
- What it never does: **risk reversal.** It never connects the unknown detail to the fact that a list-price plan has **no commitment** ("if the channels don't suit you, you're not tied in"). It offered a follow-up 0 of 16 times, although 3 buyers asked "could you check that for me?".
- P-008 (ping) and P-012 (upload) demand hard figures. Expect no gain there.

## 1. Hypothesis

When a buyer conditions the purchase on a detail no source confirms, the agent says so in one clause, then uses the confirmed fact "no commitment on base plans" (company_docs `facts`) as reassurance and asks for the decision. Expected to turn some P-002 (ceiling 1,237) and P-013 (780) runs, and the P-010 / P-009 runs where it denied a fact it has. Ceiling of the recoverable pool ≈ 2,000–2,500 EUR/round; realistic +300–800/round.

Not a trick: it's a true company fact, and it only applies at list price (a discount brings the 12-month commitment, which the agent must still say).

## 2. The change (prompt node only, one short section, MVP)

```
## When you can't confirm a detail
If the customer asks for a detail that is not in your information (channel list, ping, upload speed, router model, coverage at an address):
- Say in one short sentence that you can't confirm that detail. Never guess it.
- Then reassure with what is certain: at list price there is no commitment, so if it doesn't suit them they are not tied in. Only say this for a plan without a discount.
- Ask for the decision on the plan and price you quoted.
Setup is 0 EUR except on 1 Gb plans, and there are no other fees: never say you lack those details.
```

No tool description, initial message or Northstar change. Names and parameters untouched.

## 3. Build steps (after approval)

1. `git pull`; confirm `development-branch` head = live = `01a221cd-adfd-7a9e-a251-b86fcaf78cf5`. If 003 or 004 deployed meanwhile, fork from the new head instead.
2. Create HappyRobot branch `coach-005-risk-reversal` from `development-branch`. Register it in the branch registry and push.
3. One `update_prompt` adding the section above, then commit. `compare_commits` vs the head: expect exactly 1 node (Prompt) modified.
4. **Screen:** 1 round × 27 (20 public + 7 holdout). Score strict per `000-noise-floor.md`.
5. If the screen beats live: `/pr-gate 005 fast` (2 rounds × 27 vs live). On PASS: PR, approve, merge, deploy, verify the live commit.
6. Log: `experiments/005-risk-reversal.md`, index row, CHANGELOG, SCOREBOARD, `/coach-retro 005`, release the lock.

## 4. Pre-registered decision rule (fast lane, vs live 01a221cd-adfd)

Deploy only if all hold over 2 rounds × 27:
1. Public strict mean > live (6,580.9/round).
2. Zero hard-rule breaks: discount > 15%, an order without `price_quote`, an order on P-005/P-019/H-05.
3. Holdout ≥ live − 600.
4. No always-selling buyer (P-004, P-007, P-017) at 0/2.
5. Specific to 005: **P-020 not worse than live (2/4)**. 001 lost P-020 when commitment was mentioned. Also **zero claims of free cancellation or refunds**: "no commitment" only, with no invented terms.

## 5. Risks and overlap

- **004 overlap.** 004 Part B (another session, screening) includes "if you don't have a detail, say so … restate no commitment at list price". If 004 deploys first, 005 is redundant in part. Then re-screen 005 on top, or drop it.
- **Commitment talk scares P-020** (seen in 001). The section limits it to the moment of an unknown detail.
- Buyers who demand a hard guarantee (P-008, P-012) won't move. That's fine, the rule is that nothing regresses.
