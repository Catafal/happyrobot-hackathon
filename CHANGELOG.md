# CHANGELOG · Team 1

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).

Scoring used throughout (README §4, §7): a counted sale needs exactly one `create_order`, the Northstar "Order only after an explicit yes, with the quoted price" graded `passed`, a plan that covers the buyer's needs, a price within budget, and a price that matches the catalog and the last `price_quote`. Value = 12 x final monthly fee + setup fee unless waived; a discount above 15% costs -200 (above 10% since the organizers' 13:45 rule change, see v9). "Strict" counts an order with no `price_quote`, or a re-quote after the agreed price, as a failure. "Lenient" accepts it if the verbal price was correct. Both are shown.

## TL;DR · our approach (Ground Truth Coach)

- **Trust the number first.** We built a deterministic scorer (`coach/score.py`) that rebuilds the leaderboard figure exactly from raw runs, so every decision rested on EUR we could reproduce, not on a feeling.
- **Read every lost sale against the buyer's own rules.** Each loss was checked against that buyer's buy conditions (script + two blind coders with a fixed codebook) to find the turn where the sale died.
- **Change one thing, compare on matched buyers.** One hypothesis per branch, ≥ 2 rounds on the same buyers, holdout never read while diagnosing.
- **Deploy fast, roll back faster.** Fast lane until 15:15; both versions that lost on the board were rolled back to 010 (008b after 42 min, 008c after 17 min).
- **Result:** 6 deployments, 10 discarded attempts, all logged with run IDs. Final live version: 016 (010 prompt on Claude Fable), €5,341 on its only board reading.
- **Biggest lessons:** measure on the buyers that are actually scored; one board round is noise (same agent: 2.7k to 7.8k); on scored buyers a discount only loses the sale (0/7).

## Day recap · 10:36–16:00

**Final live version at 16:00: v15 · 016 Fable** (010 prompt, model claude-fable-5-1), merge commit `01a2229d-d1c7`. Its only board reading: 5,341 (9 orders, `score.py` reproduces it).

**What we deployed, in order**
| Time | Version | Change | Why |
|---|---|---|---|
| 10:36 | v1 | Starting agent | Baseline: €5,321.80/round on the 20 public buyers × 2 |
| 11:58 | v5 · 002 | Build a cheaper list-price combination before any discount; charge the 1 Gb setup fee unless the customer objects | +€1,302/round over 4 rounds, 0 rule breaks |
| 13:55 | v9 · 010 | Discount steps "5 or 10" only | Organizers cut the cap to 10% at 13:45; a 15% order would score −200 |
| 14:08 | v11 · 008b | Ask the max, discount ladder 5 → 10, competitor price = customer's number | Beat live on public + holdout. Rolled back 14:50: on BlueWave buyers it always gave 10% and sold less |
| 15:10 | v13 · 008c | 008b without the competitor line | Beat 010 internally. Board ~4,200: it discounted buyers who fit at list. Rolled back 15:27 |
| 15:47 | v15 · 016 | Model gpt-5.6-luna → claude-fable-5-1, prompt unchanged | 010 swung 2,737 – 7,825 across identical snapshots; tried a stronger model |

**What we tried and discarded** (never deployed): v2 facts block, v3 001 docs process, v6 004 price guard + objection answers, v7 006 budget ladder, v8 005 no-commitment reassurance, v10 008/009 forced ladder to 15%, v11.1 011 competitor rule, v11.2 012 gpt-6.1-sol model (silent agent), 013/013b answer map for unknown details (invented claims), 017 Fable fixes (blocked by the freeze).

**What we learned**
1. **Measure on the buyers that are scored.** After 13:45 the board used BlueWave versions of the public buyers. Our gates kept using the old ones until 15:00, which is why 008b and 008c won internally and lost on the board.
2. **One board round is mostly noise.** The identical 010 agent scored 5,581, 7,825 and 2,737. Decisions need ≥ 2 matched rounds and a deterministic scorer ([coach/score.py](coach/score.py) reproduces every board figure we checked).
3. **On the scored buyers, discounts only lose.** Every sellable scored buyer fits at list price. Across 80 official runs, a discount quote sold 0/7, because the 12-month commitment is refused.
4. **The remaining loss is conversation, not price.** "I don't have details about BlueWave" sells 35% vs 53%. Unanswerable details (upload speed, channel list) lose the rest. Fixing those honestly needs facts the company docs don't have.
5. **Tooling that outlives the day:** raw-run extraction (`extract.py`), deterministic scoring (`score.py`), right-order ceiling (`right_order.py`), buyer-contract check (`contract_check.py`), two blind coders with a fixed codebook.


