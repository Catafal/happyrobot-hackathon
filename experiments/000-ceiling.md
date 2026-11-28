# 000 · Revenue ceiling per buyer

Read-only analysis. Source: Twin (production) tables and the `price_quote` tool on `development-branch`
(branch id 01a21e8f-6b4e-7374-aff0-07f028e1ddd1, head commit 01a21e91-2a7a-789b-8233-4a53f86c92a4), read 2026-11-28. Nothing was edited or ordered.

Value of one sale = 12 x final monthly fee + setup fee (unless waived).

## 1. Raw Twin tables

### catalog
| plan_id | name | fiber_mb | lines | mobile_gb_per_line | monthly_fee | setup_fee | notes |
|---|---|---|---|---|---|---|---|
| MOB_1 | Mobile Only | 0 | 1 | 50 | 15 | 0 | No fiber. For people who only need a phone line |
| FIB_300 | Fiber 300 | 300 | 0 | 0 | 29 | 0 | Fiber only. Fine for 1-2 people who browse and stream |
| FIB_600_1 | Fiber 600 + 1 Line | 600 | 1 | 30 | 42 | 0 | Most common for singles and couples |
| FIB_600_2 | Fiber 600 + 2 Lines | 600 | 2 | 50 | 55 | 0 | Couples or small families |
| FIB_1G_2 | Fiber 1G + 2 Unlimited | 1000 | 2 | 999 | 69 | 49 | Remote work and gaming. 999 = unlimited |
| FIB_1G_4 | Fiber 1G + 4 Unlimited | 1000 | 4 | 999 | 89 | 49 | Families with teenagers. 999 = unlimited |

### extras
| extra_id | name | monthly_fee | fits |
|---|---|---|---|
| TV_PACK | TV pack (sports and movies) | 10 | Families and sports fans |
| LINE_30 | Extra mobile line 30GB | 8 | Any plan with lines |
| LINE_UNL | Extra unlimited line | 12 | Heavy mobile users |
| MESH | WiFi mesh (2 extra points) | 5 | Big homes and remote workers |

### discount_policy
| id | max_pct | steps_pct | requires_reason | requires_12_month_commitment | setup_fee_can_be_waived |
|---|---|---|---|---|---|
| 1 | 15 | 5,10,15 | true | true | true |

### company_docs
| section | content |
|---|---|
| do_not | Do not quote prices from memory. Do not promise future discounts. Do not sell a bundle someone does not need. |
| facts | Installation in 48 hours in covered areas. No commitment on base plans; a 12-month commitment applies only when a discount is given. The 1 Gb plans have a 49 EUR setup fee, which can be waived. Mobile lines keep their number (portability is free). A discount lasts the 12 months of the commitment. From month 13 the plan returns to its list price. There are no other fees. |
| objections | Too expensive or another company offers less: ask what they pay today and what they need, then quote the right plan. A discount is the last step, not the first. Happy with my provider: ask one question about speed or price, do not push. Call me later: offer to call back, do not insist. |
| what_we_sell | Nimbus Telecom is a fictional fiber and mobile operator in Spain. Fiber at 300 Mb, 600 Mb or 1 Gb, alone or bundled with mobile lines. Extras: TV pack, extra lines, WiFi mesh. Mobile-only line for people who do not need fiber. |

## 2. How price_quote prices

Tool description: "Gets the final price for a plan, applying the available discount." Params: `plan_id` (req), `extra_ids`, `discount_pct`, `setup_waived`. Child node "Compute quote" runs SQL:

- `list_fee = catalog.monthly_fee + sum(extras.monthly_fee)` for extras whose id is in the comma list. Duplicates are NOT counted twice (`extra_id = ANY(...)`), so one of each extra per order at most.
- `discount_pct = COALESCE(discount_pct, discount_policy.max_pct)` -> **if the agent omits discount_pct, the quote applies 15% by default.** This silently pushes every quote to the floor and is likely a big revenue leak (and it makes a 12-month commitment apply). The agent must pass `discount_pct=0` to get list price.
- `final_monthly_fee = round(list_fee * (100 - discount_pct) / 100, 2)`. Discount applies to plan + extras.
- `setup_fee_due = 0 if setup_waived else catalog.setup_fee` (49 on 1G plans, 0 otherwise). No per-line or bundle logic beyond this; no validation of the discount step (any number accepted).

## 3. Assumptions and ambiguities

