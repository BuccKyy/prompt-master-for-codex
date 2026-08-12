#!/bin/sh
set -eu

root_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$root_dir"
python3 research/validate_skill.py
python3 research/validate_results.py
python3 evals/run_checks.py
printf 'PASS: public release checks\n'
