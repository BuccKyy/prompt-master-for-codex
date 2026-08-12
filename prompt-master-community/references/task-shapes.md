# Task Shapes

Use one form; do not combine unrelated workflows.

## Narrow change

```text
In [path or workspace], [specific action]. Preserve [constraint]. Verify with [command or smallest relevant check]. Report [evidence].
```

## Change, build, or fix

```text
Objective:
[outcome]

Context:
[current state and inputs]

Scope:
- Work in: [paths]
- Do not touch: [areas]

Requirements:
- [behavior]
- Done when: [verifiable condition]

Verification:
- [tests, build, browser, or manual check]

Authority:
Make in-scope local edits and non-destructive checks. Ask before [only relevant risky actions].

Final response:
Report changed files, verification results, and residual risk.
```

## Review or diagnosis

```text
Inspect [paths, diff, or evidence] for [question or failure]. Do not edit files.
Report findings first with evidence, impact, and recommended next action. State uncertainty and remaining validation gaps.
```

## ChatGPT analysis or research

```text
Objective:
[answer or deliverable]

Context:
[facts, sources, audience]

Requirements:
- Use only [provided material / named tools].
- Cite [what needs support]; say when evidence is missing.
- Return [format, length, and tone].

Final response:
Lead with the conclusion, then essential evidence, caveats, and next action.
```
