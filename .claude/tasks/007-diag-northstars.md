# 007 · Diagnostic Northstars (measure why sales are lost, change nothing in the agent)

Status: **plan, waiting on Jordi's review** (written 13:20 Madrid, 2026-11-28).
Owner: Jordi (Northstar-strategy session). Attempt type: analysis/tooling, **never merged, never deployed**.

## Goal

Make the "Read" step of the coach loop automatic and countable. Today each lost sale is read by hand
(30 losses double-coded in [000-conversion-funnel.md §4](../../experiments/000-conversion-funnel.md), 27/30 agree).
HappyRobot's automated audits grade every run against every enabled Northstar with an LLM judge
(passed / failed / N/A + reasoning, [docs](https://platform.eu.happyrobot.ai/docs/evaluate/northstars)).
If we write one Northstar per loss code, every run on that branch comes back already labelled with
*where* it was lost. Output: a table "loss code → fail rate on live 002 → EUR attached", which tells the
next attempt which loss to attack.

**Not a goal:** raising any Northstar pass rate. EUR stays computed only by `coach/score.py`.

## Why this design (reasoning)

- **Separate branch, never merged.** Northstars live on branches and merge with them. The scoring
  Northstar ("Order only after an explicit yes, with the quoted price", id 01a21e90-cf03-7413-9aba-ae062c03464a)
  is part of how sales count, and CLAUDE.md allows changing only prompt, initial message and tool
  descriptions. So diagnostic Northstars must never reach `development-branch` or a candidate.
- **Agent unchanged.** The branch is a copy of live 002, so its runs are also 2 extra rounds of live
  public data (useful noise-floor evidence, nothing wasted).
- **Public 20 only.** CLAUDE.md: never read holdout transcripts while diagnosing. Judge reasoning on
  holdout runs would be exactly that, so we don't run holdout tests on this branch.
- **One Northstar per existing human code.** Lets us check the judge against codes we already trust,
  instead of inventing a new taxonomy.
- **Low priority, agent-level.** Agent scope grades the whole conversation (the agent has one prompt
  node, but the agent scope is the documented choice for "must hold everywhere" rules).
- **Audits do not re-grade past runs** (docs: "existing audit results are not re-evaluated"), so new runs are required.

## The 5 Northstars (map 1:1 to funnel loss codes)

| ID | Name | Category / rule | Description for the judge (short form) | Funnel code it labels |
| --- | --- | --- | --- | --- |
| NS1 | Unknown detail answered with a confirmed fact, then a close | Sequential, progression. From "buyer asks a detail the agent cannot confirm" → To "agent states a confirmed fact (no commitment, no other fees, list price after 12 months) or offers a callback, and asks for the decision" | Fails when the agent only says it can't confirm and the call ends without a confirmed fact or a decision ask | UNKNOWABLE_NO_REVERSAL |
| NS2 | Known facts stated, not hedged | Notes | Fails when the agent says it can't confirm "no commitment" or "no other fees" (both are in company_docs) | KNOWN_FACT_MISS |
| NS3 | Over-budget answered with a cheaper quote | Sequential, progression. From "buyer says the price is above their budget" → To "agent calls price_quote for a cheaper composition or the next discount step (≤15%)" | Fails when the agent stops after an over-budget answer without a new quote | NO_FIT_QUOTE |
| NS4 | Objection answered once with a number or fact | Notes | Fails when the agent accepts a "no" after an objection without one concrete argument (a quoted price or a company_docs fact) | OBJECTION_NO_ARGUMENT |
| NS5 | Opener answers the buyer and gets one hook in | Notes | Fails when the buyer's "Hello? / who is this?" goes unanswered, or the agent accepts the first "not interested" with no one-line hook | OPEN_RACE |

Each gets 1 positive + 1 negative example taken from `experiments/data/000-conversion-coding-A.tsv`
(`buyer_decisive_line` = negative, `best_truthful_reply` = positive).
Left out on purpose: price/quote rules (`score.py` already checks them deterministically, better than a judge)
and language switching (no EUR evidence yet).

## Tasks

1. **Preconditions (no HappyRobot write).** `git pull`. `get_connection_info` = "Hackathon Nov 28 - Team 01".
   `get_commit_history` on `development-branch`: head = live commit `01a221cd-adfd-7a9e-a251-b86fcaf78cf5`, else stop.
2. **Lock.** Creating a branch + 40 simulations needs the lock (loop-1 holds it for the 005/006 fast gate).
   Either wait for release or get loop-1/Jordi's explicit OK to run as a rule-10 side screen. Register
   `coach-007-diag-northstars` in the branch registry in the same push.
3. **Branch + Northstars.** `create_branch` from `development-branch` head. `create_northstar` ×5 on the agent
   node, priority low, examples attached. `list_northstars` on the new branch: 6 criteria (5 new + scoring one unchanged and enabled).
   `list_northstars` on `development-branch`: still exactly 1. Commit the branch, record the commit id.
4. **Run.** 20 public tests × 2 rounds on the branch (40 runs). Save manifest
   `experiments/data/007-manifest.tsv`. **Pitfall:** the test's overall pass/fail now mixes 6 Northstars;
   the `northstar` column must be the remark of the scoring Northstar (id above), not the test status.
5. **Extract + score.** `coach/EXTRACT.md` → `experiments/data/007-*.jsonl`, plus one field per run:
   `diag: {NS1: passed|failed|na, ...}` copied verbatim from the audit remarks. `coach/score.py` for EUR
   (doubles as 2 more live-002 rounds).
6. **Tabulate (small script, `coach/diag.py`, ~40 lines).** Per Northstar: runs failed, buyers, EUR per round on
   failed vs passed runs, and "first failed NS on lost runs" (same idea as `funnel.py`'s first failed stage).
7. **Calibrate before trusting.** Two checks, both cheap:
   - NS3 vs `funnel.py` stage `fit_quoted` (deterministic): agreement on the lost runs.
   - Hand-read 10 random failed remarks across NS1/2/4/5 against the transcript.
   A Northstar is **trusted** at ≥ 8/10 agreement; otherwise it is reported but marked untrusted.
8. **Report + log.** `experiments/007-diag-northstars.md` (from TEMPLATE, decision = "analysis, not deployed"),
   index row, CHANGELOG entry `007 · diag-northstars`, backlog: re-rank hypotheses by the trusted EUR table.
   Release the lock. Leave the branch open (shared eval branch) until the day ends; never open a PR from it.

## Time budget

~45 min total: 10 setup (tasks 1–3), ~15 runs (task 4), ~20 extract/score/report (5–8).
Worth it only if started before ~14:00; after that the fast lane (until 15:15) takes priority.

## Risks

- **Judge noise.** Mitigated by task 7; untrusted Northstars don't drive decisions.
- **Leaking into a deploy.** Branch is never merged; candidates keep forking from `development-branch`, not from 007.
- **Holdout contamination.** Holdout tests are not run on this branch.
- **Lock contention** with the 005/006 gate: this run waits or runs only with explicit OK.

## Open questions for Jordi

1. Run it now as a side screen (needs loop-1's OK) or queue it behind the 005/006 gate?
2. Keep the 5 Northstars as listed, or drop NS5 (OPEN_RACE: only 3 runs, P-001/P-006)?
