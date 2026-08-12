# Fresh release runs

Create `run-1`, `run-2`, and `run-3` from fresh Codex tasks at the same pinned revision. Copy the complete 13-case manifest from [`../release-manifest.example.json`](../release-manifest.example.json), add one non-empty UTF-8 raw response artifact per case, set its SHA-256 digest, and record the exact model, runtime, score, pass/fail result, and reviewer note.

Run the gate from the repository root:

```sh
./release-check.sh
```

Use `./release-check.sh --stable` only for the stricter stable bar: every case must pass in all three runs.

Do not treat the checked-in snapshots under `../results/` as fresh reliability evidence. If a run includes private data, redact it before committing or keep the run artifacts private and publish only the aggregate report.
