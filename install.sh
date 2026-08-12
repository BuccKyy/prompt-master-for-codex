#!/bin/sh
set -eu

root_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
source_dir="$root_dir/prompt-master-community"
target_dir="${CODEX_HOME:-$HOME/.codex}/skills/prompt-master-community"

if [ "${1:-}" = "--dry-run" ]; then
  printf 'Would copy %s to %s\n' "$source_dir" "$target_dir"
  exit 0
fi

if [ -e "$target_dir" ]; then
  printf 'Refusing to overwrite existing skill: %s\n' "$target_dir" >&2
  printf 'Remove or rename it yourself, then rerun this installer.\n' >&2
  exit 1
fi

mkdir -p "$(dirname -- "$target_dir")"
cp -R "$source_dir" "$target_dir"
printf 'Installed prompt-master-community to %s\n' "$target_dir"
