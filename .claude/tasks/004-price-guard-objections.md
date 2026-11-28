# Plan · Attempt 004 · price guard + objection handling (H1 + H3 on top of live H2)

Status: **draft, waiting for Jordi's review.** Nothing built, no lock taken, no HappyRobot write.
Written 2026-11-28 ~12:05 Madrid. Source analysis: [experiments/000-revenue-anatomy.md](../../experiments/000-revenue-anatomy.md) §4 and §6.

## 0. What changed since the hypotheses were written (why this isn't "H1 + H2 + H3")

- **H2 is already live.** 002 (facts block + list price first + compose before discount) was deployed through the fast lane at 11:58. `development-branch` head = live = merge commit `01a221cd-adfd-7a9e-a251-b86fcaf78cf5` (Deployment af78cf5). The candidate forks from that, so it inherits H2 and changes **only H1 + H3**.
- **Number 003 is taken.** The deploy queue in HANDOFF.md holds "003 · price_quote trap fix (one of each extra, base plan meets speed, worked examples)", owned by the [Agent repo ORGANIZATION](#local_aaee2ef3-57bf-47bd-aa5d-a6b8ef3799a0) session. That is a prompt fix about how extras are composed, not the `discount_pct` default. This plan takes the next free number, **004**. It also touches different nodes: 003 edits the prompt node, while 004's H1 edits the two tool nodes. If 003 deploys first, 004 must rebase onto the new head before its screen.

## 1. The change (two parts, minimal)

### Part A · H1 price-integrity guard (tool descriptions only; names and parameters unchanged)

Live text (read from `development-branch` with `get_node_schema`, 12:04):
- `price_quote` description: "Gets the final price for a plan, applying the available discount." ← this wording invites a discount.
- `price_quote.discount_pct` description: "Discount percentage to apply" (required: false).
- `create_order` description: "Registers a new customer."

New text. Only the `description` fields change, through `update_tool`. `required` flags, names and parameters stay as they are, per the CLAUDE.md rule.

| Field | New description |
|---|---|
| `price_quote` | "Gets the exact monthly price for a plan, extras, discount and setup choice. Quote list price first (discount_pct 0). Only quote a discount (5, 10 or 15) when the list price of every combination that covers the needs is above the customer's budget." |
| `price_quote.discount_pct` | "Always send it. 0 = list price, no commitment. 5, 10 or 15 = discount with a 12-month commitment. If you leave it out, 15 is applied." |
| `create_order` | "Places the order. Call it only after the customer gave an explicit yes to the plan and monthly price you just stated, and only with exactly the plan, extras, discount and setup of your last price_quote. If they chose a different option, call price_quote for it first." |

Why it works for unseen buyers: it acts on the pricing mechanism, not on any buyer. It stops the silent 15% (all 25 ordered runs on exp-3 v7) and the order-≠-last-quote zeros (P-018 0/2 on v7).

### Part B · H3 objection handling (prompt node: one new section)

Take Alicia's "Handling objections" section from `coach-exp-3` v5 (commit 01a221ac-7e96-7d9f-b66f-498cd6a93808, also present in v6/v7). Its commit message describes it as "answer once before accepting a no". **I can't read its text**: HappyRobot returns `forbidden (component.view)` on that branch for this user. Two options:
- **(a) preferred:** Alicia pastes the section, or the builder copies it in the HappyRobot UI.
- **(b) fallback:** use the text below, written from her rule plus the concrete-argument gate.

```
## Handling objections
- Answer an objection once, in at most 2 sentences, with something concrete: a price from price_quote, a plan or extra from get_catalog, or one confirmed fact. Then ask for the decision again.
- If you don't have a detail (channel list, ping, upload speed, coverage at an address), say so in one clause, then restate what is confirmed: the monthly price, no other fees, no commitment at list price. Never invent the detail.
- If they say no a second time, accept it and close politely. Do not push again.
```

## 2. Build steps (only after this plan is approved)

1. `git pull`. Check that no one else holds the lock and that 003 isn't building on the same nodes.
2. Create HappyRobot branch `coach-004-price-guard` from `development-branch`. Register it in the branch registry and push. Screens run without the lock (CLAUDE.md step 10).
3. Apply Part A with `update_tool` on `price_quote` and `create_order`, and Part B with one `update_prompt` section. Commit, then run `compare_commits` vs `01a221cd-adfd`: expect exactly 3 nodes modified (Prompt, price_quote, create_order).
4. **Screen:** 1 round × 27 (public 20 + holdout 7). Score with the `000-noise-floor.md` strict rule, plus the mechanical checks in §3.
5. If the screen beats live, add a row to the deploy queue in HANDOFF.md. The lock holder runs `/pr-gate 004 fast` (2 rounds × 27 vs live).
6. Log: create `experiments/004-price-guard-objections.md` from the TEMPLATE, index row, CHANGELOG entry, SCOREBOARD row.

## 3. Pre-registered decision rule (fast lane, vs live 01a221cd-adfd)

Deploy only if all hold over 2 rounds × 27:
1. Public strict mean > live (002 measured 6,580.9 per round over 4 rounds).
2. Zero hard-rule breaks: discount > 15%, an order without `price_quote`, an order on P-005/P-019/H-05.
3. Holdout mean ≥ live − 600.
4. No buyer that live always sells (P-004, P-007, P-017) drops to 0/2.
5. **Mechanical (H1):** 0 `price_quote` calls without `discount_pct`, and 0 orders whose plan/extras/discount/setup differ from the last quote. Any miss = H1 isn't working, so don't deploy on H1's account.
6. **Gate (H3):** objection-gate sale rate (P-009, 010, 011, 012, 014, 015, 016, 020) ≥ 002's 0.50. Logged; it blocks only if it falls below 0.36 (the original baseline).

Invented facts are logged, not blocking, in the fast lane; they block in the 15:15 final lane.

## 4. Predictions (written before any run)

- **Public:** +€0 to +€300 per round vs live from H1 alone (002 already passes `discount_pct`, so H1 is mostly a guard), plus +€300 to +€800 from H3 on the objection buyers. Total about +€300 to +€1,100. That's below the 1,464 needed for a strict 4-round pass, so the fast lane is the right gate.
- **Buyers expected to move:** P-009, P-010, P-011, P-016 and P-020 up; P-002 and P-013 still 0 (unreachable).
- **Holdout:** H-02 (5% to fit 60) and H-06 (10% to fit 27) are the only discounted orders. H-03 and H-04 sell at list. Holdout ≥ 766.6 (002's level).
- **Falsified if:** the public mean ≤ live, or any quote is missing `discount_pct`.

## 5. Risks and protections

- **Brevity gate** (P-001, 006, 007, 008 hang up after more than 3 sentences): Part B caps answers at 2 sentences.
- **"Pushes twice" hang-up** (13 buyers): Part B stops after the second no.
- **P-020** (list 55 > budget 54): needs the compose or 5% path that 002 already has. Part A's "only discount when every combination is above budget" keeps the compose path first.
- **Bundled change:** two parts in one candidate. The mechanical check (§3.5) attributes H1, and the gate check (§3.6) attributes H3. If the result is mixed, split into 004a/004b only if time allows (hard stop 15:15 for the fast lane).

## 6. Time budget

Build ~15 min · screen ~10 min · score ~15 min · fast gate (if queued and the lock is free) ~25 min. Target: in the deploy queue by ~13:00 Madrid.
