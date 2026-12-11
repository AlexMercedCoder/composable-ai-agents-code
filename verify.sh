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

verify_ch01_capture() {
  local tmp_out rc=0
  tmp_out="$(mktemp)"
  python3 examples/ch01_scorecard/run.py > "$tmp_out" || rc=1
  if [ "$rc" -eq 0 ]; then
    diff -u examples/ch01_scorecard/captures/expected_output.txt "$tmp_out" || rc=1
  fi
  if [ "$rc" -eq 0 ]; then
    python3 examples/ch01_scorecard/run.py \
      --profile examples/ch01_scorecard/profiles/coupled_invoice_prototype.json > /dev/null || rc=1
  fi
  rm -f "$tmp_out"
  return "$rc"
}

export PYTHONPATH="${PYTHONPATH:-}:src:."

check "compile package and examples" python3 -m compileall -q src examples
check "unit tests" python3 -m unittest discover -s tests -v
check "chapter 1 scorecard default and --profile runs match capture" verify_ch01_capture
check "chapter 2 baseline runs" python3 examples/ch02_baseline/run.py

printf '\npassed %s, failed %s\n' "$passed" "$failed"
test "$failed" -eq 0
