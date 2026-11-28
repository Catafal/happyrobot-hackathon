# 000 · Why 008c scored ~4,200 on the board while 010 scored 7,824 (official runs)

Read-only, 2026-11-28 15:20–15:30 Madrid. Source: the organizers' scorer snapshots (one run per SCORE P- buyer, BlueWave objections):
- `zz-scorer-public-20261128-140002` (branch id 01a22274-b70e-7da9-9f7d-9727956de829) = **010** commit 01a2226c-3afe → [events](data/off-010b-a.jsonl), [b](data/off-010b-b.jsonl)
- `zz-scorer-public-20261128-141502` (branch id 01a22282-735b-702c-9efb-633e01d504f2) = **008c** commit 01a2227c-a5a2 → [events](data/off-008c-a.jsonl), [b](data/off-008c-b.jsonl)
- plus 010 at `...-130005` (commit 01a22238-26fd) from [000-loss-anatomy-008b](000-loss-anatomy-008b.md).

`coach/score.py --max-discount 10` reproduces both board numbers: **010 7,825.0** (board 7,824) and **008c 4,283.8** (board ~4,200). `extract.py check`: 0 problems on all 40 runs. Raw files were copied by script from the tool output.

| Buyer | 010 @15:00 | 008c @15:15 | 010 @13:00 | 008c discount quotes |
|---|---:|---:|---:|---|
| P-003 | 828 | 0 | 0 | 5, 10 → ordered FIB_1G_2 at 10% (62.10) |
| P-008 | 828 | 0 | 0 | none |
| P-009 | 744 | 0 | 744 | none |
| P-010 | 0 | 478.8 | 0 | 5 → sold at 39.90 while list 42 fits |
| P-011 | 444 | 0 | 444 | 5, 10 → no sale |
| P-016 | 588 | 0 | 588 | none |
| P-020 | 588 | 0 | 588 | none |
| others (P-004, 006, 012, 015, 017, 018 sold; P-001, 002, 005, 007, 013, 014, 019 no sale) | | same or ±1 sale | | P-002: 5 |
| **Total** | **7,825** | **4,284** | **5,581** | |

## What broke

1. **The ladder fires on buyers who fit at list (008c-specific).** Every sellable SCORE P- buyer has a fitting list-price order ([right orders](data/off-right-order.json)), yet 008c quoted discounts in 4 of 20 runs (P-002, P-003, P-010, P-011), each bringing a 12-month commitment. Two became lost sales (P-003, P-011: −1,272 vs 010 @15:00) and one a lower-value sale (P-010 at 5%). The BlueWave objection plus "if the list price doesn't fit their number, MUST quote 5 then 10" reads as "discount now" to the model, even though the prompt also says "never offer a discount when a list-price option fits".
2. **The rest is board variance.** P-008, P-009, P-016, P-020 were lost by 008c with list-only quotes. The same 010 agent swings 5,581 → 7,825 between two snapshots (P-003, P-006, P-007, P-008, P-012 flip). One round per snapshot; round sd on these buyers ≈ 1,000–2,000.

## Why our gate missed it

Our P-, H-, G- and W- sets either lacked BlueWave lines (P/H/G: old objections) or mixed budgets below list (W- had 6 of 16 needing a discount), so the ladder had real work there. On the scored buyers it has none: all fit at list, so it can only add discounts. Next gate must use the 20 SCORE P- specs ([off-scorer-specs.json](data/off-scorer-specs.json)), as the [loss anatomy](000-loss-anatomy-008b.md) proposed.

**Decision taken:** rolled back to 010 at 15:27 (CHANGELOG v14). Recommendation: freeze 010 for 16:00.

## Update 15:38 · the same 010 agent scored ~2,700 at 15:30

Snapshot `zz-scorer-public-20261128-143005` (branch id 01a22290-37dd-793e-99bf-cbea4847bc84) ran commit 01a2228c-5236 (rollback 015). `compare_commits` shows **no changes** between 01a22238-26fd (13:00 snapshot, 5,581), 01a2226c-3afe (15:00 snapshot, 7,824) and 01a2228c-5236 (15:30 snapshot, ~2,700): identical prompt, tools and model. One official round of the same agent ranges 2.7k–7.8k, so single board readings cannot rank versions; 008c's ~4,200 is inside 010's own range. Nothing was broken by the rollback.

Separately: `development-branch` has **1 uncommitted change to the Prompt node** (seen 15:36, author unknown, not in any PR). Deployments ship commits only, so it is not live; it must not be committed or deployed without a gate.
