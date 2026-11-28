# 004 · Price guard (tool descriptions) + objection handling (pre-registered)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 ~12:10 |
| Coach or hand edit | Coach (revenue-anatomy session) |
| Reference HappyRobot commit | Live `development-branch` 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5 = attempt 002) |
| Candidate branch and commit | `coach-004-price-guard` (branch id 01a221d1-8be2-7b6a-86ec-acf2aa21a722), commit 01a221d1-8be8-7b11-a095-ca391b7c6566. `compare_commits` vs live: exactly Prompt, price_quote, create_order modified |
| Decision | pending (screen S1 running, [run IDs](004-runs.md)) |
| Final deployed commit | — |

## Evidence and change

From [000-revenue-anatomy.md](000-revenue-anatomy.md):
- **H1:** `price_quote` silently applies 15% when `discount_pct` is omitted. exp-3 v7 had all 25 ordered runs at 15% (about €1,079 per round), and P-018 lost twice on order ≠ last quote. The live `price_quote` description, "applying the available discount", invites a discount.
- **H3:** the concrete-argument gate (9 of 18 public buyers) is the weakest gate. Alicia's exp-3 objection handling ("answer once before accepting a no") leads that gate at 0.52/0.61 sale rate vs 0.36 on the original baseline (confounded).

Exact edit (names and parameters unchanged, only descriptions plus one prompt section):
1. `price_quote` description: "Gets the exact monthly price for a plan, extras, discount and setup choice. Quote list price first (discount_pct 0). Only quote a discount (5, 10 or 15) when the list price of every combination that covers the needs is above the customer's budget."
2. `price_quote.discount_pct` description: "Always send it. 0 = list price, no commitment. 5, 10 or 15 = discount with a 12-month commitment. If you leave it out, 15 is applied."
3. `create_order` description: "Places the order. Call it only after the customer gave an explicit yes to the plan and monthly price you just stated, and only with exactly the plan, extras, discount and setup of your last price_quote. If they chose a different option, call price_quote for it first."
4. Prompt: new `## Handling objections` section, inserted after 002's "Do not promise anything else…" sentence:
   - Answer an objection once, in ≤ 2 sentences, with something concrete (a price_quote price, a get_catalog plan or extra, or one confirmed fact), then ask for the decision again.
   - If a detail is unknown, say so in one clause, restate what is confirmed (monthly price, no other fees, no commitment at list price), and never invent it.
   - Accept a second no and close politely.

   This is the fallback wording from the plan: Alicia's original text could not be read (HappyRobot returns `forbidden`, `component.view`).

## Pre-registered rule (fast lane, vs live 01a221cd-adfd)

Screen: 1 round × 27. If it beats live, queue it, and the lock holder runs `/pr-gate 004 fast` (2 rounds × 27). Deploy only if:
1. Public strict mean > live.
2. Zero hard-rule breaks.
3. Holdout ≥ live − 600.
4. P-004, P-007 and P-017 are not 0/2.
5. Mechanical: 0 `price_quote` calls without `discount_pct`, and 0 orders ≠ last quote.
6. Objection-gate sale rate is logged; it blocks only if it falls below 0.36.

Predictions: public +€300 to +€1,100 per round vs live. P-002/P-013 stay 0. H-03/H-04 sell at list.

## Results

(pending)
