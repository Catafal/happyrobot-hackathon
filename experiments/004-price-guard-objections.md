# 004 · Price guard (tool descriptions) + objection handling (pre-registered)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 ~12:10 |
| Coach or hand edit | Coach (revenue-anatomy session) |
| Reference HappyRobot commit | Live `development-branch` 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5 = attempt 002) |
| Candidate branch and commit | `coach-004-price-guard` (branch id 01a221d1-8be2-7b6a-86ec-acf2aa21a722), commit 01a221d1-8be8-7b11-a095-ca391b7c6566. `compare_commits` vs live: exactly Prompt, price_quote, create_order modified |
| Decision | **Discarded** (not deployed): 3 one-round screens (004 / 004b / 004c) average public 6,575.7 vs live 6,580.9 and holdout 546.6 vs 766.6. The first screen's +1,138 was noise. H1 guard verified mechanically (0 omissions in 81 runs) but adds no EUR on live |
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

Screen S3 (1 round × 27) run IDs in [004-runs.md](004-runs.md). Runs report working id 01a221e5-a6a7-75a9-96ad-6f9838a09e7f (branch history: 004c 01a221dd-841c is the head, no foreign commits). Scores: [004c-screen-scored.csv](004c-screen-scored.csv).

### S3 results and decision

| Screen | Commit | Public strict | Holdout strict | Objection gate | Invented statements |
|---|---|---:|---:|---:|---:|
| Live (002, 4 rounds) | 01a221cd-adfd | 6,580.9 | 766.6 | 0.50 | — |
| S1 · 004 | 01a221d1-8be8 | 7,719.0 | 1,279.8 | 6/8 | 2 |
| S2 · 004b | 01a221d2-bbf6 | 6,100.0 | 180.0 | 4/8 | 0 clear |
| S3 · 004c | 01a221dd-841c | 5,908.0 | 180.0 | 3/8 | 2 |
| **Mean of 3 screens** | | **6,575.7** | **546.6** | 0.54 | |

S3 details:
- 0 quotes without discount_pct, 0 orders ≠ last quote, 0 hard-rule breaks.
- P-009 quoted MESH and sold (816), but P-003 did not get MESH.
- P-008 again added LINE_UNL (81, over budget) and said the line "costs nothing" (run 3834f4f9-600d-408e-b39e-705e200e77f4).
- P-001 called 29 "the lowest available price" (run 7efaac44-3526-4c29-87ef-8cd58fc834b9).
- P-015 ordered on a question, so Northstar failed (run 79ac6e32-aea4-42a6-b82f-277e81f4dbe5).

**Decision: discarded, not queued.** Pre-registered check 1 (public > live) fails on S2 and S3, and on the 3-screen mean. The S1 lead was within single-round noise (sd ≈ 1,056), and two more rounds regressed to live.

What we learned:
1. **H1 works mechanically but is EUR-neutral on live.** 0 omitted discount_pct and 0 order/quote mismatches in 81 runs. Live (002) already passed discount_pct, so the guard prevents a leak live doesn't have. Keep the text as a ready-made safety patch if a future prompt triggers the omission (as exp-3 v7 did).
2. **H3 shows no lift.** The objection-gate sale rate went 0.75 → 0.50 → 0.38 across screens (mean 0.54 vs live 0.50). The objection losses that remain are fact questions no source answers (call allowance, ping, coverage), not missing arguments.
3. **The spare-line confusion on 1G plans resists prompt wording.** P-008 fixed in S2, back in S3. A prompt rule isn't enough; it may need a catalog-level change (out of scope: plans are fixed).
4. **Process:** iterating on one-round screens chases noise. The next attempt should screen 2 rounds from the start, or test only mechanically verifiable changes.

## Retro

Reference: live 002 (4 public rounds, [002-results.md](002-results.md)). Candidate: the 3 one-round screens pooled (004 / 004b / 004c, so 3 runs per buyer on 3 commits). One reference and one candidate run per mover were read with `view_run`. Holdout transcripts were not read.

### Buyer movers (mean EUR, live -> 004 screens)

