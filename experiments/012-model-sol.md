# 012 · Agent model upgrade: gpt-5.6-luna → gpt-6.1-sol

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 14:15 (branch), runs launched 14:16–14:20 |
| Coach or hand edit | Coach (Claude Code, competitor-drop side session), on Jordi's request in chat ("the agent's own model … test it with 6.1 sol") |
| Reference HappyRobot commit | `development-branch` head = live 008b, merge commit 01a22244-7cda-7628-acf9-92f769d0eb09 ("Deployment 9d0eb09"), checked 14:13 with `get_deployment_targets` |
| Candidate branch and commit | `coach-012-model-sol` (branch id 01a2224b-7e9f-76c7-941e-86c7a0b842e8), commit 01a2224b-7ea8-7099-b0f7-661a149b6d98. `compare_commits` vs 01a22244-7cda: Prompt node modified (model field only, via `suggest_model`) + B-01..B-03 tests added |
| BlueWave reference branch | `coach-012-live-ref` (branch id 01a2224b-86f6-7d1b-95aa-70ca22155807), commit 01a2224b-8700-7e10-845a-dabc9adfe992 = live 008b unchanged + B-01..B-03 |
| Decision | Screening (2 rounds × 30: 20 public + 7 holdout + 3 BlueWave) |
| Final deployed commit | — |

## Hypothesis

The live agent runs on `gpt-5.6-luna`, the cost-sensitive tier. This was read with `get_node_schema` on the live commit, which also returns the full prompt text; the team had assumed the prompt could not be read (`component.view` forbidden on `get_prompt_editing_context`). The losses recorded today are instruction-following misses the prompt already covers:
- ladder not climbed (D- diagnosis: 9 of 14 lost runs)
- order ≠ last quote
- hedging after an unknown detail
- orders without a `price_quote`

A stronger agentic model should follow the same prompt more reliably. Only the model changes; the prompt text stays 008b's.

**Risks.**
- Different phrasing or pacing could break the brevity gates (P-001/P-006/P-007/P-008 end the call after more than 3 sentences).
- Latency per turn. Voice timing isn't scored in the simulation, but it matters on a real call.
- The model might give discounts more freely.

**Organizers' conditions.** The web call → agent → prompt chain is unchanged. Tools, names and parameters are unchanged. One `create_order`, no outside calls. Team rule: CLAUDE.md limits edits to prompt / initial message / tool descriptions, so a model change needs Jordi's explicit OK to deploy. He asked for this test in chat; deploy is a separate decision.

## Reference

008b's own fast-gate runs: same prompt, same public and holdout buyers, 2 rounds, commit 01a22238-796f-7c73-8bda-19912a6096d8. Re-scored here with `coach/score.py --max-discount 10` on `experiments/data/008b-*.jsonl`: public **6,385.0**/round (9.5 sales), holdout **1,281.8**. This matches the 008b report exactly. BlueWave B- buyers on live 008b: run fresh on `coach-012-live-ref`, 2 rounds.

## Results

Launch ids: [012-launch.tsv](data/012-launch.tsv) (variant `012` = candidate, `008bref` = live 008b on B-). One launch call (P-009 S2) hit a connection reset and was re-sent; the logged id is the retry.

Pending.
