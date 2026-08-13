"""Validate the public Codex plugin and marketplace package."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_NAME = "prompt-master-community"
PLUGIN_ROOT = ROOT / "skills" / PLUGIN_NAME


def load_object(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(value, dict), f"{path}: expected a JSON object"
    return value


def main() -> None:
    manifest_path = ROOT / ".codex-plugin" / "plugin.json"
    manifest = load_object(manifest_path)
    assert manifest["name"] == PLUGIN_NAME
    assert manifest["version"] == "0.1.1"
    assert manifest["skills"] == "./skills/"
    interface = manifest["interface"]
    for field in ("displayName", "shortDescription", "longDescription", "developerName", "category"):
        assert isinstance(interface.get(field), str) and interface[field].strip(), field
    assert isinstance(interface["defaultPrompt"], list)
    assert len(interface["defaultPrompt"]) <= 3
    for field in ("composerIcon", "logo", "logoDark"):
        assert interface[field] == "./assets/prompt-master-icon.png", field
        asset = ROOT / "assets" / "prompt-master-icon.png"
        assert asset.is_file(), f"missing plugin asset: {field}"
        assert asset.suffix.lower() == ".png", field

    marketplace_path = ROOT / ".agents" / "plugins" / "marketplace.json"
    marketplace = load_object(marketplace_path)
    entries = [entry for entry in marketplace.get("plugins", []) if entry.get("name") == PLUGIN_NAME]
    assert len(entries) == 1
    entry = entries[0]
    assert entry["source"] == {
        "source": "url",
        "url": "https://github.com/BuccKyy/prompt-master-for-codex.git",
        "ref": "main",
    }
    assert entry["policy"] == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
    assert entry["category"] == "Productivity"

    expected_files = (
        PLUGIN_ROOT / "SKILL.md",
        PLUGIN_ROOT / "agents" / "openai.yaml",
        PLUGIN_ROOT / "references" / "capability-routing.md",
        PLUGIN_ROOT / "references" / "coordination.md",
        PLUGIN_ROOT / "references" / "evaluation.md",
        PLUGIN_ROOT / "references" / "sources.md",
        PLUGIN_ROOT / "references" / "task-shapes.md",
    )
    for path in expected_files:
        assert path.is_file(), f"missing plugin payload: {path.relative_to(ROOT)}"
    print("PASS: Codex plugin and marketplace package")


if __name__ == "__main__":
    main()
