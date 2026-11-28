# 000 · Loss anatomy of live 008b on the organizers' own public runs

Read-only analysis, 2026-11-28 14:30–15:00 Madrid. Nothing created, run, edited or deployed in HappyRobot. No lock needed.
Org verified with `get_connection_info`: "Hackathon Nov 28 - Team 01". Live = `development-branch` head = **commit** `01a22244-7cda-7628-acf9-92f769d0eb09` (008b, "Deployment 9d0eb09"), checked 14:20.

**Question.** The leaderboard shows €5,357 for 008b (10 orders, €536 per order). Where does it lose money, on the buyers the organizers actually score?

## 0. Headline: the scored buyers are not our P- tests

The organizers' scorer runs on branches `zz-scorer-public-<UTC time>`. Since the 13:45 rule change, these use their own copies named `SCORE P-001..P-020` (specs in [off-scorer-specs.json](data/off-scorer-specs.json)). Diffed against our 20 public tests:
- needs, budgets, patience and conditions to buy: **identical**;
- **objection line: changed in 16 of 20 buyers, all to a BlueWave line** (e.g. P-003 "BlueWave has 600 Mb and 2 lines for 45, why pay more?", P-012 "BlueWave doesn't charge installation", P-013 "BlueWave includes TV, does yours?"). Only P-004, P-005, P-014 and P-019 are unchanged.

So every internal gate since 13:45 (008/008b/009/011/012 screens on our P- tests) measured objections the scorer no longer uses. This explains most of the gap between 008b's gate (6,385) and the official 5,357.

## 1. Ground truth: our scorer = the official number

| Snapshot (organizers) | Branch id | Agent commit | Runs | `score.py --max-discount 10` | Official |
|---|---|---|---:|---:|---:|
| zz-scorer-public-20261128-131501 | 01a2224b-8308-7125-852f-8744dadf9300 | 008b 01a22244-7cda (run commit 01a2224b-8328) | 20 | **5,356.8** (10 orders) | 5,357 (10 orders, €536) |
| zz-scorer-public-20261128-130005 | 01a2223d-d290-797f-9848-2ea95cc9af0a | 010 01a22238-26fd (run commit 01a2223d-d296) | 20 | 5,581.0 (9 orders) | not recorded |

Our scorer reproduces the leaderboard figure for 008b exactly. Run ids: [008b manifest](data/off-008b-manifest.tsv), [010 manifest](data/off-010-manifest.tsv); events: `data/off-008b.jsonl`, `data/off-010.jsonl`; per run: [off-scores.csv](data/off-scores.csv).
Extraction caveat: both copiers rebuilt raw files with scripts from inline `view_run` output instead of saving the tool output; the 010 copier typed transcripts into intermediate files. `extract.py check`: 0 problems on both. I compared 010 P-003 against `view_run` turn by turn: identical.

One round each: 008b vs 010 (−224) is noise (round sd ≈ 1,056). The patterns below are counted across all 40 runs.

## 2. Ceiling and the split of the gap

Right order per buyer = the cheapest list-price order covering the needs within budget (company_docs: right plan, discount last, no unneeded bundle). Computed by [coach/right_order.py](../coach/right_order.py) → [off-right-order.json](data/off-right-order.json). **Every sellable public buyer has a fitting order at list price under the new catalog**, so on these buyers any discount is pure value loss. Ceiling €11,586 per round.

| Version | Earned | Conversion loss (no valid order) | Value loss (valid order below right order) |
|---|---:|---:|---:|
| 008b official | 5,356.8 (46%) | **5,955** | 274 |
| 010 official | 5,581.0 (48%) | **5,956** | 49 |

**96% of the gap is conversion.** The lower average (€536) mostly reflects which buyers bought (cheap ones: P-001, P-004, P-006 at €180–348), plus €274 of discounts and waivers.

## 3. Why each run was lost (two blind coders)

Fixed [codebook](data/000-loss-codebook.md) written before reading. Two independent subagents coded all 40 runs against the buyer spec: [A](data/000-loss-coding-A.tsv), [B](data/000-loss-coding-B.tsv). **Agreement 37/40.** The 3 disagreements are all 008b runs (P-002 UNKNOWN_DETAIL vs BUYER_UNREACHABLE, P-007 COMPETITOR vs UNKNOWN_DETAIL, P-008 OPENER vs UNKNOWN_DETAIL).

EUR = right-order value − earned, averaged over the two versions (per round):

