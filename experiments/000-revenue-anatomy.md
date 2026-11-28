# 000 · Revenue anatomy: where the EUR leaks, across every variant

Read-only analysis, 2026-11-28 ~11:20–12:00 Madrid. Nothing was created, run or edited in HappyRobot, and the lock was not taken. Workflow `01a21e8f-6b47-7605-b12d-f7099937aaee`, org "Hackathon Nov 28 - Team 01" (verified with `get_connection_info`).

**Question.** What actually drives valid EUR, beyond any single attempt? Every prompt variant already run is used as a natural experiment, scored against each buyer's needs-only ceiling ([000-ceiling.md](000-ceiling.md)).

**Dataset.** 408 public runs across 7 variants, one row each in [000-revenue-anatomy-runs.csv](000-revenue-anatomy-runs.csv). Per-run scorer detail (quote args, order args, decisive line) is in the `000-revenue-anatomy-scored-*.csv` files.

| Variant | Commit (or run snapshot) | Public runs | Source of scores |
|---|---|---:|---|
| development-branch (live) | 01a21e91-2a7a-789b-8233-4a53f86c92a4 (snapshot 01a21e98-93ff) | 80 | [000-noise-floor.md](000-noise-floor.md) + codes from [000-diagnosis.md](000-diagnosis.md) |
| coach-001-docs | 01a221a7-fb3d-7e56-b4bb-0f7550305c77 | 80 | [001-results.md](001-results.md) |
| coach-002-compose | 01a221b5-0588-7540-b1e8-ea9a6551cc0a | 80 | [002-results.md](002-results.md) |
| coach-exp-2 (Priscilla) | run snapshot 01a221a0-dc88-7650-95b5-19bac777e450 | 41 | **new**, scored from transcripts here (2 reps; [exp2-results.md](exp2-results.md) has 3 reps = €4,233) |
| coach-exp-3 v6 (Alicia) | 01a221b3-1261-7e9c-914f-0b680287615d | 60 | **new**, scored here |
| coach-exp-3 v7 (Alicia) | 01a221bc-a959-7a25-b33c-3b73a50a0f88 | 40 | **new**, scored here |
| coach-combo-gaps v1 (Alicia) | run snapshot 01a221c1-c0cf-7f80-91b6-ae88fb71ed70 | 27 | **new**, scored here; incomplete (1–2 reps, P-016 missing) |

New rows were scored by 4 parallel read-only subagents with one shared brief, using the strict rule of `000-noise-floor.md`. They were not re-scored blind (see "Limits").

Holdout transcripts were **not** read for this analysis.

## 1. Rawest material: the buyers' hidden purchase rules

All 20 public buyers come from one template (read from the adversarial test prompts). Unseen buyers almost certainly come from the same generator, so the **gates generalize. The 20 named buyers do not.**

| Gate (hidden "you buy only if") | Public buyers carrying it | Pooled sale rate, all variants |
|---|---|---:|
| Plan covers needs + price within budget | all 18 sellable | — |
| **Agent answers the objection with a concrete argument** | P-009, 010, 011, 012, 013, 014, 015, 016, 020 (9 of 18) | **0.42** |
| Who + why in the first turn; needs asked before offering; ≤ 3 sentences per turn | P-001, 006, 007, 008 | 0.55 |
| Agent asks for the decision (buyer never volunteers yes) | P-002, 017, 018 | 0.58 |
| Setup-fee objection solved | P-003 | 0.75 |
| Agent understands "phone line only" | P-004 | 1.00 |

- **No buyer prompt asks about contract terms, channels, ping or upload.** Those questions are the simulator probing the "concrete argument" gate. FACT losses are therefore gate failures. "I can't confirm that" is not a concrete argument, while "€55 all-in, no other fees, no commitment" is.
- P-005 and P-019 accept if pushed twice. Selling to them fails "plan covers what the buyer needs" and counts as tricking the buyer, so their ceiling stays 0.

## 2. EUR per round and where the gap sits, per variant

Gap = Σ over buyers of (ceiling − run EUR), averaged per round. Ceiling = **€11,791** per round.

