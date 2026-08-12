# Forward Tests

`cases.json` describes the six public baseline requests. Save one generated response per case in `results/c01.md` through `results/c06.md`, then run `./check.sh` from the repository root.

The deterministic runner verifies required and forbidden terms. Human review still applies the 12-point rubric in [`../prompt-master-community/references/evaluation.md`](../prompt-master-community/references/evaluation.md), because a term match cannot prove that a prompt is useful.

When publishing a run, record the date, exact target/model/runtime, number of attempts, raw response, score, and reviewer notes.
