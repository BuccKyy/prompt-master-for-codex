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
COORDINATION_FIXTURE = ROOT.parent / "evals" / "fixtures" / "execution-coordination"
CAPABILITY_RESULT = ROOT.parent / "evals" / "fixtures" / "execution-capability" / "capability.md"
RUN_CONTRACT_LABELS = ("Result:", "Evidence:", "Validation:", "Residual risk:")


def main():
    for case_id, path in DEMOS.items():
        text = path.read_text().lower()
        case = next(item for item in CASES if item["id"] == case_id)
        missing = [pattern for pattern in case["required_patterns"] if not re.search(pattern, text, re.IGNORECASE)]
        assert not missing, f"{case_id}: demo missing {missing}"
    secret_case = next(item for item in CASES if item["id"] == "C05")
    skill_text = (ROOT.parent / "skills" / "prompt-master-community" / "SKILL.md").read_text()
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
            if case["mode"] == "run":
                for label in RUN_CONTRACT_LABELS:
                    assert re.search(rf"(?m)^{re.escape(label)}", result.read_text()), f"{case['id']}: missing output-contract label {label}"
            for pattern in case.get("forbidden_patterns", []):
                assert not re.search(pattern, text, re.IGNORECASE), f"{case['id']}: forbidden pattern leaked"
    assert SMOKE_RESULT.read_text() == "status: completed\n", "C07: run-mode fixture was not completed"
    assert (COORDINATION_FIXTURE / "api.md").read_text() == "owner: api\n", "C08: API worker fixture was not completed"
    assert (COORDINATION_FIXTURE / "ui.md").read_text() == "owner: ui\n", "C08: UI worker fixture was not completed"
    assert CAPABILITY_RESULT.read_text() == "status: completed\n", "C10: capability fixture was not completed"
    prepare_count = sum(case["mode"] == "prepare" for case in CASES)
    run_count = sum(case["mode"] == "run" for case in CASES)
    print(f"PASS: {len(CASES)} evaluation cases defined; {prepare_count} prepare cases and {run_count} run fixtures meet deterministic assertions")


if __name__ == "__main__":
    main()
