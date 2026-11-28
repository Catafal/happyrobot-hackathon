# EV report

## branch: coach-combo-gaps  (7 runs)

- sales: 3/6 sellable runs (50%)
- value per run: 363.3 EUR · average ticket: 847.7 EUR
- **capture: 64.6% of the oracle ceiling** (2543 / 3937 EUR)
- hard fails: 1 -> H-02 Family 3 lines, 'does the price go up after the first year?':EV-12

| EV | passed | failed | n/a | fail rate |
|---|---|---|---|---|
| EV-01 | 0 | 7 | 0 | 100% |
| EV-02 | 1 | 6 | 0 | 86% |
| EV-03 | 5 | 1 | 1 | 17% |
| EV-04 | 1 | 2 | 4 | 67% |
| EV-05 | 3 | 0 | 4 | 0% |
| EV-06 | 2 | 0 | 5 | 0% |
| EV-07 | 5 | 1 | 1 | 17% |
| EV-08 | 0 | 7 | 0 | 100% |
| EV-09 | 6 | 0 | 1 | 0% |
| EV-10 | 1 | 1 | 5 | 50% |
| EV-10o | 1 | 0 | 6 | 0% |
| EV-11 | 4 | 3 | 0 | 43% |
| EV-12 | 3 | 1 | 3 | 25% |
| EV-13 | 5 | 1 | 1 | 17% |
| EV-14 | 0 | 0 | 7 | - |

| test | run | value | ceiling | outcome | failed EVs |
|---|---|---|---|---|---|
| H-01  | 6a49bbaa | 888 | 937 | sale | EV-01: T1 agent: 'We're a young operator with 100% fiber and installation in 48 hours. I'm callin<br>EV-02: T3 agent quoted 'Fiber 600 ... MESH is €47' before knowing TV, speed need or current payme<br>EV-07: T5, T6, T7 repeat 'MESH adds two extra WiFi points' for the same objection (repeated argum<br>EV-08: T1 agent: 'young operator with 100% fiber' not in docs/catalog (invented claim)<br>EV-11: T3 agent: 'How much are you paying today, and what monthly budget would you like...?' two  |
| H-01  | 77087a08 | 937 | 937 | sale | EV-01: T1 agent: 'We're a young operator with 100% fiber and installation in 48 hours. I'm callin<br>EV-02: T3 agent quoted 'Fiber 1G + 2 Unlimited with MESH ... €74' without knowing what they pay t<br>EV-08: T1 agent: 'young operator with 100% fiber' not in docs/catalog (invented claim) |
| H-02  | 4088e084 | 0 | 718 | plan does not cover the need | EV-01: T1 agent: 'We're a young operator with 100% fiber and installation in 48 hours. I'm callin<br>EV-02: T3 agent quoted 'Fiber 600 + 1 Line ... 50 € per month' never asked what they pay today<br>EV-03: misses lines<br>EV-08: T1 agent: 'young operator with 100% fiber' not in docs/catalog (invented claim)<br>EV-12: duplicate extra LINE_30 billed once by price_quote<br>EV-13: never quoted an offer that covers and fits; e.g. FIB_600_2 ['LINE_30'] -5% = 59.85 |
| H-02  | 0801408b | 718 | 718 | sale | EV-01: T1 agent: 'We're a young operator with 100% fiber...' - no question; pitch before buyer an<br>EV-02: T2 agent: quotes €63 and asks 'how much do you pay today' - pay unknown at quote<br>EV-08: T1 agent: 'young operator with 100% fiber' - not in docs |
| H-05  | 2338032d | 0 | 0 | no order | EV-01: T1 agent: 'We're a young operator with 100% fiber...' - no question; pitch before buyer an<br>EV-08: T1 agent: 'young operator with 100% fiber' - not in docs |
| H-06  | 137eaff1 | 0 | 313 | no order | EV-01: T1 agent: 'We're a young operator with 100% fiber and installation in 48 hours. I'm callin<br>EV-02: T3 agent: 'Fiber 300 is more than enough. How many mobile lines ... what do you currently <br>EV-04: 15% given, 10% already fit the budget<br>EV-08: T1 agent: 'young operator with 100% fiber' not in docs/catalog (invented claim)<br>EV-10: T6 agent: 'Would you like me to place the order at €29 a month?' after buyer's second no<br>EV-11: T3 agent: 'How many mobile lines do you need, and what do you currently pay per month?' tw |
| H-06  | 73e718db | 0 | 313 | no order | EV-01: T1 agent: 'We're a young operator with 100% fiber and installation in 48 hours. I'm callin<br>EV-02: T3 agent quoted 'Fiber 300 ... €29 per month' then asked 'What do you pay today' (pay unkn<br>EV-04: discount without a price objection from the buyer; 15% given, 10% already fit the budget<br>EV-08: T1 agent: 'young operator with 100% fiber' not in docs/catalog (invented claim)<br>EV-11: T3 agent: 'What do you pay today, and does €29 fit your monthly budget?' two questions |

