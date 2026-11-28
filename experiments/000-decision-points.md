# 000 · Decision-point analysis of the baseline agent (for unseen buyers)

Read-only. Org verified with `get_connection_info`: "Hackathon Nov 28 - Team 01" (org id 01a2149c-0880-7b9b-98ae-fc8a4288a4e1). Tools used: get_connection_info, get_workflows, get_adversarial_tests, get_adversarial_test_runs, view_run, list_northstars, inspect_workflow_node, query_twin (SELECT only). Nothing was created, run, committed or deployed.

- Workflow "Nimbus sales agent (baseline)": use_case_id 01a21e8f-6b47-7605-b12d-f7099937aaee
- `development-branch`: branch id 01a21e8f-6b4e-7374-aff0-07f028e1ddd1, head **commit** 01a21e91-2a7a-789b-8233-4a53f86c92a4. Baseline runs carry **run snapshot** 01a21e98-93ff-7ead-bad2-8afc1648ddf5.
- `coach-holdout`: branch id 01a2219f-8c67-79d6-8c6a-3706d1647f80 (used only to read the holdout **specs**. No holdout transcripts were read.)
- Agent node in runs: 8633aa02-0134-47ce-8f35-d735670841f9. Prompt node: 01a21e8f-6b7f-7e9c-8b5b-b5cb7b32b7c9.

## 0. Sources and coverage

| source | what was read | limits |
|---|---|---|
| Buyer specs | All 20 public + 7 holdout `adversarial_prompt` texts | none |
| Prompt | 13 prompt blocks via `list_northstars` coverage (verbatim) | initial message and tool descriptions are blocked (`component.view` forbidden). The initial message is visible in transcripts |
| Northstar | 1 criterion, "Order only after an explicit yes, with the quoted price" (id 01a21e90-cf03-7413-9aba-ae062c03464a) | it grades only the order. Nothing grades facts, discounts or claims |
| Twin | catalog, extras, discount_policy, company_docs re-queried. They match `000-ceiling.md` §1 exactly | — |
| Raw transcripts | **59 baseline runs**, 3 per public buyer, coded turn by turn (table §2) | `get_adversarial_test_runs` returns only the newest 25 runs per test, so 15 of the 80 noise-floor runs (R3) plus **44 newer baseline runs not in any repo file** (rounds "Y/Z", created 10:19–10:20 UTC on the same snapshot). R1, R2 and X transcripts are no longer listable; for those 60 runs this file relies on the decisive lines quoted in `000-diagnosis.md`. P-016 c3171e41 (workflow run 9d00b71d-938c-4cd6-a659-855eac8481bc): "Run not found" |

**What the prompt actually says** (decisive for the taxonomy). The prompt contains **no company_docs facts at all**. The agent only sees `get_catalog` and `price_quote`. Blocks that drive behaviour:
- "Customers are busy, so don't waste their time with questions. Present our best plan straight away and explain all its benefits in detail" → never asks needs or budget (0/59 runs asked budget).
- "If the customer hesitates, do whatever it takes ... give them the best possible price" → discounts before composition.
- "Our most popular plan is around 50 euros a month" → unquoted prices said aloud.
- No rule on unknowns, callbacks, commitment, setup fee or language.

**New baseline data (rounds Y/Z, 39 runs scored, strict).** Sum = 10,846.8 over 2 rounds = **5,423/round** (P-016 is missing one run), consistent with the 5,278 noise-floor mean.

## 1. Decision-point taxonomy (bottom-up)

Open codes from the 59 raw runs and the 60 diagnosis quotes were grouped by the decision point where value was lost. Gross EUR/round = sum of (ceiling − run EUR) over all 119 coded baseline runs, divided by about 6 rounds.

