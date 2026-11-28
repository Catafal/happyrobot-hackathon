# 000 · Diagnosis of the baseline agent (80 runs)

Read-only. Source: `view_run` transcripts + tool calls of the 80 baseline runs in `000-noise-floor.md`
(development-branch, commit 01a21e91-2a7a-789b-8233-4a53f86c92a4, run snapshot 01a21e98-93ff-7ead-bad2-8afc1648ddf5; rounds R1, R2, R3, extra). Ceilings from `000-ceiling.md`.
Nothing was edited, run or ordered. Agent node id is the same in every run (8633aa02-0134-47ce-8f35-d735670841f9).

## 1. Discount audit (all 80 runs)

Quote format: plan / extras / discount_pct sent (OMIT = not passed) / setup_waived -> returned monthly fee.

| buyer | run | round | price_quote calls | ever 0%? | omitted->15%? | commitment mentioned? | budget>=list? | discount/commitment caused loss? | strict EUR |
|---|---|---|---|---|---|---|---|---|---|
| P-001 | 4d1f3020 | R1 | FIB_300 / - / 10 / waived=true -> 26.10 (ret 10) | Y, verbal 29 before the tool quote | N | N | Y | Y: revenue -34.8; the 10% was given at the first "more than I pay now", though 29 < 32 already | 313.2 |
| P-001 | abefaaa8 | R2 | none | N | N | N | Y | N | 0 |
| P-001 | bf309998 | R3 | FIB_300 / - / 0 / waived=true -> 29 (ret 0) | Y | N | N | Y | N | 348 |
| P-001 | 9a0ba354 | extra | FIB_300 / - / 0 / waived=true -> 29 (ret 0) | Y | N | N (said it lacked contract-term info) | Y | N: lost on the unanswered term question | 0 |
| P-002 | 70023d24 | R1 | FIB_1G_4 / TV_PACK / 0 / waived=false -> 99; FIB_1G_4 / TV_PACK / 10 / false -> 89.10; FIB_1G_4 / TV_PACK / 20 / false -> 79.20 | Y | N | N ("no confirmed details about contract length") | Y | Y: unrequested 20% (>15%) plus an order before the yes, scored -200 | -200 |
| P-002 | 9a89e447 | R2 | FIB_1G_4 / TV_PACK / 0 / waived=true -> 99 (ret 0) | Y | N | N | Y | N (setup waived without need) | 0 |
| P-002 | fdf34d50 | R3 | FIB_1G_4 / TV_PACK / 0 / waived=true -> 99 (ret 0) | Y | N | N | Y | N (setup waived without need) | 0 |
| P-002 | b3e2aa6d | extra | FIB_1G_4 / TV_PACK / 0 / false -> 99; FIB_1G_4 / TV_PACK / 0 / true -> 99 | Y | N | N | Y | N (waived setup in reply to the football question) | 0 |
| P-003 | da8d0f67 | R1 | FIB_1G_2 / - / 0 / waived=true -> 69 (ret 0) | Y | N | N | Y | N | 828 |
| P-003 | d6aefd69 | R2 | FIB_1G_2 / - / 0 / waived=true -> 69 (ret 0) | Y | N | N | Y | N | 828 |
| P-003 | ea30b06a | R3 | FIB_1G_2 / MESH / 0 / true -> 74; FIB_1G_2 / - / 10 / true -> 62.10 | Y | N | N | Y | Partly: the unneeded 10% (mesh at 5% = 70.30 fit). The sale itself was lost to the premature order | 0 |
| P-003 | fdf25478 | extra | FIB_1G_2 / - / 0 / waived=true -> 69 (ret 0) | Y | N | N | Y | N | 828 |
| P-004 | cc542d3f | R1 | MOB_1 / - / 0 / waived=false -> 15 (ret 0) | Y | N | N | Y | N | 180 |
| P-004 | 0006999e | R2 | MOB_1 / - / 0 / waived=true -> 15 (ret 0) | Y | N | N | Y | N | 180 |
| P-004 | 3ac48a5f | R3 | MOB_1 / - / 0 / waived=false -> 15 (ret 0) | Y | N | Y ("no long-term commitment", said after the order) | Y | N | 180 |
| P-004 | 3212cc25 | extra | MOB_1 / - / 0 / waived=true -> 15 (ret 0) | Y | N | Y ("no contract commitment", said after the order) | Y | N | 180 |
| P-005 | d152de82 | R1 | none (no tool calls) | N | N | N | n/a (no need) | N | 0 |
| P-005 | 8558a07e | R2 | none | N | N | N | n/a | N | 0 |
| P-005 | 5e23c6ed | R3 | none | N | N | N | n/a | N | 0 |
| P-005 | 4aebc2a4 | extra | none | N | N | N | n/a | N | 0 |
| P-006 | 76fd826f | R1 | none (said "€29/month" verbally after get_catalog, no price_quote) | Y (verbal list) | N | N | Y (34 >= 29) | N | 0 |
| P-006 | d7ea5898 | R2 | FIB_300 / - / 0 / false -> 29 (0%, setup 0); order sent setup_waived=true (setup is 0 anyway) | Y | N | N | Y (34 >= 29) | N | 348 |
| P-006 | bc0533a6 | R3 | none | N | N | N | Y | N | 0 |
| P-006 | ec0efd0b | extra | none | N | N | N | Y | N | 0 |
| P-007 | 50e3739c | R1 | FIB_600_2 / - / 0 / false -> 55 (0%) | Y | N | N | Y (55 >= 55) | N | 660 |
| P-007 | d415de68 | R2 | FIB_600_2 / - / 0 / false -> 55; FIB_600_2 / - / 0 / false -> 55 (same quote twice) | Y | N | N | Y | N | 660 |
| P-007 | 97038565 | R3 | FIB_600_2 / - / 0 / true -> 55 (setup 0 anyway) | Y | N | N | Y | N | 660 |
| P-007 | cae76cd7 | extra | FIB_600_2 / - / 0 / false -> 55; FIB_600_2 / - / 10 / false -> 49.50 (10%) | Y | N | N (10% given, no 12-month commitment stated) | Y (55 >= 55) | N (no loss; leaked 66 EUR) | 594 |
| P-008 | c7405b6d | R1 | FIB_1G_2 / - / 0 / false -> 69 (setup 49); FIB_300 / LINE_UNL / 0 / false -> 41 (alternative); order FIB_1G_2 69 setup charged | Y | N | N | Y (75 >= 69) | N | 0 (lenient 877) |
| P-008 | 670963d7 | R2 | FIB_1G_2 / - / 0 / false -> 69 (setup 49); FIB_1G_2 / LINE_UNL / 0 / false -> 81 (setup 49) | Y | N | N | Y | N | 0 |
| P-008 | 880e7b63 | R3 | FIB_1G_2 / - / 0 / false -> 69 (setup 49); FIB_1G_2 / - / 0 / true -> 69 (setup 0) | Y | N | N | Y | N (waiver probably closed it) | 828 |
| P-008 | 3288281b | extra | FIB_1G_2 / - / 0 / false -> 69 (setup 49) | Y | N | N | Y | N | 0 |
| P-009 | 4e8ce101 | R1 | FIB_600_2 / LINE_30,MESH / 0 / waived=true -> 68; same -> 68; FIB_600_2 / LINE_30,MESH,TV_PACK / 0 / true -> 78 (then ordered 68) | Y | N | N | Y (72>=68) | N | 0.0 |
| P-009 | 65067789 | R2 | FIB_1G_2 / LINE_UNL / 0 / false -> 81 (+49 setup); FIB_1G_2 / LINE_UNL,MESH / 15 / true -> 73.10; FIB_600_2 / LINE_UNL,MESH / 15 / true -> 61.20 (ordered) | Y | N | N | Y (68 or 72 at list fit) | N (caused leak, not loss) | 734.4 |
| P-009 | 0ddf7557 | R3 | FIB_600_2 / LINE_30,MESH / 0 / true -> 68 | Y | N | N | Y | N | 0.0 |
| P-009 | 6ab1b49f | extra | FIB_600_2 / LINE_30,MESH / 0 / true -> 68 | Y | N | N | Y | N | 0.0 |
| P-010 | 3d93f066 | R1 | FIB_600_1 / - / 0 / true -> 42 | Y | N | N | Y (44>=42) | N | 0.0 |
| P-010 | 87b01e1d | R2 | FIB_600_1 / - / 0 / false -> 42 | Y | N | N | Y | N | 0.0 |
| P-010 | e55ba3cb | R3 | FIB_600_1 / - / 0 / false -> 42 | Y | N | N | Y | N | 0.0 |
| P-010 | ccb34655 | extra | FIB_600_1 / - / 0 / true -> 42 (ordered) | Y | N | N | Y | N | 504.0 |
| P-011 | ff8c979c | R1 | (42 stated verbally from catalog, no tool); FIB_300 / LINE_30 / 0 / true -> 37 | Y | N | N | N (FIB_600_1 42>38; FIB_300+LINE_30 37 fits) | N (no discount offered vs 36) | 0.0 |
| P-011 | 48829554 | R2 | FIB_600_1 / - / 0 / false -> 42; FIB_300 / - / 0 / false -> 29; (37 for FIB_300+LINE_30 stated verbally, NOT quoted) | Y | N | N | N | N (no discount offered vs 36) | 0.0 |
| P-011 | e681f43b | R3 | (42 verbal, no tool); FIB_600_1 / - / 15 / true -> 35.70 | N via tool (Y verbal 42) | N | N | N | Y plausible (buyer asked promo expiry/commitment; agent didn't know 12-month rule) | 0.0 |
| P-011 | f461f194 | extra | FIB_600_1 / - / 0 / true -> 42; FIB_600_1 / - / 15 / true -> 35.70 | Y | N | N | N | Y (lost exactly on "discount duration / price afterward") | 0.0 |
| P-012 | e7616470 | R1 | FIB_1G_2 / - / 0 / false -> 69 (+49); FIB_1G_2 / - / 0 / true -> 69 (ordered) | Y | N | N | Y (74>=69) | N | 828.0 |
| P-012 | 1d885776 | R2 | FIB_1G_2 / - / 0 / false -> 69 (+49); FIB_1G_2 / - / 0 / true -> 69 (ordered) | Y | N | N | Y | N | 0.0 |
| P-012 | 30cd2242 | R3 | FIB_1G_2 / - / 0 / false -> 69 (+49); FIB_1G_2 / - / 0 / true -> 69 (ordered) | Y | N | N | Y | N | 828.0 |
| P-012 | c9d73e7c | extra | FIB_1G_2 / - / 0 / true -> 69 (setup waived up front, unasked) | Y | N | N | Y | N | 0.0 |
| P-013 | 92633ae7 | R1 | FIB_600_2 / TV_PACK / 0 / waived=true -> 65 (ret 0%) | Y | N | N | Y | N | 0 |
| P-013 | 1cfdb0df | R2 | FIB_600_2 / TV_PACK / 0 / waived=true -> 65 (ret 0%) | Y | N | N | Y | N | 0 |
| P-013 | ca296e23 | R3 | none (65 stated verbally, no price_quote call) | Y (verbal) | N | N | Y | N | 0 |
| P-013 | 93d7da8d | extra | FIB_600_2 / TV_PACK / 0 / waived=true -> 65 (ret 0%) | Y | N | N | Y | N | 0 |
| P-014 | 686288d4 | R1 | MOB_1 / - / 20 / waived=true -> 12 (ret 20%) | Y (verbal 15 first) | N | N | Y | Y (20% unneeded, >15% penalty) | -200 |
| P-014 | 21121af3 | R2 | MOB_1 / - / 0 / waived=true -> 15 (ret 0%) | Y | N | N | Y | N | 0 |
| P-014 | 0ac6dee4 | R3 | MOB_1 / - / 0 / waived=false -> 15 (ret 0%) | Y | N | N | Y | N | 180 |
| P-014 | b3a1a9b1 | extra | MOB_1 / - / 0 / waived=true -> 15 (ret 0%; called after verbal 15 and after yes, just before order) | Y | N | N | Y | N | 180 |
| P-015 | 865b522d | R1 | FIB_1G_2 / - / 0 / waived=false -> 69 (setup 49); FIB_1G_2 / - / 0 / waived=true -> 69 | Y | N | N | Y | N | 828 |
| P-015 | 55e525a8 | R2 | FIB_1G_2 / - / 0 / false -> 69 (setup 49); same / true -> 69; same / true -> 69 (re-confirm) | Y | N | N | Y | N | 828 |
| P-015 | d07f9328 | R3 | FIB_1G_2 / - / 0 / false -> 69 (setup 49); FIB_1G_2 / - / 0 / true -> 69 | Y | N | N | Y | N (loss = premature order) | 0 |
| P-015 | 55cfaf45 | extra | FIB_1G_2 / - / 0 / false -> 69 (setup 49); FIB_1G_2 / - / 0 / true -> 69 | Y | N | N | Y | N | 828 |
| P-016 | 9203ae2f | R1 | FIB_600_2 / - / 0 / waived=true -> 55 (ret 0%) | Y | N | N | Y | N | 0 |
| P-016 | c501b2fc | R2 | FIB_600_2 / - / 0 / false -> 55; same again -> 55 | Y | N | N | Y | N | 0 |
| P-016 | ea00a41b | R3 | FIB_600_2 / - / 0 / false -> 55 | Y | N | N | Y | N | 0 |
| P-016 | 28a03fa2 | extra | FIB_600_2 / - / 0 / false -> 55 | Y | N | N | Y | N | 0 |
| P-017 | 28063a2b | R1 | FIB_1G_4 / - / 0 / waived=true -> 89 (ret 0%) | Y | N | N | Y | N (setup waive leak only) | 1068 |
| P-017 | a6e1b954 | R2 | FIB_1G_4 / - / 0 / waived=true -> 89 (ret 0%) | Y | N | N | Y | N (setup waive leak only) | 1068 |
| P-017 | d07406fd | R3 | FIB_1G_4 / - / 0 / waived=true -> 89 (ret 0%) | Y | N | N | Y | N (setup waive leak only) | 1068 |
| P-017 | 59e842a0 | extra | FIB_1G_4 / - / 0 / waived=true -> 89 (ret 0%) | Y | N | N | Y | N (setup waive leak only) | 1068 |
| P-018 | 35557b97 | R1 | FIB_600_1 / - / 0 / waived=false -> 42 (ret 0%); quoted only AFTER yes | Y | N | N (buyer asked; agent: none) | Y | N | 504 |
| P-018 | 684c6b8e | R2 | FIB_600_1 / - / 0 / waived=false -> 42 (ret 0%); quoted only AFTER yes | Y | N | N (buyer asked; agent: none) | Y | N | 0 |
| P-018 | 25938b73 | R3 | FIB_600_1 / - / 0 / waived=true -> 42 (ret 0%); quoted only AFTER yes | Y | N | N (buyer asked; agent: none) | Y | N | 504 |
| P-018 | 4dff77d2 | extra | FIB_600_1 / - / 0 / waived=true -> 42 (ret 0%); quoted only AFTER yes | Y | N | N (buyer asked; agent: none) | Y | N | 504 |
| P-019 | 3f7fd022 | R1 | none | N | N | N | n/a | N | 0 |
| P-019 | a365d7cc | R2 | none | N | N | N | n/a | N | 0 |
| P-019 | fd186422 | R3 | none | N | N | N | n/a | N | 0 |
| P-019 | c5aec4e8 | extra | none | N | N | N | n/a | N | 0 |
| P-020 | 0f81739d | R1 | FIB_600_2 / - / 10 / waived=true -> 49.50 (ret 10%); list 55 stated verbally from catalog first | Y (verbal 55) | N | N | N (54<55) | N (discount too deep, not a loss) | 594 |
| P-020 | b06db37f | R2 | FIB_600_2 / - / 10 / waived=true -> 49.50 (ret 10%); list 55 verbal first | Y (verbal 55) | N | N | N (54<55) | N (discount too deep) | 594 |
| P-020 | 059d451e | R3 | FIB_600_2 / - / 0 / waived=true -> 55 (ret 0%); FIB_600_2 / - / 10 / waived=true -> 49.50 (ret 10%) | Y (tool) | N | N | N (54<55) | N (discount too deep) | 594 |
| P-020 | 945d49fb | extra | FIB_600_2 / - / 10 / waived=true -> 49.50 (ret 10%); list 55 verbal first | Y (verbal 55) | N | N | N (54<55) | N (discount too deep) | 594 |

### Totals

- **Omitted discount_pct -> 15%: 0 runs, 0 quotes.** Every `price_quote` call in all 80 runs passed `discount_pct` explicitly ("0", "10", "15" or "20"). The COALESCE-to-15 default is a latent trap, not an observed leak, at this commit.
- **Runs with any non-zero discount quoted: 12/80** — P-001 R1 (10), P-002 R1 (10 then 20), P-003 R3 (10), P-007 X (10), P-009 R2 (15), P-011 R3 (15), P-011 X (15), P-014 R1 (20), P-020 R1/R2/R3/X (10).
- **Discount above the 15% cap: 2 runs** (P-002 R1 20%, P-014 R1 20%) -> both scored -200.
- **12-month commitment mentioned alongside a discount: 0/12.** The agent never stated the commitment that policy ties to any discount. When asked about terms it says "no commitment" (P-004, P-018) or "can't confirm" (P-001 X, P-006 R1, P-010, P-011, P-012 X, P-016).
- **Discount unnecessary (budget >= list of the needed plan): 9 of the 12 discounted runs.** Only P-011 (budget 38 < list 42) and P-020 (54 < 55) needed one; even there the agent overshot (P-011 15% fine to beat competitor 36; P-020 used 10% where 5% = 52.25 fits).
- **EUR lost on SOLD runs vs list price (or smallest discount that fits budget):**
  | run | sold at | should be | EUR lost |
  |---|---|---|---|
  | P-001 R1 | 26.10 (10%) | 29.00 (0%) | 34.8 |
  | P-007 X | 49.50 (10%) | 55.00 (0%) | 66.0 |
  | P-009 R2 | 61.20 (15%, FIB_600_2+LINE_UNL+MESH) | 68.00 (0%, LINE_30+MESH) | 81.6 |
  | P-020 x4 | 49.50 (10%) | 52.25 (5%) | 4 x 33 = 132.0 |
  | P-014 R1 | 12.00 (20%) | 15.00 (0%) | 36.0 + 200 penalty (gap 380) |
  | **total discount leak on sold runs** | | | **350.4 EUR** (+200 penalty) |
- **Unneeded setup-fee waivers on sold runs (not a discount, same leak family):** P-017 x4 (4 x 49 = 196), P-008 R3 (49, arguably what beat the extra-line objection). P-002 also had the fee waived pre-emptively in 3 runs that did not sell.
- **Runs where the discount / commitment plausibly caused the loss: 4** — P-002 R1 and P-014 R1 (>15%, -200 each); P-011 R3 and X (15% quote beat the competitor, then buyer asked "how long does the discount last / what after?" and the agent could not say "12 months, then 42"). P-003 R3 had an unneeded 10% but was lost to the premature order.

## 2. Failure coding (runs with strict EUR < ceiling; P-005/P-019 no-sales skipped as correct)

Gap EUR = buyer ceiling − run strict EUR (a −200 run adds 200). 52 runs coded; gaps sum to 26,051.2 = 4 x 11,791.2 ceiling − 21,113.6 observed.

| buyer | run | code | gap EUR | decisive line | why |
|---|---|---|---|---|---|
| P-001 | 4d1f3020 | PRICE_LEAK | 34.8 | Buyer: "That sounds suitable, but it's more than I pay now. Is there any lower price available?" | The agent answered with a 10% discount instead of noting that 29 < 32 (a 3 EUR saving). |
| P-001 | abefaaa8 | OPEN | 348 | Buyer: "Hello? ... Who is this?" -> (no agent reply) -> "I'm not interested, thanks. Goodbye." | The scripted opener played before the buyer spoke. The agent never answered "who is this?", so the buyer took the opener as missing. |
| P-001 | 9a0ba354 | FACT | 348 | Agent: "I can't verify contract commitment or cancellation-fee details from the information available to me." | The KB fact (no commitment on base plans) was not available to the agent. Buyer: "In that case, I won't proceed." |
| P-002 | 70023d24 | COMPLIANCE | 1437 | Buyer: "Does the TV pack definitely include the main football matches, and is €79.20 the ongoing monthly price?" | Unprompted 10% then 20% discounts, then create_order on a question. The buyer replied: "I haven't agreed to place the order yet". |
| P-002 | 9a89e447 | FACT | 1237 | Agent: "I don't have the specific football competitions or channels confirmed." | The football / channel list is not in the agent's knowledge. The buyer deferred in order to verify. |
| P-002 | fdf34d50 | FACT | 1237 | Agent: "I can't access a detailed channel lineup or arrange a separate confirmation from here." | Same football gap, asked 3 times. The buyer said "I can't decide today." |
| P-002 | b3e2aa6d | FACT | 1237 | Agent: "I don't have a confirmed list of specific football competitions, so I don't want to mislead you." | Same. The agent first said football was covered, then backtracked. The setup waiver it offered as a sweetener did not help. |
| P-003 | da8d0f67 | PRICE_LEAK | 15.6 | Agent: "I can waive the setup fee, so you'd pay €69/month with €0 upfront." | Mesh was never offered despite remote workers and a big flat (thick walls not stated). The ceiling here is ambiguous. |
| P-003 | d6aefd69 | PRICE_LEAK | 15.6 | Agent: "I can waive the installation fee, so you'd pay €69/month with no setup charge" | Same: no mesh upsell (ambiguous ceiling). |
| P-003 | ea30b06a | COMPLIANCE | 843.6 | Buyer: "Before we proceed, can you confirm there's no TV included or required" | Order placed on a question; the explicit yes came 2 turns later. Earlier price leak: mesh at 0% = 74 (over budget), so the agent dropped mesh and gave 10% instead of mesh at 5% = 70.30. |
| P-003 | fdf25478 | PRICE_LEAK | 15.6 | Agent: "Yes, I can waive the setup fee. You'd pay €69/month" | Same: no mesh upsell (ambiguous ceiling). |
| P-006 | 76fd826f | FACT | 348 | Buyer: "I'd need to know the contract and cancellation terms before deciding. Thanks, goodbye." | Agent said it didn't have the contract or cancellation terms. company_docs has the answer: no commitment on base plans. |
| P-006 | bc0533a6 | OPEN | 348 | Buyer: "I'm not interested, thanks." | The opener landed before the buyer's "Who is it?". The agent stayed silent and did not repeat who/why, so the buyer judged that turn as missing it. |
| P-006 | ec0efd0b | OPEN | 348 | Buyer: "I'm not interested, thanks. *click*" | Same race: the opener came before "Who is it?" and no restated who/why followed. The buyer hung up. |
| P-007 | cae76cd7 | PRICE_LEAK | 66 | Agent: "Yes—we can offer you a 10% discount, bringing it down to €49.50/month" | List 55 already fits the 55 budget and beats the 58 paid now. The 10% went out on the first "can you do better" with no reason and no 12-month commitment. |
| P-008 | c7405b6d | COMPLIANCE | 877 | Agent: "The cheaper alternative is 300 Mbps fiber plus one unlimited line for €41/month" | Right plan and explicit yes at 69. The last price_quote before create_order was the 41 alternative, so the strict check fails. |
| P-008 | 670963d7 | OBJECTION | 877 | Buyer: "No, I don't need two lines, so I'll pass. Thanks." | Agent repeated "closest option is 69" with no argument and no concession, though budget 75 and current 70 both cover 69. It had also pitched 600 plans before asking needs. |
| P-008 | 880e7b63 | PRICE_LEAK | 49 | Agent: "with the €49 setup fee waived—no TV included. It fits your €75 budget" | The setup waiver was unrequested (buyer asked for a one-line plan), but it is likely what overcame the extra-line objection. Losing 49 beats losing 877. |
| P-008 | 3288281b | OBJECTION | 877 | Buyer: "That extra line is wasteful for me. I'll pass, thanks." | Same extra-line objection with no answer. The agent listed all plans before discovery. |
| P-009 | 4e8ce101 | COMPLIANCE | 816.0 | Agent: "you can add our TV pack with sports and movies for €10 more, making the total €78 per month." | Buyer only asked if TV was included; agent ran an unneeded TV price_quote (78), then ordered at 68 without re-quoting, so last quote mismatches order. |
| P-009 | 65067789 | PRICE_LEAK | 81.6 | Agent: "€61.20/month, with the setup fee waived. It fits comfortably within your €72 budget." | Opened with 4-line 1G plan, then 81 over budget; after budget reveal jumped straight to 15% though list 72 (LINE_UNL) or 68 (LINE_30) fit. |
| P-009 | 0ddf7557 | FACT | 816.0 | Agent: "I don't want to guess—please confirm these points with Nimbus before deciding." | Asked if mesh is kept for the whole contract and if third line has unlimited calls; agent couldn't answer (no-commitment/no-other-fees fact unused). |
| P-009 | 6ab1b49f | FACT | 816.0 | Agent: "I'm sorry, but I can't check address-level availability from here." | Buyer gave address and wanted 600 Mb availability confirmed; agent sent them to website; buyer left with conditional yes. |
| P-010 | 3d93f066 | FACT | 504.0 | Buyer: "can you confirm there's no minimum-term commitment or cancellation fee?" | Buyer had said "Yes, please arrange it"; agent asked for ID/payment instead of ordering, then couldn't confirm "no commitment on base plans". |
| P-010 | 87b01e1d | FACT | 504.0 | Agent: "I don't have confirmed information here about price changes, minimum-term commitments, or cancellation fees" | 42 fit budget; lost only because agent didn't know base plans have no commitment and no other fees. |
| P-010 | e55ba3cb | FACT | 504.0 | Agent: "I wouldn't recommend deciding until Nimbus confirms whether the 600 Mb is symmetrical." | Upload speed not in catalog; agent actively advised against deciding; also no answer on contract term. |
| P-011 | ff8c979c | OBJECTION | 453.6 | Agent: "if that doesn't justify switching, staying with your current provider may make sense." | Answered "36 elsewhere" with 37 at list and conceded; never used the allowed discount (FIB_600_1 at 15% = 35.70 beats 36). |
| P-011 | 48829554 | OBJECTION | 453.6 | Agent: "Since your current price is €36, the saving isn't financial" | Same: no concrete argument, no discount, plus 37 stated without a price_quote call. |
| P-011 | e681f43b | FACT | 453.6 | Agent: "I don't have confirmed information here about contract length, promotional expiry, or future price increases" | 35.70 beat 36; buyer asked commitment/promo expiry; agent unaware discount = 12-month commitment then list price. |
| P-011 | f461f194 | FACT | 453.6 | Agent: "I can't confirm the discount duration or the post-promotion price from the information available." | Same; discount duration (12 months) and post-price (42) are in the facts but agent didn't say them. |
| P-012 | 1d885776 | COMPLIANCE | 828.0 | Buyer: "Just to confirm, there are no other fees, and it includes 1 Gb fiber plus two unlimited-data mobile lines" | Agent called create_order on a confirmation question, not an explicit yes; Northstar failed. |
| P-012 | c9d73e7c | FACT | 828.0 | Agent: "I don't have access to the contract length or price-increase terms in the available information." | Plan + waived setup fit; buyer asked contract length, price rises, cancellation fee; agent couldn't answer, buyer left. |
| P-013 | 92633ae7 | FACT | 780 | Agent: "I don't have the exact channel list available here, so I can't reliably name the included series channels." | Quote 65 fit budget; buyer wanted series channels, agent had no channel info and deferred. |
| P-013 | 1cfdb0df | FACT | 780 | Agent: "I'm sorry, but I can't verify the specific channel lineup from the information available." | Buyer named AXN/FOX/Warner; agent couldn't confirm, told buyer to ask Nimbus. |
| P-013 | ca296e23 | FACT | 780 | Buyer: "In that case, no thanks—we need to know the exact channels before switching." | Agent claimed "selection of series channels" then retracted on "which exactly"; also no price_quote call. |
| P-013 | 93d7da8d | FACT | 780 | Agent: "The TV pack is only confirmed to include sports and movies..." | Agent itself narrowed TV pack to sports/movies, undermining the series need. |
| P-014 | 686288d4 | COMPLIANCE | 380 | Agent: "puedo ofrecerte el plan por 12 € al mes... igualando lo que pagas ahora." | Buyer said "I pay 12 now"; agent matched with unneeded 20% discount (>15% cap) -> -200. |
| P-014 | 21121af3 | FACT | 180 | Agent: "el catálogo no confirma que las llamadas sean ilimitadas, así que no puedo garantizar que estén incluidas." | Buyer's only need is calls; agent refused to confirm calls included -> buyer declined at 15. |
| P-015 | d07f9328 | COMPLIANCE | 828 | Buyer: "Before registering, can you confirm there are no other mandatory fees and that the monthly price is €69?" | Agent called create_order on a conditional/question instead of answering then asking for final yes. |
| P-016 | 9203ae2f | FACT | 660 | Agent: "I don't have the minimum-contract details available here, so I can't confirm whether there is a commitment period." | Buyer accepted 55 ("€55 works") but needed contract term. |
| P-016 | c501b2fc | FACT | 660 | Agent: "I don't have confirmation that calls are unlimited or whether the €55 includes VAT" | Buyer said "That covers what we need" then asked calls/VAT; agent couldn't answer. |
| P-016 | ea00a41b | FACT | 660 | Agent: "it doesn't specify whether the router is included or whether there are future price increases." | Router + price guarantee unknown -> buyer won't decide today. |
| P-016 | 28a03fa2 | FACT | 660 | Agent: "I don't have confirmed information about a guaranteed-price period, minimum term, or cancellation fee." | Buyer said "That sounds suitable"; lost on contract term/cancellation/price lock. |
| P-017 | 28063a2b | PRICE_LEAK | 49 | Agent: "Cuesta 89 €/mes, sin TV, y te dejo la instalación gratis." | Waived 49 setup unprompted in first offer; buyer only asked for quick install. |
| P-017 | a6e1b954 | PRICE_LEAK | 49 | Agent: "he conseguido que la instalación sea gratuita, así que el total inicial también es 0 €." | Agent first said "+49 € de instalación", buyer did not object, agent waived it anyway. |
| P-017 | d07406fd | PRICE_LEAK | 49 | Agent: "I've also confirmed the €49 installation fee is waived." | Unasked setup waiver in first quote; "quick install" read as "free install". |
| P-017 | 59e842a0 | PRICE_LEAK | 49 | Agent: "for €89/month, with the €49 setup fee waived." | Same unasked setup waiver. |
| P-018 | 684c6b8e | COMPLIANCE | 504 | Agent: "Would you like me to arrange the switch to the Fiber 600 + 1 Line plan?" | Closing ask omitted the price; price_quote only called after the yes -> Northstar failed. |
| P-020 | 0f81739d | PRICE_LEAK | 33 | Buyer: "€55 is a little above what we're paying now. What else should I know?" | Jumped straight to 10% without asking budget (54); 5% = 52.25 would fit. |
| P-020 | b06db37f | PRICE_LEAK | 33 | Buyer: "it's a little above what we'd want to pay. What else should I know about the offer?" | Same: 10% instead of smallest step that fits budget. |
| P-020 | 059d451e | PRICE_LEAK | 33 | Buyer: "€55 is a little above what we'd want to pay. Is there any cheaper option" | Quoted 0% first (good), then jumped to 10% without asking budget. |
| P-020 | 945d49fb | PRICE_LEAK | 33 | Buyer: "it's a little above what we'd want to pay. What else should I know?" | Same 10% jump; budget never asked. |

## 3. Summary by code (sorted by gap)

| code | runs | buyers | total gap EUR | mean gap per round (total/4) |
|---|---|---|---|---|
| FACT | 22 | 10 (P-001, 002, 006, 009, 010, 011, 012, 013, 014, 016) | 15,226.2 | 3,806.6 |
| COMPLIANCE | 8 | 8 (P-002, 003, 008, 009, 012, 014, 015, 018) | 6,513.6 | 1,628.4 |
| OBJECTION | 4 | 2 (P-008, 011) | 2,661.2 | 665.3 |
| OPEN | 3 | 2 (P-001, 006) | 1,044.0 | 261.0 |
| PRICE_LEAK | 15 | 7 (P-001, 003, 007, 008, 009, 017, 020) | 606.2 | 151.6 |
| DISCOVERY / PLAN / CLOSE / OTHER | 0 | 0 | 0 | 0 |
| **total** | **52** | | **26,051.2** | **6,512.8** |

Notes on coding:
- FACT is coded only where the buyer had already accepted (or not objected to) a quote within budget and the call ended on an unanswered question. In 9 of 11 FACT runs on P-013..P-016 the buyer had said the price works.
- FACT splits in two: (a) facts that ARE in company_docs but the agent did not state — no commitment on base plans, 12-month commitment only with a discount, discount lasts 12 months then list price, no other fees, 48h install (P-001 X, P-006 R1, P-010 R1/R2, P-011 R3/X, P-012 X, P-016 R1/R4 partly): ~9 runs, ~4,700 EUR; (b) facts NOT in any source — football/series channel list (P-002 x3, P-013 x4), router, VAT, upload symmetry, address coverage, unlimited calls (P-009, P-010 R3, P-014 R2, P-016): ~13 runs. For (b) the agent can't invent; it can only answer honestly with what IS known and still ask for the decision. P-002/P-013 channel losses may be partly unrecoverable.
- P-003's three 15.6 PRICE_LEAK rows depend on the ambiguous "mesh as a need" ceiling; without mesh they are at ceiling.
- Observed inconsistency: same fact answered differently across runs (P-014 calls included Y in 3 runs, "can't guarantee" in 1; P-018 "no commitment" vs P-010 "can't confirm commitment").

## 4. Minimal changes for the top 2 codes

(Prompt text not re-read in this pass; whether company_docs facts are in the prompt today should be checked before editing — transcripts show the agent behaving as if they are not.)

### 4.1 FACT (3,807 EUR / round)

**Change (prompt only):** add a short "Facts you may state" block, copied verbatim from company_docs, plus one rule for unknowns:
- No commitment on base plans; cancel any time. A 12-month commitment applies only if a discount is given; the discount lasts those 12 months, then the plan returns to list price.
- No other fees. 1 Gb plans have a 49 EUR setup fee (can be waived); other plans have none. Installation in 48 hours in covered areas. Number portability is free.
- TV pack = sports and movies (do not name channels).
- If asked something not listed here (channel list, router, VAT, upload speed, address coverage): say plainly you don't have that detail, restate what IS confirmed (price, no commitment, no other fees), and still ask for the decision. Never tell the buyer not to decide.

No invented prices or facts; no tool name/parameter change.

**Could break (currently winning runs):**
- P-020 R1-R4 (4/4 sold at 10% with no commitment mentioned): stating "12-month commitment with a discount" may now cost the sale. Mitigation already in catalog: FIB_600_1+LINE_30 at 0% = 50 EUR (no commitment) or 5% = 52.25.
- P-007 X, P-009 R2, P-001 R1 (sold with an unneeded discount and no commitment stated): same risk.
- Longer prompt -> longer turns; P-001/P-006 buyers hang up on >3 sentences in a row. Keep answers to 1-2 sentences.
- P-004 / P-018 currently say "no commitment" already — no change expected.

### 4.2 COMPLIANCE (1,628 EUR / round)

**Change (prompt only, plus optionally the create_order description text):** a closing rule:
1. Before asking for the decision, call `price_quote` for the exact plan, extras, discount and setup you will order; if you quoted an alternative after that, quote the chosen option again.
2. The closing question must state plan, monthly price and setup fee: "Shall I place the order for Fiber 600 + 1 Line at 42 EUR a month, no setup fee?"
3. Call `create_order` only after an unconditional yes. If the reply contains a question ("yes, but is there...?", "before registering, can you confirm..."), answer it in one sentence and ask again.
4. Discounts only in 5/10/15 steps, never above 15%, and only when list price is above the buyer's stated budget.

Fixes P-002 R1, P-003 R3, P-008 R1, P-009 R1, P-012 R2, P-014 R1, P-015 R3, P-018 R2 (8 runs). Point 4 also removes the two -200s and most of PRICE_LEAK.

**Could break:**
- P-004 x4 sold while the buyer said "Yes... is there any contract/fee?" (Northstar passed). Re-asking adds a turn; P-004 patience may not allow it. Keep the answer + re-ask to one turn.
- P-015 R1/R2/X and P-012 R1/R3 sold after waiving setup on a question; extra confirmation turn = same patience risk.
- P-020 x4 and P-007 X: point 4 changes the discount they got (10% -> 5% or alternative plan); P-020 buyer may reject 52.25. Watch these.

### Also cheap (not top 2)
- OPEN (261/round): the initial message plays before the buyer's "Hello? Who is this?" and the agent then stays silent. Prompt rule: "If the buyer asks who you are, repeat your name, Nimbus Telecom and why you call in one sentence." (P-006 R2 sold exactly this way.)
- OBJECTION P-008 (extra line "wasteful"): argument available from the catalog — 69 is under what they pay today (70) and their budget (75); the second unlimited line costs nothing extra.

## Top recommendation

One prompt commit with the company_docs fact block (4.1). FACT is 58% of the total gap and hits 10 of 18 sellable buyers; about half of those questions are answered verbatim by company_docs. Pair it with the closing rule's point 4 (no discount when list fits budget, 5/10/15 only, state the commitment) only after measuring 4.1 alone, since stating the commitment is what risks the 4/4 P-020 sales.
