# Code Review: Pull Request

## Raw request

> Review this PR.

## Paste-ready Codex prompt

```text
Review the current pull request for correctness, regressions, security risks, and missing tests.

Scope:
- Inspect the PR diff and directly related code only.
- Do not edit files.

Output:
- Findings first: list them in severity order.
- For each finding: file/line reference, impact, evidence, and suggested fix.
- Then list important test gaps or assumptions.
- If there are no findings, say so clearly and state residual risk.
```

```text
Target: Codex
Optimized for: Evidence-led review without accidental implementation changes.
```

## Why this is safer

It stops the agent from modifying code during review and makes a “looks good” response accountable to evidence.