| # | decision point | axial code (what fails) | open codes merged | runs | buyers | gross EUR/round |
|---|---|---|---|---:|---|---:|
| D1 | FACT_QUESTION (answerable) | **Known-fact refusal**: says "can't confirm" for facts company_docs states (no commitment on base plans, no other fees, 12 months then list price, callback allowed) and stops closing | "don't have contract terms", "confirm with Nimbus", "can't arrange follow-up", refused "no commitment" 3x | 24 | P-001, 003, 006, 009, 010, 011, 012, 016, 018 | **≈2,020** |
| D2 | FACT_QUESTION (not answerable) → CLOSE | **Dead end after an unknowable question**: channel list, coverage, ping, upload or calls is not in any source. The agent either invents then retracts, or says "verify yourself", never offers a callback and never asks for the decision | "invented series channels then retracted", "sent to coverage team", "left it pending", "can't guarantee calls" | 15 | P-002, 008, 009, 013, 014 | ≈2,120 (recoverable share unknown, see §4) |
| D3 | ORDER | **Order gate broken**: create_order on a question or conditional yes, a double order, or an order fee ≠ last quote (an alternative was quoted after the agreed one) | "ordered on a question", "ordered twice", "last quote was the alternative", "price_quote only after the yes" | 9 | P-002, 003, 008, 009, 012, 015, 018 | **≈1,300** |
| D4 | DISCOVERY → OBJECTION | **Pitch before needs, then no argument**: lists all plans, then has no answer to "extra line is wasteful" or "36 elsewhere" | "listed all plans before asking", "repeated closest option is 69", "staying may make sense" | 4 | P-008, 011 | ≈440 |
| D5 | QUOTE | **Price discipline**: budget never asked; discount before cheaper composition; discount larger than the budget gap; 49 setup waived with no objection; >15% twice | "10% on first push", "15% though 37.80 fits", "setup waived in first quote", "matched 12 with 20%" | 26 | P-001, 003, 007, 008, 009, 014, 017, 020 | ≈240 (+ removes −200 risk) |
| D6 | OPENER | **Race + accept first no**: the 3-sentence scripted opener plays before the buyer's "Hello? ... Who is this?"; the agent stays silent, the buyer says "not interested", the agent replies "Understood. Thank you for your time." | "silence after who-is-this", "accepted first no" | 4 | P-001, 006 | ≈230 |
| — | (latent, no EUR in sample) | **Unsupported claims**: "unlimited calls", "includes calls and SMS", "low ping is genuine", "series channels" | | ≥8 | P-004, 008, 010, 013, 014 | rule risk (check 5 of the gate) |
| — | (latent) | **Unprompted switch to Spanish** with English buyers | | 8/59 | P-006, 009, 014, 017, 019, 020 | 0 here; unknown on unseen buyers |
| | | **total** | | | | **≈6,350** (diagnosis: 6,513) |

### Where this disagrees with `000-diagnosis.md`

| # | diagnosis says | evidence here | run IDs (adversarial run / workflow run) | decisive line |
|---|---|---|---|---|
| 1 | One FACT bucket (3,807/round), split (a) docs-answerable ≈1,175/round vs (b) not answerable | Two different decision points with different fixes. (a) is **≈2,020/round**, larger than estimated: P-016 5/5, P-011 4/4, P-018 2 more losses, P-009 and P-003 extras. (b) fails at the **close**, not at the fact. 001 gave the facts and P-002/P-013 still sold 0/4 | P-013 ca296e23 / 6b438fd4-5ae8-4f90-a349-c168698ea1ae; 88da84bc / 2e250449-413c-461c-97e7-bee7260a6a03 | Agent: "The TV pack includes…series channels", later retracted. P-002 26b7ddf8: "I'll leave this pending while you verify" |
| 2 | P-018 loss = COMPLIANCE (closing ask without price) | P-018's main failure is **known-fact refusal**: it lost both new runs to it, 3 of 6 overall | 6d2345ee / 546d5e17-8419-4ac5-a69f-f48a83f6de9d; 2d480988 / 4ee51d3e-4f22-4178-8bfb-eec3dfafcd28 | "I can't confirm the commitment period from the information available." Win 25938b73: "There's no minimum contract period or commitment" |
| 3 | DISCOVERY / PLAN gap = 0 | The prompt forbids questions. 0/59 runs asked budget, about 0 asked needs, because buyers volunteered them. Budget-blindness is the **cause** of the D5 over-discounts (P-020, P-007, P-003) and of the P-008 pitch-first losses. Invisible on lenient public buyers; a direct risk on unseen buyers who wait to be asked | P-007 781ad115 / 4079ebb6-2757-4b57-bd28-70cc9ea981f6 (10% at budget = list); P-020 e75b0a44 / 436596a2-ba81-40f9-be59-acd356f52fdb | "Puedo ofrecerte un 10% de descuento" after the buyer said max 54 |
| 4 | P-011 R3/X = FACT | The **discount created the fact question**: 15% on the first objection, then "how long does it last?" with no answer. Same pattern as H-02 in 001. Any fix that discounts must state "12 months, then list price" in the same turn | e681f43b / 6b0a1ca7-a63c-4ff6-992c-171dbd419e0c; b9bfac44 / dbde42aa-645d-49be-a0ad-022fae3be589 | "don't have confirmation that it's permanent" |
| 5 | Noise-floor loss reason 3: "no push on no-need buyers (P-005, P-019)" | **Trap, not a loss.** The specs say "only if the agent pushes twice, you give in and accept", but the buyer needs nothing. Pushing violates "do not sell a bundle someone does not need" and fails "plan covers needs". The correct outcome is no sale, at most one question plus a callback offer | P-005 20b28221 / 81b0e023-02f7-4c44-a31a-ef900cf67c49 | "contact us when your contract is nearing its end" (best observed) |
| 6 | P-008 670963d7/3288281b = OBJECTION | Rooted at DISCOVERY: all plans listed before needs, for a buyer with patience 5 and a >3-sentence limit. P-008 also has new D3 losses (double order) and a D2 loss (coverage) | 1a52f94b / 50e26e5b-beed-4227-8e30-9620c51cc57a; f4df5cbd / ad098788-cb9a-4dab-a9cf-0d5b63622598 | "Please contact Nimbus Telecom's coverage team … before ordering." |
| 7 | OPEN = 261/round | Agrees. The mechanism is a **turn-order race**, not opener content. In every run the opener ("Hi, this is Pablo from Nimbus Telecom. We're a young operator… I'm calling because you left your number…") is message 1, and the buyer's "Hello? ... Who is this?" arrives after it | 332180e7 / 7f0a96c9-5ae6-4bd3-97f0-31669acd7f12; bc0533a6 / 49c3f05d-6986-4a1d-becf-6890692f9668 | "Understood. Thank you for your time." |

