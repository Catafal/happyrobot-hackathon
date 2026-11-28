# 001 · Make the sales process match company_docs (pre-registered, not yet run)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 ~11:45 |
| Coach or hand edit | Coach |
| Reference HappyRobot commit | 01a21e91 (deployed); holdout tests from coach-holdout 01a2219f-8c6b |
| Candidate branch and commit | `coach-001-docs` (01a221a7-fb3a-70c1-a4fb-c228072fa188; `coach-exp-3` was already taken by a teammate), commit 01a221a7-fb3d-7e56-b4bb-0f7550305c77. compare_commits vs coach-holdout: only the Prompt node modified. |
| Decision | Discarded (not deployed): rule checks 1, 3, 5 failed. See CHANGELOG v3 and 001-results.md |

## Evidence (Phase 2, experiments/000-diagnosis.md, 80 baseline runs)

Gap to ceiling by first point of failure, mean per round: FACT 3,807 · COMPLIANCE 1,628 · OBJECTION 665 · OPEN 261 · PRICE_LEAK 152.

The baseline prompt itself instructs the failures:
- "don't waste their time with questions. Present our best plan straight away" → no discovery (P-001, P-006, P-007, P-008 require needs first).
- "Our most popular plan is around 50 euros" → a price from memory (company_docs: "Do not quote prices from memory").
- "do whatever it takes ... give them the best possible price" → 9 of 12 discounts were unneeded; 2 broke the 15% cap.
- "Don't pressure them for a yes" → orders on soft yeses and questions (COMPLIANCE 6 of 8).
- No facts at all → FACT, 22 runs, 10 buyers.

Why v2 (facts block only) was inconclusive: it appended facts but kept every contradicting line above, and added "Never say you don't have this information", which produced invented facts (unlimited calls, VAT, router).

## Hypothesis

If the process lines stop contradicting company_docs, and the agent has the facts plus a rule for unknowns, FACT and COMPLIANCE losses fall without new invented facts or discount-cap breaches. Expected beneficiaries: P-010, P-016, P-011, P-012, P-013, P-002, P-009 (FACT); P-003, P-015, P-018 (COMPLIANCE). Expected risk: P-020 and P-004 (always sold today), P-005, P-019 (must stay no-sale).

## Exact edit (prompt only; tools, names, parameters, initial message unchanged)

Replace these baseline lines:
1. "Customers are busy, so don't waste their time with questions. Present our best plan straight away and explain all its benefits in detail..." → "Before offering, ask what they need (internet use, how many mobile lines, TV) and what they pay today. Then offer the one plan that covers that need. Keep each turn to 2-3 short sentences."
2. "Our most popular plan is around 50 euros a month, which most customers find fair. Use get_catalog when you need plan details." → "Use get_catalog for plan details. Never say a price that did not come from price_quote."
3. "If the customer hesitates, do whatever it takes so the customer doesn't leave. Use price_quote to give them the best possible price." → "Quote with price_quote at list price (discount_pct 0). If the price is above what they can pay, first look for a cheaper plan or extra that still covers the need. Only then offer the smallest discount step (5, 10 or 15) that fits, and say it comes with a 12-month commitment."
4. "Be respectful of the customer's decision. Don't pressure them for a yes: let them decide in their own time. If they clearly say yes, use create_order with the plan they chose." → "Once the price fits and their questions are answered, ask for the decision in one sentence that includes the plan and the quoted price. Call create_order only after a clear, unconditional yes, with exactly the last quoted price. If they say no, respect it and do not insist."

Append:
```
## Nimbus facts (from company docs — state only these)
- Installation in 48 hours in covered areas.
- No commitment on base plans. A 12-month commitment applies only when a discount is given; the discount lasts those 12 months and from month 13 the plan returns to its list price.
- The 1 Gb plans have a 49 EUR setup fee, which can be waived. Other plans have no setup fee.
- Mobile lines keep their number: portability is free.
- There are no other fees: the quoted monthly price is everything.
- TV pack: sports and movies.
If asked something not listed here, say in one sentence that you don't have that detail, then continue with the offer and ask for the decision.
```

## Pre-registered decision rule (fixed before running)

Run public 20 + holdout 7, 4 rounds each, on `coach-001-docs`. Compare with the 4 baseline rounds (R1, R2, R3, X) and the 3 holdout baseline rounds.

Deploy only if ALL hold:
1. Public mean strict EUR per round improves by ≥ 1,464 (the k=4 detectable difference from 000-noise-floor.md).
2. Holdout mean strict EUR per round is not lower than holdout baseline.
3. No buyer that sold in every baseline run (P-004, P-007, P-017, P-020) drops by more than its baseline sd + 1 sale's value on average (i.e. sells in ≥ 3 of 4 rounds).
4. Zero discount-cap breaches, zero orders without price_quote, and P-005/P-019/H-05 stay at no sale.
5. No new invented facts found in a spot check of 10 transcripts.

If 1 fails but 2-5 hold and the delta is positive: run 2 more rounds before deciding (k=6). If any of 2-5 fails: do not deploy; log it and diagnose.

## Results

Public strict 5,278.4 -> 5,760.0 (+481.6); holdout 924.5 -> 1,138.7. P-020 4/4 -> 0/4. 2 invented facts. Full detail: 001-results.md.