| Variant | Reps | EUR / round | Sales / round | FACT | OBJECTION | QUOTE | COMPLIANCE | OPEN | CLOSE | Leak on sold runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| development-branch | 4 | 5,278 | 8.8 | 3,807 | 665 | — | 1,628 | 261 | — | 152 |
| coach-001-docs | 4 | 5,760 | 9.8 | 3,748 | 1,375 | 438 | — | 87 | 113 | 62 |
| coach-002-compose | 4 | **6,581** | 10.5 | 3,284 | 573 | 865 | — | 261 | — | 24 |
| coach-exp-2 | 2 | 3,469 | 6.0 | 5,759 | — | 1,206 | 588 | 348 | 422 | — |
| exp-3 v6 | 3 | 6,378 | 10.7 | 3,874 | 151 | 595 | 168 | 232 | — | 393 |
| exp-3 v7 | 2 | 6,454 | **11.5** | **2,798** | 454 | — | 504 | 174 | 330 | **1,079** |
| combo-gaps v1 (incomplete) | ~1.4 | 4,741 | 8.0 | 3,247 | 1,387 | 942 | — | 786 | — | 27 |

**Natural experiment on the facts block.**
- The three variants with a company_docs facts block and a list-price-first rule (002, v6, v7) land together at **€6,378–6,581**, about +€1,100–1,300 over live.
- The one variant without a facts block (exp-2) is the worst, at €3,469 (k=2; €4,233 at k=3). Its biggest leak is unanswered commitment questions, 10 runs.
- The same ingredient shows the same lift in three independently written prompts. That is stronger evidence than any single comparison, each of which sits inside the noise.

## 3. Buyer states across all 7 variants (20–21 runs per buyer)

| State | Buyers | Meaning |
|---|---|---|
| Never sold, any variant | **P-002 (0/20), P-013 (0/20)**, P-011 (1/21) | P-002 and P-013 lose on football and series channel lists that exist in no source. **€2,017 of the €11,791 ceiling is unreachable without inventing facts.** P-011 is reachable (FIB_300 + LINE_30 at list 37, sold once in 002 D4). |
| Sold in nearly every variant | P-004, P-017, P-007 | Health checks. Watch the value, not the sale. |
| Volatile | the other 13 | Where a change can show up. |

**Reachable ceiling ≈ €9,774 per round.** The best variants capture about 66% of it.

## 4. A new leak found in the raw tool calls: the 15% default

`price_quote` computes `COALESCE(discount_pct, 15)`. The baseline always passed `discount_pct`, 0 omissions in 80 runs.
- **exp-3 v7:** every quote in all 25 sold or ordered runs is at 15%, because the agent calls `price_quote` with `plan_id` only.
- **exp-3 v6:** 12 sold runs are at 15%.

Verified by hand in run 3f52c13f-252a-4b9e-a067-7da9ef401428 (P-004, v7). Tool args were `{"plan_id":"MOB_1"}`, the tool returned `discount_pct: 15, final 12.75`, and the agent sold at €12.75 to a buyer with an €18 budget.

Effects:
- v7 leaves **≈ €1,079 per round** on sold runs.
- It loses P-018 twice (the buyer chose €42 without commitment, and the agent ordered at 0% without re-quoting, so it fails the last-quote check: €504 per round).
- It creates invented statements ("no commitment" at a discounted price, P-001/P-013/P-014). Those are rule risks.

This is model behaviour, not prompt intent. A variant that "works" can flip into this leak when the model omits an optional argument. **It hits every sale on every unseen buyer.**

## 5. Power: what can be detected before 15:55

Per-buyer variance sum V = 1,115,359 (baseline). Rounds needed per side to detect a difference d at ~95% = 2V(1.96/d)²:

| d (EUR / round) | rounds per side |
|---:|---:|
| 500 | 34 |
| 1,000 | 9 |
| 1,500 | 4 |

Single-attempt EUR screens can only catch effects of about €1,500. Prefer changes whose effect can be **verified mechanically in tool calls** (args, re-quote, order = last quote). Use EUR only to confirm that nothing broke.

## 6. Top 3 hypotheses (added to the backlog in README)

1. **H1 · Price-integrity guard (tool descriptions only, all buyers).**
   - `price_quote`: "Always pass discount_pct. Use 0 for list price. If omitted, 15% is applied."
   - `create_order`: "Call it immediately after a `price_quote` with exactly these plan, extras, discount and setup values. If the buyer picked a different option, quote it again first."
   - Expected: on a v7-like prompt, +€1,000–1,500 per round (the 15% leak plus P-018). On live, about 0, since live already passes the argument, so it's a guard.
   - Verify mechanically: 0 quotes without `discount_pct`, 0 orders ≠ last quote.
   - Protect: P-020 (list 55 > budget 54 still needs a 5% step or a compose), and the 0 cap breaches.
   - Falsified if quotes still omit the argument or sold-run value doesn't rise.