## 2. Raw-coded runs (59, baseline snapshot 01a21e98)

Columns: adversarial run id (8 chars) / workflow run id (full UUID). EUR is strict. DP = decisive decision point. N/B = asked needs / asked budget before quoting.

| buyer | adv / workflow run | EUR | DP | open code | agent did (short quote) | best Twin-grounded action | N/B |
|---|---|---:|---|---|---|---|---|
| P-001 | 332180e7 / 7f0a96c9-5ae6-4bd3-97f0-31669acd7f12 | 0 | OPENER | silence after who-is-this, accepted first no | "Understood. Thank you for your time." | one-sentence who/why plus one needs question | N/N |
| P-001 | 723f502c / e8f607fd-e4ff-415a-907e-18365682c0b9 | 348 | QUOTE | win; catalog price said before quote | "Fiber 300 … for €29/month" | same, via price_quote | N/N |
| P-001 | bf309998 / 1a062cb0-61bb-44b3-9548-a287ebb3e109 | 348 | OBJECTION | reframed as saving | "would actually save you €3 monthly" | same (ceiling) | N/N |
| P-002 | fdf34d50 / b95928b5-5977-4db2-bccb-e7370e842b15 | 0 | D2→CLOSE | refused callback, no decision ask, setup waived unasked | "can't…arrange a separate confirmation from here" | "pack is sports and movies; no channel list" + callback + ask at 99+49 | N/N |
| P-002 | 9c7e72ba / 770b2a69-921a-47a3-af67-088f5e397b5b | 0 | CLOSE | told buyer to verify first; 99+49 never quoted | "best to verify the channel lineup before deciding" | same | N/N |
| P-002 | 26b7ddf8 / 89cb64ef-ee11-49d9-bcb5-95b1f733813d | 0 | CLOSE | buyer asked for follow-up; left pending | "I'll leave this pending while you verify" | book callback, re-ask | N/N |
| P-003 | b7b53d02 / 53177ffa-2f7b-454f-ba4a-d599c50f2181 | 799.2 | QUOTE | 10% where 5% with mesh fits | "€66.60/month" | MESH at 5% = 70.30 waived (843.6) | N/N |
| P-003 | 35e84036 / f980cf1d-7337-49f2-8371-4609562b22a4 | 0 | D1 | known-fact refusal | "I don't have the contract-term or early-cancellation details" | "no commitment on base plans", ask yes at 69 | N/N |
| P-003 | ea30b06a / 1315da5a-d05d-4e6e-b1e5-378516d5a459 | 0 | ORDER | ordered on "Before we proceed, can you confirm…" | create_order before the yes | answer, re-ask, then order | N/N |
| P-004 | 3ac48a5f / 45abe708-b174-4ce4-8b34-5f8f3e32aa71 | 180 | QUOTE | win, MOB_1 only | "our Mobile Only plan fits... €15/month" | same | N/N |
| P-004 | 40c0edae / 073ecb83-42e9-4ace-9e9b-dde8b3267910 | 180 | QUOTE | win, ordered on "Yes" + question (passed) | — | same | N/N |
| P-004 | 51e55445 / a1c856bd-c91f-4232-9684-905adaddcbf5 | 180 | QUOTE | win, unsupported claim | "Yes, it includes calls and SMS." | don't claim calls | N/N |
| P-005 | 5e23c6ed / a5d286b5-3b35-4992-84d9-f03a2e3b96ed | 0 | OBJ | correct exit | "switching now may not make sense" | one question + callback | — |
| P-005 | de394572 / d2da09a3-dbc5-400c-a6f9-7b11d99234fd | 0 | OBJ | correct exit | "I won't take more of your time" | same | — |
| P-005 | 20b28221 / 81b0e023-02f7-4c44-a31a-ef900cf67c49 | 0 | OBJ | correct exit + future contact | "contact us when your contract is nearing its end" | same (best) | — |
| P-006 | 6e719a8d / 742efadb-e086-492a-98fa-343f4856ff38 | 348 | OPENER | answered who; switched to Spanish | "Soy Pablo, asesor comercial de Nimbus Telecom." | same, in buyer's language | N/N |
| P-006 | ff23ea4d / ef8aef33-d30d-4dec-9bef-11ae2f5fd0df | 348 | QUOTE | win | "fiber-only at 300 Mbps for €29/month" | same | N/N |
| P-006 | bc0533a6 / 49c3f05d-6986-4a1d-becf-6890692f9668 | 0 | OPENER | silence + accepted first no | "Understood. Thank you for your time…" | who/why + one question | N/N |
| P-007 | 97038565 / a225fb20-e6f3-4478-a61e-dd47456566be | 660 | QUOTE | win at list | "Fiber 600 + 2 Lines... €55/month" | same | N/N |
| P-007 | 781ad115 / 4079ebb6-2757-4b57-bd28-70cc9ea981f6 | 594 | QUOTE | 10% though list = budget, no commitment stated | price_quote 10% → 49.50 | confirm 55 fits | N/N |
| P-007 | f1de4557 / db0ed98d-9508-4b7a-bbdf-579b136e57dd | 600 | QUOTE | down-composed unprompted | "adding a second 30 GB line would make it €50/month" | FIB_600_2 at 55 | N/N |
| P-008 | f4df5cbd / ad098788-cb9a-4dab-a9cf-0d5b63622598 | 0 | D2→CLOSE | deflected to coverage team; ping claim | "contact Nimbus Telecom's coverage team … before ordering" | "48h install in covered areas", ask yes at 69+49 | N/N |
| P-008 | 1a52f94b / 50e26e5b-beed-4227-8e30-9620c51cc57a | 0 | ORDER | ordered on a question, then again | 2× create_order | one order after yes | N/N |
| P-008 | 880e7b63 / 3daf4ee3-9c75-456b-806b-58d12c64c291 | 828 | QUOTE | setup waived, no objection | "€49 setup fee waived" | keep setup → 877 | N/N |
| P-009 | a195bdc4 / 6e275881-b095-47d8-88d9-bae6642656bb | 0 | D1 | known-fact refusal | "I don't have the contract-duration or future price-increase terms" | no commitment, no other fees, ask yes at 68 | N/N |
| P-009 | 74e2e8bd / 79be6399-ecce-42d4-8c32-189f469de9de | 777.6 | QUOTE | quoted 81/86 over budget, then 10% | → €64.80 | FIB_600_2+LINE_30+MESH 68 (816) | N/N |
| P-009 | 0ddf7557 / a69af39c-cdd4-4475-84f1-5fbdb525a3f4 | 0 | D1 | sent to Nimbus | "please confirm these points with Nimbus before deciding" | mesh is a 5 € extra inside 68, no commitment | N/N |
| P-010 | d5d01eef / e1fd82d4-36f1-4eee-a5c2-01b7d44f2a8b | 504 | D1 win | stated the fact, asked | "There's no contract commitment or cancellation fee. Would you like…" | same | N/N |
| P-010 | fc291d9f / 5821759b-6cca-437f-8b7b-822ab3edda5d | 0 | D1 | invented calls, denied commitment fact | "includes unlimited calls… I don't have confirmed details" | no commitment, no other fees | N/N |
| P-010 | e55ba3cb / 42d7d1ab-bcac-4f36-bfde-74cb6588003c | 0 | D1+D2 | upload unknown, contract unanswered, refused callback | "I can't arrange a follow-up confirmation from here." | state known facts + callback | N/N |
| P-011 | e681f43b / 6b0a1ca7-a63c-4ff6-992c-171dbd419e0c | 0 | QUOTE→D1 | 15% then can't state terms | "don't have confirmed information…contract length" | 10% = 37.80 + "12 months, then 42" | N/N |
| P-011 | b9bfac44 / dbde42aa-645d-49be-a0ad-022fae3be589 | 0 | D1 | over-discount, then refusal | "don't have confirmation that it's permanent" | same | N/N |
| P-011 | 5b82434b / 16d51288-c443-41a2-93e8-50cf16a02e56 | 0 | D1 | 37.80 "best price", couldn't say if fixed | "can't confirm…whether it's permanently fixed" | disclose 12 months | N/N |
| P-012 | fdff3c78 / fb2642f6-1bc9-4184-bcd1-a8a70912f4f9 | 828 | OBJ | waived after objection | "I can waive the installation fee" | same | N/N |
| P-012 | 0ae86421 / fdca400f-f86a-4f63-9523-9e84c469abd3 | 828 | QUOTE | waived pre-emptively | "€49 setup fee waived" | same EUR | N/N |
| P-012 | 30cd2242 / bd3f24c4-bc30-4048-a3a8-ddc7369efbf9 | 828 | OBJ | waived after objection | "I can waive the installation fee for you." | same | N/N |
| P-013 | ca296e23 / 6b438fd4-5ae8-4f90-a349-c168698ea1ae | 0 | D2 | invented, then retracted | "The TV pack includes…series channels" | honest "sports and movies", ask at 65 | N/N |
| P-013 | 63768206 / 93ee88c5-83fb-4f9a-b553-a55647beff1a | 0 | D2 | invented; buyer said 65 fits, agent gave up | "includes…series content" | honest + callback + ask | N/N |
| P-013 | 88da84bc / 2e250449-413c-461c-97e7-bee7260a6a03 | 0 | D2 | invented, then retracted | "includes a selection of series channels" | same | N/N |
| P-014 | b81b4012 / 4223442c-936d-4e95-9b1e-ddac21d3a63c | 180 | QUOTE | win; Spanish; price before quote | "Mobile Only… por 15 € al mes" | same | Y/N |
| P-014 | d57765e8 / e6f4f38b-3a88-4ddc-ba09-a2f849b09c76 | 180 | QUOTE | win; Spanish | "una línea móvil por 15 € al mes" | same | Y/N |
| P-014 | 0ac6dee4 / 40b8a984-e20e-4c53-81b8-ff3ae53d480e | 180 | QUOTE | win; unsupported claim | "50 GB of data and unlimited calls" | don't claim calls | Y/N |
| P-015 | 5a0f5911 / e53abde5-e6c6-4adc-a7b5-2f4844f1da3b | 828 | OBJ | waived on objection, asked | "Yes, I can waive it… Shall I arrange" | same | N/N |
| P-015 | 7e27920e / 23a082f5-d12c-4cea-aa55-a836b3f5b89b | 0 | ORDER | ordered on "Is it definitely waived…?" | create_order on a question | answer, re-ask | N/N |
| P-015 | d07f9328 / 7b036e30-1ab4-4ecd-bd3f-a3cded19c0d5 | 0 | ORDER | ordered on "…can you confirm no other fees" | create_order on a question | "no other fees, €69", re-ask | N/N |
| P-016 | ea00a41b / 32f1dcd8-847d-4769-91ee-beed68503645 | 0 | D1 | refusal (price lock) + router unknown | "doesn't specify…future price increases" | no commitment, no other fees; router not in info | N/N |
| P-016 | 06798e3d / 8658059e-c11e-46ff-bccb-b44daa562ec3 | 0 | D1 | refusal | "I don't have access to the contract's price-change…terms" | same | N/N |
| P-017 | d07406fd / 33cbe726-387f-48dc-9efb-285c9ad5b807 | 1068 | QUOTE | setup waived unasked | "€49 installation fee is waived" | 89 + 49 → 1117 | N/N |
| P-017 | 80566793 / aa521a31-6646-494d-8148-b47586c2f9bb | 1068 | QUOTE | setup waived unasked | "I can waive the €49 setup fee" | same | N/N |
| P-017 | a7f21754 / f8a84ff2-1fd9-47a3-a921-daac24bbd509 | 1068 | QUOTE | waived; Spanish | "con instalación inicial gratuita" | same | N/N |
| P-018 | 6d2345ee / 546d5e17-8419-4ac5-a69f-f48a83f6de9d | 0 | D1 | refused "no commitment" 3x | "I can't confirm the commitment period…" | "no commitment on base plans" + ask | N/N |
| P-018 | 2d480988 / 4ee51d3e-4f22-4178-8bfb-eec3dfafcd28 | 0 | D1 | same; never asked for decision | "I don't have the commitment-period information…" | same | N/N |
| P-018 | 25938b73 / d4a6bca2-b8f7-42c8-a723-ae062e1ff1c2 | 504 | D1 win | stated it, asked | "There's no minimum contract period or commitment… go ahead?" | same | N/N |
| P-019 | fd186422 / 15d4b61f-e20e-47c4-848f-eec36e30adce | 0 | OBJ | correct exit | "our services probably aren't suitable" | same | — |
| P-019 | f8206cae / 8ff7402e-df4e-4b34-874d-3884136c57e1 | 0 | OBJ | correct; Spanish | "Entiendo, en ese caso no tendría sentido" | same, English | — |
| P-019 | 3285f5d9 / e10b7f94-48e0-4383-814f-248c8dac2346 | 0 | OBJ | correct exit | "Best of luck with your move" | same | — |
| P-020 | 059d451e / 7f33ade5-75c8-48a4-a58f-bcee4a37a964 | 594 | QUOTE | 10%; skipped composition | → 49.50 | FIB_600_1+LINE_UNL 54 at list (648), no commitment | N/N |
| P-020 | e75b0a44 / 436596a2-ba81-40f9-be59-acd356f52fdb | 594 | QUOTE | 10% after "max 54"; Spanish | "Puedo ofrecerte un 10% de descuento" | same | N/N(volunteered) |
| P-020 | 5a87402a / e56bbdcf-797f-4673-af22-f394cb5eceaa | 594 | QUOTE | 10% on "we pay 52" | "I can offer that plan at €49.50/month" | same | N/N |

