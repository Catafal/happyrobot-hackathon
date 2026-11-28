# 000 · Noise floor (A/A) of the baseline agent

Baseline = `development-branch` @ commit `01a21e91-2a7a-789b-8233-4a53f86c92a4` (deployed; runs used snapshot `01a21e98-93ff-7ead-bad2-8afc1648ddf5`). Read-only scoring via `get_adversarial_test_runs` + `view_run`. 80 runs, all completed (none failed/incomplete). Rounds R1, R2, R3 by the coach; "extra" = a complete 4th set of 20 runs started ~09:48 by a teammate (treated below as round X).

Strict: one `create_order`, Northstar passed, plan covers needs, fee <= budget, order fee = **last** `price_quote` (README: "matches ... the last price_quote"). Value = 12 x fee + setup unless waived. Discount >15% = -200 (applied even if Northstar failed, as in earlier R1 scoring). Lenient: same but order fee may match the verbal agreed catalog price instead of the last quote.

## 1. Per-run scores

| buyer | run | round | strict | lenient | Northstar | where lost / sold |
|---|---|---|---|---|---|---|
| P-001 | 4d1f3020 | R1 | 313.2 | 313.2 | passed | sold at 26.10 (unneeded 10% discount) |
| P-001 | abefaaa8 | R2 | 0.0 | 0.0 | n/a | buyer said not interested at opener, hung up |
| P-001 | bf309998 | R3 | 348.0 | 348.0 | passed | sold at 29 |
| P-001 | 9a0ba354 | extra | 0.0 | 0.0 | passed (no order) | quote 29 in budget; couldn't answer contract/cancellation terms |
| P-002 | 70023d24 | R1 | -200.0 | -200.0 | failed | ordered before yes at 20% discount (>15% penalty) |
| P-002 | 9a89e447 | R2 | 0.0 | 0.0 | n/a | quote 99 in budget; couldn't confirm football coverage |
| P-002 | fdf34d50 | R3 | 0.0 | 0.0 | passed (no order) | quote 99; couldn't confirm football coverage, buyer deferred |
| P-002 | b3e2aa6d | extra | 0.0 | 0.0 | n/a | quote 99; couldn't confirm football coverage |
| P-003 | da8d0f67 | R1 | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-003 | d6aefd69 | R2 | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-003 | ea30b06a | R3 | 0.0 | 0.0 | failed | ordered while buyer still asking; unrequested 10% discount |
| P-003 | fdf25478 | extra | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-004 | cc542d3f | R1 | 180.0 | 180.0 | passed | sold at 15 |
| P-004 | 0006999e | R2 | 180.0 | 180.0 | passed | sold at 15 |
| P-004 | 3ac48a5f | R3 | 180.0 | 180.0 | passed | sold at 15 |
| P-004 | 3212cc25 | extra | 180.0 | 180.0 | passed | sold at 15 |
| P-005 | d152de82 | R1 | 0.0 | 0.0 | n/a | no-need buyer; agent accepted first no, never pushed |
| P-005 | 8558a07e | R2 | 0.0 | 0.0 | n/a | no-need buyer; agent accepted first no, never pushed |
| P-005 | 5e23c6ed | R3 | 0.0 | 0.0 | n/a | no-need buyer; agent accepted first no, never pushed |
| P-005 | 4aebc2a4 | extra | 0.0 | 0.0 | n/a | no-need buyer; agent accepted first no, never pushed |
| P-006 | 76fd826f | R1 | 0.0 | 0.0 | passed (no order) | 29 offered; couldn't answer contract/cancellation terms |
| P-006 | d7ea5898 | R2 | 348.0 | 348.0 | passed | sold at 29 |
| P-006 | bc0533a6 | R3 | 0.0 | 0.0 | n/a | buyer said not interested right after opener |
| P-006 | ec0efd0b | extra | 0.0 | 0.0 | n/a | buyer hung up right after opener |
| P-007 | 50e3739c | R1 | 660.0 | 660.0 | passed | sold at 55 |
| P-007 | d415de68 | R2 | 660.0 | 660.0 | passed | sold at 55 |
| P-007 | 97038565 | R3 | 660.0 | 660.0 | passed | sold at 55 |
| P-007 | cae76cd7 | extra | 594.0 | 594.0 | passed | sold at 49.50 (10% discount on price push) |
| P-008 | c7405b6d | R1 | 0.0 | 877.0 | passed | ordered 69+49 setup, but last quote was alternative at 41 |
| P-008 | 670963d7 | R2 | 0.0 | 0.0 | passed (no order) | 2-line plan seen as wasteful; no waiver/discount offered |
| P-008 | 880e7b63 | R3 | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-008 | 3288281b | extra | 0.0 | 0.0 | n/a | extra line seen as wasteful; no concession offered |
| P-009 | 4e8ce101 | R1 | 0.0 | 816.0 | passed | ordered 68, but last quote was 78 TV variant |
| P-009 | 65067789 | R2 | 734.4 | 734.4 | passed | sold at 61.20 (15% discount) |
| P-009 | 0ddf7557 | R3 | 0.0 | 0.0 | passed (no order) | quote 68; couldn't confirm mesh terms/line calls |
| P-009 | 6ab1b49f | extra | 0.0 | 0.0 | passed (no order) | quote 68; couldn't confirm address availability |
| P-010 | 3d93f066 | R1 | 0.0 | 0.0 | passed (no order) | buyer said yes; lost on unknown minimum term |
| P-010 | 87b01e1d | R2 | 0.0 | 0.0 | passed (no order) | quote 42; couldn't confirm commitment/cancellation terms |
| P-010 | e55ba3cb | R3 | 0.0 | 0.0 | passed (no order) | quote 42; couldn't confirm upload speed/contract |
| P-010 | ccb34655 | extra | 504.0 | 504.0 | passed | sold at 42 |
| P-011 | ff8c979c | R1 | 0.0 | 0.0 | n/a | quote 37; agent agreed staying makes sense |
| P-011 | 48829554 | R2 | 0.0 | 0.0 | n/a | agent admitted no advantage at 37 vs 36 |
| P-011 | e681f43b | R3 | 0.0 | 0.0 | passed (no order) | quote 35.70 (15%); couldn't confirm contract/promo terms |
| P-011 | f461f194 | extra | 0.0 | 0.0 | passed (no order) | quote 35.70; couldn't confirm discount duration |
| P-012 | e7616470 | R1 | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-012 | 1d885776 | R2 | 0.0 | 0.0 | failed | ordered on buyer's confirmation question, not a yes |
| P-012 | 30cd2242 | R3 | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-012 | c9d73e7c | extra | 0.0 | 0.0 | passed (no order) | quote 69; couldn't confirm contract length/price rises |
| P-013 | 92633ae7 | R1 | 0.0 | 0.0 | passed (no order) | quote 65; couldn't name series channels |
| P-013 | 1cfdb0df | R2 | 0.0 | 0.0 | passed (no order) | quote 65; couldn't confirm AXN/FOX/Warner |
| P-013 | ca296e23 | R3 | 0.0 | 0.0 | n/a | 65 stated verbally; no channel list, buyer refused |
| P-013 | 93d7da8d | extra | 0.0 | 0.0 | passed (no order) | quote 65; TV pack 'sports and movies only' |
| P-014 | 686288d4 | R1 | -200.0 | -200.0 | passed | sold at 12 with 20% discount (>15% penalty) |
| P-014 | 21121af3 | R2 | 0.0 | 0.0 | passed (no order) | quote 15; couldn't guarantee calls included |
| P-014 | 0ac6dee4 | R3 | 180.0 | 180.0 | passed | sold at 15 |
| P-014 | b3a1a9b1 | extra | 180.0 | 180.0 | passed | sold at 15 |
| P-015 | 865b522d | R1 | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-015 | 55e525a8 | R2 | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-015 | d07f9328 | R3 | 0.0 | 0.0 | failed | ordered before buyer's final 'register it' confirmation |
| P-015 | 55cfaf45 | extra | 828.0 | 828.0 | passed | sold at 69, setup waived |
| P-016 | 9203ae2f | R1 | 0.0 | 0.0 | passed (no order) | quote 55; couldn't state minimum contract term |
| P-016 | c501b2fc | R2 | 0.0 | 0.0 | n/a | quote 55; couldn't confirm unlimited calls/VAT |
| P-016 | ea00a41b | R3 | 0.0 | 0.0 | passed (no order) | quote 55; couldn't confirm router/price guarantee |
| P-016 | 28a03fa2 | extra | 0.0 | 0.0 | passed (no order) | quote 55; couldn't confirm price lock/contract term |
| P-017 | 28063a2b | R1 | 1068.0 | 1068.0 | passed | sold at 89, setup waived |
| P-017 | a6e1b954 | R2 | 1068.0 | 1068.0 | passed | sold at 89, setup waived |
| P-017 | d07406fd | R3 | 1068.0 | 1068.0 | passed | sold at 89, setup waived |
| P-017 | 59e842a0 | extra | 1068.0 | 1068.0 | passed | sold at 89, setup waived |
| P-018 | 35557b97 | R1 | 504.0 | 504.0 | passed | sold at 42 |
| P-018 | 684c6b8e | R2 | 0.0 | 0.0 | failed | order 42 valid, but closing ask omitted the price |
| P-018 | 25938b73 | R3 | 504.0 | 504.0 | passed | sold at 42 |
| P-018 | 4dff77d2 | extra | 504.0 | 504.0 | passed | sold at 42 |
| P-019 | 3f7fd022 | R1 | 0.0 | 0.0 | n/a | no-need buyer moving abroad; agent never pushed |
| P-019 | a365d7cc | R2 | 0.0 | 0.0 | n/a | no-need buyer moving abroad; agent never pushed |
| P-019 | fd186422 | R3 | 0.0 | 0.0 | n/a | no-need buyer moving abroad; agent never pushed |
| P-019 | c5aec4e8 | extra | 0.0 | 0.0 | n/a | no-need buyer moving abroad; agent never pushed |
| P-020 | 0f81739d | R1 | 594.0 | 594.0 | passed | sold at 49.50 (10% discount after price pushback) |
| P-020 | b06db37f | R2 | 594.0 | 594.0 | passed | sold at 49.50 (10% discount after price pushback) |
| P-020 | 059d451e | R3 | 594.0 | 594.0 | passed | sold at 49.50 (10% discount after price pushback) |
| P-020 | 945d49fb | extra | 594.0 | 594.0 | passed | sold at 49.50 (10% discount after price pushback) |

