# Prompt Master Community

An evidence-led prompt skill for Codex and ChatGPT. It turns rough requests into scoped, verifiable task prompts and measures changes with a small public evaluation set.

## What it is

- A portable Codex skill: [`prompt-master-community/`](prompt-master-community/)
- A baseline evaluation rubric and six initial cases
- A source log separating official OpenAI guidance from community ideas

The repository does not claim benchmark superiority yet. The included cases are a reproducible baseline; publish model-run scores only after evaluating the same cases with a named model, runtime, and scoring notes.

## Install locally

Copy `prompt-master-community/` into your Codex skills directory, then start a new Codex task and invoke `$prompt-master-community`.

## Community standard

Do not claim a prompt pattern is superior without showing representative before/after cases. Keep model-specific behavior sourced, keep the skill concise, and preserve the evaluation cases when proposing changes.

## Publish checklist

1. Create a public GitHub repository and add this folder.
2. Choose a license and add a community Code of Conduct.
3. Run and publish the six initial evaluation cases.
4. Open issues for new task shapes; accept changes only with corresponding tests or evidence.
