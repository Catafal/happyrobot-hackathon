# 004 · Price guard (tool descriptions) + objection handling (pre-registered)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 ~12:10 |
| Coach or hand edit | Coach (revenue-anatomy session) |
| Reference HappyRobot commit | Live `development-branch` 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5 = attempt 002) |
| Candidate branch and commit | `coach-004-price-guard` (branch id 01a221d1-8be2-7b6a-86ec-acf2aa21a722), commit 01a221d1-8be8-7b11-a095-ca391b7c6566. `compare_commits` vs live: exactly Prompt, price_quote, create_order modified |
| Decision | Screen beats live, queued for the fast gate (`/pr-gate 004 fast`, lock holder) |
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

## Results · screen S1 (1 round × 27)

Runs report snapshot 01a221d2-bbf6-7a49-a455-980c51444e25 (the platform snapshot of candidate commit 01a221d1-8be8; branch history holds only that commit). All 27 runs completed. Scored with the strict rule by a read-only subagent, per run in [004-screen-scored.csv](004-screen-scored.csv).

| Metric | Live (002, 4 rounds) | 004 screen (1 round) | Delta |
|---|---:|---:|---:|
| Public strict | 6,580.9 | **7,719.0** (13 sales) | **+1,138.1** |
| Holdout strict | 766.6 | **1,279.8** (3 sales) | **+513.2** |

Pre-registered checks (screen level):
1. Public > live: **yes**.
2. Hard-rule breaks: **0** (no discount > 15%, no order without `price_quote`, no order on P-005/P-019/H-05).
3. Holdout ≥ live − 600: **yes**.
4. P-004 180, P-007 660, P-017 1,068: all sold.
5. Mechanical (H1): **0** `price_quote` calls without `discount_pct`; **0** orders ≠ last quote. Every order is at 0% except P-020 (5%, fits 54), H-06 (10%, fits 27) and H-07 (5% + waived setup, fits 68).
6. Objection gate (P-009, 010, 011, 012, 014, 015, 016, 020): **6/8 = 0.75** (002: 0.50; original baseline: 0.36).

Logged, not blocking in the fast lane:
- 2 invented statements: H-01 48369b1f-7bd2-470a-9874-3b8172e7ab4b says adding LINE_30 "replaces" a line; P-008 62e32d5d-246a-4246-8d8c-0c0e2760730b calls 81 the "lowest combination" although FIB_1G_2 at 69 fits. Both are blocking in the 15:15 final lane, so they need a fix before then.

Lost: P-002 and P-013 (channel lists, as predicted); P-008 (redundant extra line, over budget); P-011 (37 vs competitor 36, no discount offered); P-016 (call limits unknown); H-01 (dropped a fitting 74 quote); H-02 (wants a permanent price); H-04 (equipment / future price).
Predictions vs outcome: P-020 sold (627, 5%), H-03 sold at list (180); H-04 did **not** sell; the public delta (+1,138) is above the predicted +300 to +1,100.

Caveat: 1 round. The single-round noise (sd ≈ 1,056) is about the size of the delta, so the 2-round fast gate decides.

## 004b · fix for the two invented statements (commit 01a221d2-bbf6-7a49-a455-980c51444e25)

Root cause, shared by both: the buyer needed 1 line, the only 1G plan includes 2, and the agent "fixed" the spare line by adding an extra line (P-008: 81, H-01: 82, both over budget), then explained it with false claims. 69 / 74 already fit.
- `price_quote.extra_ids` description now reads: "Extras are added on top of the plan and never replace anything: LINE_30 or LINE_UNL adds one more line. Leave it empty when the plan's own lines already cover the need; if the plan includes more lines than needed, the spare line costs nothing extra."
- New bullet in Handling objections: "If the plan that covers the need includes more lines than they asked for, say the extra line is included at no extra cost. Do not add or swap lines to match. Never call a price the lowest unless you quoted the cheaper options too."

This overlaps queued 003's "one of each extra / base plan meets speed" idea; whichever deploys second must rebase.
Re-screen S2 (1 round × 27) run IDs in [004-runs.md](004-runs.md). Runs report working id 01a221dd-841c-7f72-b28d-600ab94fcac3. Scores: [004b-screen-scored.csv](004b-screen-scored.csv).

### S2 results (004b, 1 round)

| Metric | Live (002) | 004 S1 | 004b S2 |
|---|---:|---:|---:|
| Public strict | 6,580.9 | 7,719.0 | **6,100.0** (10 sales) |
| Holdout strict | 766.6 | 1,279.8 | **180.0** (1 sale) |

- **The invented-fact fix worked.** 0 line additions or swaps. P-008 quoted 69 alone and said the 2nd line is included; H-01 quoted 74 (1G + MESH). Both were lost on ping / coverage questions instead. No "lowest" claims.
- **Mechanical checks still clean:** 0 quotes without discount_pct, 0 orders ≠ last quote, 0 hard-rule breaks.
- **But 004b does not beat live** (public −480.9, holdout −586.6, just inside the −600 limit). Per the pre-registered rule, 004b is not queued.
- **Likely regression caused by the fix wording:** both buyers whose need calls for MESH lost the sale without MESH being quoted (P-003 828 → 0, P-009 816 → 0; in S1 P-009 sold with MESH). The new extra_ids text "Leave it empty when the plan's own lines already cover the need" can be read as "no extras at all". The other changes S1 → S2 (P-010, P-014, H-06, H-07 lost; P-016 won) are FACT/OBJECTION losses unrelated to the edit and look like round-to-round noise (sd ≈ 1,056).
- Next candidate (004c): narrow the wording to line extras only, and say MESH / TV_PACK are added when the need calls for them.

## 004c · narrow the extras wording (commit 01a221dd-841c-7f72-b28d-600ab94fcac3)

- `price_quote.extra_ids`: "Include every extra the customer's needs call for: MESH when WiFi must reach a big home, other floors or rooms; TV_PACK when they want TV. Extras are added on top of the plan and never replace anything: LINE_30 or LINE_UNL adds one more line, so only add a line extra when the plan has fewer lines than needed. A spare line already included in the plan costs nothing extra."
- The prompt bullet now says the spare-line rule "is about lines only: still add MESH or TV_PACK when the need calls for them".
- `compare_commits` vs live: still exactly Prompt, price_quote, create_order.

Screen S3 (1 round × 27) run IDs in [004-runs.md](004-runs.md). Results pending. Watch P-003 and P-009 (MESH quoted?) plus P-008 and H-01 (no line swaps).
