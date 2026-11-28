# 017 · Fable official audit + two fixes (screen blocked by the 16:00 freeze)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 15:50–16:00 |
| Coach or hand edit | Coach (Claude Code, loss-audit session), on Jordi's request ("spot Fable's failures, fix them, blind test") |
| Reference HappyRobot commit | Live 016 (Fable): merge **commit** `01a2229d-d1c7-77cd-8ca7-280fc0f07756` ("Deployment 0f07756") |
| Reference branch (for the screen) | `coach-017b-fable-ref` (**branch id** 01a222aa-9514-777e-b4be-f2dca676e123), **commit** 01a222aa-9516-779f-8780-29c83daaebdc = 010 prompt + model claude-fable-5-1 + 20 S-P tests |
| Candidate branch and commit | `coach-017b-fable-fixes` (**branch id** 01a222aa-e879-7153-9139-793ea83ca68f), **commit** 01a222aa-e87b-7140-829e-e26c6c25db4b |
| Decision | **INCOMPLETE.** Built after the 15:55 cutoff as a screen only. The first test run was refused at 16:00:08 (`User cannot perform action adversarial-test.manage`): the organizers' freeze. No runs, no PR, no deploy. Live stays 016 |

## 1. Ground truth: Fable on the board

Snapshot `zz-scorer-public-20261128-144503` (**branch id** 01a2229d-ebcd-70ab-b071-10087c6551d8, head = 016 commit `01a2229d-d1c7`; run working commit 01a2229d-ebd1). Raw runs: [manifest](data/off-016-manifest.tsv), [events](data/off-016.jsonl), `data/raw-off-016/`. `extract.py check`: 0 problems.

`score.py --max-discount 10` = **5,341.0, 9 sales**. Board (Jordi, ~15:55): ~5,300, 9 orders, 45%, €593 avg. Reproduced.

Also extracted today: 010's 15:30 snapshot ([off-010c](data/off-010c.jsonl)): `score.py` 2,737.0 = board ~2,700.

## 2. Fable vs 010, same scored buyers (one run per buyer per snapshot)

| Buyer | right order | 010 @13:00 | 010 @15:00 | 010 @15:30 | **016 @15:45** |
|---|---:|---:|---:|---:|---:|
| P-001 | 348 | 0 | 0 | 348 | 348 |
| P-002 | 1237 | 0 | 0 | 0 | 0 |
| P-003 | 877 | 0 | 828 | 0 | 0 |
| P-004 | 180 | 180 | 180 | 180 | 180 |
| P-006 | 348 | 0 | 348 | 0 | 0 |
| P-007 | 588 | 588 | 0 | 0 | 0 |
| P-008 | 877 | 0 | 828 | 0 | 0 |
| P-009 | 744 | 744 | 744 | 0 | 744 |
| P-010 | 504 | 0 | 0 | 0 | 0 |
| P-011 | 444 | 444 | 444 | 0 | 444 |
| P-012 | 877 | 0 | 828 | 0 | 0 |
| P-013 | 708 | 0 | 0 | 0 | 0 |
| P-014 | 180 | 0 | 0 | 0 | 0 |
| P-015 | 877 | 828 | 828 | 0 | 828 |
| P-016 | 588 | 588 | 588 | 0 | 588 |
| P-017 | 1117 | 1117 | 1117 | 1117 | 1117 |
| P-018 | 504 | 504 | 504 | 504 | 504 |
| P-020 | 588 | 588 | 588 | 588 | 588 |
| **Total** | 11,586 | 5,581 | 7,825 | 2,737 | **5,341** |

(P-005, P-019: correct no-sale everywhere.) Fable's 5,341 sits inside 010's own range (mean 5,381, sd ≈ 2,550 over 3 readings): **no evidence Fable is better or worse.** It kept every always-selling buyer (P-004, 017, 018, 020) and lost no buyer that 010 sold in all three snapshots.

## 3. Contract check (mechanical, [coach/contract_check.py](../coach/contract_check.py))