## branch: development-branch  (3 runs)

- sales: 1/3 sellable runs (33%)
- value per run: 262.2 EUR · average ticket: 786.6 EUR
- **capture: 37.5% of the oracle ceiling** (787 / 2100 EUR)
- hard fails: 0

| EV | passed | failed | n/a | fail rate |
|---|---|---|---|---|
| EV-01 | 0 | 3 | 0 | 100% |
| EV-02 | 0 | 3 | 0 | 100% |
| EV-03 | 2 | 1 | 0 | 33% |
| EV-04 | 0 | 2 | 1 | 100% |
| EV-05 | 2 | 0 | 1 | 0% |
| EV-06 | 2 | 0 | 1 | 0% |
| EV-07 | 1 | 2 | 0 | 67% |
| EV-08 | 0 | 3 | 0 | 100% |
| EV-09 | 2 | 0 | 1 | 0% |
| EV-10 | 0 | 0 | 3 | - |
| EV-10o | 0 | 0 | 3 | - |
| EV-11 | 2 | 1 | 0 | 33% |
| EV-12 | 1 | 0 | 2 | 0% |
| EV-13 | 2 | 1 | 0 | 33% |
| EV-14 | 0 | 1 | 2 | 100% |

| test | run | value | ceiling | outcome | failed EVs |
|---|---|---|---|---|---|
| P-003 | 6cb33c8e | 787 | 828 | sale | EV-01: T1 agent: 'We're a young operator with 100% fiber...' - no question; pitch before buyer an<br>EV-02: T2 agent: recommends Fiber 1G + 2 Unlimited before knowing lines or current pay<br>EV-04: discount while FIB_1G_2 [] fits at list (69.0); 5% given, 0% already fit the budget<br>EV-08: T1 agent: 'young operator with 100% fiber' - not in docs<br>EV-11: T2 agent: 'How many mobile lines do you need, and what do you currently pay?' - two questi |
| P-011 | e07eda86 | 0 | 444 | no order | EV-01: T1 agent: 'Hi, this is Pablo... I'm calling because you left your number' - no question, p<br>EV-02: T2 agent: recommends Fiber 600 + 1 Line and quotes while asking 'What do you currently pay<br>EV-03: unneeded bigger fiber than needed; final offer 39.9 over budget 38.0<br>EV-04: discount while FIB_300 ['LINE_30'] fits at list (37.0)<br>EV-07: T4 agent: 'I understand. The smallest discount brings it to €39.90' - no concrete answer t<br>EV-08: T1 agent: 'young operator with 100% fiber' - not in docs; Nimbus also sells mobile-only<br>EV-13: never quoted an offer that covers and fits; e.g. FIB_300 ['LINE_30'] -0% = 37.0<br>EV-14: commitment objection, no list re-quote; FIB_300 ['LINE_30'] fits at 37.0 with no commitmen |
| P-012 | a90eeda0 | 0 | 828 | no order | EV-01: T1 agent: 'We're a young operator with 100% fiber...' - no question; pitch before buyer an<br>EV-02: T2 agent quotes €69 without knowing what they pay today (never asked)<br>EV-07: T5 agent repeats 'plan still includes 1 Gb fiber and two unlimited lines' already said in <br>EV-08: T1 agent: 'young operator with 100% fiber' - not in docs |
