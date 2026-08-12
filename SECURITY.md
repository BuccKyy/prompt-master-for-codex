# Security

Prompt Master is an instruction-only skill. Do not provide real credentials, private customer data, or production access in prompts, examples, issues, or pull requests.

The skill does not enforce approval, capability, or tool boundaries. Verify host-runtime tool traces and obtain the required approval before any external write, deployment, destructive operation, migration, or secret/authentication change.

Before publishing a release, run a secret/path scan over the staged contents and inspect the staged diff. Treat ignored `evals/runs/` data as private by default; only publish reviewed and redacted artifacts.

Do not publish a suspected credential leak or exploitable workflow as a public issue. After the repository is published, use a private GitHub Security Advisory or contact the repository maintainer through the repository's GitHub profile. Include reproduction steps without secrets and the smallest safe evidence.