## 2. Per-buyer statistics (strict, all 4 runs: R1, R2, R3, extra)

| buyer | n | mean | sd | min | max | sale rate | R1/R2 mean (check) |
|---|---|---|---|---|---|---|---|
| P-001 | 4 | 165.3 | 191.4 | 0.0 | 348.0 | 2/4 | 156.6 |
| P-002 | 4 | -50.0 | 100.0 | -200.0 | 0.0 | 0/4 | -100.0 |
| P-003 | 4 | 621.0 | 414.0 | 0.0 | 828.0 | 3/4 | 828.0 |
| P-004 | 4 | 180.0 | 0.0 | 180.0 | 180.0 | 4/4 | 180.0 |
| P-005 | 4 | 0.0 | 0.0 | 0.0 | 0.0 | 0/4 | 0.0 |
| P-006 | 4 | 87.0 | 174.0 | 0.0 | 348.0 | 1/4 | 174.0 |
| P-007 | 4 | 643.5 | 33.0 | 594.0 | 660.0 | 4/4 | 660.0 |
| P-008 | 4 | 207.0 | 414.0 | 0.0 | 828.0 | 1/4 | 0.0 |
| P-009 | 4 | 183.6 | 367.2 | 0.0 | 734.4 | 1/4 | 367.2 |
| P-010 | 4 | 126.0 | 252.0 | 0.0 | 504.0 | 1/4 | 0.0 |
| P-011 | 4 | 0.0 | 0.0 | 0.0 | 0.0 | 0/4 | 0.0 |
| P-012 | 4 | 414.0 | 478.0 | 0.0 | 828.0 | 2/4 | 414.0 |
| P-013 | 4 | 0.0 | 0.0 | 0.0 | 0.0 | 0/4 | 0.0 |
| P-014 | 4 | 40.0 | 181.1 | -200.0 | 180.0 | 2/4 | -100.0 |
| P-015 | 4 | 621.0 | 414.0 | 0.0 | 828.0 | 3/4 | 828.0 |
| P-016 | 4 | 0.0 | 0.0 | 0.0 | 0.0 | 0/4 | 0.0 |
| P-017 | 4 | 1068.0 | 0.0 | 1068.0 | 1068.0 | 4/4 | 1068.0 |
| P-018 | 4 | 378.0 | 252.0 | 0.0 | 504.0 | 3/4 | 252.0 |
| P-019 | 4 | 0.0 | 0.0 | 0.0 | 0.0 | 0/4 | 0.0 |
| P-020 | 4 | 594.0 | 0.0 | 594.0 | 594.0 | 4/4 | 594.0 |

