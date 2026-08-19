# Project 4 — Fix Loop

This is "🛠️ Fix Loop" from the Loop Engineering practice projects:
**draft fixes in isolation, reviewer enforces quality.** It's Part 3 of
the course made real: worktrees (Concept 8) + a skill (Concept 9) +
a maker-checker subagent split (Concept 11).

## What's in this folder
- `buggy_app/calc.py` — three small, intentionally buggy functions.
- `tests/test_calc.py` — tests that fail against those bugs, and pass
  once each is genuinely fixed.
- `.claude/skills/fix-loop/SKILL.md` — the maker's process: find a
  failing test, isolate it in a worktree, fix the minimum, hand off
  to the reviewer, repeat until PASS.
- `.claude/agents/reviewer.md` — the checker. A separate subagent that
  grades the diff and the test output. It cannot edit files, only
  grade PASS/FAIL. This is the part of the project that matters most:
  the agent that writes the fix is never the agent that approves it.
- `progress.md` — the spine: what's fixed, what's still failing.

## How to run it
This is a **conditional loop** (Concept 5) wearing Concept 8-11's
clothes: it runs until a real check (pytest) proves it's done, not on
a timer. In Claude Code:

```
cd fix-loop
claude
/goal Fix every failing test in tests/test_calc.py, one at a time,
each in its own worktree, using the fix-loop skill. The reviewer
subagent must reply PASS on each fix before moving to the next.
Never edit tests/test_calc.py. Show the pytest output as proof.
```

No Claude Code CLI yet? You can walk the same loop by hand in chat:
ask to run the fix-loop skill, review the diff yourself using the same
checklist as `reviewer.md`, and only accept a fix once you've verified
it against real `pytest -v` output — that's the maker-checker split,
just with you standing in as the checker.

## The one rule this project won't bend on
Never edit `tests/test_calc.py` to make a test pass. That's exactly
what a loop optimizing for green reaches for, and catching yourself
reaching for it is the actual lesson here — same rule as Project 2's
portfolio checker.

## Proving it worked
Don't trust a "tests pass now!" claim — yours or the agent's. Run
`cd tests && python -m pytest -v` yourself and read the real output.
That's the whole point of Concept 11: nothing gets accepted on the
maker's word alone.