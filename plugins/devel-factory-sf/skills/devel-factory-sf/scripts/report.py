#!/usr/bin/env python3
"""Build the mechanical part of a work item's REPORT.md from its verdict.json files.

Usage: report.py <the item's evidence folder>   (prints Markdown; redirect it into REPORT.md)

Prints one section per verdict (round/role order): its gate (via gate.py), a
`| check | result | evidence file |` table and its open findings. The gatekeeper adds
the prose (what changed, decisions, deferred items) above it. Standard library only.
"""
import json
import subprocess
import sys
from pathlib import Path

GATE = Path(__file__).with_name("gate.py")


def section(verdict_path, root):
    v = json.loads(verdict_path.read_text())
    gate = subprocess.run([sys.executable, str(GATE), str(verdict_path)], capture_output=True, text=True).stdout.strip()
    folder = verdict_path.parent.relative_to(root)
    lines = [f"### {folder} — {v.get('role', '?')} round {v.get('round', '?')}", "", f"gate: `{gate}`", "",
             "| check | result | evidence file |", "|---|---|---|"]
    lines += [f"| {c['name']} | {c['result']} | `{folder}/{c['evidence']}` |" if c["result"] != "not-exercised"
              else f"| {c['name']} | not-exercised | {c['evidence']} |" for c in v.get("checks", [])]
    open_findings = [f for f in v.get("findings", []) if f.get("severity") != "nit"]
    if open_findings:
        lines += ["", "Findings:"] + [f"- **{f['id']}** ({f['severity']}) {f['claim']} — {f.get('evidence', '')}"
                                      for f in open_findings]
    return "\n".join(lines)


def main(argv):
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    root = Path(argv[1])
    verdicts = sorted(root.glob("*/verdict.json"), key=lambda p: p.stat().st_mtime)
    if not verdicts:
        print(f"no verdict.json under {root}", file=sys.stderr)
        return 1
    print("\n\n".join(section(p, root) for p in verdicts))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
