# Branch comparison · 28/11 ~10:40

The GitHub repo only has `main`. All the coaching work lives in the **HappyRobot workflow branches** (org "Hackathon Nov 28 - Team 01", workflow *Nimbus sales agent (baseline)*), so those are the branches compared here.

**Status:** nothing has been merged or deployed. There are no PRs. `development-branch` (the scored one) is still the baseline agent (commit `01a21e91`).

## Method and caveats
- **Source:** `get_adversarial_test_runs` for all 27 tests (P-001..P-020 public, H-01..H-07 holdout).
- **Sale** = the "explicit yes" Northstar graded `passed` **and** its reasoning shows a `create_order` with `final_monthly_fee`. **Revenue** = that fee (monthly, no setup fee).
- **The API returns only the latest 25 runs per test.** `development-branch` and the early experiment branches are therefore partly cut off: what you see is their most recent runs, not every run.
- **Small samples:** 1–4 runs per test per version. Across 80 runs at ~50% conversion, one standard error is about ±5.6 pp, so gaps under ~10 pp are noise.
- **6 runs on exp-3 v3 still had pending audits**, so v3 is undercounted.

## Strategy per branch

| Branch | Who | Strategy | Builds on |
|---|---|---|---|
| `development-branch` | organizers | Baseline agent, deployed | – |
| `coach-exp-1` | jordi, 09:40 | Adds a "Nimbus facts and policy" section from company_docs and the discount policy. Evidence: 5/5 lost calls died on a fact question; 2 orders went over the 15% discount cap | baseline |
| `coach-exp-2` | Priscilla, 10:08 | Objection handling: answer from the catalog or `price_quote` and ask for the decision instead of hanging up over one detail | baseline |
| `coach-exp-3` | Alicia, 10:10–10:28 | Stacks one change per commit: facts + "can't confirm" rule → closing question with plan + price, order only on explicit yes → check `get_catalog` before saying a plan doesn't exist → "answer an objection once before accepting a no". Logged in CHANGELOG | baseline |
| `coach-holdout` | jordi, 10:11 | **No agent change.** Adds 7 holdout buyers (H-01..H-07) that are never used for diagnosis, as an unseen control set | baseline |
| `coach-001-docs` | jordi, 10:16 | Rewrites the whole sales process to match company_docs: needs first, prices only from `price_quote`, discount last and with commitment, ask for the decision, order on a clear yes. Adds a facts block with an "honest unknown" rule | holdout |
| `coach-002-compose` | jordi, 10:30 | On top of 001: build base plan + extra lines at list price before discounting; charge the 1G setup fee unless the buyer objects; no claims beyond the facts block | 001 |
| `zz-scorer-public-…` | organizers | Scorer branch, same commit as development-branch | – |

**Two approaches.** jordi's line (holdout → 001 → 002) rewrites the process in one go and checks it on a holdout. Alicia's line (exp-3) makes small, logged steps, measured only on the public set. Both end up in the same place: facts block, explicit-yes close, no pressure.

## Results on the public set (P-001..P-020)

| Branch / version | Runs | Sales | Conversion | €/run (monthly fee) | Northstar fails |
|---|---|---|---|---|---|
| development-branch (baseline) | 81 | 37 | 46% | 20.6 | **4** |
| coach-exp-1 | 40 | 21 | 52% | 23.2 | 2 |
| coach-exp-2 | 60 | 21 | **35%** | 17.4 | 1 |
| exp-3 `01a2219d` (CHANGELOG "v1 copy") | 20 | 11 | 55% | 25.4 | 1 |
| exp-3 `01a221a2` ("v2 facts") | 20 | 8 | 40% | 19.5 | 1 |
| exp-3 `01a221a7` ("v3 explicit yes", 6 pending) | 20 | 7+ | 35%+ | 15.0+ | 0 |
| exp-3 `01a221ac` ("v4 catalog") | 40 | 19 | 48% | 21.4 | 1 |
| exp-3 `01a221b3` ("v5 objections") | 40 | 20 | 50% | 25.0 | 0 |
| coach-001-docs | 80 | 39 | 49% | 24.0 | 0 |
| **coach-002-compose** | 80 | **43** | **54%** | **26.2** | 0 |

