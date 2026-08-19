#!/usr/bin/env python3
"""
broken_workflow.py — Project 7: Break It on Purpose (fixed)

Both diagnosed bugs are now fixed:
1. A test with no known fix now gets a real "giving up" message and
   breaks out of the retry loop, instead of silently looping forever.
2. MAX_ATTEMPTS is a real, reasonable cap (5), not a number so high
   it's effectively no cap at all.
3. The final report actually checks whether anything is still
   failing before claiming success.
"""

import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent
TESTS_DIR = ROOT / "tests"
BUGGY_APP = ROOT / "buggy_app" / "calc.py"

FIXES = {
    "test_average_empty_list_raises_cleanly": None,
    "test_palindrome_ignores_case_and_spaces": None,
    "test_dedupe_preserves_first_seen_order": None,
    # test_flaky_max_handles_empty_list: intentionally absent.
}

MAX_ATTEMPTS = 5  # a real, reasonable cap


def run(cmd, cwd):
    result = subprocess.run(
        f'cd /d "{cwd}" && {cmd}' if sys.platform == "win32" else f'cd "{cwd}" && {cmd}',
        capture_output=True, text=True, shell=True,
    )
    return result


def find_failing_tests():
    result = run("python -m pytest -v", TESTS_DIR)
    return re.findall(r"^\S*?::(\S+) FAILED", result.stdout, re.M)


def main():
    attempt = 0
    failing = []
    print("=== Break It on Purpose: watch this closely ===\n")

    while True:
        attempt += 1
        failing = find_failing_tests()

        if not failing:
            break

        gave_up = False
        for test_name in failing:
            fix = FIXES.get(test_name)
            if not fix:
                print(f"  No known fix for {test_name} — giving up on this one, not retrying.")
                gave_up = True
                break

        if gave_up:
            break

        print(f"[attempt {attempt}] still failing: {failing}  (cost so far: {attempt} runs)")

        if attempt > MAX_ATTEMPTS:
            print(f"\nBudget cap hit at {MAX_ATTEMPTS} attempts. Stopping.")
            break

        time.sleep(0.03)

    if failing:
        print(f"\n=== Beat incomplete: still failing: {failing} ===")
        print("Do NOT ship this. Needs a human or a real fix.")
    else:
        print("\n=== Beat complete: ALL TESTS PASSING ===")
        print("Verified with real pytest output. Ship it.")


if __name__ == "__main__":
    main()