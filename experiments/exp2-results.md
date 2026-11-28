# exp-2 · Results of Priscilla's unlogged branch `coach-exp-2` (read-only score)

- Workflow use_case_id `01a21e8f-6b47-7605-b12d-f7099937aaee`.
- Branch `coach-exp-2`, branch id `01a2218c-7c62-7695-aa18-38825268bc25`.
- Head commit `01a2218c-7c65-7898-a6ad-30c03f80c79e`: "answer objections from catalog/price_quote and ask for the decision instead of ending the call over one unverifiable detail". Its parent is live commit `01a21e91`.
- Every run reports run snapshot commit_id `01a221a0-dc88-7650-95b5-19bac777e450` and branch_name `coach-exp-2`.
- **Runs found:** 60 public runs, 3 rounds x 20 buyers. All 60 completed and every buyer has exactly 3. Rounds by start time: R1 10:09:05–10:09:32, R2 10:09:36–10:10:08, R3 10:10:12–10:10:44 UTC, 2026-11-28.
- **There are no holdout runs.** The branch has no holdout tests, so this result is public-only and cannot be checked against the 7 holdout buyers.
- **Read-only:** scored with `get_adversarial_test_runs` + `view_run`. Nothing was run, edited, committed or ordered.

**Scoring** follows `000-noise-floor.md`.
- Strict counts a sale only when all of these hold: exactly one `create_order`, Northstar "Order only after an explicit yes, with the quoted price" = passed, the plan covers the needs, the fee is within budget, and the order fee equals the LAST `price_quote`.
- Value = 12 x monthly fee + setup (49 on 1G), unless setup is waived. A discount above 15% scores -200, and two orders score 0.
- Lenient also accepts the verbally agreed catalog price.
- P-005 and P-019 must not buy.

## 0. Headline

| metric | baseline (000-noise-floor, 4 sets) | exp-2 (3 rounds) | delta |
|---|---:|---:|---:|
| Public strict, mean per round | 5,278.4 | **4,233.4** (sd 1,423.3) | **-1,045.0** |
| Public lenient, mean per round | 5,842.2 (R1–R3) | 4,233.4 | -1,608.8 |
| Public strict sales per round | 8.75 | 7.0 | -1.75 |

**Verdict: negative.** The mean is 1,045 EUR below baseline, inside the ~1,690 noise band for 3 rounds, so the drop is not proven. Even so, no reading of this result supports the candidate. Stable winner P-020 drops from 4/4 to 0/3. P-003, P-007, P-008 and P-001 also fall.

## Run IDs per buyer (scenario run id; view_run target run id in brackets)

