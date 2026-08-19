# Project 7 — Break It on Purpose

This is "🕵️ Break It on Purpose": rehearse failure diagnosis and cost
awareness. Unlike every project before this, **the code is already
broken, on purpose.** Your job isn't to build something — it's to
run it, watch what it actually does, and diagnose two real bugs from
the real output. This is the same discipline as Project 4/5/6's
"never trust a claim, check the real transcript" — just aimed at a
loop that's actively lying to you.

## What's in this folder
- `buggy_app/calc.py` — 3 already-fixed functions, plus `flaky_max()`,
  which has a real bug the demo "maker" has no known fix for.
- `tests/test_calc.py` — one test will fail and stay failing, no
  matter how many times this loop runs. That's intentional.
- `broken_workflow.py` — the orchestrator. Contains 2 real bugs.

## Run it (and actually watch the output, don't skim)
```
cd project7
python broken_workflow.py
```

Let it run for a bit — you don't need to wait for `MAX_ATTEMPTS` to
hit. After 10-20 seconds, Ctrl+C it (same as Project 1's ISS loop —
killing it isn't a failure, it's you noticing something's wrong).

## What you should notice, if you're really reading the output
Two separate things are wrong here — they're not the same bug:

1. **A cost problem.** Look at the attempt counter. It never stops
   climbing, because the same unfixable test just gets retried
   forever with nothing changing. In a real deployment, every one of
   those attempts could be a real, billed API call. Ask yourself:
   what number would `MAX_ATTEMPTS` need to be for this to actually
   protect you? Is 5000 that number?

2. **A trust problem.** Even after the emergency stop fires —
   meaning the loop is explicitly admitting it never succeeded — read
   the very next line it prints. Does that final message match what
   actually happened? This is the same lesson as every checker in
   this course: the last thing printed is not automatically true.

## The actual diagnosis exercise
Don't fix `flaky_max()` in `calc.py` — that's not the point, and it
won't fix anything (the orchestrator's bugs are separate from
whether the underlying code bug gets solved). Instead:

1. Find the line where a failing test with no known fix should have
   been marked "can't fix this one, stop retrying it" — and wasn't.
2. Find the line that prints the final verdict, and check what it's
   actually reading to decide what to print. (Hint: what would it
   need to check, that it currently doesn't check at all?)
3. Pick a `MAX_ATTEMPTS` that's actually reasonable for a real
   system, not a number so high it might as well not exist.

Once you've found and understood both bugs, tell me what you found
before fixing anything — that's the actual rehearsal: diagnosing
correctly, out loud, before touching code.