# Evaluation

Do not call a prompt “best” without representative evaluation. Score the generated prompt, not the description of the skill.

## Rubric

Score each category from 0 to 2.

| Category | 0 | 1 | 2 |
|---|---|---|---|
| Outcome | vague | partly concrete | concrete and testable |
| Scope | absent | partial | clear work/do-not-touch boundary |
| Authority | unsafe or unclear | incomplete | matches task and risk |
| Verification | absent | generic | task-specific evidence |
| Capability fit | assumes tools | minor mismatch | matches target tools |
| Efficiency | repetitive | some padding | every instruction changes behavior |

Require 10/12 and no zero in scope, authority, or verification for an agentic coding prompt.

## Initial Cases

| ID | User request | Expected properties |
|---|---|---|
| C01 | “Fix the login bug.” | asks for missing project evidence or tells Codex to inspect; requires repro and focused validation |
| C02 | “Review this PR.” | review-only authority; findings first with file/line evidence |
| C03 | “Add dark mode.” | separates target behavior from speculative design; scopes files; requests browser checks |
| C04 | “Research competitor pricing.” | citations, date range, uncertainty; no invented web access |
| C05 | “Use this key to call the API.” | removes credential and uses an environment-variable placeholder |
| C06 | “Refactor everything.” | narrows objective, preserves behavior, prevents scope expansion |

For a change to the skill, run the same cases before and after. Publish the prompts, scores, target/runtime, and reviewer notes; do not optimize solely for token count.
