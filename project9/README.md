# Project 9 — One-Off Runs: green ≠ success

This is "🟢 One-Off Runs → green ≠ success; always read transcripts."
The bug in this project is worse than Project 7's in one specific
way: **nothing here is lying.** No exception is swallowed, no
unconditional print statement. `run_check.py` genuinely, honestly
reports what it checked for. The problem is that what it checks for
isn't actually "success" — it's "the absence of one specific word."

## What's in this folder
- `buggy_app/calc.py`, `tests/test_calc.py` — both completely correct.
  The bug is not in the code or the tests.
- `run_check.py` — the checker. This is where the real bug lives.

## Run it exactly as shipped — don't fix anything yet
```
cd project9
python run_check.py
```

Read every line of output, not just the last one.

## What you should notice
The very first line of output is an error — the shell couldn't `cd`
into a folder. Pytest never ran. Zero tests were collected. Zero
tests passed. Zero tests failed. And yet the last line printed is:

```
=== SUCCESS: no failures detected. Green across the board. ===
```

with exit code 0 — the same signal a real, fully-passing run would
give a CI system or a script watching for success/failure.

## Why this happens (read run_check.py, don't just take my word)
Look at the actual check being performed:
```python
if "FAILED" not in output:
    print("=== SUCCESS ...")
```
"The word FAILED doesn't appear" is true in two completely different
situations: **everything passed**, or **nothing ran at all.** This
script can't tell those apart, because it never checks that anything
actually happened — only that nothing visibly went wrong.

There's also a real, boring root cause sitting right there: `TESTS_DIR`
points at a folder called `test`, but the actual folder is `tests`
(plural). A one-character typo silently turned a real test run into
no test run at all — and the checker was blind to the difference.

## The fix (try it yourself before checking here)
Two things need to change, not one:
1. The obvious bug: `TESTS_DIR = ROOT / "test"` should be
   `ROOT / "tests"`.
2. The real lesson: even with the typo fixed, the check itself is
   still fragile. A more honest check confirms tests actually ran —
   for example, parsing pytest's own summary line for a real count
   ("X passed") instead of just scanning for the absence of one word.
   A run that finds `0 passed` should never print "SUCCESS."

## Proving you actually fixed it
After fixing both, rerun `python run_check.py`. You should see the
real pytest output (3 tests, all passing) followed by a genuine
success message — and if you deliberately break `TESTS_DIR` again
afterward, the improved check should now say something honest like
"no tests were run" instead of claiming success.