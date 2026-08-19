#!/usr/bin/env python3
"""
run_check.py — Project 9: One-Off Runs, green != success (fixed)

Fixed two things:
1. TESTS_DIR typo: "test" -> "tests"
2. The success check now requires a real passing count, not just
   the absence of the word "FAILED" (which was also true when
   nothing ran at all).
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
TESTS_DIR = ROOT / "tests"


def run_tests():
    cmd = "python -m pytest -v"
    full_cmd = f'cd /d "{TESTS_DIR}" && {cmd}' if sys.platform == "win32" else f'cd "{TESTS_DIR}" && {cmd}'
    result = subprocess.run(full_cmd, capture_output=True, text=True, shell=True)
    return result.stdout + result.stderr


def main():
    output = run_tests()
    print(output)

    match = re.search(r"(\d+) passed", output)
    passed_count = int(match.group(1)) if match else 0

    if "FAILED" not in output and passed_count > 0:
        print(f"=== SUCCESS: {passed_count} test(s) genuinely passed. ===")
        sys.exit(0)
    else:
        print("=== FAILURE: either something failed, or nothing ran at all. ===")
        sys.exit(1)


if __name__ == "__main__":
    main()