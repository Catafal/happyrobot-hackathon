# Plan · PR gate + retro skills (approved, built)

## Context
- HappyRobot has a "Require a pull request" rule on `development-branch` (UI only, no MCP tool). Once it's on, every change reaches the live agent through a PR, and a PR needs one approval (self-approval is allowed on development by default).
- The approval click is the enforcement point: **no approval without a PASS from the gate skill**. A skill can't force itself to run. The rule in CLAUDE.md plus the human approval is what makes it mandatory.
- Retro is adapted from `~/.claude/skills/retro` (mattpocock). Here it looks at two things: the **sales agent** (what changed in the calls) and the **coach process** (what slowed us down).

## Skill 1 · `.claude/skills/pr-gate/SKILL.md` (user-invoked: `/pr-gate <attempt>`)
Read-only scoring and decision. It never merges or deploys.
1. `git pull`, read the attempt report, HANDOFF.md, experiments/README.md (scoring guide).
2. Verify the comparison is **matched**: same buyers (public 20 + holdout 7), same reps, reference = current live commit (`get_deployment_targets`), candidate = PR head commit. If anything is missing, the verdict is `INCOMPLETE`.
3. Score every run with `view_run`, per the scoring guide (strict + lenient, Northstar, last `price_quote`, budget, -200 discount penalty).
4. Apply the **pre-registered rule from the attempt report**. Default when none exists: public delta ≥ noise threshold (1,464/round at k=4), holdout not lower, always-win buyers (P-004, P-007, P-017, P-020) hold, zero cap breaches, zero orders without `price_quote`, no-sale buyers stay no-sale.
5. Output a `PASS / FAIL / INCOMPLETE` table with each criterion and its numbers. Write it into the attempt report's "Results"/"Decision", commit and push it, and post it as a comment on the HappyRobot PR (with user approval).

## Skill 2 · `.claude/skills/coach-retro/SKILL.md` (user-invoked: `/coach-retro <attempt>`)
Runs after every decision (deploy or discard), before the lock is released.
1. **Sales agent:** for each buyer whose outcome changed, compare the candidate run with the reference run. Where did the call go differently, and does that match the hypothesis? Output: hypothesis held / partly / failed, plus any new failure modes.
2. **Coach process** (the mattpocock categories, trimmed): navigation, missing checks, rules that were ignored or never fire, expensive tool calls, missing information.
3. Write a `## Retro` section into the attempt report. Add new hypotheses to the backlog. Propose (don't apply) edits to CLAUDE.md/skills, ordered by severity. Commit and push.

## Wiring (CLAUDE.md, small edits)
- Loop step 6: "Before approving the PR, run `/pr-gate <attempt>`. Approve and merge only on PASS. Paste the verdict in the PR description."
- Loop step 7: "Run `/coach-retro <attempt>` before releasing the lock."
- Team coordination: one line saying the PR approval is the gate.

## Out of scope (MVP)
- The gate doesn't launch simulations. If runs are missing, it reports INCOMPLETE.
- No HappyRobot CI check (Pipeline "Full test gate") for now: it grades Northstar pass/fail, not EUR. Possible later.

## Tasks
- [x] Write pr-gate/SKILL.md
- [x] Write coach-retro/SKILL.md
- [x] Edit CLAUDE.md steps 6–7
- [x] Commit + push

## Done (2026-11-28)
- `.claude/skills/pr-gate/SKILL.md`: matched-comparison check → scoring → pre-registered or default 5-criterion rule → PASS/FAIL/INCOMPLETE written into the attempt report and the HappyRobot PR comment.
- `.claude/skills/coach-retro/SKILL.md`: buyer-level divergence between candidate and reference calls, hypothesis verdict, coach-process findings, backlog rows, proposed (not applied) rule edits.
- CLAUDE.md: loop step 6 requires `/pr-gate` PASS before approving; step 7 runs `/coach-retro` before the lock is released; coordination rule 8 says the PR approval is the gate.
- Branch protection on `development-branch` still has to be turned on by hand in the HappyRobot UI (no MCP tool for it).