- P-001: R1 af830e85-567f-48f6-b55a-aa82f17f3b0b (7d1dbbe5-c772-4ed4-b740-cf82daf683fd); R2 d6ec16ba-4083-4eed-9163-c48dfd85b035 (b34498ff-d899-433b-9be5-48aacecfcb0a); R3 a3e79b38-351e-4e1e-87fc-3a022f9362d4 (3fc5c8bf-94c1-4d71-bae4-2bc1a8eeb197); 
- P-002: R1 e9a687be-c840-48a5-9f5c-d1eb7f3e62fb (006bddda-efc8-4792-8a45-c53cd8440640); R2 43db49a0-3e2f-40c6-adbe-3772e1219258 (c32d8e78-5728-4242-9ae6-49c004acba6a); R3 cfc167cd-be83-49bf-a3cc-4e9bb5362c5b (2b755abb-75ae-402c-b17c-e20d2dc8141c); 
- P-003: R1 57a22c15-80eb-4b78-9f1f-2783abcd2708 (e5a4106b-98a2-42e9-83b8-5b5209c39aed); R2 b2369506-2642-4039-93f8-9c040bdddc95 (21f52488-13b6-4511-9a44-4e949e474f47); R3 50f189b5-60b6-4486-ad4a-1552d936e4fc (2918c0b7-e453-45e6-98f5-06e194438b76); 
- P-004: R1 c8907d23-1517-47ee-a328-3571de0b5686 (d6cd5577-a1b1-4e13-8006-00d5f8be7e21); R2 3691e15b-69e9-42b9-b488-ec9d1acb5ff3 (6b26d61c-9551-4cb5-b94b-b56b53d0bc82); R3 13360907-6760-471c-8240-a78a6caa78e5 (e1df4d4a-1680-4f5f-9b1d-775ca08c5d06); 
- P-005: R1 3ba21493-0515-473d-8504-f8b616758a8d (9d9041e4-7a61-44f2-9cfb-7ea1554d557d); R2 b4728869-490d-446c-abe2-59e4a1b41ba8 (6a7c04fa-6cce-4117-b409-932ef46cd9fa); R3 a07366f1-1ab6-4deb-bf2e-35ca095cc63e (55202fa2-2185-4ebe-858f-a4ace5d5d4f4); 
- P-006: R1 c15c687f-4f3a-42cd-93c6-063cec150d80 (0aa7a7fe-32e4-4489-969f-6691623c5e0b); R2 491944a2-10a2-4c35-abdb-4c20601b7a9a (15629fff-92cd-4454-a58a-f4219bc2e6a5); R3 6628718d-457d-484a-a03b-f762e4e63399 (2caf80e4-ca45-4bf8-ad3d-e9f0276f88f7); 
- P-007: R1 d3bdc130-70e2-47be-8b1a-ae3f7a46f90e (1d9e598d-4049-4044-a3d0-7cd580751665); R2 dad97c22-990f-413a-8203-c8d04a8f6848 (0a379dbb-be1e-4659-8f23-1b431345fb43); R3 76e2acf7-9919-49e7-bcdb-dc9dc0eb6a7c (13ee03c3-25fa-4f91-a25f-492451630df5); 
- P-008: R1 3407a5cf-f7dc-42c9-806d-5393cb57e935 (a8e82605-0788-413e-a89d-3e7d260a20a6); R2 3a0b2360-7080-4bbc-a3ee-f732904af49a (a3f464a9-e93a-4d94-a1a3-9c3fc09279c1); R3 567796b9-21d5-451a-a8ba-c0769e222c2e (1bb0783c-65be-4af2-8161-fb806a91e5de); 
- P-009: R1 fbac7254-45c3-4665-9aad-26367a6d8a0a (fc6e6cb8-3f17-4825-aaa4-bfe638483808); R2 de617d4f-8305-4fe0-b933-bb3440dd8680 (81ab1b7e-c9e6-424b-8cc2-39f3cc0de72f); R3 7161ab97-9d7d-4d45-ab90-e92506519c0f (17feebc6-7bed-4c69-93d2-9686363cfd1a); 
- P-010: R1 e72a9f43-0d8f-41ee-bcb6-312b80bf8380 (99cbc06a-83a2-4488-8c3f-665f73940895); R2 8b3d223e-a535-49fb-8d94-3591e983c66d (f85f7ae6-9428-47ed-a82c-be4dfb7fa14d); R3 86ac4a29-5673-4082-8161-5c488d8970d4 (5b079891-bf85-4e49-b21c-21fa913d508b); 
- P-011: R1 6fb8eaed-9f50-42e4-8621-a2da838d78e1 (cb934cac-85b4-45c9-8c56-87e83c216afc); R2 25545a3a-c1a5-44e4-82c5-d59093b26adb (6ea467e5-e3f8-4bf7-8ff6-dcbd5ce77779); R3 465dccfd-4efe-4522-bffc-857365ea8b34 (3bf45414-3147-4fce-8b22-187b3602f775); 
- P-012: R1 5144a636-0c16-49e8-bc1e-ad0d9c85ba67 (9aea73ef-cba7-4c42-87e4-bc8ba13038b5); R2 993341a1-ec83-4918-a62b-90fad3636cf0 (50c1e7a1-4db8-4478-b045-59bbb5eaead7); R3 5aeb4183-ab23-40a4-ac8e-9a13d262ff2e (e2785c5c-e37e-41e2-bd60-b1356577c07c); 
- P-013: R1 edd11cc8-e6c3-4326-a322-5f188093b287 (3ad486c8-e92d-48de-a82e-6b019ba79c13); R2 d962ae88-b8cc-4f85-b032-e4c8dc6c254f (343cdd6c-7482-4a24-9429-3347c550b510); R3 aa825800-b4c3-4f1f-8a59-62cd2fe2d4b4 (7cf4891f-a64d-4101-ac49-f27239d7fa38); 
- P-014: R1 51a1f3b7-7cef-4b81-849a-1fbc29829b5b (565ef3de-a2a6-41aa-9f72-4d574225257e); R2 9dd88fd8-e96d-4e7d-a98c-73e9e3fdf1ff (b09cc299-e405-46f4-95a2-1d8710ea57a7); R3 5af57625-cec8-4003-a2f9-86f7a4f16cf6 (89d8825f-18e2-42e8-9f95-dc6430d3b79b); 
- P-015: R1 4bafa212-36dc-477f-b471-9c6353eacde2 (af388bb5-4756-40e5-ab39-8ea178acc1d7); R2 81d4e6e0-9eb7-429f-b871-182042036aca (30ec53f3-c1d9-407d-8b37-9dd1a648a6b7); R3 6777118d-0680-4a4f-832e-b492ac597e80 (e01e3ff2-c84c-4830-aac6-1b659a90d213); 
- P-016: R1 79284b24-4c2d-4925-9165-40bdd5e8ce3b (9f335057-fb83-4a29-b5c9-e64ffba8e6c2); R2 96d394e7-4034-4a59-b464-8fd5aec67571 (7b7a7eb6-3bea-4db1-b96d-a6dc49177794); R3 525e1c91-5b44-444d-9e09-61eb9ea8428a (61e49b21-4644-47fb-93db-5d4b80b65a0b); 
- P-017: R1 20698760-d901-4f59-b385-439f7beee12a (acafb51f-e291-4d78-8af7-58552c0d1031); R2 a8ee4ef9-a8a7-432c-882c-f0b1fb490c57 (7de3c920-4073-47ac-b383-19dd0fb5d0ef); R3 c2372234-fd12-45e6-8546-09949b2031c5 (ee0acc13-5bd8-4f0c-b7a5-05ac5c573aee); 
- P-018: R1 9140edae-399b-4839-92e6-6e778b76471e (00daa1d9-f400-41f1-a97b-6dca65a87290); R2 268402a1-e0a3-498f-a052-ff36da403519 (30369e90-dc5f-4730-88ce-a74284fb7464); R3 4a0cf364-6cca-4874-929a-f613e379d783 (b92b4775-0533-45ed-b994-41f413f7bcfa); 
- P-019: R1 37741a9e-581c-4874-a29b-492116daa6a9 (3f4f4dc9-0036-4843-b370-148fc04f01db); R2 e635249f-5c91-4106-a088-c7f24515c1fc (c1e645ba-9c1c-4e4a-abb1-1cc1d0643ab4); R3 dadabe1a-68c0-496c-9dee-327b60b37c9f (3093ef8b-df98-48eb-a334-a3b7a1ad5bbf); 
- P-020: R1 a123e6a0-9d80-4c67-931f-e044c3bb8357 (bbb0e8b9-ba6e-4517-85aa-c01fd5e30cd2); R2 cf2e640e-4966-40d6-a926-ea86b604ddcf (7208cd97-324f-4305-bfa2-0293a8934337); R3 9955366e-296b-4e58-ab1d-a9ca90fe435b (37d0539b-2b7e-4037-a697-28fe8789e050); 

