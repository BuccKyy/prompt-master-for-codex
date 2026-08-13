# Changelog

## Public-alpha candidate — 2026-08-12

- Hardened the installer against unsafe root and symlinked parent targets.
- Added a guarded `uninstall.sh` lifecycle command and exercised install/uninstall in the public checks.
- Redacted matched values from release-scan diagnostics and added a regression check against log disclosure.
- Made the required reliability gate reject manifests that do not target the current `HEAD`.
- Published a redacted aggregate of the prior CLI evidence without publishing raw run artifacts.
- This checkout remains a public-release candidate until fresh three-run evidence is generated for its new revision.

## Historical measured CLI baseline — 2026-08-12

- Measured on the Codex CLI surface: CLI `0.147.0`, model `gpt-5.4`, and Unix-like shells.
- Passed the three-run reliability gate across all 13 cases: `pass@1`, `pass@3`, and `pass^3` are each 100%; every case scored at least 10/12.
- Completed a read-only security/privacy review with zero reportable findings and verified isolated install, update, rollback, and uninstall behavior.
- Kept the runtime boundary explicit: this remains guidance-only, and Codex desktop has not received a separate fresh reliability run.

- Clarified the public-alpha boundary and documented the stable/GA acceptance checklist.
- Added support, no-edit smoke-test, staged-content privacy, and installer symlink guidance.
- Made the release validator require a passing score of at least 10/12 and aligned `pass` with the score.
- Fixed executable release scripts and made CI exercise the user-facing commands.
- Added an allowlisted installer, isolated-install checks, Run output-contract checks, negative safety cases, and a three-run reliability manifest gate.
- Clarified that Prompt Master guides the host runtime and is not an enforcement or security boundary.
- Hardened release-run validation with real Git revisions, artifact hashes/content checks, symlink rejection, and an explicit stable bar.
- Added experimental-status, update/uninstall, and rollback guidance for public users.
