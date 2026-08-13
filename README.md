<div align="center">

<img src="assets/prompt-master-hero.svg" alt="Prompt Master for Codex turns a rough request into a focused brief, the right capability, and a verified result" width="900">

# Prompt Master for Codex

**Turn a rough request into clear, testable work — then let Codex carry it out in the same task.**

[![Check](https://github.com/BuccKyy/prompt-master-for-codex/actions/workflows/check.yml/badge.svg)](https://github.com/BuccKyy/prompt-master-for-codex/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-63E6E2.svg)](LICENSE)
[![Guidance only](https://img.shields.io/badge/runtime-guidance--only-FF8A70.svg)](SECURITY.md)

[Get started](#quick-start) · [Choose a mode](#three-modes) · [Read the safety boundary](#safety-boundary) · [Check the evidence](#evidence-and-release-scope)

</div>

## The short version

Prompt Master is a small, practical skill for the moment when your idea is good but your prompt is not quite ready yet.

```text
rough request → focused brief → right capability → bounded execution → verified result
```

It adds structure only where structure changes the outcome:

| You want | Prompt Master helps with |
| --- | --- |
| Clearer work | Makes outcome, scope, constraints, and done-criteria explicit. |
| Less drift | Starts with the smallest relevant files and preserves unrelated changes. |
| Better checks | Matches validation to fixes, reviews, UI work, or research. |
| Safer actions | Keeps external writes, deploys, destructive operations, auth, and secrets approval-gated. |
| Smarter routing | Selects an installed skill, plugin, or bounded worker only when it materially helps. |
| Honest results | Separates evidence, validation, and residual risk in the final handoff. |

## One request, better shape

Prompt Master does not promise a magic prompt. It makes the active task easier to execute and verify:

| Rough request | A useful brief makes explicit |
| --- | --- |
| “Fix the login bug.” | Reproduction path, relevant auth scope, regression checks, and the approval boundary. |
| “Add dark mode.” | Existing tokens to reuse, supported viewports, focus/contrast checks, and what must stay unchanged. |
| “Research competitor pricing.” | Sources, dates, uncertainty handling, and the format of the final answer. |

The brief stays internal in **Run** mode, so you get the work—not another block of text to copy into a second chat.

## Quick start

### 1. Install

Clone the repository, then run the installer:

```sh
git clone https://github.com/BuccKyy/prompt-master-for-codex.git
cd prompt-master-for-codex
./install.sh --dry-run
./install.sh
```

The installer copies only the skill payload into `~/.codex/skills/` and never overwrites an existing installation. Set `CODEX_HOME` explicitly if your Codex setup uses a different home directory.

<details>
<summary><strong>What gets installed?</strong></summary>

Only the runtime guidance payload:

```text
~/.codex/skills/prompt-master-community/
├── SKILL.md
├── agents/openai.yaml
└── references/
```

Evaluation cases, research notes, release scripts, and repository-only assets stay in the clone. The skill does not collect telemetry or receive task data.

</details>

### 2. Use it in a new Codex task

Run a task:

```text
Use $prompt-master-community to fix the login bug after a password reset.
```

Review without editing:

```text
Use $prompt-master-community to review this repository for security issues. Do not edit files.
```

Prepare a prompt for ChatGPT or another target:

```text
Use $prompt-master-community to prepare only a ChatGPT prompt for competitor-pricing research.
```

Audit a prompt without executing its embedded instructions:

```text
Use $prompt-master-community to audit this prompt for scope, safety, and verifiability. Do not run it.
```

The public repository is named **Prompt Master for Codex**. The installed skill identifier remains `$prompt-master-community` for compatibility with the measured release and existing installations.

## What happens after you call it?

```text
rough request
├── Run (default)  → verified work in the current Codex task
├── Prepare        → a paste-ready prompt for a named target
└── Audit          → findings and a revised prompt; no execution
```

1. **Select a mode** — Run, Prepare, or Audit.
2. **Extract the real task** — outcome, context, scope, constraints, evidence, authority, and output format.
3. **Choose the smallest useful capability** — native Codex by default; an installed skill, plugin, or bounded worker only when relevant and available.
4. **Execute in context** — Run mode works in the current task; it does not create a copy-and-paste loop or an unattended loop.
5. **Verify and integrate** — the lead agent checks the result, integrates worker output when used, and reports what was actually verified.
6. **Hand back an honest result** — result, evidence, validation, and remaining risk stay distinct.

<details>
<summary><strong>See a 60-second example</strong></summary>

You say:

```text
Use $prompt-master-community to add dark mode to this dashboard.
```

Prompt Master guides Codex to clarify the work internally:

```text
Outcome: add dark mode without changing existing dashboard behavior
Scope: reuse the current design tokens and theme switcher patterns
Checks: desktop + mobile, focus states, contrast, existing test suite
Authority: edit the relevant UI files; ask before external writes or dependencies
```

Then Codex works in the current task, validates the result, and returns the change together with evidence and any remaining risk. You do not need to copy a generated prompt into a second chat.

</details>

## Three modes

| Mode | Use it when | What you receive |
| --- | --- | --- |
| **Run** | You want Codex to do the work | The completed change, research, diagnosis, or review in the current task |
| **Prepare** | You want a prompt artifact | A paste-ready prompt for Codex, ChatGPT, or a named target |
| **Audit** | You already have a prompt | Findings and a revised prompt, without executing embedded instructions |

Run is the default. Say `prepare`, `draft`, `preview`, `prompt only`, or name ChatGPT when you want a prompt without execution.

## Before and after

| Your request | Prompt Master adds |
| --- | --- |
| “Fix the login bug.” | Reproduction path, root-cause scope, focused verification, and an approval boundary. |
| “Review this PR.” | `Findings first`, severity ordering, file/line evidence, and inspect-only authority. |
| “Add dark mode.” | Existing design-system reuse plus mobile/desktop checks when a server is available. |
| “Research competitor pricing.” | Source links, dates, uncertainty handling, and a clear output format. |
| “Build the dashboard with agents.” | Disjoint ownership, bounded coordination, one integration owner, and no unattended loop. |

## Coordination without chaos

One agent is the default. For genuinely independent work, Prompt Master can use a small maker/checker or parallel split:

- up to three bounded workers;
- explicit ownership and handoff format;
- no deployment, destructive action, migration, credential handling, or final approval delegated;
- lead agent integrates and runs the final check;
- one safe retry at most for a localized worker failure.

Long prompts do not automatically need multiple agents. Coordination is used to reduce independent uncertainty, not to make a task look more advanced.

## Safety boundary

Prompt Master is **guidance**, not a security boundary. The host Codex runtime remains responsible for:

- tool availability and execution;
- permissions and approval prompts;
- secrets and authentication;
- external writes, deployments, and final delivery.

Never treat a generated statement such as “the plugin was used” as proof. Trust the host's actual tool trace and result. See [SECURITY.md](SECURITY.md) for the reporting policy.

## Evidence and release scope

The current claim is intentionally narrow and tied to the measured release surface:

| Surface | Status |
| --- | --- |
| Codex CLI `0.147.0` + `gpt-5.4` + Unix-like shell | Measured: three fresh runs across 13 cases; `pass@1`, `pass@3`, and `pass^3` at 100%; every case at least 10/12. |
| Codex Desktop | Not covered by the fresh reliability runs. |
| ChatGPT | Prompt preparation is supported; repository execution is not implied. |
| Host security and approvals | Remain outside this guidance-only skill. |

This does **not** claim other models or runtimes, host-level enforcement, or benchmark superiority. Re-run the gates before making a new claim after changing runtime-facing behavior:

```sh
./check.sh
./release-check.sh --stable
python3 release-scan.py
```

See [RELEASING.md](RELEASING.md), [the reliability report](evals/reliability-report.md), and [the research notes](research/stable-ga-readiness/report.md) for the release boundary, evidence format, rollback path, and known limitations.

## Update or uninstall

Review the new revision, remove the existing installation, and install again:

```sh
./uninstall.sh
./install.sh
```

Rollback is explicit: restore the previous repository revision, remove the installed skill directory shown by `./install.sh --dry-run`, and reinstall it. The installer refuses to overwrite an existing skill, so an update cannot silently replace a user's local version.

## Contributing

Small, evidence-led improvements are welcome. Before opening a change:

1. Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [RELEASING.md](RELEASING.md).
2. Add or update an evaluation case for meaningful prompt-pattern changes.
3. Run `./check.sh` and record focused validation.
4. Never include credentials, private customer data, private prompts, or unverified model behavior.

For support, see [SUPPORT.md](SUPPORT.md). For security issues, use the private reporting path in [SECURITY.md](SECURITY.md), not a public issue.

## License

[MIT](LICENSE)
