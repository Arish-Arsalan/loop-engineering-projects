# Project 10 — Secrets Drill

This is "🔑 Secrets Drill": learn why `.env` fails in cloud clones.
Unlike most projects so far, there's nothing to fix in the code —
`use_secret.py` is already doing the right thing. The drill is about
understanding WHERE a secret lives in each environment, and why the
one that works perfectly on your laptop silently breaks the moment
something else clones your repo.

## What's in this folder
- `.env` — a real (fake/demo) secret, for local testing only.
- `.env.example` — a template showing what keys are needed, safe to
  commit (no real value in it).
- `.gitignore` — makes sure `.env` itself never gets committed.
- `use_secret.py` — reads the key from the environment and fails
  loudly and clearly if it's missing. This is correct behavior — a
  script that silently proceeds with no key would be worse.

## Part 1 — run it as-is (your laptop)
```
cd project10
pip install python-dotenv
python use_secret.py
```
You should see: `Loaded DEMO_API_KEY successfully: sk-d...ke`

## Part 2 — simulate a cloud clone
A Routine or GitHub Action doesn't copy your laptop's files — it does
a **fresh git clone** of your repo. Since `.env` is gitignored (on
purpose — you never want real secrets in git history), that clone
genuinely does not have it. Simulate that:

```
mv .env .env.backup
python use_secret.py
```

You should now see a clean, honest failure:
```
ERROR: DEMO_API_KEY is not set in this environment.
```

Restore it afterward: `mv .env.backup .env`

## Why this matters for real (not just an exercise)
Every Routine or GitHub Action you deploy from this course clones
your repo fresh, every single run. If any of your projects secretly
depended on a local `.env` you never told the platform about, they'd
fail exactly like Part 2 just did — silently, the first time it runs
unattended, with nobody watching to notice.

## You've already seen the correct fix — in Project 6
Look back at `doorbell.yml`:
```yaml
env:
  GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```
That `secrets.GITHUB_TOKEN` isn't reading a `.env` file at all — it's
reading from **GitHub's own secrets store**, configured in the repo's
Settings → Secrets and variables → Actions, completely separate from
anything in your git history. That's the actual fix this drill is
pointing at: secrets for cloud automation live in the platform's
secrets manager, not in a file that only exists on your machine.

## The actual takeaway
If you were to give this project's `DEMO_API_KEY` to a real GitHub
Action, the fix isn't "commit the .env anyway" (never do this — it
puts the real key in your git history permanently, even if you delete
it later). The fix is: add `DEMO_API_KEY` as a real secret in your
repo's GitHub settings, then reference it the same way `doorbell.yml`
references `GITHUB_TOKEN`.