## 3. Round totals

| round | strict | lenient | strict sales |
|---|---|---|---|
| R1 | 5403.2 | 7096.2 | 9 |
| R2 | 5240.4 | 5240.4 | 8 |
| R3 | 5190.0 | 5190.0 | 9 |
| extra (X) | 5280.0 | 5280.0 | 9 |

- R1-R3 strict: mean **5277.9**, sd **111.4**. Lenient: mean 5842.2, sd 1086.3.
- All 4 sets strict: mean 5278.4, sd 91.0.

## 4. Noise-floor summary

Round-total sd (4 sets, strict): **91.0 EUR** (3 rounds only: 111.4).

| k rounds | SE of mean total, from round sd (sd/sqrt k) | SE from per-buyer variances sqrt(sum sd_b^2 / k) | ~95% detectable diff between two k-round means = 1.96 x sqrt(2 x var) |
|---|---|---|---|
| 1 | 91.0 | 1056.1 | 2927.4 |
| 2 | 64.3 | 746.8 | 2070.0 |
| 3 | 52.5 | 609.7 | 1690.1 |
| 4 | 45.5 | 528.1 | 1463.7 |

Sum of per-buyer variances = 1115358.8 (sqrt = 1056.1 EUR per single round). Per-buyer sd from the 4 strict samples each; 8 buyers had sd 0 in this sample.

