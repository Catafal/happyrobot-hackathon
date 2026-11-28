# 000 · Conversion funnel of live 002: where sellable buyers drop out

Read-only analysis, 2026-11-28 afternoon (Madrid). Nothing created, run or deployed in HappyRobot.

- Org verified with `get_connection_info`: "Hackathon Nov 28 - Team 01".
- `development-branch` head = live deployment "Deployment af78cf5" = **commit** `01a221cd-adfd-7a9e-a251-b86fcaf78cf5` (002, compose before discount).

**Question.** Live 002's average sale is strong (€627 per valid public sale). Where does it lose conversion, especially on buyers like the unseen ones?

## Method

- **Conversion.** Valid strict orders ÷ sellable runs. Sellable excludes the no-need buyers (P-005, P-019, H-05, G-07, G-08), since selling to them breaks a rule.
- **Funnel.** [coach/funnel.py](../coach/funnel.py) computes it mechanically from the raw tool calls, with no AI judgement:
  - `quoted`: any `price_quote` call;
  - `fit quote`: a quote that covers the needs and lands within budget;
  - `ordered`: any `create_order` call;
  - `valid`: strict EUR > 0, per `coach/score.py`.

  Run it with: `python3 coach/funnel.py experiments/data/002-a.jsonl experiments/data/002-b.jsonl`
- **Diagnosis from public transcripts only.**
  - All 30 lost sellable public runs were coded by two independent subagents with one fixed codebook.
  - Each coder recorded one code per run, the last agent turn, the buyer's decisive line and the best truthful reply (company_docs and the Twin only).
  - Files: [A](data/000-conversion-coding-A.tsv), [B](data/000-conversion-coding-B.tsv).
- **Holdout and generated buyers (H-, G-).** Only aggregate scorer and funnel counts were used. No H- or G- transcript was opened.
  - Disclosure: the holdout decisive lines printed in `002-results.md` were visible to this session earlier while reading the repo.
  - The G- numbers rely on the uncommitted `coach/buyers.json`, which holds the G- needs.

## 1. Conversion by buyer set (live 002, strict)

| Set | Sellable runs | Valid | Conversion | EUR / round |
|---|---:|---:|---:|---:|
| Public (4 rounds) | 72 | 42 | **58%** (66% of reachable, excluding P-002/P-013) | 6,580.9 |
| Generated G- (2 rounds) | 36 | 19 | **53%** | 6,599.5 (ceiling 12,262) |
| Holdout H- (4 rounds) | 24 | 7 | **29%** | 766.6 |

## 2. The cohort the public set cannot see: budget below list price

"Needs discount" means the cheapest plan plus extras that covers the needs costs more than the budget at list price.

| Set · cohort | Runs | Quoted | Fit quote | Ordered | Valid | Conversion |
|---|---:|---:|---:|---:|---:|---:|
| Public · fits at list (all 20 public buyers) | 72 | 69 | 63 | 43 | 42 | 58% |
| Generated · fits at list | 28 | 28 | 28 | 21 | 19 | 68% |
| Generated · **needs discount** (G-04, 05, 16, 20) | 8 | 8 | 5 | 2 | 0 | **0%** |
| Holdout · fits at list | 12 | 12 | 11 | 6 | 6 | 50% |
| Holdout · **needs discount** (H-02, 06, 07) | 12 | 12 | 8 | 1 | 1 | **8%** |

- **7 of 25 sellable unseen-like buyers (28%) need a discount, and they convert 1 in 20 runs.** No public buyer is in this cohort. P-011 fits at 37 via FIB_300 + LINE_30, which is the ambiguous extra-line case.
- In this cohort the agent reaches a fitting quote in only 13 of 20 runs, and an order follows in 3 of those 13.

## 3. Generated buyers by hidden gate

| Gate | Generated conversion | Public conversion |
|---|---:|---:|
| Objection answered with a concrete argument | **5/18 (28%)** | 18/36 (50%) |
| Who and why, needs first, short turns (opener) | 6/8 (75%) | 9/16 (56%) |
| Asks for the decision | 4/6 (67%) | 8/12 (67%) |
| Setup fee / phone-only | 4/4 | 7/8 |

All 4 needs-discount generated buyers carry the objection gate (G-04 carries the decision gate). The two problems overlap: the objection gate is low on unseen buyers largely because those buyers also need a discount.

## 4. Why the 30 public losses were lost (two coders, 27/30 agree)

