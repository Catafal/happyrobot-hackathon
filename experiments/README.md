# Team 1 experiments

Keep one Markdown file per attempted change. Copy the [experiment template](TEMPLATE.md) to a numbered file such as `001-quote-timing.md`. Add it to the index when the coach makes a decision, including attempts that stop after a screen.

When the starting runs are available, save them in `000-baseline.md` and link it below. Record the original HappyRobot commit, buyer IDs, repetitions, run IDs, valid sales, and estimated EUR per buyer. Use the original commit for overall uplift and the current deployed version for each new decision.

## Experiment index

| Attempt | Status | Comparison | Estimated EUR delta | Deployed commit |
| --- | --- | --- | ---: | --- |
| 000 · Starting baseline | Pending | Original commit on the 20 public buyers | — | — |

Use **deployed**, **discarded**, or **incomplete** for completed reports. State whether a delta covers a screen or the full public set. Summarize deploys and discards in the [submission changelog](../CHANGELOG.md) and link each entry to its detailed attempt.

## Potential improvements

Add a row once a transcript or tool call gives you a hypothesis. Prioritize recurring failures where a suitable offer was available and the seller could plausibly have secured it.

| Observed failure | Evidence and affected buyers | Proposed change | Existing wins or rules to protect | Attempt |
| --- | --- | --- | --- | --- |

## Comparing simulated sales value

- Score an eligible order at 12 × its final monthly fee plus any unwaived setup fee. Check the buyer’s explicit consent, the Northstar grade, the catalog and last quote, buyer fit, and budget. Duplicate orders score €0. Discounts above policy incur the €200 penalty in the [official rules](../README.md#7-how-youre-scored).
- For each buyer, average the run values for each version across the same number of completed repetitions. Sum those buyer averages over the matched set. Subtract the reference total from the candidate total to get the attempt’s estimated EUR delta. Write down the buyers and repetitions alongside every total.
- Mark missing runs or unverified outcomes as incomplete. Keep screen and confirmation totals on separate rows. Report overall uplift against the original baseline when both totals use comparable buyers and repetitions.
