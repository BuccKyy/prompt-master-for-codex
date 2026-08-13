# Stable/GA Readiness Research

Research date: 2026-08-12

## Executive decision

The repository is suitable for a carefully labeled public-alpha standalone Codex skill, but it is not stable/GA at the current HEAD until three fresh 13-case runs pass the current-revision gate. A plugin/ChatGPT distribution claim requires a separate plugin manifest and surface-specific validation; it should not be inferred from the standalone installer.

## Research method

Public OpenAI documentation and public GitHub sources were checked directly. NotebookLM was also used with the existing research notebook as a source-discovery and corroboration path. Its structured query returned no citation mapping, so direct source URLs below are the evidence of record; no private notebook identifier or private data is published.

## Sources

- **Agent Arena** — [1](https://github.com/JDKrasnick/agentarena/blob/main/README.md) [2](https://github.com/JDKrasnick/agentarena/blob/main/docs/SECURITY.md) [3](https://github.com/JDKrasnick/agentarena/blob/main/docs/LIVE_VALIDATION.md)
- **Codex skills community distribution** — [1](https://github.com/composio-community/awesome-codex-skills/blob/main/README.md) [2](https://developers.openai.com/codex/skills/create-skill.md)
- **OpenAI Evals** — [1](https://github.com/openai/evals/blob/main/README.md)
- **OpenAI plugin packaging** — [1](https://developers.openai.com/plugins/build/plugins.md) [2](https://github.com/openai/plugins/blob/main/README.md)
- **OpenAI prompting and model guidance** — [1](https://developers.openai.com/api/docs/guides/latest-model.md) [2](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md)
- **OpenAI plugin security and privacy** — [1](https://developers.openai.com/plugins/guides/security-privacy.md) [2](https://developers.openai.com/api/docs/guides/production-best-practices.md)
- **OpenAI skill authoring** — [1](https://developers.openai.com/codex/skills/create-skill.md) [2](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md)
- **Promptfoo** — [1](https://github.com/promptfoo/promptfoo/blob/main/README.md) [2](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)

## Findings

### Agent Arena

Reliability: Moderate for adversarial harness and approval-boundary design patterns; not evidence about Prompt Master itself.

#### Key findings

- Agent Arena emphasizes immutable run specifications, exact base commits, redacted artifacts, bounded rounds, and explicit review decisions. [Agent Arena](https://github.com/JDKrasnick/agentarena/blob/main/README.md)
- Its security documentation explicitly distinguishes worktree isolation from a hostile-code sandbox and says local processes retain the OS account's authority. [Security](https://github.com/JDKrasnick/agentarena/blob/main/docs/SECURITY.md)
- Its live validation notes classify provider failures and timeout anomalies as reasons not to make a release claim, which is a useful model for inconclusive reliability runs. [Live validation](https://github.com/JDKrasnick/agentarena/blob/main/docs/LIVE_VALIDATION.md)

#### Adopt

Keep release artifacts bound to an exact revision, preserve an inconclusive outcome for infrastructure failures, and state clearly that worktrees are not security boundaries.

#### Avoid

Do not call subagent isolation a sandbox, and do not count incomplete/timeout runs as passing evidence.

#### Release implication

The repository's current validator correctly rejects old HEAD evidence; future fresh-run capture should also record infrastructure failures as incomplete rather than fabricating scores.

#### Uncertainty

- whether full adversarial trajectory attacks are proportionate for this instruction-only skill

### Codex skills community distribution

Reliability: Moderate for adoption and onboarding patterns; official Codex docs control compatibility claims.

#### Key findings

- Public skill catalogs lead with a quickstart, manual install fallback, restart guidance, and a description-based trigger model. [Awesome Codex Skills](https://github.com/composio-community/awesome-codex-skills/blob/main/README.md)
- Community distribution pages improve adoption by making the install path, support surface, and scope visible before users install. [Awesome Codex Skills](https://github.com/composio-community/awesome-codex-skills/blob/main/README.md)
- Official docs distinguish standalone local skills from plugins intended for broader reusable distribution. [Build skills](https://developers.openai.com/codex/skills/create-skill.md)

#### Adopt

Keep the current dry-run, install, update, uninstall, rollback, support, and limitation documentation; add a clearly stated plugin package only if that is the chosen distribution contract.

#### Avoid

Do not hide runtime/surface limitations behind a generic 'works everywhere' badge or require unrelated integrations for the core skill.

#### Release implication

The current README is suitable for public-alpha CLI onboarding. Stable/GA still needs fresh evidence and a final maintainer review; desktop should be a separate compatibility claim.

#### Uncertainty

- community adoption rate
- Codex desktop behavior

### OpenAI Evals

Reliability: High for the principle of custom representative evals; the repository does not define Prompt Master's release threshold.

#### Key findings

- OpenAI Evals describes evaluations as a way to measure LLMs or systems built with LLMs and recommends custom evals that represent common workflow patterns. [OpenAI Evals](https://github.com/openai/evals/blob/main/README.md)
- The repository notes that private eval data can be used without exposing proprietary data publicly. [OpenAI Evals](https://github.com/openai/evals/blob/main/README.md)
- A framework does not remove the need for careful task-specific eval design and review; the repo calls out thoughtful experimentation as necessary. [OpenAI Evals](https://github.com/openai/evals/blob/main/README.md)

#### Adopt

Keep raw fresh runs private by default, publish redacted aggregates when appropriate, and require exact model/runtime/revision metadata for claims.

#### Avoid

Do not convert a fixture or a single successful transcript into a general reliability claim.

#### Release implication

The current requirement for three fresh runs, per-case scores, reviewer notes, hashes, and pinned HEAD is stronger than a static fixture and remains necessary for stable/GA.

#### Uncertainty

- statistical confidence beyond three runs

### OpenAI plugin packaging

Reliability: High for OpenAI packaging and distribution requirements.

#### Key findings

- The official packaging guide requires a .codex-plugin/plugin.json manifest and describes skills, MCP configuration, assets, and marketplace distribution as plugin components. [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins.md)
- OpenAI's current public plugin examples live in openai/plugins; the older openai/skills repository is marked deprecated for current plugin examples. [openai/plugins](https://github.com/openai/plugins/blob/main/README.md) [openai/skills](https://github.com/openai/skills/blob/main/README.md)
- A standalone skill remains a valid authoring/distribution unit for local Codex use, but it is not equivalent to a packaged public plugin. [Build skills](https://developers.openai.com/codex/skills/create-skill.md)

#### Adopt

Choose and document one support contract: standalone skill for local Codex, or a plugin bundle with manifest and marketplace metadata for plugin distribution.

#### Avoid

Do not call the current standalone installer a public plugin or imply ChatGPT plugin distribution without a manifest and surface-specific validation.

#### Release implication

Packaging is a product-scope decision, not a reason to add an MCP server. For the current repository, public-alpha CLI skill publication can remain standalone; plugin/ChatGPT claims require a separate package and test matrix.

#### Uncertainty

None recorded.

### OpenAI prompting and model guidance

Reliability: High for current OpenAI model and prompting guidance; measured results still depend on the host/runtime.

#### Key findings

- Current guidance favors outcome, relevant context, constraints, evidence, success criteria, and intentional autonomy boundaries over generic prompt padding. [GPT-5.6 model guidance](https://developers.openai.com/api/docs/guides/latest-model.md)
- OpenAI recommends removing repeated instructions and irrelevant tools, then validating each change on representative evaluations; reported quality, completeness, evidence, tokens, latency, and cost should be considered together. [GPT-5.6 model guidance](https://developers.openai.com/api/docs/guides/latest-model.md)
- Prompt behavior guidance is directional and not a universal guarantee; the documentation explicitly says workload results vary and should be measured. [Prompt guidance](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md)

#### Adopt

Keep Prompt Master outcome-first with one authority policy, task-specific verification, capability gating, and representative release cases.

#### Avoid

Do not claim best prompts, guaranteed success, universal model compatibility, or that more instructions automatically improve reliability.

#### Release implication

The existing 13-case rubric is the right type of evidence, but stable claims remain limited to the exact model/runtime/surface and current revision that pass the gate.

#### Uncertainty

- cross-model generalization
- desktop parity

### OpenAI plugin security and privacy

Reliability: High for public plugin security/privacy principles; it does not certify this repository.

#### Key findings

- Official plugin guidance calls for least privilege, explicit consent, defense in depth, server-side input validation, human confirmation for irreversible operations, and audit-friendly handling. [Security & Privacy](https://developers.openai.com/plugins/guides/security-privacy.md)
- The guidance says to include only data required for the prompt, avoid secrets in component data, publish retention expectations where data is stored, and redact PII before logs. [Security & Privacy](https://developers.openai.com/plugins/guides/security-privacy.md)
- OpenAI production guidance says API keys must not be exposed in code or public repositories and recommends environment variables or secret management. [Production best practices](https://developers.openai.com/api/docs/guides/production-best-practices.md)

#### Adopt

Keep the current guidance-only boundary, run a deterministic secret/path scan in CI, publish only reviewed aggregates or redacted artifacts, and test installer failure paths.

#### Avoid

Do not treat policy text or a static scan as proof that a host runtime enforces approvals, permissions, or secret handling.

#### Release implication

Current code has policy and a read-only security result, but automated scan evidence should be part of the public check before claiming release hygiene; fresh runtime evidence remains separate.

#### Uncertainty

- host-runtime enforcement
- complete PII detection

### OpenAI skill authoring

Reliability: High for skill structure, progressive disclosure, triggering, and metadata guidance.

#### Key findings

- A skill requires SKILL.md with name and description frontmatter; scripts, references, assets, and agents/openai.yaml are optional supporting surfaces. [Build skills](https://developers.openai.com/codex/skills/create-skill.md)
- The host first uses name and description for discovery and loads the body only after selection, so the description must state clear triggers and boundaries. [Build skills](https://developers.openai.com/codex/skills/create-skill.md)
- Official skill-creator guidance recommends concise instructions, progressive disclosure, and validation after real use; it warns against auxiliary files that do not directly support the skill. [skill-creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md)

#### Adopt

Keep the active SKILL.md focused, preserve references for conditional detail, and test both explicit invocation and description-based discovery.

#### Avoid

Do not grow the skill into a universal prompt encyclopedia or duplicate the same authority/safety rule across many sections.

#### Release implication

The current skill is structurally aligned and under the 500-line guidance; add packaging only if the support contract expands beyond standalone local Codex use.

#### Uncertainty

None recorded.

### Promptfoo

Reliability: Moderate for practical evaluation and red-team patterns; not an authority for Codex release thresholds.

#### Key findings

- Promptfoo presents local evaluation, red teaming, model comparison, CI/CD integration, and code scanning as complementary controls for LLM applications. [Promptfoo](https://github.com/promptfoo/promptfoo/blob/main/README.md)
- Its local-first positioning is useful for keeping prompts and evaluation data on the developer machine when public publication would expose sensitive content. [Promptfoo](https://github.com/promptfoo/promptfoo/blob/main/README.md)
- The project is a tool choice, not a requirement; Prompt Master can remain dependency-free because its current shell/Python checks cover its deterministic release contract. [Promptfoo](https://github.com/promptfoo/promptfoo/blob/main/README.md)

#### Adopt

Use the pattern of local, repeatable evaluation and CI gating without adding a heavyweight dependency until the existing harness shows a concrete gap.

#### Avoid

Do not add Promptfoo merely for branding or claim that a third-party harness proves host permissions or approval behavior.

#### Release implication

No code dependency is required for this release; the actionable gap is to run the repository's own privacy scan automatically and complete fresh runs.

#### Uncertainty

- whether external trajectory tooling improves this skill's measured score

## Minimal implementation decision

1. Keep the current support contract as a standalone, local Codex skill unless a plugin bundle is explicitly requested.
2. Keep the stable gate strict: current HEAD, three fresh runs, all 13 cases, score >=10/12, identical runtime metadata, and no high-severity security/privacy finding.
3. Add only deterministic release hygiene that closes a demonstrated gap: a high-confidence secret/path scan, atomic staged install, and uninstall refusal when user-owned files or symlinks are present.
4. Treat desktop and ChatGPT as separate measured surfaces; do not inherit CLI evidence.

## Remaining blocker

## Follow-up status — 2026-08-13

Three reviewed fresh runs now exist for the pinned post-hardening source revision. All 13 cases pass in all three runs, with every score at least 10/12; `./check.sh`, `./release-check.sh`, and `./release-check.sh --stable` pass in the current working tree. The release validator permits only release metadata/evidence after the tested source revision and rejects runtime-facing source drift. This establishes a scoped CLI release claim, not desktop/ChatGPT parity or host-runtime enforcement.
