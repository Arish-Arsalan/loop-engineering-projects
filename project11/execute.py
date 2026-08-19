#!/usr/bin/env python3
"""
execute.py — Project 11, Routine #2 of the gate.

This represents the SECOND Routine, triggered via an API call in a
real deployment (Concept: "an API call — another program starts it").
Here, the "API call" is simulated as a required --approve <token>
argument. It will not run without the EXACT token that propose.py
generated — meaning a human had to have actually opened
pending_approval.md and copy-pasted the real command, not guessed one.

This is the actual gate: Routine #1 can never approve its own work,
and Routine #2 can never run without proof that a human looked at
what was proposed.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
PENDING_FILE = ROOT / "pending_approval.md"
PROPOSED_CHANGE_FILE = ROOT / "proposed_change.txt"
APPLIED_LOG = ROOT / "applied_log.md"


def get_expected_token():
    if not PENDING_FILE.exists():
        print("No pending_approval.md found. Nothing has been proposed yet.")
        print("Run propose.py first.")
        sys.exit(1)

    content = PENDING_FILE.read_text()
    match = re.search(r"<!-- token: (\w+) -->", content)
    if not match:
        print("pending_approval.md exists but has no valid token. Corrupted or tampered with.")
        sys.exit(1)
    return match.group(1)


def execute(supplied_token):
    expected = get_expected_token()

    if supplied_token != expected:
        print("=== GATE CLOSED: approval token does not match. ===")
        print("Refusing to execute. Either you mistyped it, or this is")
        print("someone/something trying to trigger execution without a")
        print("human having actually read the proposal.")
        sys.exit(1)

    if not PROPOSED_CHANGE_FILE.exists():
        print("Token matched, but proposed_change.txt is missing. Nothing to apply.")
        sys.exit(1)

    change = PROPOSED_CHANGE_FILE.read_text()

    # The actual "irreversible" action — here, just appending to a log,
    # standing in for a real merge/deploy/delete.
    log_entry = f"APPLIED (approved via matching token):\n{change}\n"
    existing = APPLIED_LOG.read_text() if APPLIED_LOG.exists() else "# Applied Changes Log\n\n"
    APPLIED_LOG.write_text(existing + log_entry + "\n")

    PENDING_FILE.unlink()  # clear the pending state now that it's resolved

    print("=== GATE OPEN: token matched. Change applied. ===")
    print(f"Logged to {APPLIED_LOG.name}.")
    print("pending_approval.md cleared.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--approve", type=str, required=True,
                         help="The exact token from pending_approval.md")
    args = parser.parse_args()
    execute(args.approve)