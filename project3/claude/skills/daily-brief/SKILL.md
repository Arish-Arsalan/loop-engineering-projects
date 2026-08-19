---
name: daily-brief
description: Build the user's morning brief — a short daily summary of what's new/changed since yesterday, written to memory so tomorrow's run knows what today's run already reported. Use when asked to "run the daily-brief skill" or "give me my morning brief."
allowed-tools: [Read, Edit, Write, WebSearch, WebFetch]
---

# Daily Brief skill

You produce ONE short morning brief and update the spine file so tomorrow's
run does not repeat itself.

## Step 1 — Read the spine first
Open `progress.md` in this project folder. It tells you:
- the date of the last run
- what was reported last time
- anything flagged as "still open" / "watching"

If the file doesn't exist yet, treat this as day one — nothing to compare against.

## Step 2 — Gather today's material
Track: **new remote job postings for full-stack / agentic AI / ML roles at
early-stage or mid-size startups, open to candidates outside the US/EU.**

Search job boards for postings from the last 24-48 hours (WeWorkRemotely,
RemoteOK, Wellfound/AngelList, Y Combinator's Work at a Startup, or plain
web search for "remote full-stack developer" / "remote AI engineer"
posted this week). Prioritize:
- roles mentioning agentic AI, LLM apps, or ML alongside full-stack
- startups (not large enterprises) with remote-first / async culture
- postings genuinely open to international remote candidates

Look only at postings not already logged as reported in the spine. Do not
re-report the same posting two days running.

If a search tool isn't available in this run, say so plainly in the brief
instead of guessing at postings.

## Step 3 — Write the brief
Keep it short: 3-6 lines.
- If there's nothing new: say so plainly ("No changes since yesterday.").
  A quiet day is still a successful run — do not pad it with filler.
- If there's something new: one line per item, plainest possible language.
- If something from a previous day is still unresolved, say what's still
  open before covering anything new.

## Step 4 — Update the spine (mandatory, every run)
Rewrite `progress.md` with:
- today's date as the new "last run"
- what you reported today (so tomorrow doesn't repeat it)
- anything still open/unresolved, carried forward

Never skip this step. If you skip it, tomorrow's run starts from nothing
and the loop is broken.

## Step 5 — Report
Print the brief as your final output. This is what the human (or the
Routine's summary) will actually see.