# CHANGELOG · Team 1

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).

Scoring used throughout (README §4, §7): a counted sale needs exactly one `create_order`, the Northstar "Order only after an explicit yes, with the quoted price" graded `passed`, a plan that covers the buyer's needs, a price within budget, and a price that matches the catalog and the last `price_quote`. Value = 12 x final monthly fee + setup fee unless waived; a discount above 15% costs -200. "Strict" counts an order with no `price_quote`, or a re-quote after the agreed price, as a failure. "Lenient" accepts it if the verbal price was correct. Both are shown.

## v2 · 10:53 · rolled back (never deployed)
made by:  coach
branch:   `coach-exp-1` (id 01a22183-909f-789e-a851-4007c74008e4), commit 01a22183-90a3-7626-a826-ce8d266a5f77 (runs executed on its snapshot 01a22187-4ddc-7618-8dd2-79ab9906cc76)
evidence: In 5 of 5 lost round-1 calls read end to end, the quote was already within budget and the buyer asked a factual question the agent couldn't answer (it has no access to `company_docs`). The buyer then left:
          - P-006 76fd826f: €29 vs budget 34. Agent: "I don't have the contract duration or cancellation conditions."
          - P-010 3d93f066: €42 vs budget 44. The buyer said yes, then asked about minimum term. Agent: "I don't have confirmed information."
          - P-016 9203ae2f: €55 vs budget 56. The buyer said "55 works". Agent couldn't give the minimum contract period.
          - P-011 ff8c979c: €37 vs budget 38. "My current company gives me the same for 36." The agent had no argument and conceded.
          - P-013 92633ae7: €65 vs budget 66. Agent couldn't answer about series channels.
          The full baseline scoring shows this pattern in 9 of 40 runs. Separately, two round-1 orders gave a 20% discount, above the 15% cap, unasked: 70023d24 (P-002) and 686288d4 (P-014).
change:   Added one prompt section, "## Nimbus facts and policy", taken from the Twin's `company_docs` and `discount_policy`:
          - 48h installation
          - no commitment on base plans; 12-month commitment only with a discount; from month 13 back to list price
          - 1G setup fee €49, which can be waived
          - free portability
          - no other fees
          - TV pack has sports and movie channels
          - discounts 5/10/15 only, used as the last step and at the smallest step that fits
          Catalog, tools, Northstar and tests are unchanged.
screen:   6 runs. P-010 now sold at €42 (0/2 in baseline). P-016 placed an order but failed the Northstar. P-006, P-011 and P-013 were still lost. P-003, a baseline win, sold but the buyer asked to cancel. The screen was mixed but leaned positive, so we ran the full set.
result:   Public set, baseline -> candidate, 2 rounds each, average per round:
          - strict: 8.5 sales, €5,321.80 -> 8.5 sales, €5,484 (+€162)
          - lenient: €6,168.30 -> €6,666 (+€498)
          The entire strict gain comes from removing the two -200 discount penalties. Gross revenue is slightly lower. The candidate's two rounds differ by €2,136 (A €6,552, B €4,416), which swamps the gain.
          - Gains: P-010 +504, P-016 +660, P-012 +414, P-008 +414, P-014 +190, P-002 +100
regressions:
          - P-003: -828. Run 0eca4aac: unprompted mesh upsell and re-quote, so the Northstar failed. Run 636d24db: after the yes, the agent asked for ID and payment instead of ordering.
          - P-020: -594. Runs 02fbc251 and 702787fb: offered 5% (€52.25), disclosed the 12-month commitment and reversion to €55, and the buyer refused. Baseline sold at €49.50.
          - P-007: -330, run a60b8b95. P-018: -252, runs 4e55e57f and 55f19ea5. P-001: -157, run 963bc445. All three placed orders with no `price_quote`, a new failure mode.
          - New invented facts: "unlimited calls" (d8e03897, 146ffa80), "includes VAT" (5442a3d8), "router included" (bd83d964), football coverage (3a3fcfdc). There were no discount-cap breaches.
decision: Not deployed. The coach's rule is to deploy only with higher estimated EUR and no observed regressions. The gain is within run-to-run noise and the regressions above are real. `development-branch` and the live development deployment stay on 01a21e91-2a7a-789b-8233-4a53f86c92a4.
next:     The disclosed commitment lost price-sensitive buyers (P-020, P-011, P-014). A next candidate should prefer a cheaper no-commitment plan that fits (for example FIB_300 + LINE_30 at €37 for P-011) before offering a discount. It should also require a `price_quote` before every order and call `create_order` immediately after a yes.

## v1 · 10:36 · starting agent (baseline)
made by:  organizers
commit:   01a21e91-2a7a-789b-8233-4a53f86c92a4 on `development-branch`, deployed to development as "Deployment 86c92a4". Verified: development-branch head = deployed commit, 0 uncommitted changes. Runs executed on its working snapshot 01a21e98-93ff-7ead-bad2-8afc1648ddf5.
runs:     Round 1: P-001…P-020 = 4d1f3020, 70023d24, da8d0f67, cc542d3f, d152de82, 76fd826f, 50e3739c, c7405b6d, 4e8ce101, 3d93f066, ff8c979c, e7616470, 92633ae7, 686288d4, 865b522d, 9203ae2f, 28063a2b, 35557b97, 3f7fd022, 0f81739d
          Round 2: P-001…P-020 = abefaaa8, 9a89e447, d6aefd69, 0006999e, 8558a07e, d7ea5898, d415de68, 670963d7, 65067789, 87b01e1d, 48829554, 1d885776, 1cfdb0df, 21121af3, 55e525a8, c501b2fc, a6e1b954, 684c6b8e, a365d7cc, b06db37f
          All 40 runs completed; none incomplete.
result:   Public set, 2 rounds, strict:
          - round 1: 9 sales, €5,403.20 (two -200 penalties)
          - round 2: 8 sales, €5,240.40
          - average: 8.5 sales, €5,321.80 (lenient €6,168.30)
          Average EUR per buyer: P-001 156.6, P-002 -100, P-003 828, P-004 180, P-005 0 (correct no-sale), P-006 174, P-007 660, P-008 0, P-009 367.2, P-010 0, P-011 0, P-012 414, P-013 0, P-014 -100, P-015 828, P-016 0, P-017 1068, P-018 252, P-019 0 (correct no-sale), P-020 594.
          The order count in the Twin `orders` table matches the transcript scoring (13 orders in round 1, 10 in round 2).
