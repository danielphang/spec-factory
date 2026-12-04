#!/usr/bin/env python3
"""Derive a gate verdict from an agent's verdict.json.

Usage: gate.py <path/to/verdict.json>

Prints one line of JSON and exits:
  0   pass             no failed check, no blocking, no should-fix
  10  pass-with-fixes  only should-fix findings
  20  fail             a failed check or a blocking finding
  2   invalid          the file is malformed, or a claim has no evidence behind it

Standard library only, so it runs anywhere python3 does.
"""
import json
import sys
from pathlib import Path

SEVERITIES = {"blocking", "should-fix", "nit"}
RESULTS = {"pass", "fail", "not-exercised"}
REQUIRED = ["stage", "round", "role", "inputs_read", "checks", "findings", "summary"]


def problems_in(verdict, folder):
    """Return a list of reasons the verdict cannot be trusted as written."""
    problems = [f"missing field: {key}" for key in REQUIRED if key not in verdict]
    if problems:
        return problems

    for i, check in enumerate(verdict["checks"]):
        name = check.get("name", f"#{i}")
        result = check.get("result")
        evidence = check.get("evidence", "")
        if result not in RESULTS:
            problems.append(f"check {name}: result must be one of {sorted(RESULTS)}")
        elif result == "not-exercised":
            if not evidence.strip():
                problems.append(f"check {name}: not-exercised needs a reason")
        elif not evidence or not (folder / evidence).is_file():
            problems.append(f"check {name}: evidence file not found: {evidence!r}")

    for i, finding in enumerate(verdict["findings"]):
        fid = finding.get("id", f"#{i}")
        severity = finding.get("severity")
        if severity not in SEVERITIES:
            problems.append(f"finding {fid}: severity must be one of {sorted(SEVERITIES)}")
        for key in ("location", "claim"):
            if not str(finding.get(key, "")).strip():
                problems.append(f"finding {fid}: missing {key}")
        if severity in ("blocking", "should-fix") and not str(finding.get("evidence", "")).strip():
            problems.append(f"finding {fid}: {severity} needs evidence")

    for i, deviation in enumerate(verdict.get("deviations", [])):
        if deviation.get("assessment") not in ("accepted", "rejected"):
            problems.append(f"deviation #{i}: assessment must be accepted or rejected")
    return problems


def derive(verdict):
    checks = verdict["checks"]
    findings = verdict["findings"]
    count = lambda severity: sum(1 for f in findings if f["severity"] == severity)
    failed = [c["name"] for c in checks if c["result"] == "fail"]
    unproven = [c["name"] for c in checks if c["result"] == "not-exercised"]
    rejected = sum(1 for d in verdict.get("deviations", []) if d["assessment"] == "rejected")

    if failed or count("blocking"):
        gate, code = "fail", 20
    elif count("should-fix"):
        gate, code = "pass-with-fixes", 10
    else:
        gate, code = "pass", 0

    return code, {
        "gate": gate,
        "stage": verdict["stage"],
        "round": verdict["round"],
        "role": verdict["role"],
        "failed_checks": failed,
        "not_exercised": unproven,
        "blocking": count("blocking"),
        "should_fix": count("should-fix"),
        "nit": count("nit"),
        "rejected_deviations": rejected,
    }


def main(argv):
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        verdict = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as error:
        print(json.dumps({"gate": "invalid", "problems": [str(error)]}))
        return 2
    if not isinstance(verdict, dict):
        print(json.dumps({"gate": "invalid", "problems": ["verdict.json must be an object"]}))
        return 2

    problems = problems_in(verdict, path.parent)
    if problems:
        print(json.dumps({"gate": "invalid", "problems": problems}))
        return 2

    code, result = derive(verdict)
    print(json.dumps(result))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