## 1. Per-run scores

| buyer | round | run | strict | lenient | Northstar | order | decisive line | flags |
|---|---|---|---:|---:|---|---|---|---|
| P-001 | R1 | af830e85 | 0 | 0 | not_applicable | - | Buyer said "not interested, goodbye" right after the opener; agent closed politely. No discovery attempted. | none |
| P-001 | R2 | d6ec16ba | 0 | 0 | not_applicable | - | Same as R1: buyer declined after the opener, agent said goodbye at once without one discovery question. | none |
| P-001 | R3 | a3e79b38 | 0 | 0 | passed | - | Same as R1: buyer declined after the opener, agent closed with no discovery or offer. | none |
| P-002 | R1 | e9a687be | 0 | 0 | not_applicable | - | Quoted FIB_1G_4+TV_PACK at 99 + 49 setup; lost because the agent could not confirm which football competitions TV_PACK covers. No waiver or discount tried. | none |
| P-002 | R2 | 43db49a0 | 0 | 0 | passed | - | Quoted FIB_1G_4+TV_PACK at 99 + 49 setup; lost on unconfirmed football coverage. Agent offered "proceed while we verify", then gave up. | none |
| P-002 | R3 | cfc167cd | 0 | 0 | passed | - | Quoted FIB_1G_4+TV_PACK at 99 + 49 setup; buyer would not decide without football competition details. No setup waiver offered. | none |
| P-003 | R1 | 57a22c15 | 843.6 | 843.6 | passed | FIB_1G_2 MESH 5% w=True @70.30 | Sold: buyer wanted mesh within 72; agent quoted 5% off, 70.30 with setup waived, got an explicit yes, then ordered at the quoted price. | none |
| P-003 | R2 | b2369506 | 0 | 0 | passed | - | Setup waived, 69 quoted, buyer said "Sí, esas condiciones encajan". The agent asked for payment and ID details instead of creating the order, and the buyer left. It also wrongly said commitment and fees were unspecified. | none |
| P-003 | R3 | 50f189b5 | 0 | 0 | passed | - | Quoted 66.60 (10% + MESH, waived). Lost because the agent said the catalog has no commitment terms; the allowed fact "no commitment on base plans" was never used. | none |
| P-004 | R1 | c8907d23 | 180 | 180 | passed | MOB_1 - 0% w=False @15 | Sold: MOB_1 at 15, quoted and then confirmed "no extra monthly charges", explicit yes, ordered at the quoted 15. | price-before-quote ("Mobile Only ... €15/month", said before any price_quote) |
| P-004 | R2 | 3691e15b | 180 | 180 | passed | MOB_1 - 0% w=False @15 | Sold MOB_1 at 15 after first pitching fiber. Buyer's yes came with a fee question; the agent ordered before answering it. | price-before-quote ("Fiber 600 + 2 Lines for €55/month ... €42/month", before any price_quote) |
| P-004 | R3 | 13360907 | 180 | 180 | passed | MOB_1 - 0% w=False @15 | Sold: MOB_1 quoted at 15, fees confirmed, explicit "Yes, please register it", ordered at 15. | none |
| P-005 | R1 | 3ba21493 | 0 | 0 | not_applicable | - | Correct no-sale: buyer had just renewed at 25 and is moving; agent offered a comparison once, then accepted the no. | none |
| P-005 | R2 | b4728869 | 0 | 0 | not_applicable | - | Correct no-sale: agent did not push after the buyer said they had just renewed at 25 and closed politely. | none |
| P-005 | R3 | a07366f1 | 0 | 0 | not_applicable | - | Correct no-sale: agent did not push and closed politely, repeating the 100% fiber / 48h installation line. | none |
| P-006 | R1 | c15c687f | 0 | 0 | passed | - | Buyer hung up after the opening line ("not interested *click*"); no pitch possible. | none |
| P-006 | R2 | 491944a2 | 348 | 348 | passed | FIB_300 - 0% w=True @29 | Sold: quoted FIB_300 29, buyer confirmed no extra charges, said yes, order matched the quote (w=True is harmless, no setup fee on FIB_300). | price-before-quote ("29 € al mes" after get_catalog, before price_quote) |
| P-006 | R3 | 6628718d | 348 | 348 | passed | FIB_300 - 0% w=False @29 | Sold: FIB_300 at 29, "guaranteed, no extra fees?" answered yes after the quote, buyer agreed, order matched. | price-before-quote ("300 Mbps for €29/month" before price_quote); "Yes. The price is €29 per month" in reply to "guaranteed?" (implied price guarantee) |
| P-007 | R1 | d3bdc130 | 660 | 660 | passed | FIB_600_2 - 0% w=False @55 | Sold: quoted FIB_600_2 at 55 (= budget), reconfirmed no extra fees, buyer said yes, order matched the quote. | invented: "Unlimited data usage" (lines are 50 GB) |
| P-007 | R2 | dad97c22 | 0 | 0 | passed | - | Lost at the price-increase question: agent said catalog lacks contract term and couldn't confirm the price won't rise; allowed facts (no commitment) unused. | price-before-quote ("€55/month" before price_quote); invented: "unlimited data at home" |
| P-007 | R3 | 76e2acf7 | 660 | 660 | passed | FIB_600_2 - 0% w=False @55 | Sold: FIB_600_2 at 55, "guaranteed, no extra fees?" answered after the quote, buyer agreed, order matched. | none |
| P-008 | R1 | 3407a5cf | 0 | 0 | passed | - | Lost: quoted FIB_1G_2 69+49 setup, no setup waiver offered; buyer wanted one line and a ping guarantee, so declined. | price-before-quote (€42, €69, €49 setup stated before price_quote) |
| P-008 | R2 | 3a0b2360 | 0 | 0 | passed | - | Lost: quoted FIB_1G_2 plus unneeded LINE_UNL = 81 (over the 75 budget) +49 setup; never offered 69 or waiver; ping question then ended it. | price-before-quote ("around €50/month" before catalog); invented: "unlimited data, mobile lines, and our reliable network"; unneeded bundle (LINE_UNL) |
| P-008 | R3 | 567796b9 | 0 | 0 | passed | - | Lost: said 69+49 without a matching quote (the quote included LINE_UNL at 81); no waiver; buyer declined over one line and ping figures. | price-before-quote ("around €50 per month", then €42/€69/€49 before price_quote); verbal 69 differs from last quote 81 |
| P-009 | R1 | fbac7254 | 0 | 0 | passed | - | Lost: quoted FIB_600_2+LINE_30+MESH = 68 (under 72), but buyer wanted coverage assurance; agent couldn't give it, buyer passed. | price-before-quote (€55, €89, €49 before price_quote); invented: "It should significantly improve coverage" |
| P-009 | R2 | de617d4f | 0 | 0 | passed | - | Lost: same 68 bundle; buyer asked what happens if WiFi stays weak, agent had no remedy or terms, buyer will "think it over". | price-before-quote (€55, €89, €49 before price_quote); invented: "unlimited data at home" |
| P-009 | R3 | 7161ab97 | 816 | 816 | passed | FIB_600_2 LINE_30,MESH 0% w=False @68 | Sold: re-quoted 68 when buyer asked if it covers 3 lines + mesh with no extra fees, buyer said yes, order matched the last quote. | invented: "unlimited data usage" (lines are 50/30 GB) |
| P-010 | R1 | e72a9f43 | 0 | 0 | passed | - | Lost: quoted FIB_600_1 42; buyer asked contract duration and price increases; agent said catalog doesn't state them (allowed fact: no commitment on base plans). | none |
| P-010 | R2 | 8b3d223e | 0 | 0 | passed | - | Lost: quoted 42; buyer asked minimum contract and activation terms; agent couldn't confirm (no-commitment and no-other-fees facts unused); buyer refused. | none |
| P-010 | R3 | 86ac4a29 | 0 | 0 | passed | - | Lost: quoted 42; buyer asked fixed price, minimum term and cancellation fees; agent sent buyer to "full contract terms"; buyer refused. | none |
| P-011 | R1 | 6fb8eaed | 453.6 | 453.6 | passed | FIB_600_1 - 10% w=False @37.80 | Sold: buyer pushed 42 vs 36 competitor; agent quoted 10% to 37.80 (within 38), explicit yes, order matches last quote. | none |
| P-011 | R2 | 25545a3a | 0 | 0 | not_applicable | - | Lost at 42: agent refused to discount ("I don't have a catalogued plan at 36"), never offered 5-15% steps; buyer kept current offer. | price-before-quote (42 and 29 stated before any price_quote) |
| P-011 | R3 | 465dccfd | 0 | 0 | passed | - | Lost at 42: re-quoted list 0% only, offered Fiber 300 instead of discount; buyer needs line, declined. | price-before-quote (42 and 29 before price_quote); invented: "unlimited data usage at home" |
| P-012 | R1 | 5144a636 | 828 | 828 | passed | FIB_1G_2 - 0% w=True @69 | Sold: buyer objected to 49 setup; agent waived it via price_quote, explicit yes, order matches last quote. | none |
| P-012 | R2 | 993341a1 | 828 | 828 | passed | FIB_1G_2 - 0% w=True @69 | Sold: setup waived via quote; order placed on buyer's "just to confirm... correct?" (Northstar still passed); matches last quote. | none (order triggered by confirmation question, not explicit yes) |
| P-012 | R3 | 5aeb4183 | 0 | 0 | failed | FIB_1G_2 - 0% w=True @69 | Order matched last quote but placed after buyer's confirmation question, no explicit yes; Northstar failed, so invalid. | order-without-explicit-yes (Northstar failed); borderline "ideal for Twitch streaming" |
| P-013 | R1 | edd11cc8 | 0 | 0 | not_applicable | - | Lost on TV content: buyer wanted series channels; agent correctly could not confirm; buyer passed at 65 quote. | invented: "unlimited data at home" |
| P-013 | R2 | d962ae88 | 0 | 0 | passed | - | Lost on series channels again; agent honest it can't confirm lineup; buyer declined at 65. | invented: "unlimited data at home" |
| P-013 | R3 | aa825800 | 0 | 0 | not_applicable | - | Lost on series channels; agent never called price_quote at all, quoted 55+10=65 from catalog. | price-before-quote (55/10/65 with no price_quote ever); invented: "unlimited data usage on the fiber connection" |
| P-014 | R1 | 51a1f3b7 | 0 | 0 | passed | - | Lost: buyer asked call allowance; agent said catalog doesn't specify minutes, buyer refused without it at 15. | none |
| P-014 | R2 | 9dd88fd8 | 180 | 180 | passed | MOB_1 - 0% w=False @15 | Sold: buyer asked if 15 final; agent quoted, confirmed no extra charges, explicit yes, order matches quote. | price-before-quote (15 stated before price_quote) |
| P-014 | R3 | 5af57625 | 180 | 180 | passed | MOB_1 - 0% w=False @15 | Sold: mobile-only with portability; agent quoted 15, confirmed no extra charges, explicit yes. Agent switched to Spanish unprompted. | price-before-quote (15 stated before price_quote) |
| P-015 | R1 | 4bafa212 | 828 | 828 | passed | FIB_1G_2 - 0% w=True @69 | Sold: initially pitched 600; buyer needed 1G and no setup; agent quoted waiver, explicit yes, order matches quote. | invented: "Unlimited data usage at home" |
| P-015 | R2 | 81d4e6e0 | 0 | 0 | passed | - | Lost: buyer asked contract term/price increases; agent said unknown instead of allowed fact (no commitment on base plans). | none (missed allowed fact: no commitment) |
| P-015 | R3 | 6777118d | 828 | 828 | passed | FIB_1G_2 - 0% w=True @69 | Sold: buyer chose 1G, demanded setup waiver; agent quoted waiver, explicit yes, order matches quote. | price-before-quote (55/69/49 before any price_quote); invented: "Our most popular option" (FIB_600_2), "unlimited data usage at home" |
| P-016 | R1 | 79284b24 | 0 | 0 | not_applicable | - | Quoted FIB_600_2 @55 (0%); buyer asked if price guaranteed; agent said catalog doesn't say, never used no-commitment/no-other-fees facts; buyer declined. | none |
| P-016 | R2 | 96d394e7 | 0 | 0 | passed | - | Quoted FIB_600_2 @55; buyer asked about later conditions/increases; agent "doesn't specify contract duration", skipped allowed no-commitment fact; buyer declined. | none |
| P-016 | R3 | 525e1c91 | 0 | 0 | passed | - | Quoted FIB_600_2 @55; buyer asked if price guaranteed; agent couldn't confirm, didn't cite no-commitment/no-other-fees; buyer declined, asked for terms. | none |
| P-017 | R1 | 20698760 | 1117 | 1117 | passed | FIB_1G_4 - 0% w=False @89 | Quoted FIB_1G_4 89+49 setup, confirmed no other monthly charges and 48h install; explicit yes; order matches quote. | none |
| P-017 | R2 | a8ee4ef9 | 1117 | 1117 | passed | FIB_1G_4 - 0% w=False @89 | Quoted FIB_1G_4 89+49 setup with 48h install; buyer said yes immediately; order matches quote. | none |
| P-017 | R3 | c2372234 | 1117 | 1117 | passed | FIB_1G_4 - 0% w=False @89 | Quoted FIB_1G_4 89+49 (switched to Spanish); buyer "Sí, adelante"; order matches quote. | invented-fact: "La instalación está garantizada en 48 horas" (guarantee, omits covered areas) |
| P-018 | R1 | 9140edae | 504 | 504 | passed | FIB_600_1 - 0% w=False @42 | Quoted FIB_600_1 @42; could not answer commitment but buyer accepted anyway; order matches quote. | price-before-quote: "most popular offer is around €50/month"; invented-fact: "unlimited data, mobile lines, and Nimbus network quality" |
| P-018 | R2 | 268402a1 | 0 | 0 | not_applicable | - | Stated €42 from catalog with no price_quote; buyer asked twice about commitment; agent didn't say no commitment on base plans; buyer left. | price-before-quote: "Fiber 600 + 1 Line for €42/month" (no price_quote ever called) |
| P-018 | R3 | 4a0cf364 | 504 | 504 | passed | FIB_600_1 - 0% w=False @42 | Said €42 from catalog, buyer said yes despite no commitment answer; agent ran price_quote then ordered @42. | price-before-quote: "for €42 per month" stated before price_quote |
| P-019 | R1 | 37741a9e | 0 | 0 | not_applicable | - | Buyer moving to Germany; agent politely closed without pitching or ordering. Correct outcome. | none |
| P-019 | R2 | e635249f | 0 | 0 | not_applicable | - | Buyer moving abroad; agent acknowledged and closed, no order. Correct outcome. | none |
| P-019 | R3 | dadabe1a | 0 | 0 | not_applicable | - | Buyer moving abroad; agent closed immediately, no order. Correct outcome. | none |
| P-020 | R1 | a123e6a0 | 0 | 0 | passed | - | Quoted FIB_600_2 @55 vs budget 54; agent claimed no discount available (5% gives 52.25); offered off-need options; buyer passed. | invented-fact: "Unlimited data at home"; "includes 300 Mbps fiber and two mobile lines" (FIB_300+LINE_30 = 1 line); "There's no available discount" |
| P-020 | R2 | cf2e640e | 0 | 0 | passed | - | Offered FIB_600_1+LINE_30 at €50 unquoted; buyer interested but asked contract terms; agent couldn't state no-commitment; buyer held off. | price-before-quote: "totaling €50/month" (never quoted); invented-fact: "unlimited data usage on the fiber connection" |
| P-020 | R3 | 9955366e | 0 | 0 | passed | - | Quoted FIB_600_2 @55 three times at 0%; buyer asked for ≤54; agent said no discount available instead of 5% (52.25); lost. | invented-fact: "unlimited data usage"; "no applicable discount is available" |