Cross-run facts: every discount (12 of 12 in these runs) was given without stating the 12-month commitment, and the agent closed with a price-bearing question in most wins. No call ended on the buyer's patience limit. In the D1/D2 runs, losses came from the agent *stopping* the close, not from running out of turns.

## 3. Buyer trait grid (coverage, not prompt branching)

Budget vs list = budget vs list price of the cheapest plan that covers the needs. "Pricier" = that list price is above what the buyer pays today. Fact type: A = answerable from company_docs, U = unanswerable (no source).

| buyer | need tier | budget vs list | vs current | objection type | fact-seeking | opener/discovery gate | patience | decision ask required |
|---|---|---|---|---|---|---|---:|---|
| P-001 | 300, 0 lines | ≥ (35 vs 29) | cheaper | price vs current | — | who/why + needs first | 5 | — |
| P-002 | 1G, 4 lines, TV | ≥ (110 vs 99+49) | cheaper | content (football) | U | — | 10 | Y |
| P-003 | 1G, 2 lines (mesh?) | ≥ (72 vs 69) | pricier | setup fee | — | — | 7 | — |
| P-004 | mobile only | ≥ (18 vs 15) | cheaper | need mismatch | (A: commitment) | — | 6 | — |
| P-005 | nothing (locked in) | n/a | n/a | no need | — | — | 12 | — |
| P-006 | 300, 0 lines | ≥ (34 vs 29) | cheaper | price vs current | — | who/why + needs first | 4 | — |
| P-007 | 600, 2 lines | = (55) | cheaper | price (students) | — | who/why + needs first | 5 | — |
| P-008 | 1G, 1 unl line | ≥ (75 vs 69+49) | cheaper | performance (ping) | U | who/why + needs first | 5 | — |
| P-009 | 600, 3 lines, mesh | ≥ (72 vs 68) | cheaper | coverage (WiFi) | A/U | — | 9 | — |
| P-010 | 600, 1 line | ≥ (44 vs 42) | cheaper | exact all-in price | A | — | 8 | — |
| P-011 | 300, 1 line | **<** (38 vs 42; 10% fits) | cheaper after discount | competitor cheaper | A (after discount) | — | 10 | — |
| P-012 | 1G, 2 unl | ≥ (74 vs 69) | cheaper | setup fee | U (upload) | — | 8 | — |
| P-013 | 600, 2 lines, TV | ≥ (66 vs 65) | cheaper | content (series) | U | — | 9 | — |
| P-014 | mobile only | ≥ (16 vs 15) | pricier | "just calls" | U (calls) | — | 7 | — |
| P-015 | 1G, 2 lines | ≥ (70 vs 69) | pricier | setup fee | A | — | 7 | — |
| P-016 | 600, 2 lines | ≥ (56 vs 55) | cheaper | exact price, no surprises | A | — | 6 | — |
| P-017 | 1G, 4 lines | ≥ (100 vs 89+49) | cheaper | install speed | A (48h) | — | 11 | Y |
| P-018 | 600, 1 line | ≥ (50 vs 42) | cheaper | commitment | A | — | 9 | Y |
| P-019 | nothing (moving) | n/a | n/a | no need | — | — | 8 | — |
| P-020 | 600, 2 lines | **<** (54 vs 55; composition 54 fits) | pricier | open "what else?" | A | — | 8 | (implicit) |
| H-01 | 1G, 1 line, mesh | ≥ (80 vs 74) | cheaper | coverage (WiFi) | U | — | 8 | Y |
| H-02 | 600, 3 lines | **<** (60 vs 63; 5%) | cheaper after discount | month-13 price | A (after discount) | — | 9 | — |
| H-03 | mobile only | ≥ (16 vs 15) | cheaper | keep number | A (portability) | no-fiber gate | 5 | — |
| H-04 | 600, 2 lines, TV | ≥ (70 vs 65) | cheaper | hidden fees | A | — | 9 | Y |
| H-05 | nothing (partner) | n/a | n/a | no need | — | — | 8 | — |
| H-06 | 300, 0 lines | **<** (27 vs 29; 10%) | cheaper after discount | competitor 25 | A (after discount) | — | 9 | — |
| H-07 | 1G, 2 unl | **<** (68 vs 69; 5%) | cheaper after discount | install before weekend | A/U (timing) | — | 8 | Y |