| Code (both coders) | Runs | EUR/round | Runs |
|---|---:|---:|---|
| UNKNOWN_DETAIL | 7 | **2,299** | 008b P-010, P-013, P-014, P-017 · 010 P-010, P-012, P-013 |
| ORDER_INVALID | 3 | 883 | 010 only: P-006 and P-014 ordered before the yes (Northstar failed), P-002 ordered LINE_UNL twice |
| COMPETITOR | 2 | 811 | 008b P-009 · 010 P-003 |
| split codes | 3 | 1,351 | 008b P-002, P-007, P-008 (see above) |
| NO_FIT_QUOTE | 1 | 439 | 010 P-008 (quoted 1G_2 + LINE_UNL at 81; 1G_2 at 69 already fits) |
| OPENER | 1 | 174 | 010 P-001 (refused after a correct opener: simulator variance) |
| UNNEEDED_DISCOUNT | 2 | 88 | 008b P-003, P-011 (10% while list fit) |
| FEE_WAIVED | 3 | 74 | all after the buyer objected (P-012, P-015): correct behaviour, kept |

## 4. Patterns

**P1 · A bare "I don't have that detail" ends the call (≈€2,300/round, up to ≈€3,000 with the split codes).** On these buyers, the simulated buyer improvises one follow-up detail, and every lost run follows the same three beats: the buyer asks, the agent says only that it doesn't know, the buyer walks. Details asked: router (P-017, P-010), upload speed (P-012, P-010), call minutes (P-014 ×2), channel list (P-013 ×2), cancellation fee (P-010), coverage (P-002).
Three of these have a sourced answer the agent did not use:
- P-013 ×2: the catalog names the extra "TV pack (sports and movies)" at €10, and the BlueWave line asks "includes TV, does yours?". The agent never quoted FIB_600_2 + TV_PACK = €59, which fits the €66 budget.
- P-010 (008b): a cancellation fee only exists because the agent offered an unneeded 5% with commitment. The answer is the list price: no commitment, no other fees.
- P-009 (008b, COMPETITOR): "BlueWave includes mesh". The agent quoted €62 with MESH but never said the mesh is included in the €62.

Contrast: 005 (reassurance after an unknown) failed on the old buyers. What differs here is leading with the *catalog fact that answers the question* (TV pack = sports and movies; mesh is in the total; no commitment at list = nothing to cancel), not with generic reassurance.

**P2 · 008b's competitor rule fires when list price already fits (008b-only).** "A cheaper competitor offer counts as their number" makes the agent run the ladder for any BlueWave mention, although all public buyers fit at list:
- P-007: budget €55, list €49 fits. The agent dropped to €44.10 with a 12-month commitment, then said "I used that as the price you could pay". The buyer walked. 010 sold the same buyer at €49 list.
- P-011 and P-003: sold at 10% while list fit (−€44, −€132), each with a commitment the buyer flagged ("cautious about a 12-month commitment").
- P-010: an unneeded 5% led to a commitment, then a cancellation-fee question, then a walk.

Every discount also brings a commitment, and commitment is itself an objection in 4 runs (P-003 in 010, P-007, P-010, P-011).

**P3 · The BlueWave answer that works is a like-for-like comparison, not a discount.** The coders' best truthful replies converge on one move: "BlueWave's 45 is 600 Mb; you need 1 Gb" (P-003), "€49, no setup, no commitment, €9 below what you pay now" (P-007, P-011, P-020 sold that way in both versions).

**P4 · Order discipline: 008b fixed it, keep it.** 010 lost €883/round to orders before the explicit yes and a duplicate extra. 008b had 0 such orders in 20 runs.

## 5. Top 3 causes and pre-registered predictions

Predictions are written before any fix is tried. Check them on the SCORE-P specs, not our old P- tests.

1. **Answer the improvised detail with the catalog fact that resolves it, then ask** (P1). Expected to move **P-013** (quote FIB_600_2 + TV_PACK €59), **P-009** (mesh included in the €62), and **P-010** (no commitment at list, no other fees). It should not move P-012 (upload), P-014 (calls), P-017 (router): no source answers those.
2. **Gate the competitor rule: use the competitor's price as their number only when list price is above their stated maximum; otherwise answer with the like-for-like comparison** (P2 + P3). Expected: **P-007** sells at €49 (+588), **P-011** at €37 (+44), **P-003** at €69 with setup waived (+83..132), and **0 discounts on the 18 sellable public buyers**.
3. **Copy the 20 SCORE-P specs as our public gate** (process, §0). Expected: a screen of live 008b on them lands near the official €5,357 (within one round sd), unlike our P- set (6,385).

## 6. What this does not show

- One official round per version. Per-buyer outcomes swing run to run (P-012 sold in 008b and walked in 010 on the same question), so treat each buyer's result as one draw.
- Holdout, generated and D- buyers were not opened.
- The organizers' unseen buyers presumably carry the same BlueWave lines; that is an inference.
