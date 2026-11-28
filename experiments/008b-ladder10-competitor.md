# 008b · Forced ladder capped at 10 + competitor price as the customer's number

| Field | Value |
| --- | --- |
| Date and time (Madrid) | 2026-11-28 13:54 (built), runs launched ~13:56, gate 14:07 |
| Coach or hand edit | Coach (Claude Code, approaches session) |
| Reference HappyRobot commit | Live re-measure `002p` = commit 01a221df-ea97-7af8-a6eb-9c4ecfd33093 (`coach-genholdout`, = live 002 + G tests) under the new catalog, 13:48–14:00. Live is now 01a22238-26fd (010 = 002 + "5 or 10" hotfix); see deviation below |
| Candidate branch and commit | `coach-008b-ladder10-competitor` (branch id 01a22238-796b-7470-b1c5-9342fb36b64f), commit 01a22238-796f-7c73-8bda-19912a6096d8, parent 008 commit 01a22224-782f. Prompt only vs 008 |
| Decision | **Deployed 14:08** (fast lane, PASS on all 4 checks, deviation documented; Jordi approved) |
| Final deployed commit | merge commit 01a22244-7cda-7628-acf9-92f769d0eb09 ("Deployment 9d0eb09"), via `coach-008b-release` 01a22243-efcb and PR #4 |

## Change

On 008's prompt:
- "call it again with 10; if still above, with 15." → "call it again with 10. Never go above 10."
- "until you have quoted 15" → "until you have quoted 10"
- after "ask for that number before offering any discount." add "If they mention a cheaper offer from another company, use that price as their number." (BlueWave 45 vs FIB_600_2 49: 10% = 44.10 beats it.)

## Fast gate (2 rounds × 27 public + holdout, `coach/score.py --max-discount 10`)

| # | Check | Live 002p | 008b | Result |
| --- | --- | ---: | ---: | --- |
| 1 | Public strict EUR/round above live | 5,398.3 (9.0 sales) | **6,385.0** (9.5 sales) | PASS (+986.7) |
| 2 | Hard-rule breaks (discount > 10%, order without price_quote, order on P-005/P-019/H-05, double order) | — | 0 | PASS |
| 3 | Holdout not more than 600 below live | 90.0 | **1,281.8** | PASS (+1,191.8) |
| 4 | No always-selling buyer at 0/2 | P-004 1/2, P-007 2/2, P-017 2/2 | P-004 1/2, P-007 2/2, P-017 2/2 | PASS |

Not blocking: 1 order ≠ last quote (P-011 S1: 3 quotes, ordered FIB_300+LINE_30 at 37, strict 0, lenient 444).

Buyer movers (strict per run, live → 008b): H-02 0,0 → 684,684 · H-07 0,0 → 0,836 · P-009 0,0 → 0,744 · P-016 0,0 → 0,588 · P-003 0,828 → 828,828 · P-012 828,0 → 828,828 · H-03 180,0 → 180,180 · P-010 0,504 → 0,0 · P-014 180,0 → 0,0 · P-006 348,348 → 0,348 · P-001 0,331 → 348,0.

**Deviation.** The reference is 002 before the 13:55 hotfix, not 010. The only difference is the discount-steps phrase ("5, 10 or 15" vs "5 or 10"); 002p made no order above 10% on public or holdout (its one, G-04, is in the generated set). 008b's prompt replaces that sentence entirely.

**Merge note.** Rebasing onto `development-branch` has one conflict (Prompt node, edited by both 010 and 008b); taking 008b's side gives exactly the tested prompt. The PR also brings the 20 G- and 8 D- tests into `development-branch` (tests only, no agent effect).

## Generated and D- (extracted after the deploy; not gating, but a warning)

Full screen: [scores](data/008b-scores.csv), [summary](data/008b-summary.md). `extract.py check`: 0 problems.

| Set | Live 002p | 008 | 008b |
| --- | ---: | ---: | ---: |
| Generated strict EUR/round | 7,006.4 (11.0 sales) | 6,873.0 | **5,779.7** (9.5) |
| D- valid / fit quote (diagnosis only) | 4/16, 8/16 | 3/16, 11/16 | **1/16**, 9/16 |
| Public + holdout + generated | 12,494.7 | 14,160.6 | 13,446.5 |

**Generated −1,226.7 vs live.** Per buyer it is single lost runs at high-value buyers, not a broad drop: G-19 (1,237 → one of two runs lost after 1 quote, no order), G-11 (−324), G-03 (−294), G-05 (−239); G-02 +174, G-04 +100, the rest flat. 008 (same ladder with a 15% step) was −133 on this set, so the extra 008b lines (cap at 10, competitor price as target) or 2-round variance explain it; 2 rounds can't separate them. Over all three sets 008b is still +951.8/round vs live.

**Follow-up for the final lane (15:15–15:55):** re-measure 008b and the previous live (010) on public + holdout + generated with more rounds before 15:55; if the generated drop holds, the candidates to compare are 008 with its ladder capped at 10 only, or 010.

## Re-measure vs 010 (14:16–14:26, decides whether 008b stays live)

Rule fixed before results: 008b stays live if its 4-round total over public + holdout + generated is at least 010's. 010 runs on `coach-010g-remeasure` (branch id 01a2224b-f4ca-79c5-945d-4b3dd3c54847, commit 01a2224b-f4d1-7b52-a02a-184fe3dd74dd = coach-genholdout + the 010 edit; runs report working commit 01a2224c-20d8, checked on the run listing). New runs: 008b S3–S4 and 010g R1–R2, 4 × 47 ([launch files](data/), [scores](data/008b-remeasure-scores.csv), [summary](data/008b-remeasure-summary.md)). `extract.py check`: 0 problems.

