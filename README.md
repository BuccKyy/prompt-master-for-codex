# Prompt Master Community

Turn a rough request into an explicit, testable task brief, then have Codex carry it out in the same task.

Use it when a task is vague, risky, or repeatedly produces half-finished results. It adds only the details that change execution: outcome, scope, verification, and authority boundaries.

This is an instruction-only skill for Codex. It improves routing and task structure; it cannot enforce tool permissions, approval gates, or model behavior outside the host runtime.

## What users get

- **Scoped execution:** coding prompts name where to work, what to preserve, and when the agent must ask first.
- **No copy/paste loop:** Codex turns the request into an internal brief, then executes it in the current task by default.
- **Bounded teamwork for large work:** it uses the smallest useful maker/checker or parallel split, then the lead integrates and verifies.
- **Relevant tools only:** it can select an installed skill or connected plugin when that capability materially helps the task.
- **Evidence-led output:** reviews request file/line findings; fixes request focused checks; research requests citations and uncertainty.
- **Honest maintenance:** every rule is either linked to an official source or treated as an evaluation hypothesis.

## Quick start

Status: **public-alpha candidate**, **local Codex**, and **guidance-only**. A prior pinned CLI revision passed the measured release gate; the current checkout must be re-run at its own `HEAD` before it can be labeled stable/GA. The measured surface is Codex CLI `0.147.0` with `gpt-5.4` on a Unix-like shell. The host Codex runtime remains responsible for tools, permissions, approvals, and secrets. Codex desktop has not been separately covered by fresh reliability runs.

```sh
# Download or clone this repository from its GitHub page first.
cd prompt-master-community
./install.sh
```

Start a new Codex task, then write:

```text
Use $prompt-master-community to prepare only a prompt that summarizes README.md. Do not edit files.
```

Codex builds the task brief internally and, in Run mode, carries out the in-scope work, validates it, and reports the result. The installer copies only `prompt-master-community/` into `~/.codex/skills/`. Use `./install.sh --dry-run` first to preview; it never overwrites an existing skill.

For a real local change after the smoke test, write:

```text
Use $prompt-master-community to fix the login bug after a password reset.
```

To update, review the new revision, run `./uninstall.sh`, then run the installer again. To uninstall, run `./uninstall.sh`; set `CODEX_HOME` explicitly when using a non-default Codex directory. The installer stages files before publishing the target, refuses symlinked parents, and the uninstaller refuses to remove a directory containing extra files or symlinks.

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

Run the deterministic project checks on every change:

```sh
./check.sh
```

The baseline cases and scoring rubric live in [`prompt-master-community/references/evaluation.md`](prompt-master-community/references/evaluation.md). They measure outcome clarity, scope, authority, verification, capability fit, and efficiency. The deterministic checks validate stored artifacts and fixtures; they do not prove that a model selected a tool or obeyed an approval boundary.

Before publishing a reliability claim, run the fresh-session release gate with three pinned runs:

```sh
./release-check.sh
```

Place the three run manifests and raw response artifacts under [`evals/runs/`](evals/runs/), using [`evals/release-manifest.example.json`](evals/release-manifest.example.json). The gate reports pass@1, pass@3, and pass^3 and requires model/runtime identity, reviewer notes, and an artifact for every case.

This repository does not claim benchmark superiority yet. Publish model-run results only with the exact model/runtime, generated prompt, scores, and reviewer notes. The stored fixtures are not fresh runtime evidence. See [`RELEASING.md`](RELEASING.md) for the public-alpha, reliability, stable/GA, and rollback gates.

The prior measured release gate passed on revision `cf2a51457a125465934bbecade023e4877f8da55`: three fresh runs, 13/13 cases passing in every run, `pass@1: 100%`, `pass@3: 100%`, `pass^3: 100%`, and every case scoring at least 10/12. The public aggregate is in [`evals/reliability-report.md`](evals/reliability-report.md). These results support the measured CLI claim only; they do not prove host-runtime enforcement or superiority over other prompts or models. Run `./release-check.sh --stable` from the current checkout before making a new stable/GA claim.

## Runtime boundary and safety

Prompt Master is guidance, not a security boundary. The host Codex runtime remains responsible for capability availability, tool execution, external-action approval, secret handling, and final output delivery. Treat a generated claim of tool use as unverified until the host reports the tool call and result. See [`SECURITY.md`](SECURITY.md) for reporting and safe-use guidance.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SUPPORT.md](SUPPORT.md). Keep the skill concise, link OpenAI/Codex behavior claims to current official docs, and add or update an evaluation case with each meaningful prompt-pattern change.