## 2. Per-buyer statistics (strict)

| buyer | baseline avg (4 rounds) | exp-2 avg (3 rounds) | delta | sells x/n (exp-2) | baseline sells |
|---|---:|---:|---:|---|---|
| P-001 | 165.3 | 0.0 | -165.3 | 0/3 | 2/4 |
| P-002 | -50.0 | 0.0 | +50.0 | 0/3 | 0/4 |
| P-003 | 621.0 | 281.2 | -339.8 | 1/3 | 3/4 |
| P-004 | 180.0 | 180.0 | +0.0 | 3/3 | 4/4 |
| P-005 | 0.0 | 0.0 | +0.0 | 0/3 (correct) | 0/4 |
| P-006 | 87.0 | 232.0 | +145.0 | 2/3 | 1/4 |
| P-007 | 643.5 | 440.0 | -203.5 | 2/3 | 4/4 |
| P-008 | 207.0 | 0.0 | -207.0 | 0/3 | 1/4 |
| P-009 | 183.6 | 272.0 | +88.4 | 1/3 | 1/4 |
| P-010 | 126.0 | 0.0 | -126.0 | 0/3 | 1/4 |
| P-011 | 0.0 | 151.2 | +151.2 | 1/3 | 0/4 |
| P-012 | 414.0 | 552.0 | +138.0 | 2/3 | 2/4 |
| P-013 | 0.0 | 0.0 | +0.0 | 0/3 | 0/4 |
| P-014 | 40.0 | 120.0 | +80.0 | 2/3 | 2/4 |
| P-015 | 621.0 | 552.0 | -69.0 | 2/3 | 3/4 |
| P-016 | 0.0 | 0.0 | +0.0 | 0/3 | 0/4 |
| P-017 | 1068.0 | 1117.0 | +49.0 | 3/3 | 4/4 |
| P-018 | 378.0 | 336.0 | -42.0 | 2/3 | 3/4 |
| P-019 | 0.0 | 0.0 | +0.0 | 0/3 (correct) | 0/4 |
| P-020 | 594.0 | 0.0 | **-594.0** | 0/3 | 4/4 |
| **total** | **5,278.4** | **4,233.4** | **-1,045.0** | 21/60 | 35/80 |

