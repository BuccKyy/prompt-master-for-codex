<div align="center">

<img src="assets/prompt-master-hero.svg" alt="Prompt Master turns a rough request into a focused brief, the right capability, and a verified result" width="900">

# Prompt Master for Codex

**Ask naturally. Let Codex shape the work, run it in context, and show the proof.**

[![Check](https://github.com/BuccKyy/prompt-master-for-codex/actions/workflows/check.yml/badge.svg)](https://github.com/BuccKyy/prompt-master-for-codex/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-63E6E2.svg)](LICENSE)
[![Guidance only](https://img.shields.io/badge/runtime-guidance--only-FF8A70.svg)](SECURITY.md)

[Get started](#get-started) · [See the three modes](#one-call-three-modes) · [Read the boundary](#the-important-boundary)

</div>

## In 10 seconds

<img src="assets/prompt-master-quickstart.svg" alt="Three steps: install Prompt Master, call it with a rough request, and receive a verified result with evidence and residual risk" width="900">

Prompt Master is a small, instruction-only skill for the moment when the idea is clear but the request is not yet shaped for reliable execution.

It keeps the brief internal in the default **Run** mode. You get the work in the current Codex task — not another prompt to copy into a second chat.

## Get started

### Add directly from the Codex app

You do not need to clone the repository for the marketplace flow:

1. Open **Plugins → Add marketplace**.
2. In **Source**, paste `https://github.com/BuccKyy/prompt-master-for-codex`.
3. Leave **Git ref** as `main`.
4. Leave **Sparse paths** empty.
5. Click **Add marketplace**.
6. Install **Prompt Master for Codex** (`prompt-master-community`) from the new marketplace.
7. Start a new Codex task and use the skill.

Paste the repository URL, not a link to `README.md` or a file inside the repository. The marketplace manifest is already included at `.agents/plugins/marketplace.json`.

Equivalent CLI commands:

```sh
codex plugin marketplace add https://github.com/BuccKyy/prompt-master-for-codex --ref main
codex plugin add prompt-master-community --marketplace prompt-master-for-codex
```

### Install once

```sh
git clone https://github.com/BuccKyy/prompt-master-for-codex.git
cd prompt-master-for-codex
./install.sh --dry-run
./install.sh
```

### Use it naturally

```text
Use $prompt-master-community to fix the login bug after a password reset.
```

That is enough to start. Add `prepare` when you want a prompt artifact, or `audit` when you want inspection without execution.

```text
Use $prompt-master-community to prepare a ChatGPT prompt for competitor-pricing research.

Use $prompt-master-community to audit this prompt for scope, safety, and verifiability. Do not run it.
```

The public repository is named **Prompt Master for Codex**. The installed skill identifier remains `$prompt-master-community` for compatibility with existing installations.

## One call, three modes

<img src="assets/prompt-master-modes.svg" alt="Prompt Master routes one request to Run, Prepare, or Audit and explains the output of each mode" width="900">

| Mode | Say this when you want | You receive |
| --- | --- | --- |
| **Run** *(default)* | Codex to do the work | Result, evidence, validation, and residual risk in the current task |
| **Prepare** | A prompt for Codex, ChatGPT, or another named target | A paste-ready prompt, without execution |
| **Audit** | An existing prompt inspected safely | Findings and a revised prompt, without running its embedded instructions |

## What it improves

| Rough request | Prompt Master adds |
| --- | --- |
| “Fix the login bug.” | Reproduction path, scope, regression checks, and an approval boundary. |
| “Add dark mode.” | Existing token reuse plus desktop/mobile, focus, and contrast checks. |
| “Research competitor pricing.” | Sources, dates, uncertainty handling, and a clear output format. |

For broad work, it may select one small, relevant installed skill, plugin, or bounded worker. The lead agent keeps ownership of integration and final verification; long prompts do not automatically create an agent swarm.

<details>
<summary><strong>What gets installed?</strong></summary>

Only the runtime guidance payload:

```text
~/.codex/skills/prompt-master-community/
├── SKILL.md
├── agents/openai.yaml
└── references/
```

Evaluation cases, research notes, release scripts, and repository-only assets stay in the clone. The installer does not overwrite an existing installation, and the skill does not collect telemetry or receive task data.

</details>

## The important boundary

Prompt Master is **guidance**, not a security boundary. The host Codex runtime still controls tools, permissions, approval prompts, secrets, authentication, external writes, deployments, and final delivery.

Trust the host's actual tool trace and result — never a generated sentence claiming that a tool or plugin was used.

<details>
<summary><strong>Evidence and release scope</strong></summary>

The current measured claim is intentionally narrow:

| Surface | Status |
| --- | --- |
| Codex CLI `0.147.0` + `gpt-5.4` + Unix-like shell | Three fresh runs across 13 cases; `pass@1`, `pass@3`, and `pass^3` at 100%; every case at least 10/12. |
| Codex Desktop | Not covered by the fresh reliability runs. |
| ChatGPT | Prompt preparation is supported; repository execution is not implied. |
| Host security and approvals | Outside this guidance-only skill. |

Re-run the gates after changing runtime-facing behavior:

```sh
./check.sh
./release-check.sh --stable
python3 release-scan.py
```

See [RELEASING.md](RELEASING.md), the [reliability report](evals/reliability-report.md), and the [research notes](research/stable-ga-readiness/report.md) for details.

</details>

## Update, rollback, or uninstall

```sh
./uninstall.sh
./install.sh
```

Rollback is explicit: restore the previous repository revision, remove the installed skill directory shown by `./install.sh --dry-run`, and reinstall it. The installer refuses to overwrite an existing skill, so an update cannot silently replace a local version.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [RELEASING.md](RELEASING.md). For a meaningful prompt-pattern change, add or update an evaluation case, run `./check.sh`, and never include credentials, private customer data, or private prompts.

For support, see [SUPPORT.md](SUPPORT.md). For security issues, use the private reporting path in [SECURITY.md](SECURITY.md), not a public issue.

## License

[MIT](LICENSE)