| Buyer | Live -> 004 | Divergent turn and why | Caused by 004? |
|---|---|---|---|
| P-020 | 300 -> 627 | Both fell back to FIB_300 at 37 (which misses the need). The candidate buyer re-asked for 600 Mb and got 5% (52.25). The live buyer hung up. | Unclear (buyer re-asked) |
| P-015 | 828 -> 552 | S3 (run 79ac6e32-aea4-42a6-b82f-277e81f4dbe5): `create_order` fired while the buyer was still asking about calls and penalties, so Northstar failed. Live answered first, then closed. | Unclear (premature order is not in the edit) |
| P-016 | 495 -> 220 | Buyer asked about call limits. The candidate said twice "I don't have those call-limit details" and offered nothing confirmed. Live was only asked the price. | Unclear (buyer-driven; non-answer hurt) |
| P-012 | 621 -> 828 | Same flow. The live buyer asked upload speed and walked; the candidate buyer never asked. | No (buyer variance) |
| P-009 | 408 -> 544 | Live ordered LINE_30+MESH without quoting that combination, so the order was invalid. The candidate quoted 68 with MESH, then ordered. | **Yes:** "order = last quote" description |
| P-011 | 111 -> 0 | Against "36 elsewhere, what advantage?" the candidate listed features and offered no price lever (5% = 35.15, or 37 at list). | Unclear (the rule allowed a price; agent chose features) |
| P-006 | 261 -> 348 | The live buyer refused at the opener; the candidate buyer engaged. | No (buyer variance) |
| P-010 | 252 -> 168 | S3: asked whether the price is guaranteed, the candidate hedged ("can't guarantee it indefinitely"). Live said "it's the list price, not a promotion". | Unclear (over-caution) |
| P-003 | 625 -> 552 | S2 never offered MESH, even when asked about WiFi equipment. | **Yes:** 004b "extras only add" wording (fixed in 004c) |
| P-017 | 1,117 -> 1,101 | S1 waived the 49 setup fee after the buyer had accepted it. | Unclear |

### Hypothesis verdicts
- **H1 · price guard: held mechanically, no EUR effect.** 0 quotes without discount_pct and 0 orders != last quote in 81 runs. One direct win (P-009: the order now matches the quote). Live already sent discount_pct, so there was no leak to recover.
- **H3 · objection handling: failed.** The gate sale rate was 0.54 vs 0.50 on live, within noise. Two signs it made the agent too cautious: P-016 and P-010 lost on hedged non-answers where live said a confirmed positive. P-011 got features instead of a price.
- **004b/004c line-extra fix: partly held.** The invented statements were gone in S2, but MESH was suppressed (P-003), and P-008 re-added LINE_UNL in S3 while saying it "costs nothing".
- **New failure modes:**
  - Premature order (P-015 S3).
  - Unasked setup waiver (P-017 S1).
  - Mid-call switch to Spanish (P-003, P-015, P-017), seen in all 3 screens. The 004 edits contain no Spanish text, and 001 also switched language (see 001-results), so the cause is unknown.

### Process findings
- **Measurement · 1-round screens drove the decision.** S1 (+1,138 public) queued 004 for the fast gate, and two more rounds regressed to the mean (-5). Single-round sd is about 1,056, so a 1-round "beats live" is a coin flip, and three edit cycles were spent chasing it.
- **Measurement · commit ids looked mismatched three times.** Each screen's runs report the branch's *working* commit id, which becomes the next commit's id. S1 reported 01a221d2-bbf6 (later = 004b), S2 reported 01a221dd-841c (later = 004c), S3 reported 01a221e5-a6a7. Every scorer flagged a "mismatch" and it had to be resolved from branch history. CLAUDE.md rule 6 says "run snapshot" but doesn't say a snapshot can be a future commit id.
- **Tool economy · LLM scoring when a deterministic scorer existed.** `coach/score.py` (with tests) landed at 12:14, yet S2 and S3 were scored by subagents at 150-285k tokens each. `get_adversarial_test_runs` returns about 75k characters per test, and a screen needs 27 calls.
- **Missing information · prompt text unreadable.** `get_prompt_editing_context` returns `forbidden (component.view)` for this account on every branch. Alicia's exact objection text couldn't be copied, and the new section was placed blind, anchored on a sentence 002 added. There's no copy of the live prompt in the repo.
- **Coordination · overlapping ideas.** Queue row "003 · price_quote trap fix (one of each extra, base plan meets speed)" was claimed "to build" with no branch, which forced this attempt to number 004. 004b/004c then touched the same extras logic. The lock rules were followed: screens ran without the lock as rule 10 allows, the branch was registered and evidence pushed within minutes at every phase.
