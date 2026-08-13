# Changelog

## Plugin icon — 2026-08-13

- Added a 512×512 RGBA icon for the Codex plugin card, composer, and dark-mode presentation.
- Bumped the plugin package version to `0.1.1` so Codex can discover the visual update.

## GitHub marketplace package — 2026-08-13

- Added a Codex plugin manifest and `.agents/plugins/marketplace.json` so users can add the GitHub repository from **Plugins → Add marketplace**.
- Kept the installed skill identifier `$prompt-master-community` and the manual installer path compatible.
- Added a package self-check for the plugin manifest, marketplace source, and skill payload.

## Stable CLI surface — 2026-08-13

- Public repository branding is now **Prompt Master for Codex**; the installed skill identifier remains `prompt-master-community` for compatibility.
- Completed three fresh reliability runs on one pinned source revision.
- All 13 cases passed in every run; `pass@1`, `pass@3`, and `pass^3` are each 100%, with every case scoring at least 10/12.
- Published reviewed manifests and redacted response artifacts needed for the tag-only stable gate; run-local workspaces remain excluded.
- Narrowed the public run allowlist to `manifest.json` and reviewed `c01.md`–`c13.md` artifacts, and removed workspace paths from published responses.
- Scope is limited to Codex CLI `0.147.0`, `gpt-5.4`, and a Unix-like shell. Prompt Master remains guidance-only; Codex desktop and ChatGPT execution are not covered by this claim.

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
