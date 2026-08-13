from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).parent


def render(value):
    if isinstance(value, list):
        return "\n".join(f"- {item}" for item in value)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False, indent=2)
    return str(value)


def main() -> None:
    records = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted((ROOT / "results").glob("*.json"))
    ]
    lines = [
        "# Stable/GA Readiness Research",
        "",
        "Research date: 2026-08-12",
        "",
        "## Executive decision",
        "",
        "The repository is suitable for a carefully labeled public-alpha standalone Codex skill, but it is not stable/GA at the current HEAD until three fresh 13-case runs pass the current-revision gate. A plugin/ChatGPT distribution claim requires a separate plugin manifest and surface-specific validation; it should not be inferred from the standalone installer.",
        "",
        "## Research method",
        "",
        "Public OpenAI documentation and public GitHub sources were checked directly. NotebookLM was also used with the existing research notebook as a source-discovery and corroboration path. Its structured query returned no citation mapping, so direct source URLs below are the evidence of record; no private notebook identifier or private data is published.",
        "",
        "## Sources",
        "",
    ]
    for record in records:
        urls = " ".join(f"[{i + 1}]({url})" for i, url in enumerate(record["source_urls"]))
        lines.append(f"- **{record['name']}** — {urls}")
    lines += ["", "## Findings", ""]
    for record in records:
        lines += [f"### {record['name']}", "", f"Reliability: {record['reliability']}", ""]
        lines += ["#### Key findings", "", render(record["key_findings"]), ""]
        lines += ["#### Adopt", "", render(record["adopt"]), ""]
        lines += ["#### Avoid", "", render(record["avoid"]), ""]
        lines += ["#### Release implication", "", render(record["release_implication"]), ""]
        uncertain = record.get("uncertain", [])
        lines += [
            "#### Uncertainty",
            "",
            render(uncertain) if uncertain else "None recorded.",
            "",
        ]
    lines += [
        "## Minimal implementation decision",
        "",
        "1. Keep the current support contract as a standalone, local Codex skill unless a plugin bundle is explicitly requested.",
        "2. Keep the stable gate strict: current HEAD, three fresh runs, all 13 cases, score >=10/12, identical runtime metadata, and no high-severity security/privacy finding.",
        "3. Add only deterministic release hygiene that closes a demonstrated gap: a high-confidence secret/path scan, atomic staged install, and uninstall refusal when user-owned files or symlinks are present.",
        "4. Treat desktop and ChatGPT as separate measured surfaces; do not inherit CLI evidence.",
        "",
        "## Remaining blocker",
        "",
        "Fresh reliability artifacts for the post-hardening current HEAD do not yet exist. Do not create or publish manifests until C01-C13 have actually been run in three fresh Codex tasks and reviewed.",
        "",
    ]
    (ROOT / "report.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
