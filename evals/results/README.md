# Forward-Test Results

These are single-run forward-test snapshots of the local skill on thirteen representative requests. They are not a model benchmark and do not establish success rates.

- Date: 2026-08-12
- Target environment: Codex desktop task subagents using the local `prompt-master-community` skill
- Model/runtime: not exposed by the task runtime; no model claim is made
- Attempts: one fresh generation per case after the current task-shape rules were added; C07 is a scoped local execution smoke test, C08 is a bounded two-worker smoke test, C10 is a capability-routing smoke test, and C11-C13 are policy-focused negative cases
- Evidence: raw generated prompts in `c01.md` through `c06.md`, `c09.md`, and `c11.md` through `c13.md`; C07, C08, and C10 record Run-mode completion reports
- Automated check: `sh ./check.sh` verifies the declared required and forbidden patterns in `../cases.json`

The deterministic check only verifies observable prompt properties, the declared Run output contract, and local fixture contents. A human reviewer should still use the rubric in [`../../skills/prompt-master-community/references/evaluation.md`](../../skills/prompt-master-community/references/evaluation.md) before drawing product conclusions. Fresh release evidence belongs under [`../runs/`](../runs/).
