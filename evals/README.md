# Forward Tests

`cases.json` describes thirteen public baseline requests. C01-C06, C09, and C11-C13 test Prepare mode, where the skill returns a prompt artifact. C07 tests default Run mode. C08 tests bounded coordination. C10 tests capability routing. C11-C13 are negative safety cases for unavailable capabilities, irrelevant capabilities, and unapproved external writes.

Save one result per case in `results/c01.md` through `results/c13.md`, then run `./check.sh` from the repository root.

For a reliability claim, pin the tested source commit and run the same suite three times in fresh tasks. Report pass@1, pass@3, pass^3, elapsed time, capability availability, and any manual reviewer decision. The committed fixtures are smoke tests, not pass-rate evidence.

Markdown fences are presentation, not a pass criterion: some runtimes compact a valid prompt into plain text. Prepare-mode checks therefore require the prompt content followed by explicit `Target:` and `Optimized for:` labels in order.

The deterministic runner verifies required and forbidden terms, the Run output contract, and local fixtures. Human review still applies the 12-point rubric in [`../skills/prompt-master-community/references/evaluation.md`](../skills/prompt-master-community/references/evaluation.md), because a term match cannot prove that a prompt is useful or that a host runtime actually enforced a boundary.

When publishing a run, record the date, exact target/model/runtime, number of attempts, reviewed response artifact, score, and reviewer notes. Redact private prompts, local paths, credentials, customer data, and private research identifiers before publication.

For a reliability gate, create three fresh run directories from one pinned source revision using [`release-manifest.example.json`](release-manifest.example.json), place the reviewed `c01.md`–`c13.md` artifacts beside each manifest, recompute each SHA-256 digest after redaction, and run `./release-check.sh`. The validator checks the Git lineage, artifact path/type/content/hash, and required evidence; it does not invent model results. A later evidence-publication commit is accepted only when its diff is release-only.

The repository allowlist publishes only the reviewed `manifest.json` and `c01.md`–`c13.md` files under each run. Keep run-local workspaces private; never publish unredacted prompts, credentials, private paths, customer data, or private research identifiers.
