#!/bin/sh
set -eu

root_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
source_dir="$root_dir/skills/prompt-master-community"
codex_root="${CODEX_HOME:-$HOME/.codex}"
skills_dir="$codex_root/skills"
target_dir="$skills_dir/prompt-master-community"

case "$codex_root" in
  ""|/)
    printf 'Refusing unsafe CODEX_HOME: %s\n' "$codex_root" >&2
    exit 1
    ;;
esac

reject_symlink_components() {
  path=$1
  boundary=$2
  while [ "$path" != "$boundary" ] && [ "$path" != "/" ] && [ "$path" != "." ] && [ -n "$path" ]; do
    if [ -L "$path" ]; then
      printf 'Refusing to follow a symlinked path component: %s\n' "$path" >&2
      exit 1
    fi
    parent=$(dirname "$path")
    [ "$parent" = "$path" ] && break
    path=$parent
  done
  if [ "$path" = "$boundary" ] && [ -L "$path" ]; then
    printf 'Refusing to follow a symlinked Codex home: %s\n' "$path" >&2
    exit 1
  fi
}

reject_symlink_components "$target_dir" "$codex_root"

if [ "${1:-}" = "--dry-run" ]; then
  printf 'Would copy %s to %s\n' "$source_dir" "$target_dir"
  exit 0
fi

if [ -e "$target_dir" ] || [ -L "$target_dir" ]; then
  printf 'Refusing to overwrite existing skill: %s\n' "$target_dir" >&2
  printf 'Remove or rename it yourself, then rerun this installer.\n' >&2
  exit 1
fi

mkdir -p "$skills_dir"
tmp_dir=
cleanup() {
  if [ -n "${tmp_dir:-}" ] && [ -e "$tmp_dir" ]; then
    rm -rf -- "$tmp_dir"
  fi
}
trap cleanup EXIT HUP INT TERM

copy_regular_file() {
  source_path=$1
  target_path=$2
  if [ ! -f "$source_path" ] || [ -L "$source_path" ]; then
    printf 'Refusing non-regular skill source: %s\n' "$source_path" >&2
    exit 1
  fi
  cp "$source_path" "$target_path"
}

tmp_dir=$(mktemp -d "$skills_dir/.prompt-master-community.tmp.XXXXXX")
mkdir -p "$tmp_dir/agents" "$tmp_dir/references"
copy_regular_file "$source_dir/SKILL.md" "$tmp_dir/SKILL.md"
copy_regular_file "$source_dir/agents/openai.yaml" "$tmp_dir/agents/openai.yaml"
for reference in \
  capability-routing.md \
  coordination.md \
  evaluation.md \
  sources.md \
  task-shapes.md
do
  copy_regular_file "$source_dir/references/$reference" "$tmp_dir/references/$reference"
done
if [ -e "$target_dir" ] || [ -L "$target_dir" ]; then
  printf 'Refusing to install over a target created during installation: %s\n' "$target_dir" >&2
  exit 1
fi
mv "$tmp_dir" "$target_dir"
tmp_dir=
printf 'Installed prompt-master-community to %s\n' "$target_dir"
