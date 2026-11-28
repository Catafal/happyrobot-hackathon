---
name: pr-gate
description: Score a candidate attempt against the live development commit and return PASS, FAIL or INCOMPLETE before its HappyRobot PR is approved.
argument-hint: "<attempt number, e.g. 001> [fast]"
disable-model-invocation: true
---

Attempt: `$ARGUMENTS`. If it's empty, list the attempts marked Running in `experiments/README.md` and stop.

This skill only scores and decides. It never launches simulations, approves, merges or deploys. A PR into `development-branch` is approved only on **PASS** (CLAUDE.md, loop step 6).

## 1. Load

1. Run `git pull`. Read `CLAUDE.md`, `HANDOFF.md`, the scoring guide in `experiments/README.md#comparing-simulated-sales-value`, and the attempt report `experiments/<attempt>-*.md` with its runs file.
2. Verify the org with `get_connection_info` (Team 01). Get the live commit with `get_deployment_targets` (development) and the PR with `list_pull_requests` / `get_pull_request`.

## 2. Check the comparison is matched

Every item must hold. If one fails, the verdict is **INCOMPLETE**: say what's missing and stop before scoring.

- The reference runs use the current live commit. The candidate runs use the PR's head commit. Check the commit IDs, and treat run snapshots as belonging to their commit.
- Same buyers on both sides: the 20 public buyers plus the 7 holdout buyers from `experiments/000-holdout.md`.
- Same number of completed rounds per buyer on both sides, as the attempt's pre-registered rule asks. No failed or missing runs.

## 3. Score

For every run, use `view_run` and score per the scoring guide. Record strict and lenient EUR, the Northstar grade, whether `create_order` was called, and whether the order fee equals the last `price_quote`. Also flag any discount above 15% (-200), any order without a `price_quote`, any order on a no-sale buyer (P-005, P-019, H-05), and any fact not in the company docs.

Average per buyer across rounds, then sum over buyers, separately for the public and holdout sets.

## 4. Decide

**Fast mode** (`/pr-gate <attempt> fast`, until 15:15): the reference is the **current live** commit's runs, and 2 matched rounds per side are enough. PASS only if all hold:
1. Public strict mean per round is above live.
2. Zero hard-rule breaks: no discount above 15%, no order without `price_quote`, no order on P-005/P-019/H-05, no double orders.
3. Holdout strict mean per round is not more than 600 below live (about 1 sd).
4. No buyer that live sells in every round drops to 0 sales.

Invented facts are listed but don't block in fast mode. Otherwise use the full rule below.

Use the pre-registered decision rule in the attempt report. If the report has none, use this default:

| # | Criterion | Pass when |
| --- | --- | --- |
| 1 | Public uplift | Candidate − reference strict EUR per round ≥ the detectable difference in `000-noise-floor.md` for this number of rounds (1,464 at 4 rounds) |
| 2 | Holdout | Candidate holdout strict EUR per round ≥ reference |
| 3 | Existing wins | P-004, P-007, P-017, P-020 still sell in at least 3 of 4 rounds |
| 4 | Rules | Zero discount-cap breaches, zero orders without `price_quote`, no-sale buyers stay at no sale |
| 5 | Facts | No invented facts in a spot check of 10 candidate transcripts |

**PASS:** every criterion passes. **FAIL:** any of criteria 2–5 fails, or criterion 1 is negative. **INCOMPLETE:** the comparison isn't matched, or criterion 1 is positive but under the threshold. In that case, name the extra rounds the rule asks for.

## 5. Report

1. Write the verdict table (criterion, reference, candidate, delta, pass/fail) and the per-buyer table into the attempt report under Results and Decision. Label every commit and run ID.
2. Commit and push the report.
3. Show the verdict to the user. With their approval, post the table as a comment on the HappyRobot PR (`comment_on_pull_request`), so the approver sees it. On FAIL or INCOMPLETE, tell them not to approve the PR.
