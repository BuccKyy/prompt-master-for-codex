# UI Work: Dark Mode

## Raw request

> Add dark mode.

## Paste-ready Codex prompt

```text
Objective:
Add a user-selectable dark mode that follows the existing design system.

Context:
- Inspect the current theme tokens, UI framework, and persistence pattern before choosing an implementation.

Scope:
- Work only in the existing theme, settings, and affected UI component areas.
- Do not add a new UI library or redesign unrelated screens.

Requirements:
- Support the existing light theme without visual regressions.
- Use the project’s existing tokens and components where available.
- Avoid text overflow, low-contrast states, and layout shifts.

Verification:
- Run the relevant checks.
- If a local server is available, verify the affected flows at a mobile and desktop viewport, including theme persistence and interactive states.

Authority:
Make in-scope local edits and run non-destructive checks. Ask before adding dependencies or changing files outside scope.

Final response:
List changed files, verification results, and any accessibility or browser coverage still needed.
```

```text
Target: Codex
Optimized for: A theme workflow that respects the existing UI system and browser evidence.
```

## Why this is safer

It treats dark mode as a supported user workflow, not a color swap or unrelated redesign.
