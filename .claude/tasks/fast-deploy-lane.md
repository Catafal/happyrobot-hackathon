# Plan · Fast deploy lane (approved 11:55, in effect)

## Why this is safe now
README §7: only the agent deployed at **16:00** is scored. The leaderboard is a preview, refreshed about every 15 min. An interim deploy that turns out slightly worse costs nothing if we roll it back before 15:55, and "regressions rolled back" earns coach-loop points (25%). So we can deploy often during the day and be strict only about the **final** one.

## Two lanes
| | Fast lane (until 15:15) | Final lane (15:15–15:55) |
| --- | --- | --- |
| Compared against | The **current live** commit, not the original baseline | Original baseline + current live |
| Runs | 2 rounds × 27 (public 20 + holdout 7), about 10 min | 4 rounds × 27 on the 1–2 best deployed versions |
| Deploy if | Public strict mean > live, **and** zero hard-rule breaks (check 4: cap, no-quote orders, orders on P-005/P-019/H-05), **and** holdout not below live by more than 600 (1 sd), **and** no buyer that live always sells drops to 0/2 | The current `/pr-gate` (all 5 checks) vs baseline. Otherwise roll back to the best deployed version |
| Invented facts | Logged, not blocking | Blocking |

## Pipeline (one deploy at a time, many screens in parallel)
1. **Anyone** can screen ideas on their own `coach-NNN-*` branch (2 rounds on the same commit; changed 12:40 after the 004 retro), without the lock.
2. **Deploy queue** in HANDOFF.md: candidates that beat live on a screen, ordered by screen EUR.
3. **Lock holder** takes the top of the queue, runs 2 rounds (`/pr-gate <NNN> fast`). If it passes: PR → approve → merge → deploy → verify the live commit, back to back.
4. After each deploy, **every new candidate forks from the new `development-branch` head**. The holdout tests come with it once a holdout-carrying branch (001/002) is merged, so `coach-holdout` is no longer needed.
5. Each deploy or rollback gets a CHANGELOG entry (2–4 lines), and a SCOREBOARD row with a leaderboard observation 15 min later.

## First move (needs a yes)
Deploy **002** under the fast lane. It beats live by +1,302 public with 4 rounds, zero hard-rule breaks, holdout −158 (within 1 sd), and P-004/P-007/P-017 at 4/4 (P-020 2/4, so not 0). Then queue Alicia's v7 (screen running) and 003.

## Changes to make
- `CLAUDE.md` loop step 6: two lanes and the 15:15 switch.
- `pr-gate` skill: a `fast` mode with the fast-lane criteria.
- `HANDOFF.md`: a deploy queue table.
- Leave the `coach-retro` skill as is (run it after each decision; it can be short).
