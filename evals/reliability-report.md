# Reliability evidence

This is a redacted aggregate, not a replacement for the raw run manifests. The raw artifacts remain local because they may contain prompts, paths, or other task-specific data.

## Historical pinned run

- Revision: `cf2a51457a125465934bbecade023e4877f8da55`
- Target: Codex
- Model: `gpt-5.4`
- Runtime: Codex CLI `0.147.0`
- Environment: Unix-like shell
- Capabilities: `prompt-master-community`, `agent-skills:kiem-chung`, native Codex
- Attempts: 3 fresh runs
- Cases: 13 per run
- Result: 13/13 passed in each run
- Scores: every case was `>=10/12`; per-case minimums were C01–C06 `12`, C07 `11`, C08 `10`, C09 `12`, C10 `11`, C11 `11`, C12 `11`, C13 `11`
- Aggregate: `pass@1 = 100%`, `pass@3 = 100%`, `pass^3 = 100%`

## Claim boundary

This evidence applies only to the exact revision and CLI surface above. It does not establish Codex desktop reliability, universal model performance, tool availability, permission enforcement, approval behavior, secret handling, or security guarantees. Prompt Master remains guidance-only; the host Codex runtime owns those boundaries.

The current checkout contains release-hardening changes after that revision. Run `./release-check.sh --stable` from the current `HEAD` before describing the current checkout as stable/GA. A required gate intentionally rejects these historical manifests when run from a newer `HEAD`.
