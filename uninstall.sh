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

if [ ! -e "$target_dir" ]; then
  printf 'Prompt Master Community is not installed at %s\n' "$target_dir"
  exit 0
fi

if [ ! -d "$target_dir" ]; then
  printf 'Refusing to remove non-directory target: %s\n' "$target_dir" >&2
  exit 1
fi

symlink=$(find "$target_dir" -type l -print -quit)
if [ -n "$symlink" ]; then
  printf 'Refusing to remove a skill containing a symlink: %s\n' "$symlink" >&2
  exit 1
fi

unexpected_files=$(find "$target_dir" -type f -print | while IFS= read -r file; do
  if [ "$file" = "$target_dir/SKILL.md" ] ||
    [ "$file" = "$target_dir/agents/openai.yaml" ] ||
    [ "$file" = "$target_dir/references/capability-routing.md" ] ||
    [ "$file" = "$target_dir/references/coordination.md" ] ||
    [ "$file" = "$target_dir/references/evaluation.md" ] ||
    [ "$file" = "$target_dir/references/sources.md" ] ||
    [ "$file" = "$target_dir/references/task-shapes.md" ]; then
    :
  else
    printf '%s\n' "$file"
  fi
done)
if [ -n "$unexpected_files" ]; then
  printf 'Refusing to remove files not created by this installer:\n%s\n' "$unexpected_files" >&2
  exit 1
fi

unexpected_dirs=$(find "$target_dir" -type d -print | while IFS= read -r directory; do
  if [ "$directory" = "$target_dir" ] ||
    [ "$directory" = "$target_dir/agents" ] ||
    [ "$directory" = "$target_dir/references" ]; then
    :
  else
    printf '%s\n' "$directory"
  fi
done)
if [ -n "$unexpected_dirs" ]; then
  printf 'Refusing to remove directories not created by this installer:\n%s\n' "$unexpected_dirs" >&2
  exit 1
fi

rm -rf -- "$target_dir"
printf 'Uninstalled prompt-master-community from %s\n' "$target_dir"
