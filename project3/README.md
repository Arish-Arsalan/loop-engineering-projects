# Project 3 — Morning Brief with a Memory

This is the "Concept 6, scheduled" project from the Loop Engineering crash
course, built for someone running everything through claude.ai / a Claude
Code Routine instead of a terminal.

## What's in this folder
- `.claude/skills/daily-brief/SKILL.md` — the instructions (Concept 9: a
  skill, so the scheduled prompt itself can stay one line).
- `progress.md` — the spine (Concept 12/6): the memory file the loop reads
  first and writes last, every single run.

## Before you deploy: pick what it actually tracks
Right now the skill says "pick ONE thing to track." Decide that first —
examples: a GitHub repo's new issues, a topic's news, a competitor's
changelog, price of something. Edit Step 2 in SKILL.md to name the exact
source. A vague target = a vague brief.

## Deploy it as a Routine (web only, no terminal)
1. Put this folder in a GitHub repo (even a private throwaway one works).
   You need *a* repo because a Routine has to point at one — that's how
   it gets a place to read/write `progress.md`.
2. Go to `claude.ai/code/routines` and create a new Routine.
3. **Prompt** field — keep it to one line, the skill holds the detail:
   `Run the daily-brief skill and give me today's morning brief.`
4. **Repo** — select the repo you pushed this folder to.
5. **Connectors** — only add what the skill actually needs (e.g. web
   search/fetch if tracking news; a GitHub connector if tracking a repo).
   Fewer tools = fewer unattended mistakes (Concept 10).
6. **Trigger** — Schedule → every day at whatever time you want your
   brief waiting (e.g. 8:00 AM).
7. Save, then use "run now" once to test it before trusting the schedule.
   Check that `progress.md` in the repo actually got updated after the
   run — that's the proof the spine is working, not just the prompt.

## Why this needs a Routine and not just this chat
A chat box (this one included) only acts when you send a message — it
can't wake itself up at 8 AM. Routines run on Anthropic's servers on a
clock, laptop closed, which is what makes this an actual *loop* instead
of you re-asking for a brief every morning by hand.

## Proving the spine works (do this before trusting it unattended)
Run it twice by hand two days apart (or use "run now" twice). On the
second run, check the brief does NOT repeat what the first run already
reported, and that anything left "open" got carried forward. That's the
whole point of Concept 6 — memory that survives between runs.