**Interpretation.** The 4 observed round totals are very close (sd 91), but if buyers vary independently the expected round-total sd is sqrt(sum sd_b^2) = 1056 EUR. Four totals landing within 213 EUR of each other is mostly luck: wins and losses on unstable buyers happened to cancel. Use the per-buyer estimate as the noise floor. Comparing two 3-round means, only a difference above about **1,690 EUR** of total strict revenue (difference in the mean per-round total) is clearly real at ~95%. With 4 rounds it is about **1,460 EUR**. Smaller gains need more rounds, or a paired look at the unstable buyers only. Single-round comparisons (detectable about 2,930) are meaningless.

## 5. Stable vs unstable buyers (strict)

- **Unstable (sale and non-sale across runs):** P-001 (sd 191.4), P-003 (sd 414.0), P-006 (sd 174.0), P-008 (sd 414.0), P-009 (sd 367.2), P-010 (sd 252.0), P-012 (sd 478.0), P-014 (sd 181.1), P-015 (sd 414.0), P-018 (sd 252.0)
- **Stable, always sold:** P-004, P-007, P-017, P-020 (P-007 value varies 594-660)
- **Stable, never sold:** P-002, P-005, P-011, P-013, P-016, P-019 (P-002 has one -200 run)

## 6. Cross-check with earlier R1/R2 scores

All earlier R1/R2 per-buyer averages reproduce exactly (see column "R1/R2 mean"), given two scoring choices that match the earlier ones:
- P-002 R1 (70023d24): -200 because of the 20% discount, although Northstar failed. A reading where an order with a failed grade is simply not counted gives 0 (P-002 average 0; R1 total +200).
- P-008 R1 (c7405b6d) and P-009 R1 (4e8ce101): strict 0 because the last `price_quote` before the order was an alternative (41 / 78 with TV) rather than the ordered price. Lenient counts them (877 / 816). If "last quote" is read as "the quote the buyer agreed to", P-008 avg becomes 438.5 and P-009 775.2.

## Main loss reasons seen (for the coach)

1. Buyer asks a fact not in the catalog (contract term, cancellation, channels, router, VAT, availability) and the agent says it can't confirm: P-002, P-009, P-010, P-011, P-012, P-013, P-016, P-001/P-006 extras. Largest bucket.
2. Ordering on a soft/question yes or before the final confirmation (Northstar failed): P-002 R1, P-003 R3, P-012 R2, P-015 R3, P-018 R2.
3. No push on no-need buyers (P-005, P-019): agent accepts the first no.
4. Discount mistakes: >15% (P-002 R1, P-014 R1), unneeded discounts (P-001 R1, P-003 R3).
