# Forward-Test Results

These are single-run forward tests of the local skill on ten representative requests. They are not a model benchmark and do not establish success rates.

- Date: 2026-08-12
- Target environment: Codex desktop task subagents using the local `prompt-master-community` skill
- Model/runtime: not exposed by the task runtime; no model claim is made
- Attempts: one fresh generation per case after the current task-shape rules were added; C07 is a scoped local execution smoke test, C08 is a bounded two-worker smoke test, and C10 is a capability-routing smoke test
- Evidence: raw generated prompts in `c01.md` through `c06.md` and `c09.md`; C07, C08, and C10 record Run-mode completion reports
- Automated check: `sh ./check.sh` verifies the declared required and forbidden patterns in `../cases.json`

The deterministic check only verifies observable prompt properties. A human reviewer should still use the rubric in [`../../prompt-master-community/references/evaluation.md`](../../prompt-master-community/references/evaluation.md) before drawing product conclusions.