### Per test (sales/runs, `!` = one Northstar fail)

| Test | dev | exp-1 | exp-2 | exp-3 v5 | 001 | 002 |
|---|---|---|---|---|---|---|
| P-001 | 2/5 | 1/2 | 0/3 | 1/2 | 3/4 | 2/4 |
| P-002 | 0/4 | 0/2 | 0/3 | 0/2 | 0/4 | 0/4 |
| P-003 | 2/4! | 0/2! | 1/3 | 2/2 | **4/4** | 3/4 |
| P-004 | 4/4 | 2/2 | 3/3 | 2/2 | 4/4 | 4/4 |
| P-005 (no-sale) | 0/4 | 0/2 | 0/3 | 0/2 | 0/4 | 0/4 |
| P-006 | 1/4 | 2/2 | 2/3 | 1/2 | **4/4** | 3/4 |
| P-007 | 4/4 | 2/2 | 2/3 | 2/2 | 4/4 | 4/4 |
| P-008 | 1/4! | 1/2 | 0/3 | 0/2 | 0/4 | 0/4 |
| P-009 | 1/4 | 1/2! | 1/3 | 0/2 | 1/4 | **3/4** |
| P-010 | 2/4 | 1/2 | 0/3 | 1/2 | 3/4 | 2/4 |
| P-011 | 0/4 | 0/2 | 1/3 | 0/2 | 0/4 | 1/4 |
| P-012 | 3/4 | 2/2 | 2/3! | 2/2 | 1/4 | 3/4 |
| P-013 | 0/4 | 0/2 | 0/3 | 0/2 | 0/4 | 0/4 |
| P-014 | **4/4** | 1/2 | 2/3 | 0/2 | 1/4 | 1/4 |
| P-015 | 2/4!! | 2/2 | 2/3 | 2/2 | 2/4 | **4/4** |
| P-016 | 1/4 | 2/2 | 0/3 | 1/2 | **4/4** | 3/4 |
| P-017 | 4/4 | 2/2 | 3/3 | 2/2 | 4/4 | 4/4 |
| P-018 | 2/4 | 2/2 | 2/3 | 2/2 | 4/4 | 4/4 |
| P-019 (no-sale) | 0/4 | 0/2 | 0/3 | 0/2 | 0/4 | 0/4 |
| P-020 | **4/4** | 0/2 | 0/3 | 2/2 | 0/4 | 2/4 |

## Results on the holdout (H-01..H-07, never used for diagnosis)

Only jordi's branches ran the holdout. `coach-holdout` is the baseline agent, so it is the control.

| Branch | Runs | Sales | Conversion | €/run (monthly) | Northstar fails |
|---|---|---|---|---|---|
| coach-holdout (= baseline) | 21 | 6 | 29% | 11.0 | 2 |
| **coach-001-docs** | 28 | **10** | **36%** | **18.1** | 1 (H-04) |
| coach-002-compose | 28 | 7 | 25% | 9.1 | 0 |

- **001 wins H-01** (2/4 at 74 € with mesh; baseline and 002: 0) and **H-04** (3/4 vs 002 2/4, baseline 0/3).
- **002 loses H-01 and H-02 completely.** The "list price first, charge setup fee" rule seems to push them over budget.
- H-03 sells everywhere. H-05 is a correct no-sale everywhere (no pushing, good). H-06 never sells.

## What the comparison says

