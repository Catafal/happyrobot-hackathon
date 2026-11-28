# 012 · Agent model upgrade: gpt-5.6-luna → gpt-6.1-sol

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 14:15 (branch), runs launched 14:16–14:20 |
| Coach or hand edit | Coach (Claude Code, competitor-drop side session), on Jordi's request in chat ("the agent's own model … test it with 6.1 sol") |
| Reference HappyRobot commit | `development-branch` head = live 008b, merge commit 01a22244-7cda-7628-acf9-92f769d0eb09 ("Deployment 9d0eb09"), checked 14:13 with `get_deployment_targets` |
| Candidate branch and commit | `coach-012-model-sol` (branch id 01a2224b-7e9f-76c7-941e-86c7a0b842e8), commit 01a2224b-7ea8-7099-b0f7-661a149b6d98. `compare_commits` vs 01a22244-7cda: Prompt node modified (model field only, via `suggest_model`) + B-01..B-03 tests added |
| BlueWave reference branch | `coach-012-live-ref` (branch id 01a2224b-86f6-7d1b-95aa-70ca22155807), commit 01a2224b-8700-7e10-845a-dabc9adfe992 = live 008b unchanged + B-01..B-03 |
| Decision | **Discarded 14:28: hard fail.** With gpt-6.1-sol the agent never takes a turn after its scripted opening: 0 tool calls and 0 orders in 30/30 S1 runs |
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

### S1 (30 runs, scored with `coach/score.py --max-discount 10`)

| Set | 008b reference (2 rounds) | 012 S1 |
| --- | ---: | ---: |
| Public strict EUR/round | 6,385.0 | **0.0** |
| Holdout | 1,281.8 | **0.0** |
| BlueWave B- (008b fresh on `coach-012-live-ref`, 2 rounds) | 829.2 | **0.0** |

**What happens.** Every candidate transcript has the same 4 messages: the scripted initial message, two buyer turns, then `session_closed` about 30 s later. `truncated` is false. The agent never answers and never calls a tool. The run's sessions view shows a text session `completed` with no failure reason, and `flags` is empty. So the platform reports no error; the `gpt-6.1-sol` agent just never produces its turn in this voice/text agent node. The likely cause is that this model isn't served for the node or doesn't answer within the turn timeout; it isn't confirmed. The grader still marked 8 runs `passed` with no order, so a Northstar grade alone can't be read as a sale.

S2 (30 runs) was launched but not extracted: same commit, and S1 is conclusive.

Data: [012-a.jsonl](data/012-a.jsonl) + [manifest](data/012-a-manifest.tsv) (candidate S1), [012-r.jsonl](data/012-r.jsonl) + [manifest](data/012-r-manifest.tsv) (live 008b on B-).

### Live 008b on the BlueWave buyers (useful by itself)

| Buyer | Budget | S1 | S2 |
| --- | ---: | --- | --- |
| B-01 | 52 | FIB_600_1 + LINE_30 at list 50 → 600.0 | FIB_600_2 at 10% (44.10) → 529.2 (unneeded discount: list fit) |
| B-02 | 47 | lost | FIB_600_2 at 10% (44.10) → 529.2 |
| B-03 | 44 | no sale (correct) | no sale (correct) |

0 cap breaches, 0 orders ≠ last quote. 008b handles the BlueWave price. B-02 (the leaderboard-like case) converted 1/2.

## Retro

- **Smoke-test a model swap with one run before launching a full screen.** One test run would have shown the silent agent in about 2 minutes and saved 59 runs.
- **A model must be proven in this node before it can be screened.** If another model is tried, first check that it replies at all on 1–2 public buyers.
