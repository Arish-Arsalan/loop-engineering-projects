# Project 8 — Daily Loop

This is "📅 Daily Loop": automate a real recurring chore. The chore
here is a daily learning log — a running, dated journal of what
actually got studied or practiced, drafted from real git activity so
it's evidence-based, not guessed.

## What's in this folder
- `.claude/skills/daily-learning-log/SKILL.md` — the process: check
  git activity from the last 24h, draft an entry from real commits,
  confirm with the user, append it.
- `learning_log.md` — the spine. This one's a bit different from
  earlier spines: it's not just state for the next run to read, it's
  the actual deliverable — a growing record you can look back on.

## Deploy it as a Routine
Same pattern as Project 3:
```
Prompt: Run the daily-learning-log skill and log today's entry.
Repo: this repo
Connectors: none needed — it just reads git log locally
Trigger: Schedule → daily, end of day (e.g. 9 PM)
```

## Important: the daily Routine cap
Claude Code Routines have a real limit — 5 runs/day on a Pro account
(15 on Max, 25 on Team/Enterprise). If you deploy Project 3's morning
brief AND Project 6's doorbell AND this daily log as Routines, that's
3 of your 5 daily runs already spoken for on a Pro plan, before
anything else. Worth checking your actual plan before scheduling all
three, and thinking about whether every one of them genuinely needs
to run daily.

## Why this one needs less infrastructure than Projects 4-7
No checker, no worktrees, no fake bugs to diagnose. This project's
lesson is simpler and more personal: pick something real, automate
the boring first draft of it (reading git log), but never let the
loop write down something you didn't actually confirm happened. The
"checker" here is just you, reading your own day back and correcting
it if it's wrong — a lighter-weight version of the maker-checker
idea from Projects 4-6.

## Proving it works
Run the skill by hand for a couple of days in a row (or via "run now"
on the Routine) and check: does each day get its own entry, does it
correctly skip re-logging a day that's already there, and does the
git-log draft actually reflect real commits rather than something
invented?