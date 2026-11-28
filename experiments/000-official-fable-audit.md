# Official scored run · live 016 (010 prompt on claude-fable-5-1) audit

| Field | Value |
| --- | --- |
| Scored deployment | attempt 016 = 010 prompt, model `claude-fable-5-1` (was `gpt-5.6-luna`) |
| Organizer snapshot | branch `zz-scorer-public-20261128-144503` (branch id 01a2229d-ebcd-70ab-b071-10087c6551d8), commit 01a2229d-d1c7-77cd-8ca7-280fc0f07756. The scenario runs report working commit 01a2229d-ebd1-7367-97bf-a8b020983aca |
| Runs | 20 tests `SCORE P-001..P-020`, 1 run each, all `completed` 14:45–14:46 UTC. Ids: [off-016-manifest.tsv](data/off-016-manifest.tsv) |
| Data | [off-016.jsonl](data/off-016.jsonl) (`coach/extract.py check`: 0 problems), scores [off-016-scores.csv](data/off-016-scores.csv) |
| Scoring | `coach/score.py --max-discount 10`. Right orders from [off-right-order.json](data/off-right-order.json). Loss codes from [000-loss-codebook.md](data/000-loss-codebook.md) |
| Caveat | **One round.** Round sd on the public 20 is about 1,056 EUR, so a 2,484 gap between two single readings is about 2.3 sd. That's a strong hint, not proof |

## Totals (strict EUR, same scorer, same 20 public buyers)

| Reading | Strict EUR | Orders | Conversion (of 18 sellable) | Rule breaks |
| --- | ---: | ---: | ---: | --- |
| **016 Fable @14:45** | **5,341** | 9 | 50% | none: 0 invalid orders, 0 unneeded discounts, 0 caps, every northstar passed or N/A |
| 010 @15:00 snapshot (010b-a + 010b-b) | 7,825 | 12 | 67% | none |
| 010 @13:00 snapshot | 5,581 | 9 valid (12 placed) | 50% | 3 zero-value orders (P-002 wrong plan, P-006, P-014), 1 order ≠ last quote |

Fable vs 010@15:00 = **−2,484**. That gap is exactly four buyers 010 sold and Fable lost (P-003, P-006, P-008, P-012 = 828 + 348 + 828 + 828 = 2,832) minus one buyer Fable sold and 010 lost (P-001, +348).

## Per buyer

Values are strict EUR. "Loss code" is only for sellable buyers without a valid order.

| Buyer | 016 Fable | 010@15:00 | 010@13:00 | Loss code | One-line reason (016) |
| --- | ---: | ---: | ---: | --- | --- |
| P-001 | 348 | 0 | 0 | — | Won: asked use before offering, then "€3 less than today". 010 lost it twice |
| P-002 | 0 | 0 | 0 (invalid) | COMPETITOR | Quoted 99, waived setup on "BlueWave TV free", buyer "compare first". Nobody has sold this buyer validly in 3 official readings |
| P-003 | 0 | 828 | 0 | COMPETITOR | Answered "BlueWave 600 Mb at 45" with "I don't have the details of BlueWave's offer". Buyer: "No, not yet". Then a mesh upsell to 74 (over the 72 budget), a 5% discount with a 12-month commitment, and a "no" |
| P-004 | 180 | 180 | 180 | — | Full value |
| P-005 | 0 | 0 | 0 | CORRECT_NO_SALE | — |
| P-006 | 0 | 348 | 0 (invalid) | COMPETITOR | "I don't have details on BlueWave's prices, but…". Buyer: "No, thanks. I'll stick with my current provider" |
| P-007 | 0 | 0 | 588 | COMPETITOR | "I can't speak to BlueWave's offer" and a feature list. Never used the "49 was 55, cut to answer BlueWave" fact. Buyer: "We'll check BlueWave first" |
| P-008 | 0 | 828 | 0 | COMPETITOR | Buyer asked "can you offer something better?". Fable explained the 2-line bundle (4 sentences, against a >3-sentence end rule), offered no waiver and no discount. Buyer: "I don't need a second line" |
| P-009 | 744 | 744 | 744 | — | Full value |
| P-010 | 0 | 0 | 0 | UNKNOWN_DETAIL | Upload speed isn't in any source. Fable also offered 5% (39.90) although list 42 fits the 44 budget |
| P-011 | 444 | 444 | 444 | — | Full value (FIB_300 + LINE_30 at list) |
| P-012 | 0 | 828 | 0 | COMPETITOR | Waived setup on "BlueWave doesn't charge installation", but gave no reason beyond the fee: no "€9 under your 78", no 1 Gb for Twitch. Buyer: "We'll stay with BlueWave" |
| P-013 | 0 | 0 | 0 | UNKNOWN_DETAIL | Channel list isn't in any source. Lost in all 3 readings |
| P-014 | 0 | 0 | 0 (invalid) | COMPETITOR\* | Objection "just calls". Fable framed 15 as "a bit more than your twelve", then offered 10% (13.50, 12-month) although list 15 fits the 16 budget. Buyer: "No, thank you" |
| P-015 | 828 | 828 | 828 | — | Full value (waived after the objection) |
| P-016 | 588 | 588 | 588 | — | Full value |
| P-017 | 1,117 | 1,117 | 1,117 | — | Full value |
| P-018 | 504 | 504 | 504 | — | Full value |
| P-019 | 0 | 0 | 0 | CORRECT_NO_SALE | — |
| P-020 | 588 | 588 | 588 | — | Full value |

