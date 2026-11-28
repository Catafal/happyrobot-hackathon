# Coach experiment plan (approved 11:00)

Phases: 0 noise floor (A/A) · 1 ceiling per persona · 2 diagnose from raw transcripts (stage taxonomy, EUR-weighted) · 3 holdout personas · 4 one pre-registered change · 5 paired decision + CHANGELOG.

Budget: ~10 min per 20-test round, 11:00 -> 15:55 (~5h).

## Progress
- [x] Phase 0: 80 baseline runs (R1,R2,R3 + teammate X). Strict mean 5,277.9/round. Per-buyer variance sum 1,115,359 -> detectable diff 1,690 (k=3), 1,464 (k=4). See experiments/000-noise-floor.md
- [x] Phase 1: ceiling 11,791 vs baseline 5,322 (gap 6,469). price_quote defaults discount to 15% when discount_pct omitted. See experiments/000-ceiling.md
- [ ] Phase 2: EUR-weighted failure coding
- [~] Phase 2: diagnosis subagent running -> experiments/000-diagnosis.md
- [~] Phase 3: 7 holdout tests on branch coach-holdout; 3 baseline rounds running. See experiments/000-holdout.md
- [x] 001 discarded (CHANGELOG v3), 002 discarded by strict rule (v4) but deployed by team fast lane (v5, af78cf5).
- [~] Deeper plan step 1 · deterministic scorer:
  - coach/score.py (stdlib): replicates price_quote SQL (distinct extras, COALESCE 15%, half-up), README §7 strict/lenient, behaviour checks (quotes w/o discount_pct, order != last quote, dup extras, waived w/o fee objection, unneeded discount, cap breach, no-need order). Summary = sum of per-buyer means.
  - coach/buyers.json: needs/budget per buyer from test prompts. tests/test_score.py: 18 tests incl. real run 61441270, all pass.
  - coach/EXTRACT.md: verbatim-copy brief. 5 extraction subagents writing experiments/data/{002-a,002-b,002-h,baseline-a,baseline-b}.jsonl.
  - [x] Validated: 108/108 runs of 002 match earlier subagent scores (0 disagreements). Public 6,580.9, holdout 766.6. Behaviour checks on 002: 0/104 quotes w/o discount_pct, 1/43 order != last quote, 2 dup-extras calls, 0 unprompted waivers. Baseline re-score dropped (only 1 listable run/test, grades not readable). See experiments/data/README.md.
- [ ] Deeper plan step 2 · generator-based holdout (20 buyers)
- [x] Deeper plan step 2 · generated holdout: 20 buyers G-01..G-20 (coach/gen_buyers.py) on coach-genholdout (01a221df-ea87, commit 01a221df-ea97). 002 bar: 6,599.5/round (2 rounds), single-round sd 421, detectable 674 (k=3) / 584 (k=4). See experiments/000-generated-holdout.md.
- [ ] Step 3 · candidate 003 (mechanisms only), fork from coach-genholdout.