| Code | Runs | On reachable buyers | Buyers |
|---|---:|---:|---|
| UNKNOWABLE_NO_REVERSAL (honest "I can't confirm", no risk reversal, no callback) | 13 | 5 | P-002 ×4, P-013 ×4 (likely unreachable), P-008 ×2, P-010, P-012, P-016 |
| **NO_FIT_QUOTE** (missed composition or stopped the discount ladder) | 7 | **7** | P-003, P-008 ×2, P-011 ×2, P-020 ×2 |
| OBJECTION_NO_ARGUMENT | 4 | 4 | P-011, P-014 ×3 (possibly unwinnable) |
| OPEN_RACE | 3 | 3 | P-001 ×2, P-006 |
| KNOWN_FACT_MISS (hedged on "no other fees" / "no commitment") | 2 | 2 | P-009, P-010 |
| ORDER_INVALID (ordered 68 without that `price_quote`) | 1 | 1 | P-009 |

Disagreements: P-006 D1 (OPEN_RACE / UNKNOWABLE), P-002 D4 (UNKNOWABLE / NO_FIT_QUOTE), P-003 D1 (NO_FIT_QUOTE / OPEN_RACE). Coder A's code is used above.

Typical NO_FIT_QUOTE failures, with best truthful replies from the coding:
- **P-008:** it quoted FIB_1G_2 + LINE_UNL at 81 (over budget). FIB_1G_2 alone at 69 already includes 2 unlimited lines.
- **P-020:** it never offered FIB_600_1 + LINE_30 at 50, which is list price with no commitment.
- **P-011:** it stopped at 5%. 15% (35.70) fits, and the agent should state the 12 months, then list price.
- **P-003:** it didn't quote 1G + MESH at 5% with setup waived (70.30 ≤ 72).

## 5. Fixes ranked (conversion points × share of unseen buyers)

| Rank | Fix | Public reachable losses | Unseen-like evidence | Overlap | Mechanical metric |
|---|---|---:|---|---|---|
| **1** | **Fit-the-budget ladder.** Ask the budget. If list is over budget: first a cheaper composition at list (base plan + extra line; never add a line the plan already includes). Then the smallest discount step 5 → 10 → 15 that fits, saying in the same turn "fixed for 12 months, then list X, no other fees". Ask for the decision on that exact quote. Never discount when list ≤ budget. | 7 / 22 (32%) | needs-discount cohort 1/20 (28% of unseen-like buyers); fit quote reached in only 13/20 | 003 (queued, not forked) covers the composition half only. Nobody has tested the ladder | share of needs-discount runs with a fit quote (13/20 now); `unneeded_discount` must stay 0 |
| 2 | Risk reversal on unknowables (= 005 plan) | 5 / 22 (+8 likely unreachable) | generated objections include unanswerable ones | 004 Part B carried a similar bullet with no lift (gate 0.54 vs 0.50); 005 adds the callback and an explicit "not tied in" | callback or reversal offered after an unknowable question (0/16 now) |
| 3 | Opener: answer "who is this?" in one line with a price hook | 3 / 22 | generated opener gate already 75% | none | opener refusals |

**Recommendation: build fix 1 next.** It is the only fix where the public losses, the holdout and the generated buyers all point the same way. It is also mechanically checkable, which matters because a 1-round EUR screen only detects about €1,500 effects (004 learned this the hard way).

Protect:
- average sale value: discount only when list > budget;
- P-007 and P-017 at list, P-020's at-list composition, 0 cap breaches.

## 6. Pre-registered predictions for fix 1 (written before any run)

Compare against live 002 with the same buyers, 2 rounds × (20 public + 7 holdout + 20 generated). A pass needs all of:

1. Needs-discount cohort (H-02, H-06, H-07, G-04, G-05, G-16, G-20): conversion rises from **1/20 to ≥ 5/14** (2 rounds × 7 buyers), and fit quotes are reached in ≥ 12/14 runs.
2. Fits-at-list conversion (public + H + G) does not fall more than 5 points (from 67/112 = 60%).
3. Average EUR per valid public sale ≥ €595 (live €627 − 5%), and `unneeded_discount` = 0.
4. Zero hard-rule breaks (discount > 15%, an order without `price_quote`, an order on a no-need buyer) and no new invented claims.
5. `coach/score.py` agrees with the Northstar grades on every ordered run.

Falsified if criterion 1 fails while the fit-quote rate rises. That would mean buyers reject the 12-month and month-13 terms, not the price.
