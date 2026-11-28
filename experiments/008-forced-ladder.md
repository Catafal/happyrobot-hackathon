# 008 · Forced discount ladder

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 13:40 (lock), runs launched 13:35–13:39 |
| Coach or hand edit | Coach (Claude Code, approaches session) |
| Reference HappyRobot commit | `development-branch` head = live, commit 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5, attempt 002), checked 13:30 |
| Candidate branch and commit | `coach-008-forced-ladder` (branch id 01a22224-782a-74d4-97ff-2994020483e3), commit 01a22224-782f-705e-b321-cdf0af42c95f, parent `coach-genholdout` commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20). `compare_commits`: Prompt modified + D-01..D-08 tests added. Runs report working id 01a22226-3825-7d39-b4e0-8008735bc283 |
| Decision | **Superseded by 008b** (not deployable: its 15% step breaks the new 10% cap) |
| Final deployed commit | — |

## Evidence and change

- **Observed failure.** [D- diagnosis](000-diagnosis-discount-step.md): 9 of 14 lost runs on live never reach the step that fits; budget-below-list buyers convert 1/20 on H-/G-. Full reasoning in the [plan](../.claude/tasks/008-009-ladder-and-docs.md).
- **Exact edit.** Edit A (plan): replace "Only if no combination fits, offer the smallest discount step (5, 10 or 15) that fits, and say it comes with a 12-month commitment." with the forced-ladder text in [the plan](../.claude/tasks/008-009-ladder-and-docs.md).
- **Predictions and gate.** Fixed in the plan before running.

## Results

**Conditions changed mid-screen.** At ~13:45 the organizers cut FIB_600_2 from 55 to 49 (answer to competitor BlueWave) and the max discount from 15% to 10%. Most screen runs saw the new catalog. So the reference is **not** the morning 002 data but a live re-measure under the new catalog: `002p`, 2 rounds × (20 public + 7 holdout + 20 generated) on `coach-genholdout` + 2 × 8 D- on `coach-diagnosis`, launched 13:48–13:50 ([L1](data/002p-launch-L1.tsv), [L2](data/002p-launch-L2.tsv), [D](data/002p-launch-D.tsv)). All scored with `coach/score.py --max-discount 10` (a 15% order = −200); the scorer reads each run's FIB_600_2 price from its own quotes (`plan_fees`).

Final (2 rounds × 55 each, all extracted; `coach/score.py --max-discount 10`; [scores](data/008-009-scores.csv), [summary](data/008-009-summary.md)):

| Set | Live 002p | 008 | 009 |
| --- | ---: | ---: | ---: |
| Public strict EUR/round | 5,398.3 (9.0 sales) | **6,273.7** (11.0) | 5,937.0 (10.0) |
| Holdout | 90.0 (0.5) | **1,013.9** (2.0) | 839.8 (2.0) |
| Generated | 7,006.4 (11.0) | 6,873.0 (10.5) | 6,887.7 (10.5) |
| D- (diagnosis only): valid / fit quote | 4/16, 8/16 | 3/16, 11/16 | 3/16, 9/16 |
| Orders above 10% (−200) | 1 (G-04) | 0 | 2 (H-06, P-003) |
| P-004 / P-007 / P-017 sales | 1/2, 2/2, 2/2 | 2/2, 2/2, 2/2 | 2/2, 2/2, 2/2 |

`extract.py check`: 3 flags, all runs where FIB_600_2 changed price inside the call (G-03 009 S1, G-11 008 S2); copied as returned. Launch ids: [S1](data/008-launch-S1.tsv), [S2](data/008-launch-S2.tsv).

## Decision and next step

- **Reason.** 008 beats the live re-measure by +875 public and +924 holdout over 2 rounds (generated −133, within its single-round sd ~421). The ladder works on the public and holdout buyers, but the D- mechanism prediction failed (fit quotes up 8 → 11/16, sales 4 → 3/16). Its written ladder includes a 15% step, now over the cap, so the deployable form is 008b (ladder capped at 10 + competitor price as the customer's number), screened next.
- **Live version.** 01a22238-26fd-74b5-8eca-530bc4a2673d (010 = 002 + 10% cap hotfix, deployed 13:55).
