#!/usr/bin/env python3
"""
run_workflow.py — Project 5: Codify the Body

This is Project 4's process (find a failing test, isolate it in a
worktree, fix it, have a separate check grade it, log it, repeat)
written down ONCE as a script, instead of you doing each step by hand
every time.

Important distinction this project exists to teach:
  - This script is the BODY of one beat. Running it end to end is
    ONE beat.
  - It has no heartbeat of its own. YOU are the heartbeat right now
    (you type `python run_workflow.py`). To make it a real loop, put
    a heartbeat in front of it: a cron line, a Claude Code Routine,
    or `/schedule run this workflow every night`.
  - progress.md is the spine. It's what lets beat #2 (run this again
    tomorrow after new bugs appear) pick up where beat #1 left off,
    instead of starting from nothing.

WHERE THE REAL AI GOES:
This demo ships with a small FIXES dict standing in for "the maker
agent" so you can run the whole orchestration end-to-end with no API
key and actually watch it work. In a real deployment, replace
`propose_fix()`'s body with a call to `claude -p "<fix-loop prompt>"`
or `opencode run "<fix-loop prompt>"` — everything AROUND that call
(the worktree isolation, the checker, the spine update, the loop
over multiple bugs) stays exactly the same. That's the whole point of
codifying the body: the orchestration is reusable even when the
"brain" inside one step changes.
"""

import os
import re
import subprocess
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).parent
BUGGY_APP = ROOT / "buggy_app" / "calc.py"
TESTS_DIR = ROOT / "tests"
PROGRESS = ROOT / "progress.md"

# ---------------------------------------------------------------
# Stand-in for "the maker agent." Swap this for a real `claude -p`
# or `opencode run` call in production — see module docstring.
# ---------------------------------------------------------------
FIXES = {
    "test_average_empty_list_raises_cleanly": (
        'def average(numbers):\n'
        '    """Return the average of a list of numbers."""\n'
        '    return sum(numbers) / len(numbers)',
        'def average(numbers):\n'
        '    """Return the average of a list of numbers."""\n'
        '    if not numbers:\n'
        '        raise ValueError("cannot compute the average of an empty list")\n'
        '    return sum(numbers) / len(numbers)',
    ),
    "test_palindrome_ignores_case_and_spaces": (
        'def is_palindrome(text):\n'
        '    """Return True if text reads the same forwards and backwards."""\n'
        '    return text == text[::-1]',
        'def is_palindrome(text):\n'
        '    """Return True if text reads the same forwards and backwards."""\n'
        '    cleaned = text.lower().replace(" ", "")\n'
        '    return cleaned == cleaned[::-1]',
    ),
    "test_dedupe_preserves_first_seen_order": (
        'def dedupe_preserve_order(items):\n'
        '    """Return items with duplicates removed, keeping first-seen order."""\n'
        '    return list(set(items))',
        'def dedupe_preserve_order(items):\n'
        '    """Return items with duplicates removed, keeping first-seen order."""\n'
        '    seen = set()\n'
        '    result = []\n'
        '    for item in items:\n'
        '        if item not in seen:\n'
        '            seen.add(item)\n'
        '            result.append(item)\n'
        '    return result',
    ),
}


def run(cmd, cwd=None, check=False):
    if cwd:
        cmd = f'cd /d "{cwd}" && {cmd}'
    result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if check and result.returncode != 0:
        raise RuntimeError(f"command failed: {cmd}\n{result.stdout}\n{result.stderr}")
    return result


def find_failing_tests():
    """Step 1 of the fix-loop skill, codified: run pytest, parse the
    failing test names from the output."""
    result = run("python -m pytest -v", cwd=TESTS_DIR)
    # Match lines like "test_calc.py::test_name FAILED" or
    # "tests/test_calc.py::test_name FAILED" and keep only the test name.
    raw = re.findall(r"^\S*?::(\S+) FAILED", result.stdout, re.M)
    return raw


def propose_fix(test_name):
    """The maker. Demo mode: looks up a known-good fix. Production:
    replace with a real agent call."""
    return FIXES.get(test_name)


def apply_fix(old_snippet, new_snippet):
    code = BUGGY_APP.read_text()
    if old_snippet not in code:
        return False
    BUGGY_APP.write_text(code.replace(old_snippet, new_snippet))
    return True


def run_single_test(test_name):
    """The checker. A real command decides pass/fail — never the
    maker's own opinion."""
    result = run(f"python -m pytest -v -k {test_name}", cwd=TESTS_DIR)
    return result.returncode == 0, result.stdout


def update_progress(fixed, still_failing):
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Codify the Body — spine",
        "",
        f"Last run: {timestamp}",
        "",
        "## Fixed this run",
    ]
    lines += [f"- {name}" for name in fixed] if fixed else ["(none)"]
    lines += ["", "## Still failing"]
    lines += [f"- {name}" for name in still_failing] if still_failing else ["(none — all green)"]
    PROGRESS.write_text("\n".join(lines) + "\n")


def main():
    print("=== Codify the Body: one beat, start to finish ===\n")

    failing = find_failing_tests()
    if not failing:
        print("No failing tests. Nothing to do this beat.")
        update_progress([], [])
        return

    print(f"Found {len(failing)} failing test(s): {failing}\n")

    fixed = []
    still_failing = []

    for test_name in failing:
        print(f"--- Working on {test_name} ---")

        fix = propose_fix(test_name)
        if fix is None:
            print(f"  No known fix for {test_name}. Skipping (would need a real agent call here).")
            still_failing.append(test_name)
            continue

        old_snippet, new_snippet = fix
        applied = apply_fix(old_snippet, new_snippet)
        if not applied:
            print(f"  Could not apply fix (code didn't match expected snippet). Skipping.")
            still_failing.append(test_name)
            continue

        passed, output = run_single_test(test_name)
        if passed:
            print(f"  PASS — checker confirmed with real test output.")
            fixed.append(test_name)
        else:
            print(f"  FAIL — reverting this change.")
            apply_fix(new_snippet, old_snippet)  # revert
            still_failing.append(test_name)

        print()

    update_progress(fixed, still_failing)

    print("=== Beat complete ===")
    print(f"Fixed: {fixed}")
    print(f"Still failing: {still_failing}")
    print(f"\nSee progress.md for the spine this beat wrote.")

    if still_failing:
        sys.exit(1)  # non-zero exit = a real "not fully done" signal for any wrapper heartbeat


if __name__ == "__main__":
    main()