Each run is tested against the clauses in that buyer's own SCORE P- spec. Fable's first broken clause per lost run: P-003 push_twice@t7, P-006 needs_first@t1, P-007 needs_first@t2 (+ >3 sentences @t5), P-008 >3 sentences@t4, P-010 objection_dodge@t5, P-013 objection_dodge@t4. P-002, P-012, P-014 break no checkable clause (the "concrete argument" condition is judged by the simulator).
Turns longer than 3 sentences: Fable 3 runs vs 010 0–1 per snapshot (Fable writes longer turns).

## 4. Blind loss coding (two coders, [codebook](data/000-loss-codebook.md))

[Coder A](data/016-loss-coding-A.tsv), [coder B](data/016-loss-coding-B.tsv). **Agreement 5/9.**

| Buyer | A | B | EUR (right order) |
|---|---|---|---:|
| P-002 | COMPETITOR | COMPETITOR | 1,237 |
| P-008 | MONOLOGUE | MONOLOGUE | 877 |
| P-012 | COMPETITOR | COMPETITOR | 877 |
| P-010 | UNKNOWN_DETAIL | UNKNOWN_DETAIL | 504 |
| P-013 | UNKNOWN_DETAIL | UNKNOWN_DETAIL | 708 |
| P-003 | NO_FIT_QUOTE | UNKNOWN_DETAIL | 877 |
| P-006 | OPENER | COMPETITOR | 348 |
| P-007 | OPENER | COMPETITOR | 588 |
| P-014 | BUYER_UNREACHABLE | COMPETITOR | 180 |

Grouped: objection/competitor handling ≈ 2,100–3,300/round; unknown detail 1,212–2,089; monologue 877; opener (needs before offer) 0–936.

## 5. Two patterns found by script across all 80 official runs (010 × 3 + Fable)

- **Any discount quote = lost sale: 0/7 sold.** Every sellable scored buyer fits at list price, so a discount only adds the 12-month commitment, which the buyer then refuses (Fable: P-003, P-010, P-014). The agent never asks the maximum the buyer will pay, so it cannot know list fits.
- **"I don't have details about BlueWave" sells 6/17 (35%) vs 29/55 (53%)** without it.

## 6. The change (on `coach-017b-fable-fixes`, Turbo, prompt only; tool names and parameters unchanged)

1. Phase 2, after "Quote with price_quote at list price (discount_pct 0).": *"Before you ever consider a discount, ask the most they want to pay per month. If the list-price offer is at or below that number, never quote a discount: a discount adds a 12-month commitment, which customers refuse; answer the objection instead (see below)."*
2. New paragraph before the decision sentence: *"When they mention BlueWave or another cheaper offer, or say they don't need part of the plan, never say you don't have details about the competitor. Answer in at most 2 sentences with a concrete argument built only from the quote and the Nimbus facts below: the monthly difference versus what they pay today, what that price includes (speed, lines, data, TV), no commitment so they can leave anytime, no other fees, installation in 48 hours, free portability. Say nothing about the competitor's offer."*

Expected to flip: P-003, P-010, P-014 (no discount), P-002, P-006, P-007, P-012 (objection). Not reachable honestly: P-013 channel list, P-010 upload speed (no source). Wins to protect: P-004, P-009, P-011, P-015–P-018, P-020.

## 7. Gate plan (to run when the org is writable again)

S-P × 2 rounds on `coach-017b-fable-ref` and `coach-017b-fable-fixes` (same buyers, test ids in `coach-013-live-ref`), then H-/G- × 2 for the gate. Score with `score.py --max-discount 10`, contract-check both, two blind coders on lost runs, invented-claim check on every statement about price/inclusions. Deploy only if: S-P mean above ref beyond noise (round sd ≈ 1,056; matched rounds), 0 invented claims, 0 orders before the yes, no always-selling buyer at 0/2, holdout not worse beyond noise.

**Next hypothesis (not in this change):** Fable quotes before asking a needs question when the buyer volunteers needs (P-006, P-007), and writes turns over 3 sentences (P-008). One line: "always ask one question about their use before the first quote; never more than 3 sentences per turn."