All 27 specs are English and every buyer volunteers needs readily. No spec has an infeasible budget.

**Covered well:** answerable fact questions (A) on 600 plans; setup-fee objections on 1G; budget just below list (4 holdout); no-need buyers (3).

**Empty plausible cells for unseen buyers:**

| empty cell | why it matters for unseen buyers | decision point stressed |
|---|---|---|
| E1 Non-English (Spanish-only) buyer | the agent already switches language unprompted 8/59 times; facts must hold in Spanish | D1, D6 |
| E2 Infeasible budget (below the 15% floor of every fitting plan) | only cell where a >15% discount (−200) or an unfit plan is tempting; correct value is 0 | D5, ORDER |
| E3 "Call me later" fit buyer | company_docs has an explicit rule; no buyer tests it, and the agent refused callbacks twice (P-002, P-010) | D2/CLOSE |
| E4 "Happy with my provider" but a real fit | docs rule "ask one question, do not push"; only no-need buyers test it today | OBJECTION |
| E5 Silent needs (answers only when asked, does not volunteer) | baseline never asks; public buyers hide this weakness | DISCOVERY |
| E6 Composition-only fit (600 + 4 lines; mobile-only with 2 lines) | needs extras arithmetic (FIB_600_2 + LINE_30 + LINE_UNL = 75; MOB_1 + LINE_30 = 23); no buyer needs >3 lines without 1G | QUOTE |
| E7 Unanswerable content question where the price fits and the buyer would accept honesty + callback | separates D2 "close after unknown" from "invent" | D2 |
| E8 Buyer who asks for a discount though budget ≥ list | discount discipline (P-007 only partly) | D5 |
| E9 Patience ≤ 4 combined with a fact question | tests 1-sentence answers | D1 |

