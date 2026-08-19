#!/usr/bin/env python3
"""
doorbell_react.py — Project 6: Doorbell Loop

This is the BODY that fires when the doorbell rings (a PR is opened,
updated, or reopened). Concept 7: event-driven — nothing runs on a
schedule here. GitHub itself decides when this executes, by firing
the Action defined in .github/workflows/doorbell.yml at the repo root.

What it does, every time it fires:
1. Reads which PR triggered it (from GitHub Actions' environment, or
   from --demo args when testing locally without a real PR).
2. Runs a real check against the PR's changes (here: the test suite
   from Project 4/5, reused, so this project doesn't need a whole new
   codebase to react to).
3. Writes a PR comment with the real result — not a vague "looks
   good," a real PASS/FAIL with the actual test output.
4. Updates progress.md — the spine — so there's a durable log of
   every PR this loop has ever reacted to.

Local testing (no real PR needed):
    python doorbell_react.py --demo --pr-number 1 --pr-title "Fix average() bug"

Real use (inside GitHub Actions):
    python doorbell_react.py
(reads PR number/title from GITHUB_EVENT_PATH automatically)
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
TESTS_DIR = ROOT / "tests"
PROGRESS = ROOT / "progress.md"


def get_pr_context(demo, demo_number, demo_title):
    """Figure out which PR fired this — real GitHub event, or a demo."""
    if demo:
        return {"number": demo_number, "title": demo_title, "source": "demo"}

    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path or not Path(event_path).exists():
        print("No GITHUB_EVENT_PATH found and --demo not set. "
              "Run with --demo to test locally, e.g.:\n"
              '  python doorbell_react.py --demo --pr-number 1 --pr-title "test"')
        sys.exit(1)

    event = json.loads(Path(event_path).read_text())
    pr = event.get("pull_request", {})
    return {
        "number": pr.get("number"),
        "title": pr.get("title"),
        "source": "github_actions",
    }


def run_checks():
    """The real check this doorbell reacts with: the test suite."""
    if not TESTS_DIR.exists():
        return False, "No tests/ folder found — nothing to check."
    result = subprocess.run(
        "python -m pytest -v",
        cwd=str(TESTS_DIR),
        shell=True,
        capture_output=True,
        text=True,
    )
    passed = result.returncode == 0
    return passed, result.stdout


def build_comment(pr, passed, output):
    status = "✅ PASS" if passed else "❌ FAIL"
    return (
        f"### Doorbell Loop — automated check\n\n"
        f"**Status:** {status}\n\n"
        f"Triggered by PR #{pr['number']}: _{pr['title']}_\n\n"
        f"<details><summary>Test output</summary>\n\n```\n{output}\n```\n</details>\n"
    )


def post_comment(pr_number, body):
    """Post a real comment via the GitHub API, using the token GitHub
    Actions provides automatically. No-ops locally in demo mode."""
    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        print("[demo mode — would post this comment to the PR:]\n")
        print(body)
        return

    import urllib.request

    url = f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments"
    req = urllib.request.Request(
        url,
        data=json.dumps({"body": body}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        print(f"Comment posted: HTTP {resp.status}")


def update_progress(pr, passed):
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    existing = PROGRESS.read_text() if PROGRESS.exists() else "# Doorbell Loop — spine\n\n## Events handled\n"

    entry = f"- {timestamp} — PR #{pr['number']} ({pr['title']}) — {'PASS' if passed else 'FAIL'}\n"

    if "## Events handled" in existing:
        existing = existing.rstrip() + "\n" + entry
    else:
        existing = existing.rstrip() + "\n\n## Events handled\n" + entry

    PROGRESS.write_text(existing)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--pr-number", type=int, default=0)
    parser.add_argument("--pr-title", type=str, default="(demo PR)")
    args = parser.parse_args()

    pr = get_pr_context(args.demo, args.pr_number, args.pr_title)
    print(f"=== Doorbell rang: PR #{pr['number']} — {pr['title']} ({pr['source']}) ===\n")

    passed, output = run_checks()
    print(output)

    comment = build_comment(pr, passed, output)
    post_comment(pr["number"], comment)
    update_progress(pr, passed)

    print(f"\n=== Done. Result: {'PASS' if passed else 'FAIL'} ===")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()