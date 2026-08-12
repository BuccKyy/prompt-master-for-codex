#!/bin/sh
set -eu

root_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$root_dir"
./check.sh
python3 evals/validate_release_runs.py --required "$@"
printf 'PASS: reliability release gate\n'
