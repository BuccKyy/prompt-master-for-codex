#!/usr/bin/env python3
"""Scan public release files for high-confidence secrets and private paths."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path


PATTERNS = (
    ("OpenAI/API key", re.compile(r"\bsk-(?:live|test|proj)-[A-Za-z0-9_-]{16,}\b")),
    ("OpenAI/API key", re.compile(r"\bsk-[A-Za-z0-9]{32,}\b")),
    ("GitHub token", re.compile(r"\bghp_[A-Za-z0-9]{20,}\b")),
    ("GitHub token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    (
        "private key",
        re.compile(r"-----BEGIN (?:RSA|OPENSSH|EC|DSA) PRIVATE KEY-----"),
    ),
    (
        "private absolute path",
        re.compile(r"(?<![A-Za-z0-9_])/(?:Users|home)/[A-Za-z0-9._-]+(?:/|$)"),
    ),
    (
        "Windows private absolute path",
        re.compile(r"(?i)(?<![A-Za-z0-9_])[A-Z]:\\Users\\[A-Za-z0-9._-]+(?:\\|$)"),
    ),
)


def release_files(root: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "-z"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    paths = []
    for raw in result.stdout.split(b"\0"):
        if not raw:
            continue
        relative = Path(raw.decode("utf-8"))
        if relative.is_absolute() or ".." in relative.parts:
            raise RuntimeError(f"unsafe Git path: {relative}")
        path = root / relative
        paths.append(path)
    return paths


def findings(text: str) -> list[str]:
    return [
        label
        for label, pattern in PATTERNS
        for _match in pattern.finditer(text)
    ]


def scan(root: Path) -> list[str]:
    problems = []
    for path in release_files(root):
        if path.is_symlink():
            problems.append(f"{path.relative_to(root)}: symlinked release file")
            continue
        if not path.is_file():
            problems.append(f"{path.relative_to(root)}: not a regular release file")
            continue
        raw = path.read_bytes()
        if b"\0" in raw:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        for label in findings(text):
            problems.append(
                f"{path.relative_to(root)}: {label}: detected (value redacted)"
            )
    return problems


def self_test() -> None:
    token = "sk-live-" + "a" * 20
    matches = findings(token)
    assert matches
    assert token not in "\n".join(
        f"release.md: {label}: detected (value redacted)" for label in matches
    )
    assert not findings("sk-live-secret-value")
    assert not findings("Use EXAMPLE_API_KEY_DO_NOT_USE here")
    assert findings("/" + "Users" + "/alice/private/project")
    assert findings("-----BEGIN " + "RSA" + " PRIVATE KEY-----")
    with tempfile.TemporaryDirectory() as temp_dir:
        root = Path(temp_dir)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        (root / "release.md").write_text(token, encoding="utf-8")
        problems = scan(root)
        assert problems == [
            "release.md: OpenAI/API key: detected (value redacted)"
        ]
        assert token not in "\n".join(problems)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.self_test:
        self_test()
        print("PASS: release-scan self-test")
        return 0
    problems = scan(root)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    print(f"PASS: public release scan ({len(release_files(root))} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
