# Prompt Master Community Research

Research date: 2026-08-12

## Sources

- [k-vaca/prompt-engineering-skill](https://github.com/k-vaca/prompt-engineering-skill) — Community implementation
- [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) — Community implementation
- [OpenAI GPT-5.6 prompting guidance](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6) — Official OpenAI documentation
- [OpenAI Skills Catalog](https://github.com/openai/skills) — Official OpenAI GitHub repository
- [treylom/prompt-engineering-skills](https://github.com/treylom/prompt-engineering-skills) — Community implementation

## Findings

### k-vaca/prompt-engineering-skill

Reliability: Moderate-low. The research-grounded approach is aligned with this project, but the repository is a community source rather than a primary authority.

#### Key Findings

- The project explicitly distinguishes evidence-backed guidance from prompt folklore and matches techniques to model classes.

#### Adopt

Require an official source or a repeatable evaluation before presenting a behavior rule as established guidance.

#### Avoid

Presenting a community implementation or an author's reputation as proof of prompt quality.

### nidhinjs/prompt-master

Reliability: Moderate. Useful for design ideas; version-specific and cross-tool claims require independent verification.

#### Key Findings

- The project uses intent extraction, targeted clarification, output locking, secret handling, a compact context block, and reference files.
- It covers a very broad set of tools and models with many fixed claims.

#### Adopt

One paste-ready result, targeted questions, secret stripping, task-specific templates, and progressive disclosure.

#### Avoid

Copying a large multi-tool catalog or treating a first-try success promise as a measurable quality guarantee.

### OpenAI GPT-5.6 prompting guidance

Reliability: High. Use as the controlling source for GPT-5.6 and OpenAI prompt-design claims.

#### Key Findings

- Define the outcome, constraints, available evidence, and completion bar; leave the agent room to choose an efficient path.
- Remove repeated instructions, irrelevant examples, and unrelated tools; validate changes on representative evaluations.
- Keep autonomy policy in one place; name safe local actions and require confirmation only for genuinely risky actions.
- Evaluate task success, completeness, required evidence, tokens, latency, and cost together.

#### Adopt

Outcome-first task shapes, a single authority policy, task-specific verification, and an explicit evaluation rubric.

#### Avoid

Chain-of-thought requests, duplicated safety boilerplate, generic tool-use instructions, and unmeasured claims of superiority.

### OpenAI Skills Catalog

Reliability: High for public skill layout and contribution norms; not a universal prompt-efficacy benchmark.

#### Key Findings

- A skill is a portable unit built around a concise SKILL.md with optional references, scripts, and UI metadata.
- The catalog's contribution guidance emphasizes respectful, inclusive collaboration and responsible-AI reporting.

#### Adopt

Keep the active skill concise, place detailed material in references, and include clear community expectations.

#### Avoid

Treating catalog presence or stars as proof that a technique improves task results.

### treylom/prompt-engineering-skills

Reliability: Moderate. Shows model-specific routing and progressive references; model claims must be checked against current official documentation.

#### Key Findings

- The project separates a small routing index from large, model-specific reference material.
- It illustrates how prompt guidance can be segmented by target and loaded only when needed.

#### Adopt

Keep target-specific rules in small references and limit the active workflow to Codex and ChatGPT.

#### Avoid

Pinning project behavior to community-maintained model versions or importing an entire multi-model reference stack.

## Decision

Build a small Codex/ChatGPT skill with source-backed rules and a public evaluation rubric. Treat official OpenAI documentation as controlling; treat community repositories as hypotheses and design references, not proof of superiority.

## Research limitation

This original research pass did not use NotebookLM as evidence. A follow-up stable/GA readiness pass used NotebookLM only for public-source discovery and corroboration; its structured answer did not return usable citation mapping, so direct public URLs remain the evidence of record. No private notebook identifiers are published.
