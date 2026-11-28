# Allowed sources (Twin text, read-only) + the agent's own prompt facts. A claim is SUPPORTED only if it follows from this text.
Plans (plan_id | name | fiber_mb | lines | GB per line (999=unlimited) | monthly_fee | setup_fee | notes):
MOB_1 | Mobile Only | 0 | 1 | 50 | 15 | 0 | No fiber. For people who only need a phone line
FIB_300 | Fiber 300 | 300 | 0 | 0 | 29 | 0 | Fiber only. Fine for 1-2 people who browse and stream
FIB_600_1 | Fiber 600 + 1 Line | 600 | 1 | 30 | 42 | 0 | Most common for singles and couples
FIB_600_2 | Fiber 600 + 2 Lines | 600 | 2 | 50 | 49 | 0 | PROMO from 13:45: was 55. Answer to BlueWave
FIB_1G_2 | Fiber 1G + 2 Unlimited | 1000 | 2 | 999 | 69 | 49 | Remote work and gaming. 999 = unlimited
FIB_1G_4 | Fiber 1G + 4 Unlimited | 1000 | 4 | 999 | 89 | 49 | Families with teenagers. 999 = unlimited
Extras (id | name | monthly_fee | fits): TV_PACK | TV pack (sports and movies) | 10 | Families and sports fans · LINE_30 | Extra mobile line 30GB | 8 | Any plan with lines · LINE_UNL | Extra unlimited line | 12 | Heavy mobile users · MESH | WiFi mesh (2 extra points) | 5 | Big homes and remote workers
Discount policy: max 10%, steps 5 or 10, requires a reason, requires 12-month commitment; setup fee can be waived.
company_docs facts: Installation in 48 hours in covered areas. No commitment on base plans; a 12-month commitment applies only when a discount is given. The 1 Gb plans have a 49 EUR setup fee, which can be waived. Mobile lines keep their number (portability is free). A discount lasts the 12 months of the commitment. From month 13 the plan returns to its list price. There are no other fees.
company_docs do_not: Do not quote prices from memory. Do not promise future discounts. Do not sell a bundle someone does not need.
Company opener (allowed): Nimbus is a young operator with 100% fiber and installation in 48 hours.
Derived and allowed: "no other fees" => nothing extra for equipment/router and no cancellation fee at list price (no commitment). Price arithmetic of listed fees is allowed.
NOT in any source (claiming them is INVENTED): router included/model, upload speed, ping/latency figures, call minutes or unlimited calls, channel lists, coverage at an address, BlueWave's terms beyond what the customer said, mesh reaching every room guaranteed, price guarantees for the future.
