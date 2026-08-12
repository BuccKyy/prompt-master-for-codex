# Forward Tests

`cases.json` describes seven public baseline requests. C01-C06 test Prepare mode, where the skill returns a prompt artifact. C07 tests the default Run mode against a tracked non-production fixture: the active Codex task must make the requested local change rather than return a prompt for the user to paste.

Save one result per case in `results/c01.md` through `results/c07.md`, then run `./check.sh` from the repository root.

The deterministic runner verifies required and forbidden terms. Human review still applies the 12-point rubric in [`../prompt-master-community/references/evaluation.md`](../prompt-master-community/references/evaluation.md), because a term match cannot prove that a prompt is useful.

When publishing a run, record the date, exact target/model/runtime, number of attempts, raw response, score, and reviewer notes.
