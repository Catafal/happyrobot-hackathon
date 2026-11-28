# Coach experiment plan (approved 11:00)

Phases: 0 noise floor (A/A) · 1 ceiling per persona · 2 diagnose from raw transcripts (stage taxonomy, EUR-weighted) · 3 holdout personas · 4 one pre-registered change · 5 paired decision + CHANGELOG.

Budget: ~10 min per 20-test round, 11:00 -> 15:55 (~5h).

## Progress
- [x] Phase 0: 80 baseline runs (R1,R2,R3 + teammate X). Strict mean 5,277.9/round. Per-buyer variance sum 1,115,359 -> detectable diff 1,690 (k=3), 1,464 (k=4). See experiments/000-noise-floor.md
- [x] Phase 1: ceiling 11,791 vs baseline 5,322 (gap 6,469). price_quote defaults discount to 15% when discount_pct omitted. See experiments/000-ceiling.md
- [ ] Phase 2: EUR-weighted failure coding
- [~] Phase 2: diagnosis subagent running -> experiments/000-diagnosis.md
- [~] Phase 3: 7 holdout tests on branch coach-holdout; 3 baseline rounds running. See experiments/000-holdout.md
