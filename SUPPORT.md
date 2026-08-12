# Support

Prompt Master is a local Codex skill, not a hosted service. It does not collect telemetry or receive task data from users.

For a usage question or reproducible bug, open a GitHub issue after publication. Include the release revision, Codex surface/runtime, exact non-sensitive reproduction, and relevant `./check.sh` output. Redact credentials, customer data, private prompts, local usernames, and absolute private paths.

For a suspected secret leak or security issue, do not open a public issue with the evidence. Follow [`SECURITY.md`](SECURITY.md) and use a private GitHub Security Advisory or the maintainer's private contact path.

Compatibility and support scope:

- Validated release surface: Codex CLI `0.147.0` with `gpt-5.4` and a Unix-like shell.
- Codex desktop is not covered by the fresh reliability runs; report desktop-specific behavior separately rather than treating the CLI evidence as desktop evidence.
- Host-runtime permissions, approvals, tool availability, and secret handling remain outside this skill.
- ChatGPT prompt preparation is supported as an output mode; repository execution is not implied for ChatGPT.