| Set (strict EUR/round, cap 10) | 008b (4 rounds) | 010 pooled (002p 2 + 010g 2) | 010g only (2 rounds) |
| --- | ---: | ---: | ---: |
| Public | **6,517.4** (conv 50%) | 5,572.3 (46%) | 5,746.3 (48%) |
| Holdout | 901.9 (29%) | 862.9 (25%) | **1,635.8** (43%) |
| Generated | 6,206.1 (49%) | **6,600.4** (49%) | 6,194.5 (42%) |
| **Total** | **13,625.5** | 13,035.6 | 13,576.6 |

**Decision: 008b stays live** (+589.9 vs pooled 010, +48.9 vs fresh 010g). The first generated gap (−1,227 at 2 rounds) shrank to −394 vs pooled and +12 vs fresh 010g: mostly variance. Honest reading: 008b's edge is on the public set (+771 to +945); on the unseen-like sets (holdout + generated) it is about even with 010.

## BlueWave set (W-01..W-16): 008b vs 010 (14:33–14:46)

New gate-only set from `coach/gen_buyers.py bluewave` ([buyers](bluewave-buyers.json)): post-13:45 catalog (FIB_600_2 49, cap 10), 12 buyers cite BlueWave's Fiber 600 + 2 lines at 45 (budgets 45–59: list fits for 6, 5% for 2, 10% for 4), 4 controls without BlueWave. Tests created on `coach-008b-ladder10-competitor` and `coach-010g-remeasure` (prompts verified character for character against the file), 2 rounds each = 64 runs ([008b launch](data/008b-launch-W.tsv), [010g launch](data/010g-launch-W.tsv), [scores](data/W-scores.csv)). `extract.py check`: 0 problems; every run matched to its launch round, no duplicates.

| Set (strict EUR/round, cap 10) | 008b | 010 |
| --- | ---: | ---: |
| 12 BlueWave buyers | 1,881.6 | **2,822.4** |
| 4 controls | 1,885.0 | 1,885.0 |
| Sales / conversion | 13/32, 41% | **16/32, 50%** |
| Avg EUR per sale | 579 | 588 |
| Discount given when list fits (`unneeded_discount`) | 5 | 5 |

**Mechanism (from tool calls, no transcripts read):** 008b's competitor line makes 45 the target, so every BlueWave sale is FIB_600_2 at 10% = 44.10 (529.2/yr), including buyers whose budget covers list (W-03 55, W-07 50, W-12 53). 010 sells the same buyers at 5% (46.55, 558.6) or list (588) and converts more (W-01, W-03, W-04, W-07). Neither version sells the buyers who need the full 10% (W-02, W-05, W-08, W-11) or W-06 (TV), and both discount some buyers whose budget covers list.

**Reading:** on buyers like the post-13:45 leaderboard ones, 008b's competitor line costs about 941 EUR/round vs 010. The ladder itself is neutral on the controls.

## 008c: 008b without the competitor line (14:50–15:09) · deployed 15:10

`coach-008c-ladder10-only` (branch id 01a2226c-8328-7c0d-a273-a4e59909daa2), prompt commit 01a2226c-832a-7ab6-b924-2864410307e9 (removes "If they mention a cheaper offer from another company, use that price as their number."); W- tests committed as 01a2226c-cac9 (runs report it as working commit). 32 W runs ([launch](data/008c-launch-W.tsv)) + 54 public/holdout runs ([launch](data/008c-launch-PH.tsv)); W- prompts verified against the file. `extract.py check`: 0 problems.

| Set (strict EUR/round, cap 10) | 008c | 010 (live before) | 008b |
| --- | ---: | ---: | ---: |
| BlueWave W-01..W-16 (2 rounds) | **5,002.9** (17/32 sales, 3 unneeded discounts) | 4,707.4 (16/32, 5) | 3,766.6 (13/32, 5) |
| Public | **6,754.3** (1.9 rounds; round 1 still extracting at decision) | 5,572.3 pooled 4r / 5,746.3 fresh 2r | 6,517.4 (4r) |
| Holdout | 1,320.0 (2r) | 862.9 pooled / 1,635.8 fresh | 901.9 |
| Hard-rule breaks | 0 (no >10%, no order without quote, no no-sale order, no double order) | | |
| P-004 / P-007 / P-017 | 2/2, sells, 2/2 | | |

**Decision: deployed** (fast-lane PASS vs live 010, and the condition Jordi set at 14:48: beat 010 on both W and public + holdout). Rebased as `coach-008c-release` (01a2227c-070a, commit 01a2227c-0813, Prompt = 008c) -> PR #6 -> merge commit 01a2227c-a5a2-78e4-9c75-c15838622610, "Deployment 8622610".

**Complete screen (15:15).** Public round C1 finished after the deploy: 008c public over 2 full rounds = **6,460.3** EUR/round (11.0 sales/round), counting P-007 C1 as 0 because HappyRobot had not graded it yet (create_order FIB_600_2 at 49 after an explicit yes; 6,754.3 if it passes). Still above 010 (5,572.3 pooled / 5,746.3 fresh). Holdout 1,320.0, BlueWave 5,002.9 unchanged. [Scores](data/008c-scores.csv), [summary](data/008c-summary.md). Decision unchanged.
