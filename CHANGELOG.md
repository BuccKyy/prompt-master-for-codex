# Changelog

## Unreleased

- Clarified the public-alpha boundary and documented the stable/GA acceptance checklist.
- Added support, no-edit smoke-test, staged-content privacy, and installer symlink guidance.
- Made the release validator require a passing score of at least 10/12 and aligned `pass` with the score.
- Fixed executable release scripts and made CI exercise the user-facing commands.
- Added an allowlisted installer, isolated-install checks, Run output-contract checks, negative safety cases, and a three-run reliability manifest gate.
- Clarified that Prompt Master guides the host runtime and is not an enforcement or security boundary.
- Hardened release-run validation with real Git revisions, artifact hashes/content checks, symlink rejection, and an explicit stable bar.
- Added experimental-status, update/uninstall, and rollback guidance for public users.
