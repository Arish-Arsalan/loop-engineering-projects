# Project 5 — Codify the Body

This is "⚙️ Codify the Body" from the practice projects: **orchestration
as one re-runnable unit.** It's the course's "dynamic workflow" idea
(the interlude after Concept 11): instead of you walking through Project
4's steps by hand every time, the whole process — find failing tests,
isolate, fix, let a checker grade it, log it, repeat — is written down
once, as `run_workflow.py`.

## What's in this folder
- `buggy_app/calc.py`, `tests/test_calc.py` — the same 3 bugs from
  Project 4, reused so this project runs standalone.
- `run_workflow.py` — the orchestration script. **This is the body of
  one beat**, not a loop by itself.
- `progress.md` — the spine. Written fresh by every run of the script.

## The one idea this project is actually teaching
A workflow is the **body**, not the loop. Running `run_workflow.py`
once is one beat. It has no heartbeat and no memory of its own — run
it twice in a row and it just does the same job twice. What makes it a
real loop is putting a heartbeat in front of it:

```
python run_workflow.py                          # ← you, right now, are the heartbeat
/schedule every night, run this workflow          # ← a real heartbeat, in Claude Code
0 2 * * * cd project5 && python run_workflow.py   # ← a real heartbeat, in cron
```

Same script, same body, three different heartbeats. That's the whole
point: the orchestration is reusable independent of what starts it.

## How to run it
```
cd project5
python run_workflow.py
```

It will:
1. Run pytest and find every failing test.
2. For each one: apply a fix, re-run just that test, accept it only if
   the real test output says PASS, and revert it if not.
3. Write `progress.md` with exactly what happened this beat.
4. Exit with code 0 if everything passed, or 1 if something's still
   failing — a real signal any wrapper (cron, a Routine) can act on.

## Where the real AI goes (important — read this)
To actually run end-to-end without needing an API key, this script's
`propose_fix()` looks up a known-good fix from a small dictionary
instead of calling a real agent. **That's a stand-in.** In a real
deployment, `propose_fix()` is where you'd call `claude -p "<prompt>"`
or `opencode run "<prompt>"` with the fix-loop skill from Project 4.
Everything *around* that call — the checker, the spine update, looping
over multiple bugs — doesn't change at all. That's exactly what
"codifying the body" means: the maker can be swapped out; the
orchestration around it stays fixed.

## Proving it actually works
Reset `calc.py` to the buggy version (copy the 3 original buggy
functions back in) and run the script again. It should fix all 3 bugs
again, from scratch, and `progress.md` should show a fresh timestamp.
That re-runnability is the entire point of this project.