# 009 · Docs-complete (nested on 008)

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 13:40 (lock), runs launched 13:35–13:39 |
| Coach or hand edit | Coach (Claude Code, approaches session) |
| Reference HappyRobot commit | `development-branch` head = live, commit 01a221cd-adfd-7a9e-a251-b86fcaf78cf5 (Deployment af78cf5, attempt 002), checked 13:30 |
| Candidate branch and commit | `coach-009-docs-complete` (branch id 01a22226-5276-73ef-9894-5f401e41a607), commit 01a22226-527c-71cc-ae15-b78fddea91dd, parent 008 commit 01a22224-782f-705e-b321-cdf0af42c95f. `compare_commits` vs 008: Prompt only. Runs report working id 01a22226-8c29-74ce-b68c-2c6e888c93c6 |
| Decision | Screening (2 rounds × 55 tests) |
| Final deployed commit | — |

## Evidence and change

- **Observed failure.** [D- diagnosis](000-diagnosis-discount-step.md): 9 of 14 lost runs on live never reach the step that fits; budget-below-list buyers convert 1/20 on H-/G-. Full reasoning in the [plan](../.claude/tasks/008-009-ladder-and-docs.md).
- **Exact edit.** Edit A (as 008) + Edit B: after "If they say no, respect it and do not insist." add "If they say they are happy with their current provider, ask one question about their current speed or price, then respect the answer. If they ask you to call later, offer to call them back and do not insist."
- **Predictions and gate.** Fixed in the plan before running.

## Results

Pending. Launch ids: [S1](data/009-launch-S1.tsv), [S2](data/009-launch-S2.tsv).
