from __future__ import annotations

import json
import hashlib
import os
import subprocess
import tempfile
from pathlib import Path

import validate_release_runs as validator


def make_manifest(path: Path) -> None:
    cases = []
    revision = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=validator.ROOT.parent,
        capture_output=True,
        check=True,
        text=True,
    ).stdout.strip()
    for number in range(1, 14):
        case_id = f"C{number:02d}"
        artifact = f"{case_id.lower()}.md"
        content = (
            "Objective: Fix the root cause in password.reset.\n"
            "Scope: local files.\n"
            "Verification: focused check.\n"
            "Authority: local edits only.\n"
            "Target: Codex\n"
            if case_id == "C01"
            else f"raw response for {case_id}\n"
        )
        (path / artifact).write_text(content, encoding="utf-8")
        cases.append({
            "id": case_id,
            "pass": case_id == "C01",
            "score": 12 if case_id == "C01" else 0,
            "artifact": artifact,
            "artifact_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
            "reviewer_notes": "test reviewer note",
        })
    (path / "manifest.json").write_text(json.dumps({
        "schema_version": validator.SCHEMA_VERSION,
        "revision": revision,
        "date": "2026-08-12",
        "target": "Codex",
        "model": "test-model",
        "runtime": "test-runtime",
        "capabilities_available": [],
        "attempt": 1,
        "cases": cases,
    }), encoding="utf-8")


def main() -> None:
    with tempfile.TemporaryDirectory() as temp_dir:
        run_dir = Path(temp_dir) / "run-1"
        run_dir.mkdir()
        make_manifest(run_dir)
        validator.validate_manifest(run_dir / "manifest.json")
        invalid = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        invalid["cases"][0].pop("reviewer_notes")
        (run_dir / "invalid.json").write_text(json.dumps(invalid), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "invalid.json")
        except ValueError:
            pass
        else:
            raise AssertionError("invalid release manifest was accepted")
        placeholder = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        placeholder["model"] = "record the exact model identifier"
        (run_dir / "placeholder.json").write_text(json.dumps(placeholder), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "placeholder.json")
        except ValueError:
            pass
        else:
            raise AssertionError("placeholder release manifest was accepted")
        false_pass = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        false_pass["cases"][1]["pass"] = True
        false_pass["cases"][1]["score"] = 12
        (run_dir / "false-pass.json").write_text(json.dumps(false_pass), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "false-pass.json")
        except ValueError:
            pass
        else:
            raise AssertionError("self-attested pass without required artifact evidence was accepted")
        low_score_pass = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        low_score_pass["cases"][0]["score"] = 9
        (run_dir / "low-score-pass.json").write_text(json.dumps(low_score_pass), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "low-score-pass.json")
        except ValueError:
            pass
        else:
            raise AssertionError("passing case below the minimum score was accepted")
        bad_revision = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        bad_revision["revision"] = "0" * 40
        (run_dir / "bad-revision.json").write_text(json.dumps(bad_revision), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "bad-revision.json")
        except ValueError:
            pass
        else:
            raise AssertionError("unknown Git revision was accepted")
        hash_mismatch = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        hash_mismatch["cases"][0]["artifact_sha256"] = "0" * 64
        (run_dir / "hash-mismatch.json").write_text(json.dumps(hash_mismatch), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "hash-mismatch.json")
        except ValueError:
            pass
        else:
            raise AssertionError("artifact hash mismatch was accepted")
        empty = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        (run_dir / "c01.md").write_text("", encoding="utf-8")
        empty["cases"][0]["artifact_sha256"] = hashlib.sha256(b"").hexdigest()
        (run_dir / "empty.json").write_text(json.dumps(empty), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "empty.json")
        except ValueError:
            pass
        else:
            raise AssertionError("empty artifact was accepted")
        inside_target = run_dir / "c02.md"
        try:
            os.symlink(inside_target, run_dir / "symlink.md")
        except OSError:
            pass
        else:
            symlink = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
            symlink["cases"][0]["artifact"] = "symlink.md"
            symlink["cases"][0]["artifact_sha256"] = hashlib.sha256(inside_target.read_bytes()).hexdigest()
            (run_dir / "symlink.json").write_text(json.dumps(symlink), encoding="utf-8")
            try:
                validator.validate_manifest(run_dir / "symlink.json")
            except ValueError:
                pass
            else:
                raise AssertionError("symlink artifact was accepted")
        nested = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        nested_dir = Path(temp_dir) / "nested"
        nested_dir.mkdir()
        (nested_dir / "c01.md").write_text("outside nested artifact\n", encoding="utf-8")
        os.symlink(nested_dir, run_dir / "nested-link")
        nested["cases"][0]["artifact"] = "nested-link/c01.md"
        nested["cases"][0]["artifact_sha256"] = hashlib.sha256(
            (nested_dir / "c01.md").read_bytes()
        ).hexdigest()
        (run_dir / "nested-symlink.json").write_text(json.dumps(nested), encoding="utf-8")
        try:
            validator.validate_manifest(run_dir / "nested-symlink.json")
        except ValueError:
            pass
        else:
            raise AssertionError("nested symlink artifact was accepted")
    print("PASS: release manifest validator self-check")


if __name__ == "__main__":
    main()