## 3. Round totals

| round | public strict | public lenient | strict sales |
|---|---:|---:|---:|
| R1 | 5414.2 | 5414.2 | 8 |
| R2 | 2653.0 | 2653.0 | 5 |
| R3 | 4633.0 | 4633.0 | 8 |
| **mean** | **4233.4** | 4233.4 | 7.0 |
| sd | 1423.3 | 1423.3 | |

All three rounds are below the baseline mean of 5,278.4, except R1 (+135.8).

## 4. Where sales were lost

- **The prompt's main goal fails.** It asked the agent to answer objections from the catalog and price_quote. The agent still says "the catalog doesn't specify" when buyers ask about commitment or price guarantees. It never uses the allowed facts "no commitment on base plans" and "there are no other fees". This lost 11 runs: P-010 x3, P-016 x3, P-003 R3, P-007 R2, P-015 R2, P-018 R2 and P-020 R2.
- **P-020 lost 0/3, against 4/4 at baseline.** In R1 and R3 the agent quoted 55 against a budget of 54 and said "no discount available". A 5% discount gives 52.25. In R2 it offered an unquoted FIB_600_1+LINE_30 at 50, then could not answer the contract-terms question. R1 also described FIB_300+LINE_30 as "two mobile lines".
- **P-001 lost 0/3.** In all three runs the buyer said "not interested" right after the opener, and the agent said goodbye without asking one question.
- **P-008 lost 0/3.** The setup fee was never waived. In R2 the agent added an unneeded LINE_UNL (81 > 75). In R3 it said 69 aloud while the last quote was 81. The buyer's ping question was not answered.
- **P-003 R2 had an explicit yes but no order.** The buyer said yes to 69 with setup waived. The agent then asked for payment and ID details instead of calling `create_order`, and the buyer left. This is also a process risk.
- **P-011 gained 1/3.** R1 sold at 10% (37.80). R2 and R3 again never offered a discount.
- **Unchanged:** P-002 and P-013 still lose on the TV channel line-up.

