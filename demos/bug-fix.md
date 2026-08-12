# Bug Fix: Password Reset Login Failure

## Raw request

> Fix the login bug in our web app. It fails for some users after they reset their password.

## Paste-ready Codex prompt

```text
Objective:
Fix the login failure that affects some users after a password reset.

Context:
- Current symptom: login fails after a password reset for a subset of users.
- First reproduce or inspect the authentication and password-reset flow to identify the shared cause.

Scope:
- Start with the authentication and password-reset code paths.
- Keep edits to the smallest files needed.
- Preserve unrelated user changes and existing public APIs unless a change is necessary for the fix.

Requirements:
- Identify the root cause before editing.
- Handle the affected state consistently for all callers.
- Do not add dependencies or change authentication/security behavior beyond the required fix without asking first.

Verification:
- Add or update the smallest focused regression test if the repository has a matching test pattern.
- Run the focused test and the smallest related authentication check.

Authority:
Make in-scope local edits and run non-destructive validation. Ask before changing dependencies, schemas, secrets, auth policy, or files outside scope.

Final response:
Lead with the root cause. List changed files, checks run and their results, plus any remaining risk.
```

```text
Target: Codex
Optimized for: A root-cause fix with safe scope and focused verification.
```

## Why this is safer

It avoids guessing a cause, prevents broad auth rewrites, and asks for a test that would fail if the password-reset regression returns.
