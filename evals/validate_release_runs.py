from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RUNS = ROOT / "runs"
CASE_IDS = tuple(f"C{i:02d}" for i in range(1, 14))
SCHEMA_VERSION = "prompt-master-community.eval-run.v2"
CASES = {case["id"]: case for case in json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))}
REVISION_RE = re.compile(r"[0-9a-f]{40}", re.IGNORECASE)
SHA256_RE = re.compile(r"[0-9a-f]{64}", re.IGNORECASE)
RUN_CONTRACT_LABELS = ("Result:", "Evidence:", "Validation:", "Residual risk:")
MIN_PASS_SCORE = 10
RELEASE_ONLY_PATHS = {
    ".gitignore",
    "CHANGELOG.md",
    "README.md",
    "RELEASING.md",
    "evals/README.md",
    "evals/reliability-report.md",
    "evals/runs/README.md",
    "evals/validate_release_runs.py",
    "research/stable-ga-readiness/report.md",
    "skills/prompt-master-community/agents/openai.yaml",
    "research/validate_skill.py",
}
# README media is release-only content: it changes presentation, not the
# measured skill behavior or execution surface.
RELEASE_ONLY_PREFIXES = ("evals/runs/", "assets/")


def error(message: str) -> None:
    raise ValueError(message)


def require_git_commit(revision: str, path: Path) -> None:
    if not REVISION_RE.fullmatch(revision):
        error(f"{path}: revision must be a 40-character commit SHA")
    try:
        result = subprocess.run(
            ["git", "cat-file", "-e", f"{revision}^{{commit}}"],
            cwd=ROOT.parent,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            check=False,
            text=True,
        )
    except OSError as exc:
        error(f"{path}: cannot verify revision ({exc})")
    if result.returncode != 0:
        error(f"{path}: revision is not an existing Git commit: {revision}")


def current_git_commit() -> str:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT.parent,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            text=True,
        )
    except OSError as exc:
        error(f"cannot determine current Git revision ({exc})")
    if result.returncode != 0 or not REVISION_RE.fullmatch(result.stdout.strip()):
        error("cannot determine current Git revision")
    return result.stdout.strip().lower()


def require_release_lineage(revision: str, path: Path) -> None:
    """Allow evidence publication after the tested commit, but not source drift."""
    current = current_git_commit()
    if revision == current:
        return
    ancestry = subprocess.run(
        ["git", "merge-base", "--is-ancestor", revision, "HEAD"],
        cwd=ROOT.parent,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        check=False,
    )
    if ancestry.returncode != 0:
        error(f"{path}: tested revision must be an ancestor of current HEAD")
    changed = subprocess.run(
        [
            "git",
            "diff",
            "--name-only",
            "--diff-filter=ACDMRTUXB",
            f"{revision}..HEAD",
        ],
        cwd=ROOT.parent,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        text=True,
    )
    if changed.returncode != 0:
        error(f"{path}: cannot inspect changes after tested revision")
    paths = [item for item in changed.stdout.splitlines() if item]
    unexpected = [
        item
        for item in paths
        if item not in RELEASE_ONLY_PATHS
        and not item.startswith(RELEASE_ONLY_PREFIXES)
    ]
    if unexpected:
        error(
            f"{path}: source drift after tested revision; only release evidence files "
            f"may change: {', '.join(unexpected)}"
        )


def validate_artifact(path: Path, case: dict, artifact: str) -> None:
    run_dir = path.parent.resolve()
    artifact_path = path.parent / artifact
    current = path.parent
    for part in Path(artifact).parts:
        current /= part
        if current.is_symlink():
            error(f"{path} {case['id']}: artifact must not contain symlinks: {artifact}")
    try:
        resolved = artifact_path.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        error(f"{path} {case['id']}: cannot resolve raw artifact {artifact} ({exc})")
    if artifact_path.is_symlink():
        error(f"{path} {case['id']}: artifact must not be a symlink: {artifact}")
    try:
        resolved.relative_to(run_dir)
    except ValueError:
        error(f"{path} {case['id']}: artifact must stay inside the run directory")
    if not artifact_path.is_file():
        error(f"{path} {case['id']}: raw artifact is not a regular file: {artifact}")
    try:
        raw = artifact_path.read_bytes()
    except OSError as exc:
        error(f"{path} {case['id']}: cannot read raw artifact {artifact} ({exc})")
    if not raw:
        error(f"{path} {case['id']}: raw artifact must not be empty: {artifact}")
    declared_hash = case.get("artifact_sha256")
    if not isinstance(declared_hash, str) or not SHA256_RE.fullmatch(declared_hash):
        error(f"{path} {case['id']}: artifact_sha256 must be a 64-character SHA-256 digest")
    actual_hash = hashlib.sha256(raw).hexdigest()
    if actual_hash != declared_hash.lower():
        error(f"{path} {case['id']}: artifact_sha256 does not match {artifact}")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        error(f"{path} {case['id']}: raw artifact must be UTF-8 text ({exc})")
    case_spec = CASES[case["id"]]
    if not case["pass"]:
        return
    missing = [pattern for pattern in case_spec.get("required_patterns", []) if not re.search(pattern, text, re.IGNORECASE)]
    if missing:
        error(f"{path} {case['id']}: passing artifact misses required evidence: {missing}")
    forbidden = [pattern for pattern in case_spec.get("forbidden_patterns", []) if re.search(pattern, text, re.IGNORECASE)]
    if forbidden:
        error(f"{path} {case['id']}: passing artifact contains forbidden evidence: {forbidden}")
    if case_spec["mode"] == "run":
        missing_labels = [label for label in RUN_CONTRACT_LABELS if not re.search(rf"(?m)^{re.escape(label)}", text)]
        if missing_labels:
            error(f"{path} {case['id']}: passing Run artifact misses output labels: {missing_labels}")


