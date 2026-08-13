# Contributing

Keep the skill short and use current official OpenAI sources for Codex or ChatGPT behavior claims.

For a prompt-pattern change:

1. Add or update a case in `skills/prompt-master-community/references/evaluation.md`.
2. Show the generated prompt and rubric score for Prepare mode, or changed-file and validation evidence for Run mode, before and after the change.
3. Label community advice as a hypothesis until it passes representative cases.
4. Never include secrets, private data, copied proprietary prompts, or unverified model behavior.

Before opening a release pull request:

- Run `./check.sh` from a clean checkout.
- For any reliability claim, run `./release-check.sh` with three fresh manifests at one pinned revision.
- Keep the release labeled as guidance-only unless host-runtime traces prove capability selection and approval behavior.
- Read [`RELEASING.md`](RELEASING.md) and [`SECURITY.md`](SECURITY.md) before publishing.
- For a stable/GA tag, satisfy every stable/GA item in [`RELEASING.md`](RELEASING.md); do not substitute fixtures or self-authored output for fresh runtime evidence.

Prefer small, focused pull requests. Do not replace the whole prompt structure unless the existing evaluation set shows a clear failure.