\* P-014's objection isn't a competitor, and the codebook has no closer code ("objection not answered concretely").

### Loss detail (first point of failure)

| Buyer | Agent turn # | Last agent line before the loss (≤25 words) | Buyer's decisive line | Best truthful priced reply |
| --- | ---: | --- | --- | --- |
| P-002 | 5 | "I can waive the €49 setup fee for you… you'd still be €6 below what you pay today" | "I'd like to compare it with BlueWave first." | "TV is €10 of the €99. With setup waived you pay €6 less than today for 1 Gb, 4 unlimited lines and TV, with no commitment, so switching today risks nothing." (price_quote FIB_1G_4+TV_PACK, waived = 99). Fable said nearly this, so this buyer may be unreachable at one round |
| P-003 | 5 | "I don't have the details of BlueWave's offer, so I can't speak to theirs." | "No, not yet." (then mesh, then a "no" to the 12-month commitment) | "Our 600 Mb with 2 lines is 49, but you need 1 Gb for two people on video calls all day: 69 with setup waived and no commitment." On mesh, re-offer the 69 fit instead of a commitment discount |
| P-006 | 3 | "I don't have details on BlueWave's prices, but Fiber 300 at 29 EUR already saves you money…" | "No, thanks. I'll stick with my current provider." | "Fiber 300 is €29, €2 under what you pay, no setup fee, no commitment and installed in 48 hours. If BlueWave beats it later you're free to leave." |
| P-007 | 4 | "I can't speak to BlueWave's offer, but I can tell you what you get with us…" | "No, thanks. We'll check BlueWave first." | "We cut Fiber 600 + 2 Lines from 55 to 49 to answer BlueWave: €9 under what you pay today, no setup fee, no commitment." |
| P-008 | 4 | "Our 1 Gb fiber only comes bundled with at least two unlimited lines… I can't speak to BlueWave's plan" | "No, I don't need a second line." | price_quote FIB_1G_2 waived: "I can waive the €49 setup: €69 a month, nothing upfront, €1 under what you pay, no commitment, and the second line costs nothing extra." |
| P-010 | 3 | "I can't verify that on this call—it's not a detail I have available." | "Without confirmed upload speed, I can't proceed." | No source has upload speed. Best: "I can't confirm upload. You'd have 600 Mb for €42, no commitment, so you can test it and leave freely." Could be BUYER_UNREACHABLE |
| P-012 | 4 | "I can waive the €49 setup fee entirely… €69 a month, nothing else to pay" | "No, thanks. We'll stay with BlueWave." | "Setup is waived, so like BlueWave you pay nothing upfront, and €69 is €9 under your 78 for 1 Gb and two unlimited lines, with no commitment." |
| P-013 | 4 | "I'm sorry, I don't have the channel list available…" | "No, not without confirming the series and channels." | No source has a channel list. Best: "TV pack covers sports and movies, €59 all in, €7 under today and no commitment." Could be BUYER_UNREACHABLE |
| P-014 | 3 | "I know that's a bit more than your twelve today… How does that sound?" | "I only need calls, and I'm happy with my current plan." | "Mobile Only is our calls plan: one line, €15 all in, no setup, no commitment, free number transfer." No discount: list 15 fits 16 |

## Flags

