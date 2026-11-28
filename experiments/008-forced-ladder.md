# 008 · Forced discount ladder

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 13:40 (lock), runs launched 13:35–13:39 |
| Coach or hand edit | Coach (Claude Code, approaches session) |
| Reference HappyRobot commit | `development-branch` head = live, commit 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5, attempt 002), checked 13:30 |
| Candidate branch and commit | `coach-008-forced-ladder` (branch id 01a22224-782a-74d4-97ff-2994020483e3), commit 01a22224-782f-705e-b321-cdf0af42c95f, parent `coach-genholdout` commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (= live 002 + G-01..G-20). `compare_commits`: Prompt modified + D-01..D-08 tests added. Runs report working id 01a22226-3825-7d39-b4e0-8008735bc283 |
| Decision | Screening (2 rounds × 55 tests) |
| Final deployed commit | — |

## Evidence and change

- **Observed failure.** [D- diagnosis](000-diagnosis-discount-step.md): 9 of 14 lost runs on live never reach the step that fits; budget-below-list buyers convert 1/20 on H-/G-. Full reasoning in the [plan](../.claude/tasks/008-009-ladder-and-docs.md).
- **Exact edit.** Edit A (plan): replace "Only if no combination fits, offer the smallest discount step (5, 10 or 15) that fits, and say it comes with a 12-month commitment." with the forced-ladder text in [the plan](../.claude/tasks/008-009-ladder-and-docs.md).
- **Predictions and gate.** Fixed in the plan before running.

## Results

**Conditions changed mid-screen.** At ~13:45 the organizers cut FIB_600_2 from 55 to 49 (answer to competitor BlueWave) and the max discount from 15% to 10%. Most screen runs saw the new catalog. So the reference is **not** the morning 002 data but a live re-measure under the new catalog: `002p`, 2 rounds × (20 public + 7 holdout + 20 generated) on `coach-genholdout` + 2 × 8 D- on `coach-diagnosis`, launched 13:48–13:50 ([L1](data/002p-launch-L1.tsv), [L2](data/002p-launch-L2.tsv), [D](data/002p-launch-D.tsv)). All scored with `coach/score.py --max-discount 10` (a 15% order = −200); the scorer reads each run's FIB_600_2 price from its own quotes (`plan_fees`).

Interim (13:58, some batches still extracting; * = partial):

| Set | Live 002p | 008 | 009 |
| --- | ---: | ---: | ---: |
| Public strict EUR/round | 5,398.3 | 6,273.7 | 5,937.0* |
| Holdout | 90.0 | 1,013.9 | 839.8* |
| Generated | 7,006.4 | 6,873.0* | 6,887.7 |
| D- (diagnosis only, never gates): valid / fit quote | 4/16, 8/16 | 3/16, 11/16 | 3/16, 9/16 |

Pending. Launch ids: [S1](data/008-launch-S1.tsv), [S2](data/008-launch-S2.tsv).
