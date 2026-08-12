from pathlib import Path
import json


ROOT = Path(__file__).parent
CATEGORY_MAPPING = {
    "Basic Info": ["basic_info", "Basic Info"],
    "Findings": ["findings", "Findings"],
}
SKIP = {"uncertain", "_source_file"}


def flatten(data):
    for key, value in data.items():
        if key in SKIP or key in data.get("uncertain", []):
            continue
        if isinstance(value, dict):
            yield from flatten(value)
        else:
            yield key, value


def render(value):
    if isinstance(value, list):
        return "\n".join(f"- {item}" for item in value)
    return str(value)


def main():
    records = [json.loads(path.read_text()) for path in sorted((ROOT / "results").glob("*.json"))]
    lines = ["# Prompt Master Community Research", "", "Research date: 2026-08-12", "", "## Sources", ""]
    lines += [f"- [{record['name']}]({record['source_url']}) — {record['source_type']}" for record in records]
    lines += ["", "## Findings", ""]
    for record in records:
        lines += [f"### {record['name']}", "", f"Reliability: {record['reliability']}", ""]
        for key, value in flatten(record):
            if key in {"name", "source_url", "source_type", "reliability", "research_date"}:
                continue
            lines += [f"#### {key.replace('_', ' ').title()}", "", render(value), ""]
    lines += [
        "## Decision",
        "",
        "Build a small Codex/ChatGPT skill with source-backed rules and a public evaluation rubric. Treat official OpenAI documentation as controlling; treat community repositories as hypotheses and design references, not proof of superiority.",
        "",
        "## Research limitation",
        "",
        "NotebookLM accepted all seven public sources, but its CLI query did not return content in this environment. This report uses the direct, cited sources only.",
    ]
    (ROOT / "report.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
