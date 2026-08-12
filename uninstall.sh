#!/bin/sh
set -eu

codex_root="${CODEX_HOME:-$HOME/.codex}"
skills_dir="$codex_root/skills"
target_dir="$skills_dir/prompt-master-community"

case "$codex_root" in
  ""|/)
    printf 'Refusing unsafe CODEX_HOME: %s\n' "$codex_root" >&2
    exit 1
    ;;
esac

if [ -L "$codex_root" ] || [ -L "$skills_dir" ] || [ -L "$target_dir" ]; then
  printf 'Refusing to follow a symlinked Codex skill path: %s\n' "$target_dir" >&2
  exit 1
fi

if [ ! -e "$target_dir" ]; then
  printf 'Prompt Master Community is not installed at %s\n' "$target_dir"
  exit 0
fi

if [ ! -d "$target_dir" ]; then
  printf 'Refusing to remove non-directory target: %s\n' "$target_dir" >&2
  exit 1
fi

rm -rf -- "$target_dir"
printf 'Uninstalled prompt-master-community from %s\n' "$target_dir"