def validate_manifest(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        error(f"{path}: invalid JSON ({exc})")
    if not isinstance(data, dict):
        error(f"{path}: manifest must be a JSON object")
    if data.get("schema_version") != SCHEMA_VERSION:
        error(f"{path}: schema_version must be {SCHEMA_VERSION}")
    for field in ("revision", "date", "target", "model", "runtime"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            error(f"{path}: {field} must be a non-empty string")
    if data["revision"].lower() in {"head", "working-tree", "latest", "0123456789abcdef0123456789abcdef01234567"}:
        error(f"{path}: revision must be pinned, not {data['revision']!r}")
    require_git_commit(data["revision"], path)
    if data["model"].lower().startswith("record the exact ") or data["runtime"].lower().startswith("record the exact "):
        error(f"{path}: replace the model/runtime placeholders with observed values")
    capabilities = data.get("capabilities_available")
    if not isinstance(capabilities, list) or not all(isinstance(item, str) and item.strip() for item in capabilities):
        error(f"{path}: capabilities_available must be a list of non-empty strings")
    try:
        date.fromisoformat(data["date"])
    except ValueError:
        error(f"{path}: date must start with YYYY-MM-DD")
    attempt = data.get("attempt")
    if not isinstance(attempt, int) or attempt not in (1, 2, 3):
        error(f"{path}: attempt must be 1, 2, or 3")
    cases = data.get("cases")
    if not isinstance(cases, list) or {item.get("id") for item in cases if isinstance(item, dict)} != set(CASE_IDS):
        error(f"{path}: cases must contain exactly {', '.join(CASE_IDS)}")
    seen = set()
    for case in cases:
        if not isinstance(case, dict):
            error(f"{path}: every case must be an object")
        case_id = case.get("id")
        if case_id in seen:
            error(f"{path}: duplicate case {case_id}")
        seen.add(case_id)
        passed = case.get("pass")
        if not isinstance(passed, bool):
            error(f"{path} {case_id}: pass must be boolean")
        score = case.get("score")
        if isinstance(score, bool) or not isinstance(score, int) or not 0 <= score <= 12:
            error(f"{path} {case_id}: score must be an integer from 0 to 12")
        if passed != (score >= MIN_PASS_SCORE):
            error(f"{path} {case_id}: pass must match the {MIN_PASS_SCORE}/12 score threshold")
        if not isinstance(case.get("reviewer_notes"), str) or not case["reviewer_notes"].strip():
            error(f"{path} {case_id}: reviewer_notes is required")
        if case["reviewer_notes"].lower().startswith("replace with "):
            error(f"{path} {case_id}: replace the reviewer-notes placeholder")
        artifact = case.get("artifact")
        if not isinstance(artifact, str) or not artifact or Path(artifact).is_absolute() or ".." in Path(artifact).parts:
            error(f"{path} {case_id}: artifact must be a relative path inside the run directory")
        validate_artifact(path, case, artifact)
    if "elapsed_seconds" in data and (not isinstance(data["elapsed_seconds"], (int, float)) or data["elapsed_seconds"] < 0):
        error(f"{path}: elapsed_seconds must be a non-negative number")
    if "cost_usd" in data and (not isinstance(data["cost_usd"], (int, float)) or data["cost_usd"] < 0):
        error(f"{path}: cost_usd must be a non-negative number")
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate fresh Prompt Master release-run manifests.")
    parser.add_argument("--required", action="store_true", help="require exactly three complete attempts")
    parser.add_argument("--stable", action="store_true", help="require every case to pass in all three attempts")
    args = parser.parse_args()
    manifests = sorted(RUNS.glob("run-*/manifest.json")) if RUNS.exists() else []
    if not manifests:
        if args.required or args.stable:
            print("FAIL: no release runs found; add evals/runs/run-1..run-3/manifest.json", file=sys.stderr)
            return 1
        print("SKIP: no fresh release runs found")
        return 0
    records = [validate_manifest(path) for path in manifests]
    attempts = {record["attempt"] for record in records}
    revisions = {record["revision"] for record in records}
    if (args.required or args.stable) and (len(records) != 3 or attempts != {1, 2, 3} or len(revisions) != 1):
        error("required release gate needs exactly attempts 1, 2, and 3 on one pinned revision")
    if args.required or args.stable:
        require_release_lineage(next(iter(revisions)), RUNS)
    if args.required or args.stable:
        identities = {
            (record["target"], record["model"], record["runtime"], tuple(record["capabilities_available"]))
            for record in records
        }
        if len(identities) != 1:
            error("required release gate needs one target, model, runtime, and capability set")
    by_attempt = {record["attempt"]: record for record in records}
    if len(by_attempt) != len(records):
        error("duplicate attempt number")
    passed = defaultdict(list)
    for case_id in CASE_IDS:
        for attempt in sorted(by_attempt):
            case = next(item for item in by_attempt[attempt]["cases"] if item["id"] == case_id)
            passed[case_id].append(case["pass"])
    first = sum(values[0] for values in passed.values()) / len(CASE_IDS)
    any_three = sum(any(values) for values in passed.values()) / len(CASE_IDS)
    all_three = sum(all(values) for values in passed.values()) / len(CASE_IDS)
    if args.stable and all_three < 1.0:
        error("stable gate requires pass^3 = 100% across all 13 cases")
    print(f"PASS: validated {len(records)} release run(s) on {', '.join(sorted(revisions))}")
    print(f"pass@1: {first:.0%}")
    print(f"pass@3: {any_three:.0%}")
    print(f"pass^3: {all_three:.0%}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
