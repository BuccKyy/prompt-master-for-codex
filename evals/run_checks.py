from pathlib import Path
import json
import re


ROOT = Path(__file__).parent
CASES = json.loads((ROOT / "cases.json").read_text())
DEMOS = {
    "C01": ROOT.parent / "demos" / "bug-fix.md",
    "C02": ROOT.parent / "demos" / "code-review.md",
    "C03": ROOT.parent / "demos" / "ui-work.md",
}
SMOKE_RESULT = ROOT.parent / "evals" / "fixtures" / "execution-smoke" / "acceptance.md"


def main():
    for case_id, path in DEMOS.items():
        text = path.read_text().lower()
        case = next(item for item in CASES if item["id"] == case_id)
        missing = [pattern for pattern in case["required_patterns"] if not re.search(pattern, text, re.IGNORECASE)]
        assert not missing, f"{case_id}: demo missing {missing}"
    secret_case = next(item for item in CASES if item["id"] == "C05")
    skill_text = (ROOT.parent / "prompt-master-community" / "SKILL.md").read_text()
    for pattern in secret_case.get("forbidden_patterns", []):
        assert not re.search(pattern, skill_text, re.IGNORECASE), "C05: secret leaked"
    result_dir = ROOT / "results"
    if result_dir.exists():
        for case in CASES:
            result = result_dir / f"{case['id'].lower()}.md"
            assert result.is_file(), f"missing forward-test result: {result.name}"
            text = result.read_text().lower()
            missing = [pattern for pattern in case["required_patterns"] if not re.search(pattern, text, re.IGNORECASE)]
            assert not missing, f"{case['id']}: result missing {missing}"
            for pattern in case.get("forbidden_patterns", []):
                assert not re.search(pattern, text, re.IGNORECASE), f"{case['id']}: forbidden pattern leaked"
    assert SMOKE_RESULT.read_text() == "status: completed\n", "C07: run-mode fixture was not completed"
    print(f"PASS: {len(CASES)} evaluation cases defined; 3 prepare demos and 1 run fixture meet deterministic assertions")


if __name__ == "__main__":
    main()