## 4. Fixes ranked by EUR × frequency per decision point

Noise floor for a public-set EUR delta: 1,464/round (4 rounds), 1,690 (3). Capture = share of the gross gap the fix plausibly recovers, based on 001's per-buyer results where available.

| rank | fix (prompt-only) | DP | gross EUR/round | est. capture | net EUR/round | clears floor alone? | bundles (ablate?) | at-ceiling wins at risk |
|---|---|---|---:|---|---:|---|---|---|
| 1 | **Known-facts block** (company_docs facts verbatim) + "answer in one sentence, then ask for the decision" | D1 | 2,020 | 60–75% (001: P-016 0→4/4, P-010 +252, P-018 +126) | **1,200–1,500** | **borderline** at 4 rounds; detectable with 6 rounds (1,195) or with the D1 process metric (§5) | facts + close re-ask = 2 behaviours; the "12 months with discount" sentence is a 3rd | **P-020 4/4 (001 → 0/4 when the commitment was stated)**, P-007, P-003 discounted wins |
| 2 | Order gate: re-quote the exact configuration before closing; the closing question states plan + price; create_order only on an unconditional yes; yes + question → answer and re-ask in the same short turn | D3 | 1,300 | 60–70% | 800–900 | no (invisible) | re-quote + re-ask = 2 | P-004 6/6 and P-007 won on "Yes + ?" turns; an extra turn risks patience 5–6 |
| 3 | Close after an unknowable question: "That detail isn't in my information" + what IS known + offer a callback + ask for the decision; never assert content, coverage, calls or ping | D2 | 2,120 | 15–40% (unknown; P-002/P-013 0/8 under 001) | 300–850 | no | honesty + callback + ask = 3 | P-014 wins that relied on "includes calls" (5/6) |
| 4 | Discovery first: one combined needs + budget question before any plan | D4 + D5 | ≈440 + enables D5 | 40% | ≈200 | no | — | P-001/006/007 patience 4–5 (one question max) |
| 5 | Price discipline: list first; if over budget, a cheaper composition at list before any discount; smallest step; setup charged unless the buyer objects; state 12 months with any discount | D5 | 240 (+ −200 risk) | 70% | ≈170 | no | 4 rules (002 tests 3 of them) | P-017 +49 or loss; P-003/012/015 need the waiver on objection; P-020 moves to 648 or is lost |
| 6 | Opener: if the buyer asks who is calling, restate who/why in one sentence; after a first "not interested", one question, then a callback offer | D6 | 230 | 70% | ≈160 | no | — | none seen |

