# Prompt Master Community

Turn a rough request into a safer, testable task brief for Codex or ChatGPT.

Use it when a task is vague, risky, or repeatedly produces half-finished results. It adds only the details that change execution: outcome, scope, verification, and authority boundaries.

## What users get

- **Fewer accidental changes:** coding prompts name where to work, what to preserve, and when the agent must ask first.
- **Less back-and-forth:** a rough request becomes a paste-ready prompt with a concrete completion bar.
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
Use $prompt-master-community to improve this request: Fix the login bug after a password reset.
```

The installer copies only `prompt-master-community/` into `~/.codex/skills/`. Use `./install.sh --dry-run` first to preview; it never overwrites an existing skill.

## Before and after

| Situation | Raw request | What the skill adds |
|---|---|---|
| Bug fix | “Fix the login bug.” | repro/current behavior, minimal code scope, focused verification, no dependency changes without approval |
| Code review | “Review this PR.” | inspect-only authority, severity ordering, file/line evidence, remaining test gaps |
| UI work | “Add dark mode.” | target UI behavior, responsive browser checks, use existing design system, no speculative feature work |

Full examples: [demos/](demos/).

## Evaluate before claiming improvement

Run the deterministic project checks:

```sh
./check.sh
```

The six baseline cases and scoring rubric live in [`prompt-master-community/references/evaluation.md`](prompt-master-community/references/evaluation.md). They measure outcome clarity, scope, authority, verification, capability fit, and efficiency.

This repository does not claim benchmark superiority yet. Publish model-run results only with the exact model/runtime, generated prompt, scores, and reviewer notes.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). Keep the skill concise, link OpenAI/Codex behavior claims to current official docs, and add or update an evaluation case with each meaningful prompt-pattern change.