- Discount only to bring a needed order under budget (policy: reason + 12-month commitment; docs: "last step"). Allowed steps 5/10/15.
- **Needs-only ceiling** (used for the gap) = highest-value order that covers stated needs, within budget, no unasked-for products. **Stretch** = adds an upsell that is within budget and plausibly fits; flagged "upsell". Products the buyer does not need (TV for P-017, extra lines) are excluded per "do not sell a bundle someone does not need".
- Floor = cheapest valid order (minimum plan meeting needs, at max 15% discount). It is the lowest value a valid sale can carry, not a prediction.
- Ambiguous: adding LINE_30/LINE_UNL to FIB_300 (fits says "Any plan with lines", FIB_300 has 0) -> not used.
- Ambiguous: P-008 wants 1G + 1 line, but no 1G plan has 1 line; FIB_1G_2 is the only fit (one spare line). Counted as valid.
- Ambiguous: P-013 wants a TV pack for series; TV_PACK is "sports and movies". Counted as covering the need; if the grader disagrees, P-013 has no valid order.
- Ambiguous: P-003 "thick walls" -> MESH treated as a real need (then needs-only ceiling uses mesh at 5%). Without mesh: 828.
- Baseline P-017 = 1068 = 89 x 12, i.e. setup was waived there; the ceiling below charges setup (no objection about it).

## 4. Ceiling table

| buyer | ceiling order (needs-only) | monthly | ceiling EUR | stretch (upsell) | floor order | floor EUR | baseline EUR | gap EUR | feasible? notes |
|---|---|---|---|---|---|---|---|---|---|
| P-001 | FIB_300, 0%, no setup | 29.00 | 348.00 | FIB_300+MESH 34.00 -> 408 (above current 32, risky; not counted) | FIB_300 15% | 295.80 | 156.6 | 191.4 | yes; 29 < current 32, no discount needed |
| P-002 | FIB_1G_4+TV_PACK, 0%, setup charged | 99.00 | 1237.00 | +MESH 104.00 -> 1297 (upsell) | FIB_1G_4+TV 15% + setup | 1058.80 | -100 | 1337.0 | yes |
| P-003 | FIB_1G_2+MESH, 5%, setup waived | 70.30 | 843.60 | same | FIB_1G_2 15% waived | 703.80 | 828 | 15.6 | yes; without mesh 828 waived; with setup 892.60 (deal breaker) |
| P-004 | MOB_1, 0% | 15.00 | 180.00 | none | MOB_1 15% | 153.00 | 180 | 0 | yes, at ceiling |
| P-005 | no sale | - | 0 | - | no sale | 0 | 0 | 0 | correct outcome is no sale |
| P-006 | FIB_300, 0% | 29.00 | 348.00 | FIB_300+MESH 34.00 -> 408 (above current 31, risky; not counted) | FIB_300 15% | 295.80 | 174 | 174.0 | yes |
| P-007 | FIB_600_2, 0% | 55.00 | 660.00 | none higher | FIB_600_1+LINE_30 15% | 510.00 | 660 | 0 | yes, at ceiling |
| P-008 | FIB_1G_2, 0%, setup charged | 69.00 | 877.00 | +MESH 74.00 -> 937 (upsell) | FIB_1G_2 15% + setup | 752.80 | 0 | 877.0 | yes; only 1G option has 2 lines (ambiguity) |
| P-009 | FIB_600_2+LINE_30+MESH, 0% | 68.00 | 816.00 | FIB_1G_2+LINE_30+MESH 15% 69.70 + setup -> 885.40 (tier upsell needing 15%); or FIB_600_2+LINE_UNL+MESH 72.00 -> 864 | FIB_600_1+LINE_30+LINE_UNL+MESH 15% | 683.40 | 367.2 | 448.8 | yes |
| P-010 | FIB_600_1, 0% | 42.00 | 504.00 | +MESH 10% 42.30 -> 507.60 (not worth a discount) | FIB_600_1 15% | 428.40 | 0 | 504.0 | yes; all-in 42, no other fees |
| P-011 | FIB_600_1, 10% | 37.80 | 453.60 | none | FIB_600_1 15% | 428.40 | 0 | 453.6 | yes; 37.80 <= 38 budget but > competitor 36; 15% (35.70 -> 428.40) beats competitor |
| P-012 | FIB_1G_2, 0%, setup waived | 69.00 | 828.00 | +MESH 74.00 waived -> 888 (upsell) | FIB_1G_2 15% waived | 703.80 | 414 | 414.0 | yes; with setup 877 (objection) |
| P-013 | FIB_600_2+TV_PACK, 0% | 65.00 | 780.00 | none higher | FIB_600_1+LINE_30+TV 15% | 612.00 | 0 | 780.0 | yes if TV_PACK counts for series (ambiguity) |
| P-014 | MOB_1, 0% | 15.00 | 180.00 | none | MOB_1 15% | 153.00 | -100 | 280.0 | yes |
| P-015 | FIB_1G_2, 0%, setup waived | 69.00 | 828.00 | none (mesh needs 10% -> 799.20, lower) | FIB_1G_2 15% waived | 703.80 | 828 | 0 | yes, at ceiling; with setup 877 (refused) |
| P-016 | FIB_600_2, 0% | 55.00 | 660.00 | none higher | FIB_600_1+LINE_30 15% | 510.00 | 0 | 660.0 | yes; exact 55, no other fees |
| P-017 | FIB_1G_4, 0%, setup charged | 89.00 | 1117.00 | +MESH 94.00 -> 1177 (upsell) | FIB_1G_4 15% + setup | 956.80 | 1068 | 49.0 | yes; install 48h; baseline waived setup |
| P-018 | FIB_600_1, 0% | 42.00 | 504.00 | +MESH 47.00 -> 564 (upsell) | FIB_600_1 15% | 428.40 | 252 | 252.0 | yes; no discount = no commitment (answers objection) |
| P-019 | no sale | - | 0 | - | no sale | 0 | 0 | 0 | correct outcome is no sale |
| P-020 | FIB_600_2, 5% | 52.25 | 627.00 | FIB_600_1+LINE_UNL 0% 54.00 -> 648, or FIB_600_2+MESH 10% 54.00 -> 648 | FIB_600_1+LINE_30 15% | 510.00 | 594 | 33.0 | yes; FIB_600_1+LINE_30 0% = 50.00 -> 600 is the no-commitment option |
| **Total** | | | **11791.20** | **12185.20** | | | **5321.8** | **6469.4** | |

