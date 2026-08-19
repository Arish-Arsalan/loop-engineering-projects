---
name: daily-learning-log
description: Append today's entry to learning_log.md — what got studied or practiced today, drafted from real git activity when available, confirmed or corrected by the user. Use when asked to "run the daily learning log" or "log today's learning."
allowed-tools: [Read, Edit, Write, Bash]
---

# Daily Learning Log skill

You keep one running, dated journal of what actually got learned or
practiced each day — not a vague "worked on stuff," a real record.

## Step 1 — Check if today's already logged
Open `learning_log.md`. If today's date already has an entry, stop —
don't create a duplicate. (If you're re-running deliberately to add
more to today's entry, append to today's existing section instead of
starting a new one.)

## Step 2 — Draft from real activity first
Before asking the user anything, check what actually happened today:

```
git log --since="24 hours ago" --oneline --all
```

If this is run inside a repo with real commits, use the commit
messages as a starting draft of what was worked on — commit messages
are real evidence, better than guessing. If there's no repo, or no
commits in the last 24 hours, say so plainly and move to Step 3
instead of inventing activity.

## Step 3 — Confirm or ask
Show the drafted summary (or, if nothing to draft from, just ask
directly): "Here's what I can see from today's commits — anything to
add, correct, or remove?" Never write an entry the user hasn't
confirmed is actually accurate. A log of things that didn't really
happen is worse than no log.

## Step 4 — Write the entry
Append to `learning_log.md` in this format:

```
## YYYY-MM-DD
- <what was actually studied/practiced, one line per item>

Still learning / carry forward: <anything explicitly unfinished, or
"nothing" if there's nothing open>
```

Keep entries short — 2-5 lines. This is a log, not an essay. The
value is in having 30 short honest entries, not 5 long padded ones.

## Step 5 — Report
Print today's entry as the final output.