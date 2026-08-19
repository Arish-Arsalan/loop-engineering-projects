# Project 12 — Dreaming Loop

This is "💡 Dreaming Loop": a weekly meta-loop that proposes rule
changes with evidence. It's the capstone — instead of doing project
work, it looks back at how your *other* eleven loops actually
performed, using their real spine files as evidence, and drafts
suggestions. It never applies anything itself, same discipline as
Project 11's gate.

## What's in this folder
- `dreaming_loop.py` — reads every sibling project's spine file
  (`progress.md`, `learning_log.md`), pulls out real evidence (actual
  quoted lines — never invented), and drafts proposals.
- `proposals.md` — the output. Grows one dated section per run.

## How it finds evidence
It looks at every folder next to `project12` (so `project3`,
`project4`, `project6`, `project8`, etc. — whatever's actually there),
opens their spine files, and checks for real patterns:
- Repeated failure mentions → flags it for manual review, quoting the
  actual failing line.
- Spine still showing "not yet run" / placeholder text → flags that
  the Routine may never have actually fired, quoting the placeholder.
- Clean pass history with no failures recorded → notes it, no action
  needed.

Every single proposal is required to carry a direct quote from a real
file. If it can't find genuine evidence, it says so plainly instead
of inventing something to fill the space.

## Run it
```
cd project12
python dreaming_loop.py
```

Needs to sit next to your other project folders (same level as
`project3`, `project4`, etc. under OPENCLW) to find anything to
analyze.

## The one rule this project enforces
This script has no function that edits another project's files —
same pattern as Project 11's `propose.py`. It can only write to its
own `proposals.md`. Reading `proposals.md` and deciding what to
actually change is entirely on you — the loop dreams, it doesn't act.

## Deploying it as a real weekly Routine
```
Prompt: Run dreaming_loop.py and summarize any new proposals.
Repo: this repo (needs the whole workspace, not just project12)
Trigger: Schedule → weekly (e.g. Sunday evening)
```
Worth remembering the Routine daily cap from Project 8's README —
a weekly run barely touches it, so this one's cheap to keep running
alongside the others.

## Proving it actually reasons from evidence, not vibes
Run it once against your real projects and read `proposals.md`. Every
proposal should quote something real. If any proposal doesn't have a
genuine quote backing it, that's a bug in this script, not a feature
— report it back to whoever wrote it (in this case, me).