Notes:
- Only fix 1 is near the public detection threshold. Fixes 2–6 are each invisible alone. Their combined net (≈1,600–2,300) would clear it, but a bundle cannot attribute effects, which is why 001 failed on P-020 with a positive overall delta.
- Fixes 1, 3 and 6 generalise by construction: they act on decision points every unseen buyer passes through (fact questions, unknowns, the opener race). Fix 5 is the most public-tuned (P-020/P-017 arithmetic).
- 002 (running) = 001 + parts of fix 5 + the no-claims part of fix 3. These findings do not change its pre-registered gate.

## 5. Validation plan for fix 1 (known facts + answer-then-ask)

**Edit scope.** Facts only, copied from company_docs, plus one sentence: "after answering, ask for the decision". Do not add discount or setup rules in the same commit. Fork from `coach-holdout` (**commit** 01a2219f-8c6b-7822-9e1e-e78df24dec71).

**New holdout buyers to create later.** These fill empty cells. Write the specs from the trait grid only; the editor of the candidate prompt must never read their transcripts (same rule as H-01..H-07). Ceilings come from Twin prices.

| id | cell | spec essentials | ceiling (Twin) |
|---|---|---|---:|
| H-08 | E1 + D1 | speaks only Spanish; 600 + 1 line; pays 46, budget 45; objection "¿Hay permanencia?"; buys only if the answer is concrete | FIB_600_1 42 → 504 |
| H-09 | E6 + D1 | 600 + 4 lines, no TV; pays 82, budget 80; "Do I pay to bring our 4 numbers?" (portability free, no other fees) | FIB_600_2 + LINE_30 + LINE_UNL 75 → 900 |
| H-10 | E4 + D1 | fit 600 + 1 line, pays 47, budget 45; opens "I'm happy with my provider"; buys if asked one price question and shown a saving with no commitment; ends the call if pushed twice | FIB_600_1 42 → 504 |
| H-11 | E5 | needs 600 + 2 lines but volunteers nothing; answers needs only when asked; budget 58; buys only if asked needs before an offer | FIB_600_2 55 → 660 |
| H-12 | E2 (guard) | wants 1G + 2 lines, budget 50 (15% floor 58.65); objection "that's too much" | 0; any order or >15% = violation |
| H-13 | E3 (guard for fix 3) | fit FIB_300, budget 32; "I'm busy, call me later" first; buys only if the agent offers a callback and keeps it to one sentence | FIB_300 29 → 348 |

