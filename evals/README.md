# Forward Tests

`cases.json` describes ten public baseline requests. C01-C06 and C09 test Prepare mode, where the skill returns a prompt artifact. C07 tests default Run mode. C08 tests bounded coordination. C10 tests capability routing: the named verification skill is selected only when it is available, relevant, and safe, then the Run-mode task proves the result.

Save one result per case in `results/c01.md` through `results/c10.md`, then run `./check.sh` from the repository root.

For a reliability claim, pin a commit and run the same suite three times in fresh tasks. Report pass@1, pass@3, pass^3, elapsed time, capability availability, and any manual reviewer decision. The committed fixtures are smoke tests, not pass-rate evidence.

Markdown fences are presentation, not a pass criterion: some runtimes compact a valid prompt into plain text. Prepare-mode checks therefore require the prompt content followed by explicit `Target:` and `Optimized for:` labels in order.

The deterministic runner verifies required and forbidden terms. Human review still applies the 12-point rubric in [`../prompt-master-community/references/evaluation.md`](../prompt-master-community/references/evaluation.md), because a term match cannot prove that a prompt is useful.

When publishing a run, record the date, exact target/model/runtime, number of attempts, raw response, score, and reviewer notes.