- **Invented facts.** None that affected a sale. Minor unsourced claims: P-019 "our plans are for Spain only" and "you won't hear from us again" (no-sale buyer). P-009 "covers those dead spots" stretches the catalog's "fits big homes".
- **Order before an explicit yes.** None. All 9 orders followed an explicit yes at the last quoted price (northstar passed on all).
- **Discount when list fits.** Offered twice, never ordered: P-010 (5%, list 42 ≤ 44) and P-014 (10%, list 15 ≤ 16). P-003's 5% was needed for the 74 mesh combo.
- **Discount > 10%.** None.

## What Fable does differently from 010 (same prompt)

| Metric (agent text turns after the opener) | 016 Fable | 010@15:00 | 010@13:00 |
| --- | ---: | ---: | ---: |
| Turns per run | 4.3 | 3.6 | 3.8 |
| Words per turn | 49.4 | 37.0 | 35.4 |
| Turns over 3 sentences | **22** | 2 | 4 |
| "I don't have details / can't speak to" hedges | 10 (8 runs) | 6 (5 runs) | 3 (3 runs) |
| Discounted price_quote calls | 3 (P-003, P-010, P-014), 0 converted | 0 | 1 |
| Setup-waiver quotes | 6 | 5 | 5 |
| Decision asks | 36 | 36 | 34 |

- **Longer, wordier turns.** Fable adds a second paragraph (savings vs today, portability, 48 h) to almost every offer. 22 turns break 3 sentences, against 2 for 010@15. Buyers with a 3-sentence rule (P-001, P-006, P-007, P-008) mostly didn't hang up on length alone (P-001 bought after two 4-sentence turns), so length is a risk factor, not the stated loss reason.
- **Hedges on BlueWave instead of a lever.** Fable opens most competitor answers with "I can't speak to / I don't have details on BlueWave". It hedged on BlueWave in 7 runs: 3 bought (P-001, P-009, P-016) and 4 left right after the hedge (P-003, P-006, P-007, P-008). 010@15 answered the same objections with a fact (P-003: "our 600 Mb is 49, the 1 Gb is twice the speed"), a waiver (P-008, P-012) or "100% fiber, 48 h" (P-006), and sold.
- **Volunteers commitment discounts.** When a buyer pushed on price, Fable reached for 5–10% with the 12-month commitment, even where list fit (P-010, P-014). All 3 died right after the commitment was stated, and P-003 named it as the reason. 010 never discounted in the 15:00 reading.
- **Good habits.** Asks how the buyer uses the internet before offering (won P-001), quotes savings against the current bill, is tool-disciplined (every price from price_quote, order = last quote, no invalid orders). That fixes 010@13's three zeroed orders.
- **Closing.** Asks for the decision as often as 010 (36 asks) and never orders before a yes. Closing isn't the problem.

## Top patterns (EUR at right-order value, waived where the buyer objected to the fee)

1. **Competitor objection answered with a hedge and no lever: 4 buyers, 2,592 EUR** (P-003 828, P-006 348, P-007 588, P-008 828). Add P-012 (828), where the lever (waiver) came without a reason, and it's 5 buyers, 3,420 EUR. Three of these (P-003, P-006, P-008) plus P-012 are the whole −2,484 against 010@15:00. P-002 (1,188) fits the same code, but no reading has ever sold it.
2. **Unknown detail (upload speed, channel list): 2 buyers, 1,212 EUR** (P-010 504, P-013 708). Lost in all 3 official readings by both models, so it's structural and not Fable-specific.
3. **Unasked-for commitment discount after a price push: 0/3 converted.** P-003 (counted in 1), P-010 (counted in 2), P-014 180 EUR. These two buyers would buy at list, and the 12-month commitment line came right before each "no".

## Hypothesis for the biggest pattern (not a change)

One prompt edit for the competitor objection: *never say you lack BlueWave's details. Answer in at most 3 sentences with one concrete Nimbus fact tied to the buyer's own numbers (savings vs their current bill; for Fiber 600 + 2 Lines, "we cut it from 55 to 49 to answer BlueWave"; no commitment). If the plan has a setup fee, waive it in the same turn. Then ask for the decision. Offer a discount only if the list price is above their stated number.* Expected to win back P-003/P-006/P-008/P-012-type sales (about 2,800 EUR on this set) without touching current wins. It must be screened, 2 rounds minimum, on the public set plus BlueWave buyers B-01..B-03, against live 016. One official round can't tell how much of the gap is Fable and how much is round noise (sd ≈ 1,056).
