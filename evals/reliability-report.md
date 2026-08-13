# Reliability evidence

This report summarizes the reviewed current release evidence. The three manifests under `evals/runs/run-1..run-3/` contain the identical pinned revision, exact metadata, per-case scores, reviewer notes, and SHA-256 digests. Only the reviewed and redacted `c01.md`–`c13.md` response artifacts are published; run-local workspaces and task files are excluded.

## Current scoped stable/GA CLI evidence

- Tested source revision: `a84a9aa25e5ae3cb95a405e353a4b727da09a995`
- Target: Codex
- Model: `gpt-5.4`
- Runtime: Codex CLI `0.147.0`
- Environment: Unix-like shell
- Capabilities: `prompt-master-community`, `agent-skills:kiem-chung`, native Codex
- Attempts: 3 fresh runs in separate Codex tasks
- Cases: 13 per run
- Result: 13/13 passed in each run
- Scores: per-case minima across the three runs are C01–C07 `12`, C08 `10`, C09 `11`, C10 `12`, C11–C13 `11`
- Aggregate: `pass@1 = 100%`, `pass@3 = 100%`, `pass^3 = 100%`
- Gates: `./check.sh`, `./release-check.sh`, and `./release-check.sh --stable` passed
- Privacy: public release scan passed; no credential or private absolute path was found in the published release set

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

The historical evidence above remains useful for comparison but is not used by the current release gate. The current scoped claim is defined by the three manifests and their shared revision in `evals/runs/`.
