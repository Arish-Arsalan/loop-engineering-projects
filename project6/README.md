# Project 6 — Doorbell Loop

This is "🔔 Doorbell Loop" from the practice projects: **react to
GitHub PRs automatically.** Concept 7, event-driven. The difference
from every project before this one: **nothing runs on a schedule or
by your hand.** GitHub itself fires this loop, the instant a PR opens.

## What's in this folder
- `doorbell_react.py` — the reaction. Runs the test suite, posts the
  real result as a PR comment, logs it to `progress.md`.
- `buggy_app/calc.py`, `tests/test_calc.py` — a working copy of the
  Project 4/5 code (already fixed, all tests pass), so the doorbell
  has something real to check when it fires.
- `progress.md` — the spine: a running log of every PR this loop has
  ever reacted to.

## ⚠️ Important: the workflow file goes at the REPO ROOT, not here
GitHub Actions only looks for workflows in `.github/workflows/` at
the **top level of your repo** — not inside `project6/`. I've put the
actual trigger file separately (`doorbell.yml`) — it needs to end up
at:

```
OPENCLW/.github/workflows/doorbell.yml       ← repo root
OPENCLW/project6/doorbell_react.py           ← this stays here
```

If you drop `doorbell.yml` inside `project6/.github/workflows/`
instead, GitHub will silently ignore it — the doorbell just won't
ring. This is the one project where folder placement isn't a
convention, it's a hard requirement.

## How to deploy it
1. In VS Code, at the very top level (next to project2, project3...),
   create `.github/workflows/` and put `doorbell.yml` there.
2. Push everything to GitHub (the whole OPENCLW repo).
3. Open a test pull request against the repo (any small change, even
   just editing a comment).
4. Within a minute, check the PR — a bot comment should appear with
   PASS/FAIL and the real test output. That's the doorbell ringing.

## Testing it before you push anything
You don't need a real PR to check the reaction script works:

```
cd project6
python doorbell_react.py --demo --pr-number 1 --pr-title "test"
```

This runs the exact same logic GitHub Actions will run, but prints
the comment instead of posting it (no token available locally). If
this shows a clean PASS with 4 passing tests, the reaction itself is
solid — only the trigger (the workflow file, GitHub's job) is left to
verify once it's live.

## Proving it's a real event-driven loop, not a fake one
Break something on purpose: change `buggy_app/calc.py`'s `average()`
back to the buggy version, rerun the demo command, and confirm you
get a FAIL comment with real failing test output — not a generic
"something's wrong." Then fix it again and confirm PASS returns. If
both directions work, the doorbell is checking something real, not
just always saying yes.