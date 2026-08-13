#!/bin/sh
set -eu

root_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$root_dir"
test -x "$root_dir/check.sh"
test -x "$root_dir/install.sh"
test -x "$root_dir/uninstall.sh"
test -x "$root_dir/release-check.sh"
sh -n "$root_dir/check.sh" "$root_dir/install.sh" "$root_dir/uninstall.sh" "$root_dir/release-check.sh"
python3 research/validate_skill.py
python3 research/validate_plugin_package.py
python3 research/validate_results.py
python3 release-scan.py --self-test
python3 release-scan.py
python3 evals/run_checks.py
python3 evals/test_validate_release_runs.py
install_tmp=$(mktemp -d)
trap 'rm -rf "$install_tmp"' EXIT HUP INT TERM
CODEX_HOME="$install_tmp/codex" "$root_dir/install.sh"
installed_skill="$install_tmp/codex/skills/prompt-master-community"
test -f "$installed_skill/SKILL.md"
test -f "$installed_skill/agents/openai.yaml"
test ! -e "$installed_skill/.DS_Store"
test ! -e "$installed_skill/evals"
printf 'user note\n' > "$installed_skill/user-note.txt"
if CODEX_HOME="$install_tmp/codex" "$root_dir/uninstall.sh" >/dev/null 2>&1; then
  printf 'FAIL: uninstaller removed a directory containing an extra user file\n' >&2
  exit 1
fi
test -f "$installed_skill/user-note.txt"
rm -f "$installed_skill/user-note.txt"
symlink_codex="$install_tmp/symlink-codex"
mkdir -p "$symlink_codex/skills"
ln -s "$symlink_codex/skills" "$symlink_codex/skills/prompt-master-community"
if CODEX_HOME="$symlink_codex" "$root_dir/install.sh" >/dev/null 2>&1; then
  printf 'FAIL: installer accepted a symlink target\n' >&2
  exit 1
fi
symlink_parent="$install_tmp/symlink-parent"
mkdir -p "$install_tmp/real-codex"
ln -s "$install_tmp/real-codex" "$symlink_parent"
if CODEX_HOME="$symlink_parent" "$root_dir/install.sh" >/dev/null 2>&1; then
  printf 'FAIL: installer followed an intermediate symlink\n' >&2
  exit 1
fi
if CODEX_HOME=/ "$root_dir/install.sh" >/dev/null 2>&1; then
  printf 'FAIL: installer accepted the filesystem root\n' >&2
  exit 1
fi
CODEX_HOME="$install_tmp/codex" "$root_dir/uninstall.sh"
test ! -e "$installed_skill"
printf 'PASS: public release checks\n'
