from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1] / "skills" / "prompt-master-community"
skill = (ROOT / "SKILL.md").read_text()
metadata = (ROOT / "agents" / "openai.yaml").read_text()

assert skill.startswith("---\nname: prompt-master-community\ndescription: ")
assert skill.count("\n---\n") >= 1
assert "[TODO" not in skill
assert len(skill.splitlines()) < 500
for path in ("task-shapes.md", "evaluation.md", "sources.md", "coordination.md", "capability-routing.md"):
    assert (ROOT / "references" / path).is_file(), path
assert "## Codex Rules" in skill and "## ChatGPT Rules" in skill and "## Capability Selection" in skill
assert "relevant, confirmed available, and within the task's authority boundary" in skill
assert "Target: [Codex | ChatGPT | named target]" in skill
assert "## Initial Cases" in (ROOT / "references" / "evaluation.md").read_text()
assert "$prompt-master-community" in metadata
assert re.search(r'display_name: "Prompt Master for Codex"', metadata)
print("PASS: prompt-master-community structure")