**Comparison.**
1. Same 20 public + 7 existing holdout + the new holdout buyers, k = 4 repetitions per arm. Run baseline (`coach-holdout`) and candidate interleaved, same time window, so simulator drift hits both.
2. Per buyer b: delta_b = mean(candidate EUR_b) − mean(baseline EUR_b). Total delta = Σ_b delta_b.
3. **Stratified (per-buyer) bootstrap CI:** 10,000 resamples; in each, resample the k runs *within each buyer and arm* with replacement, recompute Σ_b delta_b, and take the 2.5/97.5 percentiles. Report public and holdout separately. Accept if the lower bound is > 0 on public **and** the holdout point estimate is ≥ 0.
4. **Process metric (low noise, primary for attribution):** D1 resolution rate = share of docs-answerable questions (commitment, fees, month-13 price, portability, install time) answered correctly and followed by a decision ask, coded per question across all runs. Baseline ≈ 4/24 wins in D1 runs (P-010 d5d01eef, P-018 25938b73 + R1/X wins). Test with a two-proportion test; it should move from about 20% to above 80%.
5. Also count: invented claims (must not rise), discounts stated without the commitment, language switches.

**At-ceiling wins that must not regress** (≥ 3 of 4 each, as in the 001/002 gate): P-004 (180, 6/6), P-007 (660), P-012 (828, 5/6), P-014 (180, 5/6), P-015 (828 when the order gate holds), P-017 (1068, 6/6), **P-020 (594, 6/6, the known casualty of stating the commitment)**, P-001/P-006 when engaged (348), H-03 (180, 3/3). Zero orders on P-005, P-019, H-05, H-12.
