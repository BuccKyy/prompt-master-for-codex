# Forward Tests

`cases.json` describes eight public baseline requests. C01-C06 test Prepare mode, where the skill returns a prompt artifact. C07 tests default Run mode. C08 tests bounded coordination: independent workers complete disjoint fixture files and the lead verifies the combined result rather than returning a prompt for the user to paste.

Save one result per case in `results/c01.md` through `results/c08.md`, then run `./check.sh` from the repository root.

The deterministic runner verifies required and forbidden terms. Human review still applies the 12-point rubric in [`../prompt-master-community/references/evaluation.md`](../prompt-master-community/references/evaluation.md), because a term match cannot prove that a prompt is useful.

When publishing a run, record the date, exact target/model/runtime, number of attempts, raw response, score, and reviewer notes.
