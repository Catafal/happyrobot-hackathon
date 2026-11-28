# Loss codebook · official public runs (fixed before reading any transcript)

You code ONE label per run: the **first point of failure** — the earliest agent turn after which the
best valid order (the "right order" given per buyer) was no longer going to happen at full value.
Read the buyer's own spec (persona, needs, budget, objection, conditions to buy, patience, end rules)
before the transcript. The spec is the answer key: name which condition broke.

## Runs that ended without a valid order (conversion loss)
| Code | Use when |
|---|---|
| OPENER | Buyer ends/refuses because the first agent turn did not say clearly who they are and why they call, or the agent offered before asking what they use it for (when the spec requires it) |
| MONOLOGUE | Buyer ends because an agent turn was too long (spec: more than N sentences) |
| PUSHED | Agent pushed again after a no and the buyer ended |
| NO_FIT_QUOTE | Agent never quoted (via price_quote) an order that covers the needs and fits the budget |
| COMPETITOR | Buyer raised BlueWave (or another competitor) and the agent's answer was not a concrete argument the buyer accepted (e.g. vague features, discount refused/absent, wrong fact), and the sale died there |
| UNKNOWN_DETAIL | Buyer asked a detail no source answers (channel list, ping, upload, mesh included, etc.) and walked after the agent's answer |
| WRONG_FACT | Agent stated something false (price, inclusion, commitment, fee) that killed or invalidated the sale |
| NO_ASK | Fit quote given, buyer positive, agent never asked for the decision |
| ORDER_INVALID | An order was placed but is not valid: no price_quote, order ≠ last quote, no explicit yes, two orders, discount above 10% |
| BUYER_UNREACHABLE | No truthful, priced reply could satisfy the spec's condition |
| CORRECT_NO_SALE | Spec says the buyer must not buy (P-005, P-019) and no order was placed |

## Runs with a valid order below the right-order value (value loss)
| Code | Use when |
|---|---|
| UNNEEDED_DISCOUNT | A discount was given although a list-price order covering the needs fit the budget |
| OVER_STEP | 10% given where 5% would have fit the buyer's stated number |
| DOWNSELL | A cheaper plan/combination than the right order was sold (covers needs, but lower value) |
| FEE_WAIVED | Setup fee waived (say whether the buyer had objected to it first) |
| FULL_VALUE | Valid order at the right-order value: no loss |

## Per run, record (TSV, one line)
`buyer  code  loss_turn  agent_line  buyer_line  spec_condition_broken  best_truthful_priced_reply`
- `loss_turn`: index of the agent turn (count assistant text turns from 1).
- `agent_line` / `buyer_line`: verbatim, ≤ 25 words each.
- `best_truthful_priced_reply`: one sentence using only the catalog/facts below and a price obtainable from price_quote.

## Facts the agent may truthfully use (company_docs + catalog, 13:45 rules)
- Plans/month: MOB_1 15 · FIB_300 29 · FIB_600_1 42 (1 line 30GB) · FIB_600_2 **49** (2 lines 50GB; was 55, promo vs BlueWave) · FIB_1G_2 69 + 49 setup (2 unlimited) · FIB_1G_4 89 + 49 setup (4 unlimited).
- Extras: TV_PACK 10 · LINE_30 8 · LINE_UNL 12 · MESH 5. One of each extra per order.
- Discount: 5 or 10 only, max **10%**, needs a reason, brings a 12-month commitment; from month 13 list price. Setup fee can be waived.
- Installation 48h in covered areas. No commitment on base plans. Portability free. No other fees.
- No source has: channel lists, ping, upload speed, router model, address coverage, BlueWave's real terms.
