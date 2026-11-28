# Demo script · Team 1 (about 3 minutes)

Demo is 25% of the score. The README asks for three things: **the loop working** (a screen recording made before 15:55), **a live call with Pablo**, and **what the coach learned**.

## Before 15:55: record the loop

- Record the screen while the coach runs a gate or a screen (for example the final-lane `/pr-gate` on whatever is live at 15:15, now 010). It shows the loop working.
- Keep 60–90 seconds of it. Show: runs launching, `coach/score.py` output, and the PASS/FAIL verdict.
- Keep open in tabs: [CHANGELOG.md](CHANGELOG.md), [SCOREBOARD.md](SCOREBOARD.md), [APPROACHES.md](APPROACHES.md).

## 0:00–0:30 · The problem and how we measure

> "Pablo, the starting agent, earned only 45% of what its buyers could have bought. Before changing anything, we measured the noise. One test round swings by about €1,000, so we never trust one round, and code scores every call, not an AI judge."

Show: [000-ceiling.md](experiments/000-ceiling.md) and the noise floor in one sentence.

## 0:30–1:30 · The loop (play the recording)

> "Our coach runs the tests, reads only the lost calls, groups the reasons, changes one thing on its own branch, and gates it against what's live. It deploys only through a HappyRobot PR that passes the gate."

Walk through 4 entries in [CHANGELOG.md](CHANGELOG.md):
1. **v5 · 002:** "Lost buyers had budgets just under list price. Building a plan that fits at list price first was worth +€1,302 a round."
2. **v9 · 010:** "At 13:45 the market changed: a competitor at 45, and the discount cap went to 10%. Our coach shipped a cap fix in 10 minutes."
3. **v11 → v12:** "Its first BlueWave answer, 'beat the competitor price', lost money on BlueWave-style test buyers. The coach caught it and rolled back in minutes."
4. **v13 → v14:** "008c, a forced discount ladder, won on our own tests but scored about 4,200 on the official board, against 7,824 for 010. The coach read the official runs, found the ladder offering discounts to buyers who already fit at list price, and rolled back to 010."

## 1:30–2:30 · Live call with Pablo

Play this buyer (it exercises the BlueWave objection on live 010; rehearse first, since 010 has no forced ladder and may answer differently):

> "Hi, I need fiber, at least 600 megas, and two mobile lines. BlueWave offers me 600 with two lines for 45 euros. The most I can pay is 47."

What a good call looks like:
1. Pablo asks needs and the budget, and quotes with `price_quote`.
2. List price 49 is over 47, so it looks for a list-price option, then offers a discount of 5% (**46.55**) or 10% (44.10), with the 12-month commitment.
3. When you say yes, it places one order at the quoted price. It never goes above 10%.

Backup if the call goes sideways: say "the simulated buyers are the score, a live call is one sample", and show the matching run in `view_run`.

## 2:30–3:00 · What the coach learned

> "Three lessons. One: your test buyers must match the scored buyers. 008c won on our own BlueWave tests and lost on the organizers' ones, so the coach now gates on copies of the official buyer specs. Two: one round is not a result. The same 010 agent read 5,581, 7,824 and 2,700 on three board snapshots, so we compare versions over several rounds, never one. Three: most ideas lose. Eight attempts were discarded with evidence, and two deploys were rolled back within minutes. That is the coach doing its job."

Close on the leaderboard: 010, our 10-minute response to the market change, reached 7,824 with 12 orders and 60% conversion (see [SCOREBOARD.md](SCOREBOARD.md)).

## Checklist

- [ ] Loop recording saved (before 15:55)
- [ ] Last deploy by 15:55; `development-branch` head = live commit
- [ ] Submission form before 16:15 (team number, repo link, CHANGELOG)
- [ ] 15:25 / 15:40 leaderboard readings in SCOREBOARD.md
- [ ] Rehearse the live call once during the 16:00–16:30 read-only window
