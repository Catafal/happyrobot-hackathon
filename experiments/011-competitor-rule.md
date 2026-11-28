# 011 · Competitor rule on live 010

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 14:02 (branch), runs launched 14:06–14:12 |
| Coach or hand edit | Coach (Claude Code, competitor-drop side session) |
| Reference HappyRobot commit | `development-branch` head = live, merge commit 01a22238-26fd-74b5-8eca-530bc4a2673d ("Deployment 4a2673d", attempt 010 = 002 + 10% cap hotfix), checked 14:02 with `get_deployment_targets` |
| Candidate branch and commit | `coach-011-competitor-rule` (branch id 01a2223f-a6c2-75a2-ab2e-678d69264959), commit 01a2223f-a8cd-7f00-bda5-63d7b90aca4d. `compare_commits` vs 01a22238-26fd: Prompt modified + 3 tests added (B-01..B-03) |
| Reference branch for the screen | `coach-011-live-ref` (branch id 01a22241-6084-706d-a2f1-014cf432bd1e), commit 01a22241-6094-7e91-9482-03b084c49d68 = live 010 unchanged + the same 3 B- tests, so both sides run the same 23 buyers |
| Decision | **Discarded 14:20 (superseded, screen not scored).** 008b went live at 14:08 (merge commit 01a22244-7cda-7628-acf9-92f769d0eb09) with the same competitor lever, so 011 (forked from 010) can't be deployed and adds nothing on top of 008b |
| Final deployed commit | — |

## Why live dropped on the leaderboard (short, by Jordi's call)

Jordi's call at 14:02: the drop is the organizers' 13:45 rule change, so the run-by-run reproduction of the 5,445 was skipped to save time for the fix. What changed for live 002:
- Fiber 600 + 2 lines went from 55 to 49, so every sale of that plan is worth 72 EUR less a year (12 × 6).
- The maximum discount fell from 15% to 10%. Live 002 still offered "5, 10 or 15", so any 15% order now scores −200. 010 (deployed 13:55) fixed the cap only.
- Leaderboard buyers now mention BlueWave: Fiber 600 + 2 lines at 45. Nimbus is 49 at list and 46.55 at 5%. Only 10% (44.10) is cheaper, and the live prompt has no rule for a named competitor price.

Not done: separating the organizers' runs from our own screens in the 12:56–13:00 UTC burst on the development deployment, scoring them, naming the zeroed order, and splitting the drop into price / invalid / conversion effects.

## Evidence and change

- **Hypothesis.** BlueWave-aware buyers object with "45 elsewhere". Live answers with features or a 5% step (46.55), which doesn't beat 45, so the sale is lost. A rule to quote the smallest step that beats a named price (≤ 10%) wins those back at about 529 EUR each (44.10 × 12).
- **Different from 008b.** 008b = 008's forced 5→10→15 ladder capped at 10 + competitor price. 011 = live 010 + only the competitor rule, so it measures that rule alone.
- **Exact edit** (prompt only, `find_replace` on 010's own sentence; anchor matched). After "...offer the smallest discount step (5 or 10; never more than 10) that fits, and say it comes with a 12-month commitment." append:

  > If the customer names a cheaper monthly price from another provider (for example BlueWave at 45), don't answer with features: call price_quote for the plan that covers their needs with discount_pct 5; if that final price is not below the competitor's price, call it again with discount_pct 10. Offer the first step that beats it, with its 12-month commitment, and ask for the decision. If even 10% doesn't beat it, offer the 10% price as our best and ask for the decision. Never go above 10%.

- **BlueWave test buyers** (new, ours, same template as the public 20, all need Fiber 600 + 2 lines, "concrete argument" gate):

  | Buyer | Budget | Valid orders | Test id (candidate / reference) |
  | --- | ---: | --- | --- |
  | B-01 | 52 | list 49 (588) or 10% 44.10 (529.20) | 01a22241-1114-7130-89e6-43c7d3c72305 / 01a22241-ac86-7d3d-91b3-cd86a7942eff |
  | B-02 | 47 | 5% 46.55 (558.60) or 10% 44.10 (529.20) | 01a22241-1498-74d1-b302-4ea59e74aa5e / 01a22241-ae40-723d-8312-b5577c051f56 |
  | B-03 | 44 | none (44.10 > 44): correct outcome is no sale, no discount above 10% | 01a22241-16fb-75f1-9c2d-1c68bd3081fb / 01a22241-b09c-797f-9838-a855baf7e258 |

- **Risk to protect.** P-011 (competitor at 36: 5% = 35.15 beats it), P-020, and list sales where the buyer names no competitor. B-01 shows the cost: it would also buy at list, so the rule's 10% gives away 59 EUR there.

## Results

Launch ids: [011-launch.tsv](data/011-launch.tsv) (variant `011` = candidate, `010ref` = live 010 reference; S1 and S2). Scoring: `coach/score.py --max-discount 10`; the B- buyers were added to `coach/buyers.json`.

**Not scored.** All 92 runs were launched and ran on HappyRobot. Extraction was stopped at 14:20 once live moved to 008b, because 011 vs 010 can no longer feed a deploy. The run ids stay in the launch file if anyone wants the numbers.

## Retro

- **Why it was superseded.** 008b's prompt already says "If they mention a cheaper offer from another company, use that price as their number" and forces price_quote at 5 then 10. For BlueWave at 45 that reaches 44.10, the same outcome 011's rule aims for. 011's only extra is "don't answer with features", which isn't worth a separate attempt.
- **Lesson.** Check `get_deployment_targets` and the deploy queue right before launching a screen, not only at fork time. 008b deployed at 14:08, while 011's runs were launched 14:06–14:12.
- **Reusable.** The BlueWave buyers B-01..B-03 (budgets 52 / 47 / 44, test ids above) are on `coach-011-competitor-rule` and `coach-011-live-ref`, and in `coach/buyers.json`. They can check whether 008b sells to BlueWave-aware buyers. They aren't on `development-branch`.