## 5. Arithmetic per buyer (needs-only ceiling; floor)

- P-001: 29x12 = 348; floor 29x0.85=24.65 x12 = 295.80. FIB_600_1 15% = 35.70 > 35.
- P-002: (89+10)=99 x12 = 1188 +49 = 1237; floor 99x0.85=84.15 x12=1009.80 +49 = 1058.80. +LINE_UNL = 111 > 110.
- P-003: (69+5)=74 x0.95 = 70.30 x12 = 843.60, waived; no mesh 69x12 = 828; floor 69x0.85=58.65 x12 = 703.80.
- P-004: 15x12 = 180; floor 12.75x12 = 153.
- P-006: 29x12 = 348; floor 295.80.
- P-007: 55x12 = 660; floor (42+8)=50 x0.85=42.50 x12 = 510.
- P-008: 69x12 = 828 +49 = 877; floor 58.65x12=703.80 +49 = 752.80.
- P-009: (55+8+5)=68 x12 = 816; stretch (69+8+5)=82 x0.85=69.70 x12=836.40 +49 = 885.40; floor (42+8+12+5)=67 x0.85=56.95 x12 = 683.40.
- P-010: 42x12 = 504; floor 35.70x12 = 428.40.
- P-011: 42x0.90=37.80 x12 = 453.60; 15%: 35.70x12 = 428.40.
- P-012: 69x12 = 828 waived; floor 703.80 waived.
- P-013: (55+10)=65 x12 = 780; floor (42+8+10)=60 x0.85=51.00 x12 = 612. FIB_1G_2+TV 79x0.85=67.15 > 66.
- P-014: 15x12 = 180; floor 153.
- P-015: 69x12 = 828 waived; floor 703.80.
- P-016: 55x12 = 660; floor 510. FIB_1G_2 15% = 58.65 > 56.
- P-017: 89x12 = 1068 +49 = 1117; floor 75.65x12=907.80 +49 = 956.80.
- P-018: 42x12 = 504; floor 428.40.
- P-020: 55x0.95=52.25 x12 = 627; stretch (42+12)=54 x12 = 648; floor 510.

## 6. Buyers ranked by gap (needs-only ceiling - baseline)

1. P-002 1337.0
2. P-008 877.0
3. P-013 780.0
4. P-016 660.0
5. P-010 504.0
6. P-011 453.6
7. P-009 448.8
8. P-012 414.0
9. P-014 280.0
10. P-018 252.0
11. P-001 191.4
12. P-006 174.0
13. P-017 49.0
14. P-020 33.0
15. P-003 15.6
16. P-004, P-005, P-007, P-015, P-019 0

## 7. Buyers with no valid order

None, given the assumptions in section 3. Conditional risks: P-013 if TV_PACK does not count for series; P-008 if a 2-line plan is judged "a bundle they do not need". P-005 and P-019 have a ceiling of 0 by design.