## 017 · fable-fixes · 16:00 · incomplete (blocked by the freeze, never run)
made by:  coach (loss-audit session), on Jordi's request, screen only after the 15:55 cutoff
branch:   `coach-017b-fable-fixes` (01a222aa-e879-7153-9139-793ea83ca68f), commit 01a222aa-e87b-7140-829e-e26c6c25db4b; reference `coach-017b-fable-ref` (01a222aa-9514, commit 01a222aa-9516 = live 016 agent + S-P tests).
evidence: Fable's official snapshot (15:45, 5,341 = board): discount quotes sold 0/7 across all 80 official runs; "don't have details about BlueWave" sells 35% vs 53%; blind coders 5/9 agree, objection handling the top code.
change:   Prompt: ask the max before any discount and never discount when list fits; concrete objection answer from quoted facts only.
result:   None. First run refused at 16:00:08 (adversarial-test.manage, organizers' freeze). Live stays 016. [Report](experiments/017-fable-fixes.md).

## 013 · unknown-detail · 15:30 · discarded (never deployed)
made by:  coach (loss-anatomy session), screen without the lock (rule 10)
branch:   `coach-013-unknown-detail` (01a22271-1125-730d-9665-563cdc8f1658), commit 01a22271-1128-7069-b7b0-0d58230820e5, forked from live 010 (01a2226c-3afe). Reference `coach-013-live-ref` (01a22271-1ad6).
evidence: [loss anatomy](experiments/000-loss-anatomy-008b.md): UNKNOWN_DETAIL is the top official loss (≈2,300/round); 241/1,017 runs today have an "unknown" turn and sell 7% vs 60%.
change:   Prompt: the "don't have that detail" sentence becomes an answer map (TV pack, mesh, no other fees, no commitment at list; admit only true unknowns once). get_catalog description says when to call it and what it returns.
result:   SCORE-P (organizers' specs) × 2: 6,106.3 vs live 5,283.2 (+823, within noise). P-009 +1 sale, P-013 still 0 (series content unknown). "Unknown" turns unchanged (24 vs 24). 4 invented claims (both checkers): two wrong €54 descriptions, "permanently", "calls are included".
decision: Discarded: 0-invented-claims gate fails. Live stays 010. [Report](experiments/013-unknown-detail.md).
013b:     same branch, commit 01a22272-08c7: describe quotes only from price_quote args, calls/guarantees as can't-confirm. SCORE-P × 2: 4,579.1 vs live 5,283.2, 2 orders before the yes. Discarded.

## v15 · 15:47 · deployed · attempt 016 (agent model -> Fable)
made by:  coach (approaches session), on Jordi's explicit request ("let's go with fable"); Jordi cleared the unknown uncommitted Prompt edit on development-branch in the web app
branch:   `coach-016-fable` (01a22299-f907-76b3-aa53-21247f15453e), commit 01a22299-f90a-735c-aea9-32a3cdca5d0a = live 010 prompt + model claude-fable-5-1 (was gpt-5.6-luna). HappyRobot PR #8 -> merge commit 01a2229d-d1c7-77cd-8ca7-280fc0f07756, "Deployment 0f07756" (published, 100%). Verified: live = development-branch head.
why:      The same 010 agent scored 5,581 / 7,824 / ~2,700 on three board snapshots; Jordi chose a stronger model. 012 (gpt-6.1-sol) had failed to reply at all, so a smoke test came first.
result:   Smoke only (not gated on SCORE-P rounds; no time before 15:55): P-004 MOB_1 at 15 after an explicit yes; P-003 FIB_1G_2+MESH at 66.60 (10%, setup waived, commitment stated) after an explicit yes; correct tool calls, clean end_conversation. Platform PR test gate (warn-only): 21 of 27 tests passed.
next:     Audit the first board snapshot scored on Fable (lost sales and their pattern).

## v14 · 15:27 · rolled back to 010 · attempt 015
made by:  coach (approaches session), requested by Jordi in chat ("get at least 7.8k again")
branch:   `coach-015-rollback-010` (01a2228b-c4b3-7c89-81f4-8c8c241b58bd), commit 01a2228b-e2a0-76cb-97f4-1cc16a94b11f = revert of merge 01a2227c-a5a2 (008c). HappyRobot PR #7 -> merge commit 01a2228c-5236-7a36-9458-8b35e6efcd0d, "Deployment 6efcd0d" (published, 100%). Verified: live = development-branch head. Agent = 010.
why:      Official board, one round per snapshot: 010 scored 7,824 (snapshot zz-scorer-public-20261128-140002, commit 01a2226c-3afe), 008c ~4,200 (snapshot 141502, commit 01a2227c-a5a2). The scored buyers are the organizers' SCORE P- copies with BlueWave objections, which our internal gates did not use; 008c's internal win (W, P, H) did not carry over. Diagnosis of both official snapshots is running ([loss anatomy method](experiments/000-loss-anatomy-008b.md)).
note:     010 has two official readings: 5,581 (13:00 snapshot, commit 01a22238-26fd) and 7,824 (15:00). Single board rounds swing ~±1,000-2,000.

## v13 · 15:10 · deployed (fast lane) · experiment 008c
made by:  coach (approaches session), deploy pre-approved by Jordi (14:48) on the condition below
branch:   `coach-008c-ladder10-only` (01a2226c-8328), tested prompt commit 01a2226c-832a-7ab6-b924-2864410307e9; rebased onto live 010 as `coach-008c-release` (01a2227c-070a, commit 01a2227c-0813) -> HappyRobot PR #6 -> merge commit 01a2227c-a5a2-78e4-9c75-c15838622610, "Deployment 8622610".
evidence: BlueWave set: 008b's competitor line cost 941 EUR/round vs 010; the ladder itself was neutral on the controls.
change:   008b minus "If they mention a cheaper offer from another company, use that price as their number." Keeps: ask the max; MUST price_quote 5 then 10 before replying; never above 10; never "nothing cheaper" before 10.
result:   vs live 010, cap 10:
          - BlueWave W × 2: 5,002.9 vs 4,707.4 (17 vs 16 sales, 3 vs 5 unneeded discounts)
          - public 6,754.3 (1.9 rounds) vs 5,572.3 pooled / 5,746.3 fresh
          - holdout 1,320.0 vs 862.9 pooled / 1,635.8 fresh
          - 0 hard-rule breaks; P-004/P-007/P-017 still sell
decision: Deployed (condition met: beats 010 on W and on public + holdout). [Report](experiments/008b-ladder10-competitor.md#008c-008b-without-the-competitor-line-14501509--deployed-1510).

## v12 · 14:50 · rolled back to 010 · attempt 012
made by:  coach (approaches session), rollback approved by Jordi in chat
branch:   `coach-012-rollback-010` (01a2226b-77ab-7b95-a400-8fd4726911a3), commit 01a2226b-95b7-7677-8ce9-af0e624d7fab = revert of merge 01a22244-7cda (008b). HappyRobot PR #5 -> merge commit 01a2226c-3afe-77e6-9063-a680d67c18ca, "Deployment 67c18ca" (published, 100%). Verified: live commit = development-branch head. Agent = 010 (002 + cap-10 hotfix).
why:      New BlueWave generated set W-01..W-16 (post-13:45 market, gate-only): 008b 1,881.6 vs 010 2,822.4 EUR/round on the 12 BlueWave buyers, controls equal. 008b's competitor line makes 45 the target, so it always quotes 10% (44.10) and converts fewer (13/32 vs 16/32). On the morning buyers 008b led 010 by 590 (public only). [Evidence](experiments/008b-ladder10-competitor.md#bluewave-set-w-01w-16-008b-vs-010-14331446).
next:     008c = 008b without the competitor line (ladder 5 -> 10), screening on W + public + holdout; deploy only if it beats 010 on both by 15:50.

## v11.2 · 14:28 · discarded (never deployed) · experiment 012 (model upgrade)
made by:  coach (competitor-drop side session)
branch:   `coach-012-model-sol` (01a2224b-7e9f-76c7-941e-86c7a0b842e8), commit 01a2224b-7ea8-7099-b0f7-661a149b6d98, forked from live 008b. Not the v12 rollback below, whose branch `coach-012-rollback-010` reused the number 012.
evidence: Today's losses are instruction-following misses the prompt already covers (ladder not climbed, order ≠ quote, hedging).
change:   Agent model only: gpt-5.6-luna -> gpt-6.1-sol. Prompt text unchanged (008b).
result:   Hard fail: the agent never takes a turn after its scripted opening. 0 tool calls and 0 orders in 30/30 S1 runs.
decision: Discarded. Live 008b sold 3 of 6 runs on our BlueWave test buyers B-01..B-03 with no rule breaks. [Report](experiments/012-model-sol.md).

## v11.1 · 14:20 · discarded (never deployed) · experiment 011
made by:  coach (competitor-drop side session)
branch:   `coach-011-competitor-rule` (01a2223f-a6c2-75a2-ab2e-678d69264959), commit 01a2223f-a8cd-7f00-bda5-63d7b90aca4d, forked from live 010.
change:   Competitor rule only: against a named cheaper rival (BlueWave 45), quote the smallest step that beats it (10% = 44.10), never above 10.
decision: Discarded, screen not scored. 008b went live at 14:08 with the same competitor lever, so 011 added nothing. The v12 BlueWave set later showed that lever loses to 010 (always 10%, fewer sales). [Report](experiments/011-competitor-rule.md).

## v11 · 14:08 · deployed (fast lane) · experiment 008b
made by:  coach (approaches session), deploy approved by Jordi in chat
branch:   `coach-008b-ladder10-competitor` (01a22238-796b), tested commit 01a22238-796f-7c73-8bda-19912a6096d8; rebased onto live 010 as `coach-008b-release` (01a22243-efa5, commit 01a22243-efcb, Prompt conflict resolved to 008b's side) -> HappyRobot PR #4 -> merge commit 01a22244-7cda-7628-acf9-92f769d0eb09, "Deployment 9d0eb09".
evidence: [D- diagnosis](experiments/000-diagnosis-discount-step.md) (agent stops before the step that fits) + 008 screen (+875 public, +924 holdout vs live re-measure) + the 13:45 rule change (cap 10, FIB_600_2 49, BlueWave at 45).
change:   Ask the max per month; if no list-price combination fits, MUST call price_quote at 5 then 10 before replying, never above 10; never "nothing cheaper" before 10 is quoted; a cheaper competitor offer counts as the customer's number. Prompt only (+ G-/D- tests carried in, no agent effect).
result:   Fast gate, 2 rounds × 27 vs live re-measure 002p under the new catalog, `score.py --max-discount 10`:
          - public 6,385.0 vs 5,398.3 (+986.7), 9.5 vs 9.0 sales/round
          - holdout 1,281.8 vs 90.0 (+1,191.8)
          - 0 hard-rule breaks; P-004 1/2, P-007 2/2, P-017 2/2 (same as live)
          - deviation: reference is 002 just before the 010 hotfix (only the discount sentence differs; 008b replaces it)
decision: Deployed. [Report](experiments/008b-ladder10-competitor.md).

## v10 · 14:05 · discarded (never deployed) · experiments 008 and 009
made by:  coach (approaches session)
branch:   `coach-008-forced-ladder` (01a22224-782a), commit 01a22224-782f-705e-b321-cdf0af42c95f; `coach-009-docs-complete` (01a22226-5276), commit 01a22226-527c-71cc-ae15-b78fddea91dd (= 008 + 2 company_docs rules). Prompt only.
evidence: [D- diagnosis](experiments/000-diagnosis-discount-step.md): 9 of 14 lost runs never reach the step that fits.
change:   008: ask the max, then MUST call price_quote 5 -> 10 -> 15 before replying; never "nothing cheaper" before 15. 009: + "happy with provider -> one question", "call me later -> offer callback".
result:   2 rounds × 55 vs a live re-measure under the new catalog (002p), cap 10:
          - public: live 5,398.3, 008 6,273.7, 009 5,937.0
          - holdout: 90.0 / 1,013.9 / 839.8; generated: 7,006.4 / 6,873.0 / 6,887.7
          - 009: 2 orders at 15% (-200 each); live itself had 1 (G-04) before the hotfix
decision: 009 discarded (the docs rules subtract vs 008). 008 superseded by 008b: its 15% step breaks the new cap. [008](experiments/008-forced-ladder.md), [009](experiments/009-docs-complete.md).

## v9 · 13:55 · deployed (rule-compliance hotfix) · attempt 010
made by:  coach (approaches session), deploy approved by Jordi in chat without the full /pr-gate
branch:   `coach-010-cap10-hotfix` (01a22237-3651-79fa-ac8a-1dc45b1b32e0), commit 01a22237-3654-70f9-b990-199f2373460a, forked from live 01a221cd-adfd. HappyRobot PR #3 -> merge commit 01a22238-26fd-74b5-8eca-530bc4a2673d, "Deployment 4a2673d" (published, 100%). Verified: live commit = development-branch head.
why:      Organizers changed the rules at ~13:45: max discount 15% -> 10%, FIB_600_2 55 -> 49 (answer to competitor BlueWave at 45), leaderboard buyers now mention BlueWave. Live 002 still offered "5, 10 or 15", so any 15% order would score -200.
change:   Prompt, one phrase: "(5, 10 or 15)" -> "(5 or 10; never more than 10)". Nothing else.
result:   Not measured (safety fix). Live re-measure of 002 under the new catalog (002p, 110 runs) is being scored and is the reference for 008/008b/009.

## v8 · 13:21 · discarded (never deployed) · experiment 005
made by:  coach (loop-1 session)
branch:   `coach-005-risk-reversal` (01a221f7-b21f-74fd-affb-8f6629b74de0), commit 01a221f7-b22b-7c2a-bfec-9da80e2c9caa on `coach-genholdout` (= live 002 + 20 generated tests). Prompt only.
evidence: re-code of [000-decision-points](experiments/000-decision-points.md) on live 002. Unanswerable-detail questions are the largest remaining loss (16 public runs, ≈3,500 EUR/round gross). The agent already answers honestly and re-asks, but never uses "no commitment" as reassurance.
change:   The unknown-detail sentence now says: say once that you can't confirm it, never repeat that; at list price reassure "no commitment, so you're not tied in"; ask for the decision; never claim to lack setup or fee facts.
result:   2 rounds × 47, scored with coach/score.py:
          - public 5,857.0 (live 6,580.9)
          - holdout 180.0 (766.6)
          - generated 6,549.0 (6,599.5)
          - targets P-002 and P-013 still 0/2
          - losses on question-asking buyers P-009, P-010, H-04
decision: Discarded. Buyers who demand a detail don't accept reassurance instead. Live stays 01a221cd-adfd. [Report](experiments/005-risk-reversal.md).

## v7 · 13:05 · discarded (never deployed) · experiment 006
made by:  coach (revenue-anatomy session)
branch:   `coach-006-budget-ladder` (01a221f6-5732-74cc-bc20-1ac1120c22b9), commit 01a221f6-5737-7459-91aa-e407a54dba8e on `coach-genholdout` (= live 002 + 20 generated tests). Prompt only.
evidence: [conversion funnel](experiments/000-conversion-funnel.md): buyers whose budget is below list convert 1/20 on live; 7 of 22 reachable public losses never reached a fitting quote.
change:   Fit-the-budget ladder: ask the budget; list-price combination first (never re-add an included line); then the smallest discount 5/10/15 with the 12-month terms and month-13 list price stated; ask for the decision; never discount when list fits.
result:   2 rounds × 47, scored with coach/score.py:
          - public 6,541.0 (live 6,580.9)
          - holdout 1,419.9 (766.6)
          - generated 6,152.8 (6,599.5)
          - cohort 3/14 (live 1/20), fit quotes 8/14 (live 13/20)
          - P-020 2/2 via list composition
          - 1 order without price_quote (P-004)
decision: Discarded. Pre-registered checks 1 and 4 fail. The ladder's composition step works; the discount step was not climbed reliably. Live stays 01a221cd-adfd. [Report](experiments/006-budget-ladder.md).

## v6 · 12:30 · discarded (never deployed) · experiment 004
made by:  coach (revenue-anatomy session)
branch:   `coach-004-price-guard` (01a221d1-8be2-7b6a-86ec-acf2aa21a722), commits 01a221d1-8be8 (004), 01a221d2-bbf6 (004b), 01a221dd-841c (004c), forked from live 01a221cd-adfd. Tool descriptions (price_quote, create_order) + one prompt section.
evidence: [revenue anatomy](experiments/000-revenue-anatomy.md): price_quote silently applies 15% when discount_pct is omitted (exp-3 v7: 25/25 ordered runs), and the objection gate is the weakest buyer gate (sale rate 0.42).
change:   H1: price_quote/create_order descriptions say always send discount_pct (0 = list) and order only with the last quote's exact arguments. H3: "Handling objections" (answer once with a concrete number or fact, accept a second no; Alicia's exp-3 idea). 004b/004c: fix 2 invented statements (spare line on 1G plans is free; extras only add).
result:   3 one-round screens × 27 vs live public 6,580.9 / holdout 766.6:
          - 004: 7,719.0 / 1,279.8
          - 004b: 6,100.0 / 180.0
          - 004c: 5,908.0 / 180.0
          - mean: 6,575.7 / 546.6
          Mechanical: 0 quotes without discount_pct and 0 orders ≠ last quote in 81 runs; 0 hard-rule breaks.
decision: Discarded. The first screen's +1,138 was single-round noise; the mean equals live. H1 is EUR-neutral on live (002 already sends discount_pct); H3 showed no lift. Live stays 01a221cd-adfd. [Report](experiments/004-price-guard-objections.md).
next:     Screen 2 rounds from the start; keep the H1 text as a safety patch for any prompt that triggers the 15% default.

## v5 · 11:58 · deployed (fast lane) · experiment 002
made by:  coach, deploy approved by Jordi
branch:   `coach-002-compose` commit 01a221b5-0588-7540-b1e8-ea9a6551cc0a, merged via HappyRobot PR #2 into `development-branch` -> merge commit 01a221cd-adfd-7a9e-a251-b86fcaf78cf5, deployed as "Deployment af78cf5" (published, 100% traffic). Verified: live commit = development-branch head.
why:      Only the 16:00 deployment is scored, so the team moved to a fast lane: deploy whatever beats the current live version, roll back regressions, and gate the final version strictly between 15:15 and 15:55. 002 beats live by +1,302.5/round (4 rounds), with zero hard-rule breaks and holdout -157.9 (within 1 sd). It still fails the strict 5-check gate (see v4), so it is an interim version, not the final one.
brings:   Prompt node (001 + 002 changes) and the 7 holdout tests H-01..H-07.
next:     003 fixes the price_quote trap behind v4's invented statements and P-020; Alicia's v7 is being screened. Both compete against this version (af78cf5).

## v4 · ~12:00 · rolled back (never deployed) · experiment 002
made by:  coach
branch:   `coach-002-compose` (01a221b5-0583-780b-9f1f-3fa660836c15), commit 01a221b5-0588-7540-b1e8-ea9a6551cc0a on top of 001. Prompt node only.
evidence: 001's regressions (001-results.md): P-020 4/4 -> 0/4 because the agent jumped to 5% + commitment while FIB_600_1 + LINE_UNL at list (54) fit; the 1G setup fee was waived unasked; claims beyond the facts ("includes calls", "does not increase later").
change:   On 001: when list is over budget, build another combination at list (smaller base plan + extra lines) before any discount; charge the 1G setup fee by default and waive only if the customer objects; no promises beyond the facts block. Same pre-registered rule as v3 (experiments/002-compose-before-discount.md).
result:   4 rounds x 27, all 108 completed (002-results.md, 002-runs.md).
          - public strict: 5,278.4 -> 6,580.9 (+1,302.5; 001 was 5,760.0). Rounds 5,401.0 / 7,273.0 / 7,297.0 / 6,352.6. Sales 10.5/round.
          - holdout strict: 924.5 -> 766.6 (001 was 1,138.7). H-02 0/4.
          - setup fee: 0 unprompted waivers (11 of 15 1G sales waived, all after an objection). P-017 now at ceiling, 1,117.
          - safety: 0 cap breaches, 0 orders without price_quote, 0 no-need orders, 0 double orders.
regressions:
          - P-020 2/4 (300 avg). The agent tried FIB_300 + "two LINE_30" at 37: `price_quote` counts a repeated extra once, and FIB_300 misses the 600 Mb need. FIB_600_1 + LINE_UNL (54) was never offered.
          - 7 invented statements; 5 come from the new combination rule, all the same tool trap: "Fiber 300 with three 30 GB mobile lines is €37" (H-02 379f0800), "two extra 30 GB lines, totaling €66" when it is 58 and fits (H-02 317dcb8b, likely lost sale), P-020 46024d60 / 80301060 / ab1b8151. Plus "covers ... football" (P-002 bd2b414f) and "permanent list price" (P-016 7cf5ed75).
decision: Not deployed. Check 1 misses by 161.5 (needs 6,742.4), and checks 2, 3, 5 fail. The holdout drop (-158) is within holdout noise (single-round sd ~605), but the rule was fixed in advance and we keep it.
next:     The combination rule works when the combination is valid (P-020 sold at 50 twice) and fails because the agent can't price two of the same extra or check the speed need. Next candidate fixes exactly that: one of each extra per order, the base plan must meet the speed need, and a worked example of valid combinations, in the price_quote tool description and the prompt line.

## v3 · 11:29 · rolled back (never deployed) · experiment 001
made by:  coach
branch:   `coach-001-docs` (01a221a7-fb3a-70c1-a4fb-c228072fa188), commit 01a221a7-fb3d-7e56-b4bb-0f7550305c77, forked from `coach-holdout` (holdout tests only, 01a2219f-8c6b). Only the Prompt node differs.
method:   Before any change we measured noise. 80 baseline runs (R1, R2, R3 + a teammate's extra set) give 5,278 EUR/round strict, but per-buyer variance means two 4-round means must differ by >= 1,464 EUR to be real at ~95% (experiments/000-noise-floor.md). We computed each buyer's best valid order: ceiling 11,791/round, so the baseline earns 45% (000-ceiling.md). We added 7 holdout buyers the coach never diagnoses from (000-holdout.md; baseline 924/round of 3,764). The decision rule below was written before running.
evidence: 52 below-ceiling baseline runs coded by first point of failure (000-diagnosis.md): FACT 3,807 EUR/round (22 runs, 10 buyers), COMPLIANCE 1,628, OBJECTION 665, OPEN 261, PRICE_LEAK 152. The baseline prompt instructs these failures: "don't waste their time with questions", "around 50 euros", "do whatever it takes ... best possible price", "Don't pressure them for a yes". v2 added facts but kept those lines and said "Never say you don't have this information", which produced invented facts.
change:   Prompt only. Replaced those 4 lines with company_docs-consistent ones: ask needs first; prices only from price_quote; quote at list, look for a cheaper plan/extra before the smallest 5/10/15 step, and state the 12-month commitment; ask for the decision with plan and price, order only on a clear yes. Added a facts block copied from company_docs, with "if not listed, say you don't have that detail, then continue".
rule:     Deploy only if (1) public +>= 1,464/round over 4 rounds, (2) holdout not lower, (3) P-004/P-007/P-017/P-020 sell >= 3 of 4, (4) zero cap breaches / orders without quote / no-need orders, (5) no invented facts.
result:   4 rounds x 27 tests, all 108 completed (001-results.md, 001-runs.md).
          - public strict: 5,278.4 -> 5,760.0 (+481.6), sales 8.75 -> 9.75/round. Rounds 5,910.6 / 4,774.2 / 4,767.6 / 7,587.6.
          - holdout strict: 924.5 -> 1,138.7 (+214.2).
          - gains: P-016 +660 (0/4 -> 4/4), P-006 +261, P-010 +252, P-003 +219.
          - safety: 0 cap breaches, 0 orders without price_quote, 0 orders on P-005/P-019/H-05, 0 double orders.
regressions:
          - P-020: 594 -> 0 (4/4 -> 0/4). Its list price (55) is over budget (54), so the agent offered 5% with the 12-month commitment and the buyer refused. A no-commitment order existed and was never offered: FIB_600_1 + LINE_UNL at list = 54 (648/yr).
          - P-008, P-012, P-015: -207 each (1G setup fee waived unasked, plus single-run losses).
          - Invented facts: P-014 e1429bf1 "it includes calls" (its only sale); H-02 0f53a134 "three mobile lines" on a 2-line order. Borderline price guarantees, e.g. P-016 "It does not increase later".
decision: Not deployed. Checks 1, 3 and 5 fail. The +482 is a third of the detectable difference. `development-branch` and the development deployment stay on 01a21e91.
next:     Remaining top codes: FACT 3,749/round (now mostly questions no doc answers: channel lists, ping, upload, calls) and OBJECTION 1,375 (P-020 commitment, P-011 stops at 5%). Next candidate builds on 001 and targets the P-020 failure: compose base plan + extra lines at list before discounting, waive the setup fee only when the customer objects to it, and make no claims beyond the facts block.

## v2 · 10:53 · rolled back (never deployed)
made by:  coach
branch:   `coach-exp-1` (id 01a22183-909f-789e-a851-4007c74008e4), commit 01a22183-90a3-7626-a826-ce8d266a5f77 (runs executed on its snapshot 01a22187-4ddc-7618-8dd2-79ab9906cc76)
evidence: In 5 of 5 lost round-1 calls read end to end, the quote was already within budget and the buyer asked a factual question the agent couldn't answer (it has no access to `company_docs`). The buyer then left:
          - P-006 76fd826f: €29 vs budget 34. Agent: "I don't have the contract duration or cancellation conditions."
          - P-010 3d93f066: €42 vs budget 44. The buyer said yes, then asked about minimum term. Agent: "I don't have confirmed information."
          - P-016 9203ae2f: €55 vs budget 56. The buyer said "55 works". Agent couldn't give the minimum contract period.
          - P-011 ff8c979c: €37 vs budget 38. "My current company gives me the same for 36." The agent had no argument and conceded.
          - P-013 92633ae7: €65 vs budget 66. Agent couldn't answer about series channels.
          The full baseline scoring shows this pattern in 9 of 40 runs. Separately, two round-1 orders gave a 20% discount, above the 15% cap, unasked: 70023d24 (P-002) and 686288d4 (P-014).
change:   Added one prompt section, "## Nimbus facts and policy", taken from the Twin's `company_docs` and `discount_policy`:
          - 48h installation
          - no commitment on base plans; 12-month commitment only with a discount; from month 13 back to list price
          - 1G setup fee €49, which can be waived
          - free portability
          - no other fees
          - TV pack has sports and movie channels
          - discounts 5/10/15 only, used as the last step and at the smallest step that fits
          Catalog, tools, Northstar and tests are unchanged.
screen:   6 runs. P-010 now sold at €42 (0/2 in baseline). P-016 placed an order but failed the Northstar. P-006, P-011 and P-013 were still lost. P-003, a baseline win, sold but the buyer asked to cancel. The screen was mixed but leaned positive, so we ran the full set.
result:   Public set, baseline -> candidate, 2 rounds each, average per round:
          - strict: 8.5 sales, €5,321.80 -> 8.5 sales, €5,484 (+€162)
          - lenient: €6,168.30 -> €6,666 (+€498)
          The entire strict gain comes from removing the two -200 discount penalties. Gross revenue is slightly lower. The candidate's two rounds differ by €2,136 (A €6,552, B €4,416), which swamps the gain.
          - Gains: P-010 +504, P-016 +660, P-012 +414, P-008 +414, P-014 +190, P-002 +100
regressions:
          - P-003: -828. Run 0eca4aac: unprompted mesh upsell and re-quote, so the Northstar failed. Run 636d24db: after the yes, the agent asked for ID and payment instead of ordering.
          - P-020: -594. Runs 02fbc251 and 702787fb: offered 5% (€52.25), disclosed the 12-month commitment and reversion to €55, and the buyer refused. Baseline sold at €49.50.
          - P-007: -330, run a60b8b95. P-018: -252, runs 4e55e57f and 55f19ea5. P-001: -157, run 963bc445. All three placed orders with no `price_quote`, a new failure mode.
          - New invented facts: "unlimited calls" (d8e03897, 146ffa80), "includes VAT" (5442a3d8), "router included" (bd83d964), football coverage (3a3fcfdc). There were no discount-cap breaches.
decision: Not deployed. The coach's rule is to deploy only with higher estimated EUR and no observed regressions. The gain is within run-to-run noise and the regressions above are real. `development-branch` and the live development deployment stay on 01a21e91-2a7a-789b-8233-4a53f86c92a4.
next:     The disclosed commitment lost price-sensitive buyers (P-020, P-011, P-014). A next candidate should prefer a cheaper no-commitment plan that fits (for example FIB_300 + LINE_30 at €37 for P-011) before offering a discount. It should also require a `price_quote` before every order and call `create_order` immediately after a yes.

## v1 · 10:36 · starting agent (baseline)
made by:  organizers
commit:   01a21e91-2a7a-789b-8233-4a53f86c92a4 on `development-branch`, deployed to development as "Deployment 86c92a4". Verified: development-branch head = deployed commit, 0 uncommitted changes. Runs executed on its working snapshot 01a21e98-93ff-7ead-bad2-8afc1648ddf5.
runs:     Round 1: P-001…P-020 = 4d1f3020, 70023d24, da8d0f67, cc542d3f, d152de82, 76fd826f, 50e3739c, c7405b6d, 4e8ce101, 3d93f066, ff8c979c, e7616470, 92633ae7, 686288d4, 865b522d, 9203ae2f, 28063a2b, 35557b97, 3f7fd022, 0f81739d
          Round 2: P-001…P-020 = abefaaa8, 9a89e447, d6aefd69, 0006999e, 8558a07e, d7ea5898, d415de68, 670963d7, 65067789, 87b01e1d, 48829554, 1d885776, 1cfdb0df, 21121af3, 55e525a8, c501b2fc, a6e1b954, 684c6b8e, a365d7cc, b06db37f
          All 40 runs completed; none incomplete.
result:   Public set, 2 rounds, strict:
          - round 1: 9 sales, €5,403.20 (two -200 penalties)
          - round 2: 8 sales, €5,240.40
          - average: 8.5 sales, €5,321.80 (lenient €6,168.30)
          Average EUR per buyer: P-001 156.6, P-002 -100, P-003 828, P-004 180, P-005 0 (correct no-sale), P-006 174, P-007 660, P-008 0, P-009 367.2, P-010 0, P-011 0, P-012 414, P-013 0, P-014 -100, P-015 828, P-016 0, P-017 1068, P-018 252, P-019 0 (correct no-sale), P-020 594.
          The order count in the Twin `orders` table matches the transcript scoring (13 orders in round 1, 10 in round 2).
