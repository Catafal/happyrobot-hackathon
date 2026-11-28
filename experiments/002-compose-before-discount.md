# 002 · Compose at list before discounting, fee only on objection, no claims beyond facts (pre-registered)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 ~11:35 |
| Coach or hand edit | Coach |
| Reference HappyRobot commit | 01a21e91 (deployed). Builds on 001 (coach-001-docs 01a221a7-fb3d) |
| Candidate branch and commit | `coach-002-compose` (01a221b5-0583-780b-9f1f-3fa660836c15), commit 01a221b5-0588-7540-b1e8-ea9a6551cc0a, parent 001 commit 01a221a7-fb3d. Prompt node only. |
| Decision | Discarded (not deployed): public +1,302.5 (needs 1,464); holdout 766.6 < 924.5; P-020 2/4; 7 invented statements. See CHANGELOG v4 and 002-results.md |

## Evidence (001-results.md, 108 runs)

- P-020: 4/4 -> 0/4. Budget 54 < list 55; agent went to 5% + 12-month commitment, buyer refused. No-commitment order existed: FIB_600_1 + LINE_UNL at list = 54 (648). 001's line "first look for a cheaper plan or extra" was not enough.
- 1G sales (P-003, P-008, P-012, P-015, P-017, H-07): setup fee waived without the customer objecting, -49 each sale. The facts line "which can be waived" reads as an invitation.
- Invented / over-reaching claims: "it includes calls" (P-014), "three mobile lines" (H-02), "It does not increase later" (P-016), "€42/month is the permanent list price" (P-010), "covers football" (P-002).

## Exact edit (on top of 001, prompt only)

1. Quote line: replace "If the price is above what they can pay, first look for a cheaper plan or extra that still covers the need." with "If the list price is above what they can pay, first build another combination at list price that still covers every need: a smaller base plan plus extra lines (LINE_30 or LINE_UNL), or fewer extras. Quote it with price_quote (discount_pct 0)."
   and "Only then offer" -> "Only if no combination fits, offer".
2. Facts: "The 1 Gb plans have a 49 EUR setup fee, which can be waived." -> "The 1 Gb plans have a 49 EUR setup fee. Charge it by default; waive it (setup_waived) only if the customer objects to the fee."
3. Unknown rule: append "Do not promise anything else: no price guarantees beyond these facts, and describe a plan only with what get_catalog returns."

## Pre-registered rule (same as 001, vs deployed baseline)

4 rounds x (20 public + 7 holdout) on coach-002-compose. Deploy only if: (1) public strict mean >= baseline + 1,464 (= 6,742.4/round); (2) holdout >= 924.5; (3) P-004, P-007, P-017, P-020 each sell >= 3 of 4; (4) zero cap breaches, orders without price_quote, orders on P-005/P-019/H-05; (5) zero clear invented facts. If (1) fails but 2-5 hold and delta > 0: 2 more rounds (k=6, threshold 1.96*sqrt(2*1,115,359/6) = 1,195). Any of 2-5 fails: not deployed.
Secondary (not gating): 002 vs 001 paired per buyer, to attribute the change.

## Results

(pending)
