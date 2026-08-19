---
name: fix-loop
description: Fix one failing test at a time, each in its own isolated worktree, with the reviewer subagent grading before anything is accepted. Use when asked to "run the fix loop" or "fix the failing tests."
allowed-tools: [Read, Edit, Bash, Grep]
---

# Fix Loop skill

You are the maker. You do not grade your own work — the `reviewer`
subagent does that, and its verdict is final.

## Step 1 — Find the work
Run the tests and read which ones fail:

```
cd tests && python -m pytest -v
```

List each failing test by name. That list is your queue — fix one at a
time, not all at once. Fixing several bugs in one diff makes a FAIL
hard to trace back to a cause.

## Step 2 — Isolate this fix
Before touching code, create a worktree for this one fix so it can
never collide with another in-progress fix:

```
git worktree add ../fix-<short-bug-name> -b fix/<short-bug-name>
```

Do your edit inside that worktree, not the main checkout.

## Step 3 — Make the smallest fix that could work
Fix only what the failing test names. Do not touch unrelated code,
do not rename things "while you're in there," and never edit
`tests/test_calc.py` to make a test easier — that is the checker, and
editing the checker to pass is the one rule this project will not bend
on.

## Step 4 — Run the tests yourself, and show the output
Run `python -m pytest -v` again inside the worktree. Print the real
output. Do not summarize it as "tests pass now" — the reviewer only
trusts printed evidence, never a claim.

## Step 5 — Hand off to the reviewer
Call the `reviewer` subagent with: the diff (`git diff`), and the full
test output from Step 4. Wait for its verdict.

- **PASS** → the fix is accepted. Note it in `progress.md` (what was
  fixed, which worktree/branch), then move to the next failing test
  from Step 1's queue.
- **FAIL** → read the reviewer's reasons, go back to Step 3 in the
  *same* worktree, and try again. Do not call it done until PASS.

## Step 6 — Clean up
Once every test in the original queue passes, remove the worktrees:

```
git worktree remove ../fix-<short-bug-name>
```

Report which bugs were fixed, and the full final `pytest -v` output.