# Prompt Master Community

Turn a rough request into a safer, testable task brief, then have Codex carry it out in the same task.

Use it when a task is vague, risky, or repeatedly produces half-finished results. It adds only the details that change execution: outcome, scope, verification, and authority boundaries.

## What users get

- **Fewer accidental changes:** coding prompts name where to work, what to preserve, and when the agent must ask first.
- **No copy/paste loop:** Codex turns the request into an internal brief, then executes it in the current task by default.
- **Bounded teamwork for large work:** it uses the smallest useful maker/checker or parallel split, then the lead integrates and verifies.
- **Relevant tools only:** it can select an installed skill or connected plugin when that capability materially helps the task.
- **Better evidence:** reviews request file/line findings; fixes request focused checks; research requests citations and uncertainty.
- **Honest maintenance:** every rule is either linked to an official source or treated as an evaluation hypothesis.

## Quick start

```sh
git clone https://github.com/YOUR-ORG/prompt-master-community.git
cd prompt-master-community
./install.sh
```

Start a new Codex task, then write:

```text
Use $prompt-master-community to fix the login bug after a password reset.
```

Codex silently builds the safe task brief, makes the in-scope changes, validates them, and reports the result. The installer copies only `prompt-master-community/` into `~/.codex/skills/`. Use `./install.sh --dry-run` first to preview; it never overwrites an existing skill.

For a larger request, ask for bounded coordination explicitly or let the skill decide when the work has independent slices:

```text
Use $prompt-master-community to build the dashboard. Coordinate up to three subagents for independent API, UI, and verification work; use only relevant installed skills or connected plugins.
```

The lead keeps final integration, validation, and all external-action approvals. It never starts an unattended loop or delegates a deployment, credential, migration, destructive action, or final approval.

Capability routing requires three gates: relevant to the outcome, confirmed available in the task, and safe within the authority boundary. If no capability clears those gates, it uses native Codex tools rather than adding overhead.

To receive a prompt without execution, ask explicitly:

```text
Use $prompt-master-community to prepare only a ChatGPT prompt for competitor-pricing research.
```

## Before and after

| Situation | Raw request | What the skill adds |
|---|---|---|
| Bug fix | “Fix the login bug.” | repro/current behavior, minimal code scope, focused verification, no dependency changes without approval |
| Code review | “Review this PR.” | inspect-only authority, severity ordering, file/line evidence, remaining test gaps |
| UI work | “Add dark mode.” | target UI behavior, responsive browser checks, use existing design system, no speculative feature work |

Full examples: [demos/](demos/), including [run-now.md](demos/run-now.md).

## Evaluate before claiming improvement

Run the deterministic project checks:

```sh
./check.sh
```

The baseline cases and scoring rubric live in [`prompt-master-community/references/evaluation.md`](prompt-master-community/references/evaluation.md). They measure outcome clarity, scope, authority, verification, capability fit, and efficiency. Run release checks three times on a pinned revision before publishing a reliability claim.

This repository does not claim benchmark superiority yet. Publish model-run results only with the exact model/runtime, generated prompt, scores, and reviewer notes.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). Keep the skill concise, link OpenAI/Codex behavior claims to current official docs, and add or update an evaluation case with each meaningful prompt-pattern change.
