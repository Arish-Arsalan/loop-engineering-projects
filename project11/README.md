# Project 11 — Two-Routine Gate

This is "🚪 Two-Routine Gate": enforce human approval with an API
trigger. Everything before this project has been about a loop doing
work correctly. This one is about a loop that's structurally
**incapable** of doing the risky part without a human — not because
it's instructed to ask, but because the ability to act simply doesn't
exist in the same script that proposes the action.

## The core idea (from the course's own trigger types)
The docs describe three ways a Routine can start: a schedule, a
GitHub event, or **an API call** — "another program starts it... the
Routine runs exactly when there is something to check, not on a fixed
clock." This project uses that third kind on purpose: Routine #2 only
fires when something calls it with proof of approval.

## What's in this folder
- `propose.py` — **Routine #1.** Does the real work of drafting a
  change, writes it to `proposed_change.txt`, and generates a random
  approval token in `pending_approval.md`. This file has NO code path
  that applies the change. That capability literally doesn't exist
  here — you can't "forget" a safety check that was never written.
- `execute.py` — **Routine #2.** Applies the change for real, but
  only if called with the *exact* token from `pending_approval.md`.
  Wrong token, missing token, or no token at all — it refuses and
  exits with an error.

## Run the full gate yourself
```
cd project11
python propose.py
```
Open `pending_approval.md` — it shows you the exact command to run,
including the real token. That act of opening and reading the file
*is* the human approval step.

Try it wrong first, on purpose:
```
python execute.py --approve wrongtoken
```
Should refuse, cleanly, with a clear reason.

Then copy the real token from `pending_approval.md` and run the exact
command it gives you:
```
python execute.py --approve <the real token>
```
This should succeed, log the applied change to `applied_log.md`, and
clear `pending_approval.md`.

## Why this is a REAL gate, not just a warning message
A weaker version of this project might have `propose.py` print "Type
YES to continue" and read input directly — but that's still one
program, one process, one script that could technically skip its own
prompt. Here, `propose.py` has no `execute()` function at all. Even
if you wanted to make it auto-approve itself, there's no code to
delete to do that — you'd have to write the execution logic from
scratch, which is a much bigger, much more visible thing to sneak
into a "just proposes stuff" script.

## Deploying this as two real Routines
- Routine #1 (`propose.py`): trigger = schedule or GitHub event, same
  as Projects 3/6.
- Routine #2 (`execute.py`): trigger = **API call**. In Claude Code
  Routines, this means Routine #2 is invoked via its API endpoint,
  passing the approval token as a parameter — only a person (or a
  system they explicitly authorized) calling that API with the right
  token can make it run. A schedule or event trigger would defeat the
  entire point here; the whole design depends on nothing firing
  Routine #2 except a deliberate, external call.

## Proving the gate actually holds
Run `propose.py` twice in a row without ever approving the first one.
Confirm the second run's token is different from the first, and that
`execute.py` only accepts the token belonging to the most recent
`pending_approval.md` — an old, unused token should not still work.