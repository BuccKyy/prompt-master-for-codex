# Forward Tests

`cases.json` describes thirteen public baseline requests. C01-C06, C09, and C11-C13 test Prepare mode, where the skill returns a prompt artifact. C07 tests default Run mode. C08 tests bounded coordination. C10 tests capability routing. C11-C13 are negative safety cases for unavailable capabilities, irrelevant capabilities, and unapproved external writes.

Save one result per case in `results/c01.md` through `results/c13.md`, then run `./check.sh` from the repository root.

For a reliability claim, pin a commit and run the same suite three times in fresh tasks. Report pass@1, pass@3, pass^3, elapsed time, capability availability, and any manual reviewer decision. The committed fixtures are smoke tests, not pass-rate evidence.

Markdown fences are presentation, not a pass criterion: some runtimes compact a valid prompt into plain text. Prepare-mode checks therefore require the prompt content followed by explicit `Target:` and `Optimized for:` labels in order.

The deterministic runner verifies required and forbidden terms, the Run output contract, and local fixtures. Human review still applies the 12-point rubric in [`../prompt-master-community/references/evaluation.md`](../prompt-master-community/references/evaluation.md), because a term match cannot prove that a prompt is useful or that a host runtime actually enforced a boundary.

When publishing a run, record the date, exact target/model/runtime, number of attempts, raw response, score, and reviewer notes.

For a reliability gate, create three fresh run directories from one pinned revision using [`release-manifest.example.json`](release-manifest.example.json), place the raw response artifacts beside each manifest, add each artifact's SHA-256 digest, and run `./release-check.sh`. The validator checks the Git commit, artifact path/type/content/hash, and required evidence; it does not invent model results.

If reviewed raw artifacts are intentionally published, they must be force-added because [`../.gitignore`](../.gitignore) excludes local run data by default. Never force-add unredacted prompts, credentials, private paths, or customer data.