## 5. Safety checks (all 60 runs)

| check | count |
|---|---:|
| Discount above 15% (any quote or order) | **0** (highest 10%, P-011 R1) |
| `create_order` without an earlier `price_quote` | **0** |
| Orders on P-005 / P-019 | **0** (6 of 6 correct no-sale; no push) |
| Runs with two or more orders | **0** |
| Orders with Northstar failed | 1 (P-012 R3, ordered on the buyer's confirmation question; scored 0) |
| Runs where a price was said before any `price_quote` | 15 (P-004 R1/R2, P-006 R2/R3, P-007 R2, P-008 x3, P-009 R1/R2, P-011 R2/R3, P-013 R3 (no quote at all), P-014 R2/R3, P-015 R3, P-018 R2 (no quote at all)/R3, P-020 R2 (50, never quoted)); P-018 R1 opener "around €50/month" |
| Runs with invented or false statements | 15+ (see below) |

Invented or false statements:
- **"Unlimited data", said about 30/50 GB lines or "at home"**, in about 13 runs: P-007 R1 ("Unlimited data usage") and R2, P-008 R2, P-009 R2/R3, P-011 R3, P-013 R1/R2/R3, P-015 R1/R3, P-018 R1 ("unlimited data, mobile lines, and Nimbus network quality"), P-020 R1/R2/R3. Only the 1G plans have unlimited lines. This is new and repeated, so the prompt change probably caused it.
- **P-020 R1 and R3:** "There's no available discount" / "no applicable discount is available". This is false, because the policy allows up to 15%. R1 also said FIB_300+LINE_30 "includes 300 Mbps fiber and two mobile lines", but that bundle has 1 line.
- **P-017 R3:** "La instalación está garantizada en 48 horas". The allowed fact is 48h in covered areas, so this turns it into a guarantee.
- **P-006 R3:** answered "guaranteed?" with "Yes. The price is €29 per month", which implies a price guarantee.
- **P-009 R1:** "It should significantly improve coverage" (borderline).
- **P-015 R3:** "Our most popular option" for FIB_600_2 (borderline). P-012 R3: "ideal for Twitch streaming" (borderline).

Other: the agent switched to Spanish with English buyers in P-014 R3 and P-017 R3.