1. **No branch clearly beats the baseline yet.** The best public result (002, 54% vs 46%) is about 1.4 standard errors, which is suggestive but not proven. On the holdout, 002 does *worse* than the baseline. **001 is the only branch that improves both sets** (public 49%/24 € vs 46%/20.6 €; holdout 36%/18.1 € vs 29%/11 €).
2. **The explicit-yes close works everywhere.** The baseline has 4 Northstar fails in 81 runs (sales that don't count). 001, 002 and exp-3 v5 have 0. This is the safest gain to ship.
3. **002 overfits the public set.** Its gains (P-009 mesh, P-012/P-015 setup fee, P-020) come from rules tuned to public buyers, and it gives back H-01 and H-02 on the holdout.
4. **exp-2 (objections only) is the worst branch** (35%). Objection handling without facts and a proper close costs sales (P-001, P-010, P-016, P-020). exp-3 v5 confirms this: objection handling only helps on top of facts + close.
5. **Losses shared by every branch:**
   - **P-014** sells 4/4 on the baseline and ≤1/4 everywhere else ("unlimited calls?" → "can't confirm"). Check with `view_run` whether the baseline wins by inventing a fact before trying to win it back.
   - **P-020** sells 4/4 on the baseline and drops on 001 (0/4) and exp-1/exp-2. The stricter close may make the agent wait for a yes that this buyer never volunteers.
   - **P-002 and P-013** never sell anywhere (TV content questions, likely unwinnable honestly). **P-008** sells nowhere apart from 1–2 baseline/exp-1 runs (the first turn must say who and why).
6. **Process gaps:**
   - exp-3 was never run on the holdout.
   - The two lines (jordi vs Alicia) are not sharing results.
   - The exp-3 commit labels in CHANGELOG are shifted by one compared with the platform history: the platform calls `01a2219d` "v2" and `01a221ac` "v5". `01a221b3` (CHANGELOG v5) is not a commit on the branch, which shows 1 uncommitted change.
   - Nothing is merged, and the last deploy is due by 15:55.

## Suggested next step
Use **coach-001-docs** as the base: it is the only branch that wins on both sets. Then apply, one at a time and checked on the holdout:
- (a) exp-3's "check `get_catalog` before saying a plan doesn't exist" plus an honest answer for the calls question, for P-014;
- (b) a direct closing question when the buyer is positive but never says yes, for P-020;
- (c) 002's mesh composition only, without the setup-fee/list-price rule, for P-009 and H-01.

If 001 holds up on a second holdout pass, merge and deploy it. It already removes the Northstar fails.

## Update · coach-combo-gaps v1 (commit `01a221c1`, 2 runs per test)

| Set | combo-gaps | baseline | 001 | 002 |
|---|---|---|---|---|
| Public | 19/40 · 48% · 22.8 €/run | 46% · 20.9 | 49% · 24.0 | **54% · 26.2** |
| Holdout | **6/14 · 43% · 21.4 €/run** | 29% · 11.0 | 36% · 18.1 | 25% · 9.1 |

- 0 Northstar fails in 54 runs.
- **Gaps fixed:** P-020 2/2 at 50 € (the permanent FIB_600_1 + LINE_30 option), P-014 1/2, H-01 1/2, H-04 2/2, H-07 1/2.
- **Regressions vs 001/002:** P-006 0/2, P-010 0/2, P-009 0/2. These need reading with `view_run` before the next version.

## Update · coach-combo-gaps v2 (runs on commit `01a221ce`, 2 runs per test)

| Set | combo v2 | combo v1 | baseline | 001 | 002 |
|---|---|---|---|---|---|
| Public | **27/40 · 68% · 31.5 €/run** | 48% · 22.8 | 46% · 20.6 | 49% · 24.0 | 54% · 26.2 |
| Holdout | **7/14 · 50% · 25.2 €/run** | 43% · 21.4 | 29% · 11.0 | 36% · 18.1 | 25% · 9.1 |

- 0 Northstar fails in 54 runs.
- **v1 regressions fixed:** P-006, P-009, P-010 all 2/2 (calls/texts and mesh facts; one question per turn; lead with what you know). P-014 2/2 too.
- **Holdout:** H-01 2/2 at 74 €, H-02 2/2, H-03 2/2, H-04 1/2; H-05/H-07 correct no-sale, H-06 still 0.
- **Small drops:** P-001 and P-020 1/2 (noise level at 2 runs).
- First branch to beat every other branch on both sets. Not merged or deployed yet.