2. **H2 · Facts block + list price first (the shared ingredient of 002, v6, v7).**
   - Expected: +€1,100–1,300 vs live (3 variants agree).
   - Protect: P-020 4/4 on live, the holdout (002 lost 158 there), and no invented facts (all 3 variants produced some).
   - Falsified if a 4-round matched run with H1 included is not ≥ +€1,464.
3. **H3 · Concrete-argument rule (largest gate, 9 of 18 public buyers, likely ~half of unseen buyers).**
   - The rule: "Answer every objection in ≤ 2 sentences with a number from `price_quote` or `get_catalog` plus one confirmed fact. If you don't have the detail, say so in one clause, restate what *is* confirmed (price, no other fees, no commitment at list), then ask for the decision."
   - **Builds on Alicia's objection handling in `coach-exp-3`.** Her v5 (commit 01a221ac-7e96-7d9f-b66f-498cd6a93808) added a "Handling objections" section, described in its commit message as "answer once before accepting a no". v6 and v7 keep it. The prompt text itself could not be read (HappyRobot returns `forbidden`, `component.view`, on that branch), so copy it from Alicia's branch when building the candidate. Combined with the rule above:
     - On the first no or objection, answer it once with the concrete argument, then ask for the decision again.
     - On a second no, accept it and close politely. This respects the "pushes twice after you say no" hang-up trigger that 13 buyers carry.
   - **Evidence on the 9 objection-gate buyers** (sale rate / share of runs lost at OBJECTION):

     | Variant | Sale rate | Objection losses |
     |---|---:|---:|
     | live | 0.36 | 0.06 |
     | 001 | 0.33 | 0.25 |
     | 002 | 0.50 | 0.14 |
     | **exp-3 v6** | **0.52** | **0.04** |
     | **exp-3 v7** | **0.61** | 0.11 |
     | combo-gaps (carries the same rule, k≈1.4) | 0.33 | 0.25 |

     v6 and v7 lead, but they also carry facts, discovery and pricing changes. combo-gaps has the rule and does not show the lift, on very few runs. Treat the effect as promising but confounded. A clean v4 vs v5 comparison needs the unscored v5 runs (60 runs on snapshot 01a221ac-7e96).
   - Targets FACT/OBJECTION on P-009/010/011/012/016/020. Don't count P-002/P-013 as targets (they're unreachable).
   - Falsified if the gate's sale rate stays ≤ 0.5.

**Overfitting check.** H1 and H3 are written against mechanisms and gates, not named buyers. Anything that only helps one named buyer (e.g. a P-011 competitor line) is flagged as overfitting and excluded.

## 7. Pre-registered holdout predictions (for whoever runs H1 + H2)

Written before any holdout run of such a candidate. Holdout needs are from [000-holdout.md](000-holdout.md).
- H-03 (list 15 ≤ budget 16) and H-04 (list 65 ≤ 70): sell at list, **no 15% quote**. Value 180 / 780 when sold.
- H-01, H-07 (1G): no setup waiver unless the buyer objects. Every order equals the last quote.
- H-02 (needs a 5% step to fit 60) and H-06 (needs 10% to fit 27): the only holdout orders with a discount.
- Holdout mean ≥ 924.5 (live), with 0 quotes missing `discount_pct`.

Note: the 001 holdout rows in `001-results.md` were already visible to this analysis, so these predictions are not blind to them.

## 8. Coordination flags (for the lock holder, not acted on)

- `coach-combo-gaps` (branch id 01a221c1-51d3-7e2a-be20-71723bd1d63c, head 01a221c1-51d5-790f-9efe-ac423619adf8) and `coach-exp-4-pb1-facts` (branch id 01a221c4-1e21-7869-a030-14782ad6c012, head = exp-3 v7) are **not in the branch registry**.
- combo-gaps ran about 39 seller simulations at ~11:45 Madrid while 002 held the lock.

## Limits

- New rows were scored by subagents and not re-scored blind. Only the 15% finding was checked by hand.
- k is 1.4–3 for the new variants, so their per-buyer cells are noisy. Use them for direction and mechanism, not as decisions.
- The per-test run listing returns the 25 most recent runs per test, so older exp-3 commits (v2–v5) were not scored.
