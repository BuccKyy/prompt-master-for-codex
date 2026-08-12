from pathlib import Path
import json


ROOT = Path(__file__).parent
FIELDS = json.loads((ROOT / "fields.yaml").read_text())
REQUIRED = {
    field["name"]
    for category in FIELDS["field_categories"]
    for field in category["fields"]
    if field["required"]
}


def main():
    results = sorted((ROOT / "results").glob("*.json"))
    assert results, "No research results found"
    for path in results:
        data = json.loads(path.read_text())
        missing = REQUIRED - data.keys()
        assert not missing, f"{path.name}: missing {sorted(missing)}"
        assert isinstance(data["key_findings"], list) and data["key_findings"], f"{path.name}: key_findings"
    print(f"PASS: {len(results)} research records cover {len(REQUIRED)} required fields")


if __name__ == "__main__":
    main()
