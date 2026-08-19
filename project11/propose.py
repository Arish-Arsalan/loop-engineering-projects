#!/usr/bin/env python3
"""
propose.py — Project 11, Routine #1 of the gate.

This represents the FIRST Routine: it does real work (here, drafts a
change) and stops. It has no ability to actually apply anything
irreversible — that capability doesn't exist in this file at all.
It writes a proposal plus a random approval token to pending_approval.md
and waits for a human.

In a real deployment, this Routine would run on a schedule or event
trigger (Concept 3/7), just like Projects 3 and 6.
"""

import secrets
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
PENDING_FILE = ROOT / "pending_approval.md"
PROPOSED_CHANGE_FILE = ROOT / "proposed_change.txt"


def propose():
    # The "work": here, a simple text change proposal. In a real loop
    # this could be a diff, a PR, a deploy plan — anything irreversible
    # enough to need a second pair of eyes before it happens.
    proposal_text = (
        f"Proposed change generated at "
        f"{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}:\n"
        f"  -> Bump version string to v1.1.0 and update the changelog.\n"
    )
    PROPOSED_CHANGE_FILE.write_text(proposal_text)

    token = secrets.token_hex(8)

    pending_content = (
        f"# Pending Approval\n\n"
        f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}\n\n"
        f"## What's proposed\n"
        f"See proposed_change.txt for the full proposal.\n\n"
        f"## To approve this and let Routine #2 run it:\n"
        f"```\n"
        f"python execute.py --approve {token}\n"
        f"```\n\n"
        f"## To reject it:\n"
        f"Just don't run the command above. Delete this file if you\n"
        f"want to clear the pending state entirely.\n\n"
        f"<!-- token: {token} -->\n"
    )
    PENDING_FILE.write_text(pending_content)

    print("=== Routine #1 (propose) complete ===")
    print(f"Proposal written to {PROPOSED_CHANGE_FILE.name}")
    print(f"Approval needed — see {PENDING_FILE.name} for the exact command.")
    print("Routine #1 CANNOT execute this itself. That capability doesn't exist here.")


if __name__ == "__main__":
    propose()