# Releasing

## Release classes

Public GitHub publication and stable/GA are separate decisions. This repository may be published as a public alpha when the alpha gate passes and the README keeps the guidance-only label. A stable/GA tag requires every gate below, including fresh runtime evidence; documentation or fixtures cannot substitute for it.

## Public-alpha gate

- `./check.sh` passes in a clean checkout.
- `./install.sh` succeeds with an isolated `CODEX_HOME` and copies only the skill payload.
- `./uninstall.sh` removes only the installed skill and refuses symlinked targets.
- README commands work directly on a Unix-like environment.
- The release is labeled `public alpha`, `local Codex`, and `guidance-only`.
- `python3 release-scan.py` passes on the public file set with no high-confidence secret or private-path finding.

## Reliability gate

- Run all 13 cases three times in fresh Codex tasks at one pinned revision.
- Record exact target, model, runtime, capabilities, elapsed time, cost when available, raw artifacts, 0–12 rubric scores, and reviewer notes.
- Run `./release-check.sh`; do not publish a pass-rate claim if it fails.
- Run `python3 release-scan.py` against the exact release contents; it is a hygiene check, not proof of host-runtime enforcement.
- Add fresh evidence under `evals/runs/` or publish only redacted aggregates when raw outputs contain private data.
- Required release evidence must target the current `HEAD`; evidence from an older revision is historical and cannot clear the current release.

## Stable gate

- The reliability gate passes on the current pinned revision with three fresh runs.
- Run `./release-check.sh --stable` only when all 13 cases pass in all three runs (`pass^3 = 100%`).
- The tested Codex surface, supported shell environment, known limitations, and rollback path are documented.
- No unresolved high-severity security or privacy finding affects the install or runtime guidance.
- Claims are limited to the measured cases; capability selection and approval behavior remain guidance-only unless host traces prove them.

## Stable/GA acceptance checklist

- The exact release revision is pinned and all three fresh attempts run against that revision.
- `./check.sh` passes from a clean checkout, including the isolated installer test and release-validator regression tests.
- `./release-check.sh --stable` passes with all 13 cases at `pass^3 = 100%`, every passing case scoring at least 10/12, and identical target/model/runtime/capability metadata across attempts.
- Every published raw artifact is UTF-8, hashed, reviewed, and redacted; no credentials, private prompts, local paths, customer data, or private research identifiers are included.
- `python3 release-scan.py` passes on the exact release contents, and the staged diff has been manually reviewed by the release owner.
- The tested Codex surface, Unix-like shell support, known limitations, update/uninstall path, rollback path, support path, and guidance-only runtime boundary are documented.
- A read-only security/privacy review has no unresolved high-severity finding affecting installation, release evidence, or runtime guidance.
- The changelog identifies the release and the release owner has reviewed the staged diff, file modes, and generated release contents.
- A `v*` tag also passes the repository's tag-only stable-release workflow; the workflow is intentionally a no-op for ordinary branch pushes.

Until these items are true, use `public alpha` rather than `stable` or `GA` in the README, tags, and announcements.

## Rollback

The skill has no service-side migration. To roll back a local install, remove only the installed directory shown by `./install.sh --dry-run`, then restore the previous skill revision. A future installer must keep refusing to overwrite an existing installation so rollback remains explicit and recoverable.
