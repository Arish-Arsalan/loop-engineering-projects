#!/usr/bin/env python3
"""
dreaming_loop.py — Project 12: Dreaming Loop

A weekly meta-loop. It doesn't do project work itself — it reads the
REAL spine files other loops have already written (progress.md,
learning_log.md, etc. in sibling project folders) and proposes rule
changes, each one backed by a direct quote from a real file, not a
vibe.

Like Project 11, this loop can only PROPOSE. It has no code path that
edits another project's files. A human reads proposals.md and decides
what, if anything, to actually change by hand.

Run it from inside project12/, with sibling project folders (project3,
project4, etc.) next to it — same layout as everything else you've
built in this course.
"""

import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
WORKSPACE = ROOT.parent  # the OPENCLW folder — where all sibling projects live
PROPOSALS_FILE = ROOT / "proposals.md"

# Files this loop knows how to read as "spines" — real evidence, not guesses.
SPINE_FILENAMES = ["progress.md", "learning_log.md"]


def find_spines():
    """Find every real spine file in sibling project folders."""
    spines = []
    if not WORKSPACE.exists():
        return spines
    for project_dir in sorted(WORKSPACE.iterdir()):
        if not project_dir.is_dir() or project_dir.name == ROOT.name:
            continue
        for filename in SPINE_FILENAMES:
            spine_path = project_dir / filename
            if spine_path.exists():
                spines.append((project_dir.name, spine_path))
    return spines


def analyze_spine(project_name, spine_path):
    """Pull real evidence out of one spine file. Returns a list of
    (finding, evidence_quote) tuples — every finding must cite
    something that's actually in the file."""
    content = spine_path.read_text(encoding="utf-8", errors="replace")
    findings = []

    fail_mentions = re.findall(r"^.*(?:FAIL|still failing|Still failing).*$", content, re.M)
    pass_mentions = re.findall(r"^.*(?:PASS|passing|passed).*$", content, re.M)

    if len(fail_mentions) >= 2:
        findings.append((
            f"{project_name}'s spine mentions failure {len(fail_mentions)} separate times.",
            fail_mentions[0].strip()[:120],
        ))

    if "not yet" in content.lower() or "not run yet" in content.lower():
        findings.append((
            f"{project_name}'s spine shows work that was never actually started or run.",
            [l.strip() for l in content.splitlines() if "not yet" in l.lower() or "not run" in l.lower()][0][:120],
        ))

    if len(pass_mentions) > 0 and len(fail_mentions) == 0:
        findings.append((
            f"{project_name}'s spine shows a clean run history, no recorded failures.",
            pass_mentions[-1].strip()[:120],
        ))

    return findings


def draft_proposals(all_findings):
    """Turn raw findings into actual proposed rule changes — each one
    still tied to the evidence that motivated it."""
    proposals = []
    for project_name, findings in all_findings.items():
        for finding_text, evidence in findings:
            if "never actually started" in finding_text:
                proposals.append({
                    "project": project_name,
                    "proposal": f"Check whether {project_name}'s Routine is actually deployed and firing — its spine suggests it may never have run for real.",
                    "evidence": evidence,
                })
            elif "failure" in finding_text and "separate times" in finding_text:
                proposals.append({
                    "project": project_name,
                    "proposal": f"{project_name} has a recurring failure pattern — worth a closer manual review rather than assuming it'll self-resolve.",
                    "evidence": evidence,
                })
    return proposals


def write_proposals(all_findings, proposals):
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [f"## Dreaming Loop run — {timestamp}", ""]

    if not all_findings:
        lines.append("No sibling project spines found to analyze. Nothing to propose this run.")
    elif not proposals:
        lines.append("Scanned all available spines. No concerning patterns found — nothing proposed this run.")
        lines.append("")
        lines.append("Projects scanned: " + ", ".join(all_findings.keys()))
    else:
        for p in proposals:
            lines.append(f"### Proposal: {p['proposal']}")
            lines.append(f"**Evidence** (from {p['project']}): `{p['evidence']}`")
            lines.append("")
        lines.append("**None of these are applied automatically.** Review each one, and if you agree, make the change yourself — this loop only proposes.")

    lines.append("\n---\n")

    existing = PROPOSALS_FILE.read_text() if PROPOSALS_FILE.exists() else "# Dreaming Loop — Proposals\n\n"
    PROPOSALS_FILE.write_text(existing + "\n".join(lines) + "\n\n")


def main():
    print("=== Dreaming Loop: weekly review, evidence only ===\n")

    spines = find_spines()
    if not spines:
        print(f"No sibling project spines found under {WORKSPACE}.")
        print("Make sure project12 sits next to your other project folders.")
        write_proposals({}, [])
        return

    all_findings = {}
    for project_name, spine_path in spines:
        print(f"Reading {project_name}/{spine_path.name}...")
        findings = analyze_spine(project_name, spine_path)
        if findings:
            all_findings[project_name] = findings

    proposals = draft_proposals(all_findings)

    print(f"\nScanned {len(spines)} spine file(s) across {len(set(p for p, _ in spines))} project(s).")
    print(f"Drafted {len(proposals)} proposal(s) — all backed by real quotes, none applied automatically.")

    write_proposals(all_findings, proposals)
    print(f"\nSee {PROPOSALS_FILE.name} for the full write-up.")


if __name__ == "__main__":
    main()