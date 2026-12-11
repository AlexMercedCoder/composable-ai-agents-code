#!/usr/bin/env bash
set -u

passed=0
failed=0

check() {
  name="$1"
  shift
  if "$@"; then
    printf 'ok   %s\n' "$name"
    passed=$((passed + 1))
  else
    printf 'FAIL %s\n' "$name"
    failed=$((failed + 1))
  fi
}

export PYTHONPATH="${PYTHONPATH:-}:src:."

check "compile package and examples" python3 -m compileall -q src examples
check "unit tests" python3 -m unittest discover -s tests -v
check "chapter 1 scorecard matches committed capture" bash -c 'diff -u examples/ch01_scorecard/captures/expected_output.txt <(python3 examples/ch01_scorecard/run.py)'
check "chapter 2 baseline runs" python3 examples/ch02_baseline/run.py

printf '\npassed %s, failed %s\n' "$passed" "$failed"
test "$failed" -eq 0
